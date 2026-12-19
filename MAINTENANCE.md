# 维护主页项目列表

将本仓库的 main 分支推送到 GitHub 后，工作流会在首次上传、相关文件变更及每天北京时间 09:23 计划运行。GitHub 调度可能延迟。其他仓库的推送不会立即触发此工作流。需要立即更新时，在 Actions → Refresh public projects → Run workflow 选择 main。

脚本只替换 README.md 中 projects:start 和 projects:end 注释之间的内容。其他区域由你维护，包括原有的三个实验名称。如果将主页改为公开，先检查手写内容是否适合公开。

展示个人账号最近推送的 8 个公开项目，排除同名主页、分叉、归档和禁用仓库。简介来自仓库 About 的 Description。未填写时显示破折号。仓库转为私有后，下次成功刷新会移除对应条目，历史提交仍会保留。

工作流使用内置 GITHUB_TOKEN 写入当前仓库，不需要个人令牌。需要开启 Actions，允许工作流写入 main。分支保护如果禁止直接提交，推送会失败。没有变更时跳过提交。

本地使用 Python 3.10+，在仓库目录运行以下命令。

    python -B -m unittest -v
    python -B refresh.py --preview
    python -B refresh.py

第一行测试，第二行只预览，第三行写入本地 README.md。脚本不会修改 GitHub 账号的 Bio。
