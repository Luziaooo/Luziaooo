"""Refresh the public repository section of a GitHub profile."""
import argparse
import html
import json
import os
import re
import string
from pathlib import Path
from urllib.request import Request, urlopen

START = "<!-- projects:start -->"
END = "<!-- projects:end -->"
README = Path(__file__).with_name("README.md")


def fetch(owner):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "profile-refresh"}
    if os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    page = 1
    while True:
        url = f"https://api.github.com/users/{owner}/repos?type=owner&per_page=100&page={page}"
        with urlopen(Request(url, headers=headers), timeout=30) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError("Unexpected GitHub response")
        yield from batch
        if len(batch) < 100:
            break
        page += 1


def escape(value):
    text = " ".join((value or "—").split())[:120]
    return "".join(html.escape(c) if c in "<>&" else chr(92) + c if c in string.punctuation else c for c in text)


def render(owner, repos):
    selected = {}
    for repo in repos:
        name = repo["name"]
        if (repo.get("private") is not False or repo.get("visibility") != "public"
                or repo["owner"]["login"].lower() != owner.lower()
                or repo["fork"] or repo["archived"] or repo.get("disabled")
                or name.lower() == owner.lower() or not repo.get("pushed_at")
                or not re.fullmatch(r"[a-zA-Z0-9_.-]+", name) or name in (".", "..")):
            continue
        selected[name] = repo
    if not selected:
        return "目前暂无可展示的公开项目。"
    rows = ["| 项目 | 简介 | 主要语言 | 最近推送（UTC） |", "| --- | --- | --- | --- |"]
    for name in sorted(selected, key=lambda n: (selected[n]["pushed_at"], n), reverse=True)[:8]:
        r = selected[name]
        link = f"[{escape(name)}](https://github.com/{owner}/{name})"
        rows.append(f"| {link} | {escape(r.get('description'))} | {escape(r.get('language'))} | {r['pushed_at'][:10]} |")
    return "\n".join(rows)


def replace(text, body):
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        raise ValueError("Expected one ordered pair of project markers")
    return text.split(START)[0] + START + "\n\n" + body + "\n\n" + END + text.split(END)[1]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--owner", default="Luziaooo")
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch("[a-zA-Z0-9-]+", args.owner):
        parser.error("Invalid owner")
    body = render(args.owner, fetch(args.owner))
    if args.preview:
        print(body)
    else:
        original = README.read_text(encoding="utf-8-sig")
        updated = replace(original, body)
        if updated != original:
            tmp = README.with_suffix(".md.tmp")
            tmp.write_text(updated, encoding="utf-8", newline="\n")
            tmp.replace(README)
