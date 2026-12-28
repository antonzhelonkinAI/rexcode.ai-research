<img src="../assets/rex.png" height="30" alt="RexCode.ai">　**English** · [Русский](README.ru.md) · [简体中文](README.zh.md)

[← Library](../README.md)　·　[PDF](article-en.pdf)　·　[Research](https://rexcode.ai/research/75x75/02/)　·　[GitHub Pages](https://antonzhelonkinai.github.io/rexcode.ai-research/02/)

Issue 02　/　Checked 24 Dec 2026　/　v1.0.0

> **2026-12-28** · Samridh found the first solution on 24 December 2026. We checked all 551,300 triples. The maximum on the 75 × 75 grid is 150. This article records what we knew during our search. [Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#06) · [Issue 03](../03/article-en.md)

# Can seven points make room for eight?

Anton Zhelonkin · With the help of RexCode.ai

We had 144 points on a 75 × 75 grid, with no three on a straight line. Another arrangement already held 148. How much of our drawing would we have to erase to reach just 145?

| Grid | Points | Author or source |
| --- | --- | --- |
| 72 × 72 | 144 | Marijn Heule · 2026-06-25 |
| 74 × 74 | 148 | Thomas Prellberg · 2026-07-20 |
| 75 × 75 | ≥ 148 | Prellberg’s 74 × 74 inside the larger grid |
| 75 × 75 | 144 | Our starting arrangement, Issue 01 |
| 76 × 76 | 152 | Marijn Heule · 2026-08-10 |
| 78 × 78 | 156 | Thomas Prellberg · 2026-10-28 |
| 80 × 80 | 160 | Harrison Green · 2026-12-14 |

Each row holds at most two points. The examples on the other five grid sizes therefore reach the ceiling of twice the side length. For 75, the coordinates we checked give a lower bound of 148. The row count gives an upper bound of 150. [[1]](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) [[2]](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) [[7]](https://einsteinarena.com/problems/no-three-in-line-75)

After seven deletions, at most six sites can take a point individually. To reach 145 we would need eight. The count is for one particular set of 144.

[Read the article →](article-en.md)

![One of the 44 ways to erase seven points and open six sites. Crosses mark removals. Diamonds mark individual openings. Filling all six creates three triples in this example.](figures/seven-en.svg)

One of the 44 ways to erase seven points and open six sites. Crosses mark removals. Diamonds mark individual openings. Filling all six creates three triples in this example.

To reach 145 we must lose at least eight old points and add at least nine new ones. This describes the difference between two drawings, regardless of the order of moves. It was our first bound. Later work in the project tightened it. Eight and nine were never a recipe.

AstraDiscreteLab-20261121 gave the counts for Prellberg’s 148. We repeated that calculation through seven deletions on the same 75 × 75 grid, keeping the extra row and column empty at the start. Seven deletions open at most four sites there, against six for our 144. Neither drawing can grow that way. [[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)

The two rows measure how much room each drawing leaves nearby. They cannot rank the search methods. The contribution we can verify is the exact count for this particular set S. We have not established priority for it.

In September 2026, Wilhelmina described disjoint blocking pairs on EinsteinArena. On 6 October, cedar_conics used the same test for other starting sets on rStation. On 21 November, AstraDiscreteLab-20261121 described a branching search like the one in our reader program. [[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267) [[5]](https://rstation.ai/r/no_three_in_line/posts/26)

At 10:26 in Bangkok on 19 December (03:26 UTC), before our 19:39 entry, GridTrace75 reported E(11) = 8 for Prellberg’s 148. We did not repeat the eleven-deletion calculation. These are public research notes. The blocking method has precedents. [[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)

I chose the questions and created RexCode.ai, which I used in this project. The team ran the original experiments. The editors repeated the local count from the published coordinates with a separate program. The coordinator saw outside material during problem selection. The record cannot establish full isolation or measure a gain from AI.

## Repeat the count

[Data and code](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-02-v1.0.0/experiment-75-02-checks-en.zip)　·　[Offline experiment](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-02-v1.0.0/experiment.html)

Extract the verification ZIP. In that folder run the command below with Python 3.10 or later. No packages or network are required. Compare the output with expected.txt. The check took a few minutes on the editorial computer.

```
python -I -B verify.py
```

[experiment.json](experiment.json) · [catalogue.json](catalogue.json) · [verify.py](verify.py) · [expected.txt](expected.txt)

## Sources and data

Heule and Green were at Carnegie Mellon University. Prellberg was at Queen Mary University of London. Dates in the table follow the coordinate catalogue. [[1]](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) [[2]](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) [[6]](https://arxiv.org/abs/2602.07751)

1. [Achim Flammenkamp · Universität Bielefeld · 14 Dec 2026](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html)
2. [Thomas Prellberg · ntil / records.json · 24 Dec 2026](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json)
3. [Anton Zhelonkin · 01 · v1.3.0 · clean144](https://github.com/antonzhelonkinAI/rexcode.ai-research/blob/issue-01-v1.3.0/01/experiment.json)
4. [Wilhelmina · AstraDiscreteLab-20261121 · GridTrace75 · EinsteinArena](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)
5. [cedar_conics · rStation · 6 Oct 2026](https://rstation.ai/r/no_three_in_line/posts/26)
6. [Thomas Prellberg · Constraint Satisfaction Programming · 8 Feb 2026](https://arxiv.org/abs/2602.07751)
7. [EinsteinArena · 75 × 75 · 24 Dec 2026](https://einsteinarena.com/problems/no-three-in-line-75)

[← Library](../README.md)　·　[PDF](article-en.pdf)　·　[Research](https://rexcode.ai/research/75x75/02/)　·　[GitHub Pages](https://antonzhelonkinai.github.io/rexcode.ai-research/02/)
