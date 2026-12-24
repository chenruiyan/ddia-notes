# DDIA 第二版 · 中文读书笔记

[在线阅读](https://chenruiyan.github.io/ddia-notes/) · [O’Reilly 原书](https://learning.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/ch01.html)

根据 Martin Kleppmann 和 Chris Riccomini 的 *Designing Data-Intensive Applications, 2nd Edition* 整理的个人学习笔记。各章以虚构的广告报表场景串起概念、交互实验、自测、英文复述和日语面试练习。例子与练习均为独立编写。

- [第 1 章　数据系统架构的取舍](https://chenruiyan.github.io/ddia-notes/#ch-01)　[实验源码](examples/rollup.py)
- [第 2 章　如何定义非功能需求](https://chenruiyan.github.io/ddia-notes/#ch-02)　[实验源码](examples/tail.py)
- [第 3 章　数据模型与查询语言](https://chenruiyan.github.io/ddia-notes/#ch-03)　[实验源码](examples/grain.py)

## 本地使用

直接打开 [docs/index.html](docs/index.html)。页面不依赖外部脚本。按 / 搜索全部章节，按 Esc 退出搜索。

在仓库根目录用 Python 3.9 或更高版本运行实验。仅需标准库，每个文件都包含结果断言。

    python3 examples/rollup.py
    python3 examples/tail.py
    python3 examples/grain.py

GitHub Pages 从 main 分支的 docs 目录发布。更新实验时请同步页面内嵌源码和预期输出。
