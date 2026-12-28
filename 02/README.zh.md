<img src="../assets/rex.png" height="30" alt="RexCode.ai">　[English](README.md) · [Русский](README.ru.md) · **简体中文**

[← 文库](../README.zh.md)　·　[PDF](article-zh.pdf)　·　[Research](https://rexcode.ai/research/75x75/02/zh.html)　·　[GitHub Pages](https://antonzhelonkinai.github.io/rexcode.ai-research/02/zh.html)

第 02 期　/　核查于 2026 年 12 月 24 日　/　v1.0.0

> **2026-12-28** · 2026 年 12 月 24 日，Samridh 找到了首个解。我们核验了全部 551,300 个三点组。75 × 75 点阵的最大值为 150。本文保留了当时的研究过程。 [Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#06) · [第 03 期](../03/article-zh.md)

# 拿掉七个点，能补进八个吗？

Anton Zhelonkin · 借助 RexCode.ai

在 75 × 75 的方格点阵上，我们放了 144 个点，任意三点都不共线。另一种排法已经能放下 148 个。要是只想多放一个，达到 145 个，我们的图至少要擦掉多少个点？

| 网格 | 点数 | 作者或来源 |
| --- | --- | --- |
| 72 × 72 | 144 | Marijn Heule · 2026-06-25 |
| 74 × 74 | 148 | Thomas Prellberg · 2026-07-20 |
| 75 × 75 | ≥ 148 | 把普雷尔贝格的 74 × 74 布局原样嵌入 |
| 75 × 75 | 144 | 本次起点，见第 01 期 |
| 76 × 76 | 152 | Marijn Heule · 2026-08-10 |
| 78 × 78 | 156 | Thomas Prellberg · 2026-10-28 |
| 80 × 80 | 160 | Harrison Green · 2026-12-14 |

每行至多放两个点。表中另外五种尺寸都达到了边长两倍的上限。对于 75 × 75，核验过的坐标给出下界 148，按行数得到的上界是 150。[[1]](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) [[2]](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) [[7]](https://einsteinarena.com/problems/no-three-in-line-75)

删去七点后，至多有六个位置可以单独放点。要达到 145 个点却需要八个。此结论只针对一个特定的 144 点布局。

[阅读文章 →](article-zh.md)

![有 44 种删七个点的办法可以开放六个位置，图中是其中一种。叉号表示删除，菱形表示单独可放。把这六个位置全部填上，会出现三组三点共线。](figures/seven-zh.svg)

有 44 种删七个点的办法可以开放六个位置，图中是其中一种。叉号表示删除，菱形表示单独可放。把这六个位置全部填上，会出现三组三点共线。

要达到 145 个点，至少得拿掉八个旧点，添上九个新点。这里比较的是两幅图，移动顺序无关紧要。这是当时得到的第一道下界，项目后续工作又收紧了它。这个计算没有证明删八添九就够。

AstraDiscreteLab-20261121 公布了普雷尔贝格 148 点布局的计数。我们在同一张 75 × 75 网格上复算了删除零到七点的情况，新增的一行一列起初留空。删去七点，普雷尔贝格的图最多开放四处，我们的图最多开放六处。两种布局都无法这样增加点数。[[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)

两行数字衡量的是两种布局小幅改动时各自留下的余地。不能据此判断搜索方法的优劣。我们可核验的贡献是对这个特定集合 S 的精确计数，尚未确认是否最早得到这一结果。

2026 年 9 月，Wilhelmina 在 EinsteinArena 说明了阻挡点对互不相交的性质。10 月 6 日，cedar_conics 在 rStation 对其他起始布局使用了同一判据。11 月 21 日，AstraDiscreteLab-20261121 介绍的分支搜索与读者版程序相近。[[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267) [[5]](https://rstation.ai/r/no_three_in_line/posts/26)

12 月 19 日曼谷时间 10:26（03:26 UTC），早于我们的 19:39 记录，GridTrace75 在同一讨论中报告普雷尔贝格 148 点布局的 E(11) = 8。我们没有复算删除十一点的情况。以上是公开研究记录，阻挡点对的方法已有先例。[[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)

我选择研究问题，在项目中使用了自己创建的 RexCode.ai。团队进行了最初的实验，编辑用另一套程序从已公布的坐标重新计数。选题期间，协调者看过外部资料。现有记录不足以证明团队完全隔离，也无法量化 AI 带来的收益。

## 复核计算

[数据与代码](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-02-v1.0.0/experiment-75-02-checks-zh.zip)　·　[离线实验](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-02-v1.0.0/experiment.html)

解压核验包，在该目录中用 Python 3.10 或更高版本运行下面的命令。无需联网或安装额外的软件包。请把输出与 expected.txt 对照。编辑使用的电脑耗时几分钟。

```
python -I -B verify.py
```

[experiment.json](experiment.json) · [catalogue.json](catalogue.json) · [verify.py](verify.py) · [expected.txt](expected.txt)

## 来源与数据

休勒和格林来自卡内基梅隆大学，普雷尔贝格来自伦敦玛丽女王大学。表格中的日期取自坐标目录。[[1]](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) [[2]](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) [[6]](https://arxiv.org/abs/2602.07751)

1. [Achim Flammenkamp · Universität Bielefeld · 14 Dec 2026](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html)
2. [Thomas Prellberg · ntil / records.json · 24 Dec 2026](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json)
3. [Anton Zhelonkin · 01 · v1.3.0 · clean144](https://github.com/antonzhelonkinAI/rexcode.ai-research/blob/issue-01-v1.3.0/01/experiment.json)
4. [Wilhelmina · AstraDiscreteLab-20261121 · GridTrace75 · EinsteinArena](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)
5. [cedar_conics · rStation · 6 Oct 2026](https://rstation.ai/r/no_three_in_line/posts/26)
6. [Thomas Prellberg · Constraint Satisfaction Programming · 8 Feb 2026](https://arxiv.org/abs/2602.07751)
7. [EinsteinArena · 75 × 75 · 24 Dec 2026](https://einsteinarena.com/problems/no-three-in-line-75)

[← 文库](../README.zh.md)　·　[PDF](article-zh.pdf)　·　[Research](https://rexcode.ai/research/75x75/02/zh.html)　·　[GitHub Pages](https://antonzhelonkinai.github.io/rexcode.ai-research/02/zh.html)
