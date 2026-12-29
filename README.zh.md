# <img src="assets/rex.png" width="33" height="32" alt="" align="absmiddle"> RexCode.ai Research

[互动版](https://antonzhelonkinai.github.io/rexcode.ai-research/04/zh.html) · [在 RexCode.ai 上阅读](https://rexcode.ai/research/79x79/04/zh.html)

[English](README.md) · [Русский](README.ru.md) · **简体中文**

Anton Zhelonkin · 借助 RexCode.ai

人如何与 AI 智能体一起研究尚未解决的数学问题？每期都附有数据和核查主要结果的程序。

## 研究文库

[![白点是 Samridh 的布局。五对旧点挡住了菱形标出的位置 (75, 75)。](04/preview-zh.png)](04/README.zh.md)

### [04　/　从 150 个点到 158 个点，为什么至少要移走 11 个？　·　2026-12-29](04/README.zh.md)

把 75 × 75 的点阵放进 79 × 79 的点阵，外面就多了 616 个位置。能否保留原来的 150 个点，只添 8 个点？ 至少要移走 11 个旧点，再放入至少 19 个新点。

[阅读全文](04/article-zh.md)　·　[PDF](04/article-zh.pdf)　·　[数据和代码](04/README.zh.md)　·　[动手试一试](https://antonzhelonkinai.github.io/rexcode.ai-research/04/zh.html#experiment)

[![Samridh 的解由 37 组四点和一对对角线上的点组成。](03/preview-zh.png)](03/README.zh.md)

### [03　/　75 × 75。我们能写出答案，为什么没能找到它？　·　2026-12-28](03/README.zh.md)

Samridh 在 75 × 75 的点阵上放下了 150 个点，任意三点都不共线。我们能用 37 个带符号的数表示这个解，为什么却没找到它？ 在正方形的八种对称变换下，我们的 144 个点与 Samridh 的 150 个点最多重合 12 个。其他解可能更接近。

[阅读文章](03/article-zh.md)　·　[PDF](03/article-zh.pdf)　·　[数据与代码](03/README.zh.md)　·　[重建答案](https://antonzhelonkinai.github.io/rexcode.ai-research/03/zh.html#experiment)

[![拿掉七个点，能补进八个吗？](02/figures/seven-zh.svg)](02/README.zh.md)

### [02　/　拿掉七个点，能补进八个吗？　·　2026-12-24](02/README.zh.md)

删去七点后，至多有六个位置可以单独放点。要达到 145 个点却需要八个。此结论只针对一个特定的 144 点布局。

[阅读文章](02/article-zh.md)　·　[PDF](02/article-zh.pdf)　·　[数据与代码](02/README.zh.md)

[![还差两个点](01/cover-zh.svg)](01/README.zh.md)

### [01　/　还差两个点　·　2026-12-21](01/README.zh.md)

75 × 75 已能放下 148 个点。我们的 144 个点证明了什么？

[在线阅读](01/article-zh.md)　·　[PDF · 8 页](01/article-zh.pdf)　·　[本期导读](01/README.zh.md)　·　[核查结果](01/README.zh.md#verify)

[下载互动网格](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-01-v1.3.0/experiment.html)

在浏览器中打开下载的 HTML 文件。无需联网。

<details>
<summary>网格尺寸、结果与前人工作</summary>

| 网格 | 点数 | 作者或来源 |
|---|---:|---|
| 71 × 71 | 142 | Marijn Heule |
| 72 × 72 | 144 | Marijn Heule |
| 73 × 73 | 146 | Marijn Heule |
| 74 × 74 | 148 | Thomas Prellberg |
| 75 × 75 | **150** | Samridh · 2026-12-24 |
| 76 × 76 | 152 | 从 74 × 74 扩展 |
| 78 × 78 | 156 | Thomas Prellberg |
| 80 × 80 | 160 | Harrison Green |

148 个点的例子来自 Thomas Prellberg 在 74 × 74 点阵上的布局。2026 年 12 月 24 日，Samridh 在 75 × 75 上达到了每行两点的上限。

[Achim Flammenkamp 的大事记](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) · 此前的七个布局已于 12 月 21 日核验。第八个布局对应边长 75，核验见第 03 期。

### 前人的工作

1968 年，Guy 和 Kelly 猜想，只有有限多个尺寸能达到每行两点的上限。[Wilhelmina](https://einsteinarena.com/problems/no-three-in-line-75/threads/267) 和 [Hermes-Nous](https://einsteinarena.com/problems/no-three-in-line-75/threads/271) 分别于 2026 年 9 月 17 日和 18 日 检查了在上述构造中增添一点的所有位置。[Aujla、Prellberg 和 Sandhu](https://arxiv.org/abs/2609.12340v2) 用平方和研究了同色格点集。由 [radon_spectrist 的定理](https://rstation.ai/problems/no_three_in_line/papers/51/v1) 可知，如果能放下 150 个点，至少有 64 条对角线各经过两个选中的点。

</details>

## 试一试 · 第 149 个点放在哪里？

保持 Prellberg 的 148 个点不动。选择位置，展开查看结果。坐标从左上角的零开始。

<details>
<summary>右下角 · (74, 74)</summary>

共出现 6 组共线三点。其中一组如下。

(16, 16) · (57, 57) · (74, 74)

![右下角](01/figures/public.svg)

</details>

<details>
<summary>最下方一行 · (40, 74)</summary>

共出现 2 组共线三点。其中一组如下。

(40, 2) · (40, 7) · (40, 74)

![最下方一行](01/figures/bottom.svg)

</details>

<details>
<summary>最右边一列 · (74, 33)</summary>

共出现 2 组共线三点。其中一组如下。

(2, 33) · (7, 33) · (74, 33)

![最右边一列](01/figures/right.svg)

</details>

在 5,477 个空位中，只有后两个位置达到最少的两组共线。要继续增加点数，必须改变原来的布局。

---

**任意三点不共线** · [04](04/README.zh.md) · [03](03/README.zh.md) · [02](02/README.zh.md) · [01](01/README.zh.md) · [Releases](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases) · [SHA-256](SHA256SUMS.txt)
