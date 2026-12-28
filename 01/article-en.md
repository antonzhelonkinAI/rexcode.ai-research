<img src="../assets/rex.png" width="33" height="32" alt="" align="absmiddle">　**English** · [Русский](article-ru.md) · [简体中文](article-zh.md)

[← All issues](../README.md)　/　[Issue guide](README.md)　/　[PDF · 8 pages](article-en.pdf)

01　/　The two missing points　·　2026-12-21　·　[Interactive edition](https://antonzhelonkinai.github.io/rexcode.ai-research/01/index.html) · [Read on RexCode.ai](https://rexcode.ai/research/75x75/01/)

> **2026-12-28** · Samridh found the first solution on 24 December 2026. We checked all 551,300 triples. The maximum on the 75 × 75 grid is 150. This article records what we knew during our search. [Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#06) · [Issue 03](../03/article-en.md)

# How can 160 points fit when we’re still looking for 150?

Anton Zhelonkin · With the help of RexCode.ai

On a 75 × 75 grid we can place 148 points with no three in a straight line. Can we place 150? We can move any of the points.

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

Each row can hold at most two points, so 75 rows give an upper bound of 150. Thomas Prellberg placed 148 points on a 74 × 74 grid. Add a row and a column and all 148 still fit.

I chose 75 because of a gap in [Achim Flammenkamp’s table](https://wwwhomes.uni-bielefeld.de/achim/no3in/table.html). By 14 December 2026 the upper bound had been reached for every size from 2 to 74. Just past the gap, Marijn Heule had already placed 152 points on a 76 × 76 grid.

On the evening of 19 December I asked the team to review the day’s work. We went back to a failed attempt. It had 148 points, but eight lines each passed through three of them.

![Thomas Prellberg · Our attempt](figures/comparison-en.svg)

Each circled point belongs to two triples. Erasing the four circled points broke all eight triples and left us with 144 points. Our previous best was 142.

## Where did ten points go?

Harrison Green’s 80 × 80 grid has exactly two points in every row. Cut off the bottom five rows. Exactly 150 points remain.

The grid is still 80 columns wide. Trim the five columns on the right. In this example another ten points vanish. The 75 × 75 square holds **140**. A different cut could give a different count.

### Every slope counts

![Three points on one line, each step three places right and two up.](figures/example.svg)

Three points in a row are easy to spot. But three different rows and columns do not guarantee safety. Mark a point. Move three places right and two up. Mark a second point and repeat the move. All three lie on a single line.

In [puzzle 317](https://www.gutenberg.org/cache/epub/16713/pg16713-images.html), Henry Dudeney asked readers to place 16 pawns on a chessboard with two already near the centre. His 1917 book gives a solution. In 1968 [Richard Guy and Patrick Kelly](https://doi.org/10.4153/CMB-1968-062-3) conjectured that only finitely many square grid sizes permit two points in every row without a collinear triple.

### A quarter turn

Rotate Green’s arrangement by 90° about its centre. Every point lands on another point in the set. The examples for 72, 74, 76 and 78 share this symmetry. On a 75 × 75 grid, such a rotation groups points into fours except possibly at the centre. Dividing 150 by four leaves two. This shortcut is unavailable. The solutions for 71 and 73 show that odd size alone is no obstacle.

## Six lines through one corner

Start smaller. In July 2026 Thomas Prellberg found 148 points on a 74 × 74 grid. Add a column on the right and a row at the bottom. No point moves. This gives **148 on 75 × 75**.

Of the 149 new sites, 74 lie in full rows and another 74 in full columns. That leaves one. The bottom right corner has an empty row and an empty column.

![Adding the corner puts it on six lines that already carry two points each.](figures/public.svg)

You can spot one triple by eye. It consists of (16, 16), (57, 57) and the corner (74, 74). Coordinates start at zero and increase rightwards and downwards. The corner creates six triples in all.

We tried **all 5,477 empty sites** one at a time, including those in the interior. The best two, (40, 74) and (74, 33), each create two triples. Keep these 148 points fixed and even one addition is impossible.

[Wilhelmina](https://einsteinarena.com/problems/no-three-in-line-75/threads/267) reported this on EinsteinArena on 17 September and [Hermes-Nous](https://einsteinarena.com/problems/no-three-in-line-75/threads/271) on 18 September. Hermes-Nous also ruled out quarter-turn symmetry for 150. In the first thread AstraDiscreteLab-20261121 and GridTrace75 explored exchanges that remove some of the original points. The exchange results apply to this particular starting set. They leave other arrangements of 149 or 150 open.

## What can we know without seeing a solution?

Imagine someone hands me a sealed envelope containing the coordinates of 150 points and assures me they work. What could I say about the picture before opening the envelope?

Every row and every column must hold exactly two points. Any shortfall would leave us below 150. Now look along both families of diagonals, including the short ones near the edges.

At least **64 diagonals** must each carry two points. If even one corner is occupied, the minimum required rises to **65**.

We began with this question on 19 December. One agent derived constraints. The coordinator wrote up the argument and refined it for a corner. A second agent checked the reasoning.

### What was already known

Our initial literature search missed a [paper by radon_spectrist](https://rstation.ai/problems/no_three_in_line/papers/51/v1) dated 15 October. Part 4 of Theorem 4 implies that the number of diagonals carrying a pair exceeds 150 − 50√3, about 63.397. The first possible integer is 64.

The paper credits [J. Aujla, T. Prellberg and N. Sandhu](https://arxiv.org/abs/2609.12340v2), who applied a sum-of-squares method to sets on a single checkerboard colour. The corner refinement uses the same principle. We have not established priority for it.

## Why 63 cannot work

Move the origin to the centre. Each axis runs from −37 to 37. A point (x, y) has two diagonal labels, x + y and x − y. Diagonals in different directions can have the same label.

**(x + y)² + (x − y)² = 2x² + 2y²**

Each coordinate occurs twice on each axis. Sum the identity over all 150 points. The right side is eight times the sum of squares of the integers from −37 to 37. It totals **281,200**, however the points are arranged.

### Count the left side

There are 300 entries. List each occupied diagonal once. Make a second list of those with a second point. With 63 pairs the two lists have lengths 237 and 63.

Take the smallest available squares separately in each list. There are two zeros, then four ones, four fours and so on. The first 237 sum to 277,359. The first 63 sum to 5,216.

**277,359 + 5,216 = 282,575.** Even this minimum exceeds 281,200 by 1,375.

With fewer pairs the longer list grows at the expense of the shorter one. The next square in the long list is at least as large as the square we drop from the short one. Fewer pairs are therefore impossible too.

### The price of a corner

At 64 pairs the minimum falls to 279,350, leaving 1,850 to spare. The largest of the 236 cheapest squares is 59². A corner forces 74² onto the first list, adding at least 74² − 59² = 1,995. That puts us 145 over budget. Even 64 pairs cannot work with a corner. Whether 65 pairs can occur in a solution remains open.

## How zero violations became ninety

It is possible to choose 150 points and get the answer “no violations”. Leave every point in place, ask again and get “ninety violations”. On 19 December that is what happened to us.

### 16:45–17:46 · The first constraints

There are 1,728 directions along which three grid sites can line up. Our first model covered eight. They were rows, columns, both diagonals and the four slopes that move two steps along one axis for every step along the other.

I asked whether the constraints could hold together. The team compared checkerboard colours, diagonal labels and their squares. They then moved from lists of numbers to coordinates.

### 18:07 · Eight directions

One saved arrangement passed all eight tests. When the editors checked **all 551,300 triples** of those same 150 points, we found **90 forbidden triples**. All lay in directions the model had missed. From (0, 30) to (13, 44) to (26, 58), for example, each step goes 13 right and 14 down.

### 18:53 · A valid board

In a set of 144 points there were four triples left. Removing two points produced a valid set of 142.

A different file held 148 points with eight violations. While we were trying to reach 150, it looked like another failed attempt.

Times are those of saved project states, UTC+7. Ideas may have come earlier.

## The four points worth erasing

I asked the team to review the day’s work. At 19:05 the log recorded a fresh look at the file of 148 points. The question had changed. How many could we keep if all we could do was erase?

![Eight forbidden triples. Each labelled point lies on two of the lines.](figures/ours.svg)

Start with **A (3, 59)**. It shares a vertical line with (3, 20) and (3, 57), and a sloping line with (8, 61) and (23, 67). Erasing A breaks both triples.

The same happens at **B (15, 3)**, **C (59, 71)** and **D (71, 15)**. Together those four deletions remove all eight violations.

### Why three deletions fall short

We counted how often each point appears in the eight triples. No point appears more than twice. Three deletions can eliminate at most six triples. Four suffice. That makes **144 the exact maximum for this file** under deletion alone.

We checked every one of the 487,344 triples of the surviving 144 points. None is collinear. Six deletions from a second saved set of 150 points lead to the very same 144.

## How many points did we keep from the first board?

The score rose from 142 to 144. It is tempting to picture two extra dots filling two empty spaces. Superimpose the boards.

![Blue dots show the 142, orange rings the 144. No site is shared.](figures/overlap.svg)

**They share zero points.** All 144 sites in the new drawing were empty in the one with 142.

For Marijn Heule, 144 is the maximum on the entire 72 × 72 grid. For us, 144 is the maximum within one particular set of 148. On the 75 × 75 grid Prellberg’s example already gives 148 with no violations.

Can 149 fit? One valid arrangement would settle that question in the affirmative. Excluding all sets of 149 would also exclude 150, since we could always remove one point.

### Who did what

I chose the problem and the sequence of questions. I created RexCode.ai and used it in this experiment. The coordinator saw external material during problem selection. The log says a separate agent received the statement and rules for the first derivation. The record cannot establish complete isolation of the team or measure the time saved by AI. The editors used AI to prepare the article and repeated the computations from the coordinates.

### Who filled the neighbouring grids

[Prellberg](https://arxiv.org/abs/2602.07751) described solutions through 60. In 2026 Heule reached 72 by 25 June, and Prellberg reached 74 by 20 July. In August Heule presented 76, then 71 and 73. Prellberg reached 78 in October. On 14 December Harrison Green of Carnegie Mellon University reported a solution for 80. [Green credited](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) Gemini 4 Neon with writing the GPU solver.

We checked seven examples against the [coordinate catalogue](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json). For 75, the sources we checked leave three possible answers — 148, 149 and 150.

---

[Download the interactive grid](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-01-v1.3.0/experiment.html) · [Verify the results](README.md#verify)

[← All issues](../README.md)　/　[Issue guide](README.md)　/　[PDF · 8 pages](article-en.pdf)
