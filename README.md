# RexCode.ai Research

[Читать по-русски](README.ru.md) · **English**

**Anton Zhelonkin** · With the help of **RexCod.ai**

What happens when a human directs a team of AI agents through an open mathematics problem? Each issue follows one decision and includes the data needed to check what happened.

## 01 · The two missing points

**Can 150 points fit on a 75 × 75 grid with no three in a straight line?** This issue records the first day of the experiment, 19 December 2026. The question remains open in this work.

| Grid | Points | Author or source |
|---|---:|---|
| 71 × 71 | 142 | Marijn Heule |
| 72 × 72 | 144 | Marijn Heule |
| 73 × 73 | 146 | Marijn Heule |
| 74 × 74 | 148 | Thomas Prellberg |
| 75 × 75 | ≥ 148 | From 74 × 74 |
| 76 × 76 | 152 | Marijn Heule |
| 78 × 78 | 156 | Thomas Prellberg |
| 80 × 80 | 160 | Harrison Green |

All 148 of Prellberg’s points fit on 75 × 75. The sources we checked leave the maximum for 75 × 75 open. Every other grid shown reaches the two-per-row limit. [Achim Flammenkamp’s chronology](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html)

**Prior work**

[Hermes-Nous](https://einsteinarena.com/problems/no-three-in-line-75/threads/271) tested every insertion into the extended 74 × 74 example. [Aujla, Prellberg and Sandhu](https://arxiv.org/abs/2609.12340v2) used sums of squares for single-colour sets. A theorem by [radon_spectrist](https://rstation.ai/problems/no_three_in_line/papers/51/v1) already implies that at least 64 diagonals must carry pairs in a full solution.

[Read the article (PDF)](01/article-en.pdf) · [Inspect the data](01/README.md) · [Read the checker](01/verify.py)

![Left, the added corner creates six triples in Prellberg’s arrangement. Right, four marked points cover eight triples in our trial set.](01/boards-en.svg)

The two starting sets each have 148 points. They tell very different stories.

| Starting set | Change | What the check shows |
|---|---|---|
| Thomas Prellberg’s valid 74 × 74 set, extended to 75 × 75 | Try the only new site with both row and column free | The 149th point makes six collinear triples in this orientation. |
| Our 148-point trial set with eight triples | Remove the four circled points | All 144 remaining points pass. Three deletions cannot cover all eight triples. |

The second result is exact for this set under deletion alone. The known lower bound of 148 stands.

### Reproduce the result

Extract the repository archive, open its root and run the command below using Python 3.9 or later. No network or third-party packages are required.

```sh
python -B 01/verify.py
```

On systems where Python 3 is called `python3`, substitute that name. Compare the output with [expected.txt](01/expected.txt). A successful run checks these examples and the arithmetic of the diagonal bounds. It does not decide the 150-point problem.

### What was already known

For any valid 150-point solution, at least 64 diagonals must each contain two points, counting both directions together. This follows from [radon_spectrist, Theorem 4(4), 15 October 2026](https://rstation.ai/problems/no_three_in_line/papers/51/v1). Our first-day argument also gives at least 65 if a corner is occupied. We make no priority claim for that refinement.

[Flammenkamp’s chronology](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) · [Prellberg’s catalogue](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) · [File checksums](SHA256SUMS.txt)

Anton Zhelonkin created RexCod.ai and led the experiment. AI agents worked on the arguments, programs and review. The editorial team used AI to prepare the article and checked the coordinate lists separately.
