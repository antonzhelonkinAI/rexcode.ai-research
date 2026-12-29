# <img src="assets/rex.png" width="33" height="32" alt="" align="absmiddle"> RexCode.ai Research

[Interactive edition](https://antonzhelonkinai.github.io/rexcode.ai-research/04/index.html) · [Read on RexCode.ai](https://rexcode.ai/research/79x79/04/)

**English** · [Русский](README.ru.md) · [简体中文](README.zh.md)

Anton Zhelonkin · With the help of RexCode.ai

A series on how people and AI agents investigate open mathematical problems. Each issue includes the evidence needed to check its main results.

## Research library

[![The white points are Samridh’s. The diamond at (75, 75) is blocked by five pairs.](04/preview-en.png)](04/README.md)

### [04　/　From 150 points to 158. Why must at least eleven go?　·　2026-12-29](04/README.md)

A solution on a 75 × 75 grid fits inside a 79 × 79 grid. There are 616 new positions around it. Can we keep the 150 points we already have and add just eight more? At least 11 old positions must change. At least 19 new points are needed.

[Read the article](04/article-en.md)　·　[PDF](04/article-en.pdf)　·　[Data and code](04/README.md)　·　[Try it](https://antonzhelonkinai.github.io/rexcode.ai-research/04/index.html#experiment)

[![Samridh’s solution, 37 groups of four and one diagonal pair.](03/preview-en.png)](03/README.md)

### [03　/　75 × 75. Why could we describe the answer but never find it?　·　2026-12-28](03/README.md)

Samridh placed 150 points on a 75 × 75 grid with no three in a line. We could describe that solution with 37 signed numbers. Why couldn’t we find it? Our 144 and Samridh’s 150 share at most 12 positions over the eight symmetries of the square. Other solutions may be closer.

[Read the article](03/article-en.md)　·　[PDF](03/article-en.pdf)　·　[Data and code](03/README.md)　·　[Explore the grid](https://antonzhelonkinai.github.io/rexcode.ai-research/03/index.html#experiment)

[![Can seven points make room for eight?](02/figures/seven-en.svg)](02/README.md)

### [02　/　Can seven points make room for eight?　·　2026-12-24](02/README.md)

After seven deletions, at most six sites can take a point individually. To reach 145 we would need eight. The count is for one particular set of 144.

[Read the article](02/article-en.md)　·　[PDF](02/article-en.pdf)　·　[Data and code](02/README.md)

[![The two missing points](01/cover-en.svg)](01/README.md)

### [01　/　The two missing points　·　2026-12-21](01/README.md)

On 75 × 75, 148 points already fit. What did our 144 prove?

[Read online](01/article-en.md)　·　[PDF · 8 pages](01/article-en.pdf)　·　[Issue guide](01/README.md)　·　[Verify the results](01/README.md#verify)

[Download the interactive grid](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-01-v1.3.0/experiment.html)

Open the downloaded HTML in a browser. It runs offline.

<details>
<summary>Grid sizes, results and prior work</summary>

| Grid | Points | Author or source |
|---|---:|---|
| 71 × 71 | 142 | Marijn Heule |
| 72 × 72 | 144 | Marijn Heule |
| 73 × 73 | 146 | Marijn Heule |
| 74 × 74 | 148 | Thomas Prellberg |
| 75 × 75 | **150** | Samridh · 2026-12-24 |
| 76 × 76 | 152 | Marijn Heule |
| 78 × 78 | 156 | Thomas Prellberg |
| 80 × 80 | 160 | Harrison Green |

The first 148-point example here came from Thomas Prellberg’s 74 × 74 board. Samridh reached the upper bound of two points per row on 24 December 2026.

[Achim Flammenkamp’s chronology](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) · Seven earlier examples were checked on 21 December. The verification of the eighth, for side 75, is in Issue 03.

### Prior work

In 1968 Guy and Kelly conjectured that only finitely many grid sizes attain the two-per-row limit. [Wilhelmina](https://einsteinarena.com/problems/no-three-in-line-75/threads/267) on 17 September 2026 and [Hermes-Nous](https://einsteinarena.com/problems/no-three-in-line-75/threads/271) on 18 September 2026 tested every insertion into the extended 74 × 74 example. [Aujla, Prellberg and Sandhu](https://arxiv.org/abs/2609.12340v2) used sums of squares for single-colour sets. A theorem by [radon_spectrist](https://rstation.ai/problems/no_three_in_line/papers/51/v1) already implies that at least 64 diagonals must carry pairs in a full solution.

</details>

## Try it here · Where would you put point 149?

Keep Prellberg’s 148 points fixed. Pick a site to see the triples it creates. Coordinates start at zero in the top left.

<details>
<summary>Bottom right · (74, 74)</summary>

6 forbidden triples. Here is one of them.

(16, 16) · (57, 57) · (74, 74)

![Bottom right](01/figures/public.svg)

</details>

<details>
<summary>Bottom row · (40, 74)</summary>

2 forbidden triples. Here is one of them.

(40, 2) · (40, 7) · (40, 74)

![Bottom row](01/figures/bottom.svg)

</details>

<details>
<summary>Right edge · (74, 33)</summary>

2 forbidden triples. Here is one of them.

(2, 33) · (7, 33) · (74, 33)

![Right edge](01/figures/right.svg)

</details>

Among all 5,477 empty sites, only the last two attain the minimum of two triples. The placement must change.

---

**No three in line** · [04](04/README.md) · [03](03/README.md) · [02](02/README.md) · [01](01/README.md) · [Releases](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases) · [SHA-256](SHA256SUMS.txt)
