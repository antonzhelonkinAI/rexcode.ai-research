<img src="../assets/rex.png" height="30" alt="RexCode.ai">　[English](README.md) · [Русский](README.ru.md) · **简体中文**

[← 全部期刊](../README.zh.md)　·　[动手试一试](https://antonzhelonkinai.github.io/rexcode.ai-research/04/zh.html#experiment)　·　[PDF](article-zh.pdf)　·　[ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/experiment-79-04-checks-zh.zip)

# 从 150 个点到 158 个点，为什么至少要移走 11 个？

Anton Zhelonkin · 借助 RexCode.ai 完成

第 04 期 · v1.0.0 · 2026-12-29

至少要移走 11 个旧点，再放入至少 19 个新点。 此界适用于 Samridh 这份布局的所有放置方式、旋转和翻转，对任意一个 79 × 79 点阵的 158 点解都成立。我们没有确定恰好移走 11 个点是否足够。

[阅读全文](article-zh.md)

![白点是 Samridh 的布局。五对旧点挡住了菱形标出的位置 (75, 75)。](figures/border-zh.svg)

## 数据和代码

解压 ZIP，在该目录使用 Python 3.10 或更新版本运行下列命令。把结果与 expected.txt 比较。程序核验两个解、单点插入、200 种叠放和 168 份指定点组清单。Green 的两个朝向都把特殊点对放在主对角线上。以中心为原点，[a,b] 表示点 (a,b) 及其绕中心依次旋转 90 度的像，[a,a] 只表示相对的两个点。程序不重跑当时的搜索。

```sh
python -I -B verify.py
```

完整排除需要用支持 2021 版语法的 Rust 稳定编译器（1.70 或更新版本）编译。请将 seed75.txt 保留在同一目录。PowerShell 下用 .\border04.exe 代替 ./border04。无需下载其他库。

```sh
rustc --edition=2021 -O border.rs -o border04
./border04
```

各列依次为水平位移、垂直位移、可行标记和搜索节点数。应有 25 行可行标记均为零，总计访问 34,492,955 个节点。程序检验必要条件。新增的每行每列都须有两个不受剩余旧点对阻挡的位置，允许新点之间发生冲突。对于同一位置，阻挡点对互不相交。可行的移除清单必定包含每对的至少一个端点，因此至少有一条分支始终只移除清单中的点。

[Samridh · Harrison Green · Achim Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) · [Thomas Prellberg](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) · [RexCode.ai](https://rexcode.ai/research/79x79/04/zh.html) · [GitHub](https://github.com/antonzhelonkinAI/rexcode.ai-research/blob/issue-04-v1.0.0/04/README.zh.md) · [HTML](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/experiment.html) · [PDF](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/article-zh.pdf) · [ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/experiment-79-04-checks-zh.zip)
