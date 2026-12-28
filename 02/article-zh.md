<img src="../assets/rex.png" height="30" alt="RexCode.ai">　[English](article-en.md) · [Русский](article-ru.md) · **简体中文**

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

## 我们保留下来的那张图

我们自己的 148 点文件里有八组三点共线。2026 年 12 月 19 日，擦去特定的四个点就消除了这八组冲突。曼谷时间 19 时 05 分，团队记录了剩下的 144 个点。把这个集合记为 S。它的坐标已在第 01 期公布。[[3]](https://github.com/antonzhelonkinAI/rexcode.ai-research/blob/issue-01-v1.3.0/01/experiment.json)

我请团队做下一次实验。这次既可以拿走原来的点，也可以在别处放新点。到 19 时 39 分，我们有了第一个答案。即使允许拿掉最多七个点，也拼不出另一张有 144 个点的图。

## 穿过一个空位的两条直线

从左上角的零开始，向右数列，向下数行。看右边缘的空位 (74, 36)。同一行有两个原来的点，同一列又有两个。经过这个空位且已经穿过两个旧点的直线，恰好就这两条。

![行上是 (4, 36) 和 (18, 36)，列上是 (74, 25) 和 (74, 31)。每对各去掉一个点，交点就可以用了。](figures/edge-zh.svg)

行上是 (4, 36) 和 (18, 36)，列上是 (74, 25) 和 (74, 31)。每对各去掉一个点，交点就可以用了。

斜线也一样。通过同一个空位的两条不同直线只在该处相交，不可能共用一个旧点。因此，这类直线的条数恰好等于单独插入这个点所需的最少删除数。

我们检查了全部 5,481 个空位。最低代价是删两个点，共有 20 个空位达到这个值。每个空位有四种删法，合计 80 对，互不重复。因此删两个点最多只能开放一个位置。

## 两个空位，只能选一个

擦掉 (39, 11)、(66, 13) 和 (71, 17)。(71, 11) 可以单独放，(71, 15) 也可以。若两个都放，就会和保留下来的 (71, 54) 在同一条竖线上。

![删去三点后的第 71 列。两个菱形分别可用，同时放入就会和白点共线。](figures/three-zh.svg)

删去三点后的第 71 列。两个菱形分别可用，同时放入就会和白点共线。

## 同一组删除能开放多少个位置？

如果 S 以外的一个位置在删除后能单独放入一个点，就称它为开放位置。对每个 k，在恰好删去 k 个旧点的所有方案中，取开放位置数的最大值，记为 E(k)。

| 删去 k 个 | 最多开放 E(k) | 达到 145 需要 | 总数上界 |
| --- | --- | --- | --- |
| 0 | 0 | 1 | 144 |
| 1 | 0 | 2 | 143 |
| 2 | 1 | 3 | 143 |
| 3 | 2 | 4 | 143 |
| 4 | 2 | 5 | 142 |
| 5 | 3 | 6 | 142 |
| 6 | 4 | 7 | 142 |
| 7 | 6 | 8 | 143 |

设 P 是最终合规的布局。只数 S 中最终没有留在 P 里的点。若有 k 个这样的点，留下的旧点恰为 144 − k 个。P 中每一个新点都必须能与留下的旧点单独共存。因此，把彼此冲突的开放位置也全部算进去，仍能得到可靠的上界。

**|P| ≤ 144 − k + E(k)**

当 k 从 1 到 7 时，最后一列都不超过 143。若 k = 0，点数至少为 144 的布局只有 S 本身。因此，任何其他至少含 144 个点的合规布局都至多保留 S 中的 136 个点。

要达到 145 个点，至少得拿掉八个旧点，添上九个新点。这里比较的是两幅图，移动顺序无关紧要。这是当时得到的第一道下界，项目后续工作又收紧了它。这个计算没有证明删八添九就够。

## 六个空位在哪里

![有 44 种删七个点的办法可以开放六个位置，图中是其中一种。叉号表示删除，菱形表示单独可放。把这六个位置全部填上，会出现三组三点共线。](figures/seven-zh.svg)

有 44 种删七个点的办法可以开放六个位置，图中是其中一种。叉号表示删除，菱形表示单独可放。把这六个位置全部填上，会出现三组三点共线。

## 如何核查 219,683,466,288 种删法

这是从 144 个点里选出七个点的方案数。为求最大值，可以跳过其中大部分。原计算合并了开放各个位置所需的删除集合，又用另一种方法复核。读者版程序直接从候选位置出发。

排除阻挡点对超过七对的位置，给余下的 2,216 个位置编号。依次尝试开放每个位置。对于仍然完整的每对旧点，删去其中一个，遍历预算内的全部选择。数一数所有已开放的位置，包括顺带开放的。下一次只在编号更小的位置中选择。

为何不会漏掉最优情况？任取删除集合 D。在 D 能开放但目前仍关闭的位置中，选编号最大的一个。每对完整的阻挡点中至少有一个属于 D，所以总有一个分支只删除 D 内的点。重复此过程，直到 D 能开放的位置全被计入。补足删除数不会让它们重新关闭。这就覆盖了从零到七的每一种预算。

## 两种布局各删七点

![网格、比例和规则相同，起始点数不同。两图各展示一种最优的七点删法。叉号表示删去的点，菱形表示单独可放的位置。](figures/grid-zh.svg)

网格、比例和规则相同，起始点数不同。两图各展示一种最优的七点删法。叉号表示删去的点，菱形表示单独可放的位置。

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S · 144 | 0 | 0 | 1 | 2 | 2 | 3 | 4 | 6 |
| 148 | 0 | 0 | 1 | 1 | 2 | 2 | 3 | 4 |

AstraDiscreteLab-20261121 公布了普雷尔贝格 148 点布局的计数。我们在同一张 75 × 75 网格上复算了删除零到七点的情况，新增的一行一列起初留空。删去七点，普雷尔贝格的图最多开放四处，我们的图最多开放六处。两种布局都无法这样增加点数。[[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)

两行数字衡量的是两种布局小幅改动时各自留下的余地。不能据此判断搜索方法的优劣。我们可核验的贡献是对这个特定集合 S 的精确计数，尚未确认是否最早得到这一结果。

## 谁研究过类似的问题

2026 年 9 月，Wilhelmina 在 EinsteinArena 说明了阻挡点对互不相交的性质。10 月 6 日，cedar_conics 在 rStation 对其他起始布局使用了同一判据。11 月 21 日，AstraDiscreteLab-20261121 介绍的分支搜索与读者版程序相近。[[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267) [[5]](https://rstation.ai/r/no_three_in_line/posts/26)

12 月 19 日曼谷时间 10:26（03:26 UTC），早于我们的 19:39 记录，GridTrace75 在同一讨论中报告普雷尔贝格 148 点布局的 E(11) = 8。我们没有复算删除十一点的情况。以上是公开研究记录，阻挡点对的方法已有先例。[[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)

## 19 时 39 分之后

点数仍是 144。现在我们知道了坚持保留原图的代价。我请团队重新审视整个问题。能否先摆出 150 个允许有冲突的点，再比较不同排法消除冲突后能留下多少个点？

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
