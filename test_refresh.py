import io
import json
import unittest
from unittest.mock import patch

from refresh import START, END, fetch, render, replace


def repo(name="demo", **kwargs):
    return dict(dict(name=name, owner={"login": "dev"}, private=False, visibility="public",
                     archived=False, fork=False, pushed_at="2026-01-01T00:00:00Z"), **kwargs)


class ProfileTest(unittest.TestCase):
    def test_privacy(self):
        for changes in (dict(private=True), dict(visibility="internal"), dict(private=None),
                        dict(owner={"login": "other"}), dict(fork=True), dict(archived=True)):
            self.assertNotIn("demo", render("dev", [repo(**changes)]))
        self.assertNotIn("github.com", render("dev", [repo("DEV")]))

    def test_recent(self):
        rows = render("dev", [repo(f"app{i}", pushed_at=f"2026-01-{i:02}T00:00:00Z") for i in range(1, 10)])
        self.assertLess(rows.index("app9"), rows.index("app8"))
        self.assertNotIn("app1", rows)
        self.assertEqual(rows.count("https://"), 8)

    def test_escape(self):
        row = render("dev", [repo(description="a|b\n![image](url) <img>")])
        self.assertIn(r"a\|b", row)
        self.assertNotIn("![", row)
        self.assertNotIn("<img", row)

    def test_repeat(self):
        text = "before" + START + "old" + END + "after"
        result = replace(text, "new")
        self.assertTrue(result.startswith("before") and result.endswith("after"))
        self.assertEqual(result, replace(result, "new"))

    def test_invalid_markers(self):
        for text in ("", END + START, START + START + END):
            with self.assertRaises(ValueError):
                replace(text, "new")

    @patch("refresh.urlopen")
    def test_pages(self, request):
        request.side_effect = [io.BytesIO(json.dumps([repo()] * 100).encode()), io.BytesIO(b"[]")]
        self.assertEqual(len(list(fetch("dev"))), 100)
        self.assertIn("&page=2", request.call_args.args[0].full_url)
