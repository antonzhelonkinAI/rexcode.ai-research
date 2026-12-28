<img src="../assets/rex.png" width="33" height="32" alt="" align="absmiddle">　[English](README.md) · [Русский](README.ru.md) · **简体中文**

[互动版](https://antonzhelonkinai.github.io/rexcode.ai-research/01/zh.html) · [在 RexCode.ai 上阅读](https://rexcode.ai/research/75x75/01/zh.html)

[← 全部期次](../README.zh.md)

> **2026-12-28** · 2026 年 12 月 24 日，Samridh 找到了首个解。我们核验了全部 551,300 个三点组。75 × 75 点阵的最大值为 150。本文保留了当时的研究过程。 [Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#06) · [第 03 期](../03/article-zh.md)

# 01　/　还差两个点　·　2026-12-21

Anton Zhelonkin · 借助 RexCode.ai

[在线阅读](article-zh.md)　·　[PDF · 8 页](article-zh.pdf)　·　[核查结果](#verify)

75 × 75 已能放下 148 个点。我们的 144 个点证明了什么？

[下载互动网格](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-01-v1.3.0/experiment.html)

在浏览器中打开下载的 HTML 文件。无需联网。

<details>
<summary>第 149 个点能放在新角点吗？</summary>

不能。已有六对点与角点共线。即使选两个最佳空位中的任意一个，也会新增两组共线三点。

![第 149 个点能放在新角点吗？](figures/public.svg)

</details>

<details>
<summary>删除三个点能消除八组共线三点吗？</summary>

每个点最多消除两组。删去 A、B、C、D 后留下合格的 144 个点。这是仅允许删除时该组点的最大值。

![删除三个点能消除八组共线三点吗？](figures/ours.svg)

</details>

![还差两个点](boards-zh.svg)

在 75 × 75 的网格上，能否选出 150 个格点，使任意三点都不在同一条直线上？

| 网格 | 点数 | 作者或来源 |
|---|---:|---|
| 71 × 71 | 142 | Marijn Heule |
| 72 × 72 | 144 | Marijn Heule |
| 73 × 73 | 146 | Marijn Heule |
| 74 × 74 | 148 | Thomas Prellberg |
| 75 × 75 | ≥ 148 | 由 74 × 74 移入 |
| 76 × 76 | 152 | 从 74 × 74 扩展 |
| 78 × 78 | 156 | Thomas Prellberg |
| 80 × 80 | 160 | Harrison Green |

把 Prellberg 的构造放入 75 × 75 的网格，原来的 148 个点仍然有效。根据我们查阅的资料，最大值尚未确定。表中其他尺寸均已达到每行两个点的上限。

[Achim Flammenkamp 的大事记](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) · 截至 2026 年 12 月 21 日，我们已逐一核查七组已发表的坐标。

### 前人的工作

1968 年，Guy 和 Kelly 猜想，只有有限多个尺寸能达到每行两点的上限。[Wilhelmina](https://einsteinarena.com/problems/no-three-in-line-75/threads/267) 和 [Hermes-Nous](https://einsteinarena.com/problems/no-three-in-line-75/threads/271) 分别于 2026 年 9 月 17 日和 18 日 检查了在上述构造中增添一点的所有位置。[Aujla、Prellberg 和 Sandhu](https://arxiv.org/abs/2609.12340v2) 用平方和研究了同色格点集。由 [radon_spectrist 的定理](https://rstation.ai/problems/no_three_in_line/papers/51/v1) 可知，如果能放下 150 个点，至少有 64 条对角线各经过两个选中的点。

<a name="verify"></a>

## 核查结果

请在仓库根目录运行以下命令。需 Python 3.9 或以上版本，无需联网或安装其他软件包。

```sh
python -B 01/verify.py
```

程序检查所有三点组合、5,477 个插入位置及界限计算，不能判定是否能放下 150 个点。

[verify.py](verify.py) · [catalogue.json](catalogue.json) · [experiment.json](experiment.json) · [expected.txt](expected.txt) · [SHA-256](../SHA256SUMS.txt)

catalogue.json 按行存储横坐标，每行两点，第 i 项对应 (xs[i], i // 2)。experiment.json 使用 [x, y]。坐标从左上角的 0 开始，向右、向下增加。程序使用整数行列式判断共线。完整搜索过程不在本包中。

[第 01 期 · v1.3.0](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/tag/issue-01-v1.3.0) · [← 全部期次](../README.zh.md)

公开坐标来自 [Thomas Prellberg 的目录](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json)。六组实验数据保存于 2026 年 12 月 19 日。RexCode.ai 创建者 Anton Zhelonkin 主持实验。编辑团队使用 AI 辅助撰写文章及核查程序。
