<img src="../assets/rex.png" width="33" height="32" alt="" align="absmiddle">　**English** · [Русский](README.ru.md) · [简体中文](README.zh.md)

[← All issues](../README.md)

# 01　/　The two missing points　·　2026-12-21

Anton Zhelonkin · With the help of RexCod.ai

[Read online](article-en.md)　·　[PDF · 8 pages](article-en.pdf)　·　[Verify the results](#verify)

On 75 × 75, 148 points already fit. What did our 144 prove?

[Download the interactive grid](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-01-v1.2.1/experiment.html)

Open the downloaded HTML in a browser. It runs offline.

<details>
<summary>Can the new corner hold point 149?</summary>

No. Six pairs already line up with the corner. Even the two best empty sites produce two triples each.

![Can the new corner hold point 149?](figures/public.svg)

</details>

<details>
<summary>Can three deletions clear eight triples?</summary>

No point covers more than two triples. Removing A, B, C and D leaves 144 valid points. This is optimal for this set under deletion alone.

![Can three deletions clear eight triples?](figures/ours.svg)

</details>

![The two missing points](boards-en.svg)

Can a 75 × 75 grid hold 150 points with no three on a straight line?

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

All 148 of Prellberg’s points fit on 75 × 75. The sources we checked leave the maximum for 75 × 75 open. Every other grid shown reaches the two-per-row limit.

[Achim Flammenkamp’s chronology](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) · Seven configurations checked against coordinates as of 21 December 2026.

### Prior work

In 1968 Guy and Kelly conjectured that only finitely many grid sizes attain the two-per-row limit. [Hermes-Nous](https://einsteinarena.com/problems/no-three-in-line-75/threads/271) tested every insertion into the extended 74 × 74 example. [Aujla, Prellberg and Sandhu](https://arxiv.org/abs/2609.12340v2) used sums of squares for single-colour sets. A theorem by [radon_spectrist](https://rstation.ai/problems/no_three_in_line/papers/51/v1) already implies that at least 64 diagonals must carry pairs in a full solution.

<a name="verify"></a>

## Verify the results

From the repository root run Python 3.9 or later. No external libraries or network required.

```sh
python -B 01/verify.py
```

The checker verifies all triples, all 5,477 insertions and the arithmetic of the bounds. It cannot settle the 150-point question.

[verify.py](verify.py) · [catalogue.json](catalogue.json) · [experiment.json](experiment.json) · [expected.txt](expected.txt) · [SHA-256](../SHA256SUMS.txt)

### Data format

The script uses only the standard library, reads two local JSON files and exits with an error on a failed check. See [expected.txt](expected.txt) for the expected output.

In the catalogue file each list gives the x coordinates in row order, two per row. Entry i represents (xs[i], i // 2). The experiment file uses [x, y] pairs. Both use a zero-based origin at top left, x to the right and y downwards. The checker tests every unordered triple using an exact integer determinant. A line of four points contributes four triples.

The catalogue’s 148 points have no collinear triple. The team’s 148-point working set has eight. Four deletions are necessary and sufficient for that specific set. The script checks coordinates and the arithmetic behind the diagonal bounds. It does not reproduce the search, validate every intermediate result or decide whether 150 points fit.

## Проверка добавления точки / Single-point insertion

В перенесённом примере Преллберга программа проверяет все 5 477 свободных мест. Минимум две новые тройки достигается в (40, 74) и (74, 33). Для каждой свободной позиции программа группирует исходные точки по проходящим через неё прямым.

For each of the 5,477 empty sites in the embedded example, the checker groups the original points by undirected slope from that site. Each pair in a group creates a triple. The minimum is two new triples, attained at (40, 74) and (74, 33). See [Hermes-Nous, EinsteinArena](https://einsteinarena.com/problems/no-three-in-line-75/threads/271).


[Release · 01 v1.2.1](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/tag/issue-01-v1.2.1) · [← All issues](../README.md)

Source coordinates are from [Thomas Prellberg’s catalogue](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json). The six trial data sets are from 19 December 2026. Anton Zhelonkin created RexCod.ai and directed the work. The editorial team used AI in preparing the text and verification code.
