# Luziaooo

**Java 工程师 · 正在学习用 Python 构建 AI Agent**

Java engineer exploring Python agents through backend debugging experiments.

☕ Java 17　·　🐍 Python　·　🔎 日志分析与检索增强生成

## 最近更新的公开项目

<!-- projects:start -->

| 项目 | 简介 | 主要语言 | 最近推送（UTC） |
| --- | --- | --- | --- |
| [sql2excel](https://github.com/Luziaooo/sql2excel) | 数据库查询导出excel | Python | 2026-12-20 |

<!-- projects:end -->

## 一个订单号，三个实验

订单号 A12 让服务报错，0012 却成功变成了 12。哪一种更难发现？

| 项目 | 我在验证的问题 | 本地进度 |
| --- | --- | --- |
| java-notes | 编号从接口到数据库，哪些信息可能丢失？ | JDK 17 可复现实验 |
| java-trace-agent | 怎样从包装异常中找到第一个业务栈帧？ | 5 项测试通过 |
| python-agent-lab | 找不到相关笔记时，能否避免调用模型？ | 4 项测试通过，模型使用测试替身 |

我关注的是工具给出的结论能否复查。比如，定位到 parseInt 只能说明数字转换失败。要决定是否保留字母，还得回到订单号的业务定义。

## 接下来

- [ ] 用更多脱敏堆栈评估定位准确率
- [ ] 对比直接返回笔记和本地模型生成的回答
- [ ] 尝试用 MCP 暴露只读检索工具

欢迎交流 Java 后端和 Python Agent 开发经验。
