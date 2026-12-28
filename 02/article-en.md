<img src="../assets/rex.png" height="30" alt="RexCode.ai">　**English** · [Русский](article-ru.md) · [简体中文](article-zh.md)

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

## The drawing we kept

Our own file of 148 points had eight offending triples. On 19 December 2026, deleting four particular points broke all eight. At 19:05 Bangkok time the team saved the remaining 144. We call this set S. Its coordinates are the ones published in Issue 01. [[3]](https://github.com/antonzhelonkinAI/rexcode.ai-research/blob/issue-01-v1.3.0/01/experiment.json)

I asked the team to carry out the next test. This time we could remove old points and put new ones elsewhere. By 19:39 we had our first answer. Even if we gave up seven points, we could not get back to 144 with a different drawing.

## Two lines through one empty site

Count from zero, rightwards and downwards. Try the empty site (74, 36) on the right edge. Two old points share its row and two share its column. These are the only two lines through this site that already carry a pair.

![The row contains (4, 36) and (18, 36). The column contains (74, 25) and (74, 31). Removing one point from each pair clears the intersection.](figures/edge-en.svg)

The row contains (4, 36) and (18, 36). The column contains (74, 25) and (74, 31). Removing one point from each pair clears the intersection.

Why does this work for sloping lines too? Two different lines through an empty site meet only there. Their pairs cannot share an old point. So the number of such lines is exactly the removal cost of that one insertion.

We counted all 5,481 empty sites. The lowest cost was two, attained at 20 sites. Each offers four choices of which points to erase. All 80 choices are distinct. No two deletions clear two sites.

## Two openings, one choice

Erase (39, 11), (66, 13) and (71, 17). Now (71, 11) works on its own. So does (71, 15). Put both in and they line up with the surviving point (71, 54).

![Column 71 after three deletions. Each diamond works alone. The pair creates a triple.](figures/three-en.svg)

Column 71 after three deletions. Each diamond works alone. The pair creates a triple.

## How many sites can the same deletions clear?

Call a site open if it lies outside S and can be added by itself after the deletions. For each k, take the largest number of open sites over all ways of erasing exactly k old points. Call that maximum E(k).

| Erased k | Open E(k) | Needed for 145 | Total at most |
| --- | --- | --- | --- |
| 0 | 0 | 1 | 144 |
| 1 | 0 | 2 | 143 |
| 2 | 1 | 3 | 143 |
| 3 | 2 | 4 | 143 |
| 4 | 2 | 5 | 142 |
| 5 | 3 | 6 | 142 |
| 6 | 4 | 7 | 142 |
| 7 | 6 | 8 | 143 |

Let P be the final valid drawing. Count only points of S missing from P. If that number is k, exactly 144 − k old points survive. Every new point of P must work by itself with those survivors. Counting every open site, even when some clash, gives a safe upper bound.

**|P| ≤ 144 − k + E(k)**

For k from 1 to 7 the last column never exceeds 143. With k = 0 the only possible drawing of size at least 144 is S itself. Any other valid drawing with at least 144 points shares at most 136 with S.

To reach 145 we must lose at least eight old points and add at least nine new ones. This describes the difference between two drawings, regardless of the order of moves. It was our first bound. Later work in the project tightened it. Eight and nine were never a recipe.

## Where the six openings are

![One of the 44 ways to erase seven points and open six sites. Crosses mark removals. Diamonds mark individual openings. Filling all six creates three triples in this example.](figures/seven-en.svg)

One of the 44 ways to erase seven points and open six sites. Crosses mark removals. Diamonds mark individual openings. Filling all six creates three triples in this example.

## How to check 219,683,466,288 cases

That is the number of ways to erase seven of the 144 points. Most are irrelevant to the maximum. The original calculation grouped deletions by the sites they opened and checked the counts a second way. Our reader program starts from the sites themselves.

Discard any site blocked by more than seven pairs. Order the remaining 2,216 sites. Try each as the next site to clear. For every pair still intact, choose one endpoint to erase. Try all choices that fit the budget. Count every site now open, including those cleared incidentally. Continue with lower indices only.

Why can we skip the rest? Fix any set of deletions D. Among the sites D would open that are still closed, take the highest index. Every intact pair has an endpoint in D. One branch therefore stays inside D. Repeat until every site D opens is counted. Unused deletions can only help. This proves coverage for every budget through seven.

## Seven deletions on two starting boards

![Same scale, same grid, same rule. One maximizing set of seven crosses per board. Diamonds are sites available individually. The starting sizes differ.](figures/grid-en.svg)

Same scale, same grid, same rule. One maximizing set of seven crosses per board. Diamonds are sites available individually. The starting sizes differ.

| k | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S · 144 | 0 | 0 | 1 | 2 | 2 | 3 | 4 | 6 |
| 148 | 0 | 0 | 1 | 1 | 2 | 2 | 3 | 4 |

AstraDiscreteLab-20261121 gave the counts for Prellberg’s 148. We repeated that calculation through seven deletions on the same 75 × 75 grid, keeping the extra row and column empty at the start. Seven deletions open at most four sites there, against six for our 144. Neither drawing can grow that way. [[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)

The two rows measure how much room each drawing leaves nearby. They cannot rank the search methods. The contribution we can verify is the exact count for this particular set S. We have not established priority for it.

## Who asked the same question?

In September 2026, Wilhelmina described disjoint blocking pairs on EinsteinArena. On 6 October, cedar_conics used the same test for other starting sets on rStation. On 21 November, AstraDiscreteLab-20261121 described a branching search like the one in our reader program. [[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267) [[5]](https://rstation.ai/r/no_three_in_line/posts/26)

At 10:26 in Bangkok on 19 December (03:26 UTC), before our 19:39 entry, GridTrace75 reported E(11) = 8 for Prellberg’s 148. We did not repeat the eleven-deletion calculation. These are public research notes. The blocking method has precedents. [[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)

## What changed after 19:39

The count stayed at 144. What changed was our reason for starting over. I asked the team to reconsider the whole problem. Instead of protecting most of one drawing, could we start with 150 points containing errors and compare how many good points survived the cleanup?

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
