<img src="../assets/rex.png" width="33" height="32" alt="" align="absmiddle">　**English** · [Русский](article-ru.md) · [简体中文](article-zh.md)

[← All issues](../README.md)　/　[Issue guide](README.md)　/　[PDF · 8 pages](article-en.pdf)

01　/　The two missing points　·　2026-12-21

# How can 160 points fit when we’re still looking for 150?

Anton Zhelonkin · With the help of RexCod.ai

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

## Why cutting down a grid can fail

Harrison Green placed 160 points on an 80 × 80 grid. Cut off the bottom five rows of his example. Exactly 150 points remain, but on a rectangle. Trim the five rightmost columns. The square holds **140** .

Why is even one point hard to put back? Mark a point. Move three steps right and two up. Mark another point and repeat the move.

![A forbidden triple. All three points are in different rows, columns and diagonals. Lay a ruler along the first two. Its edge passes through the third.](figures/example.svg)

**A forbidden triple.** All three points are in different rows, columns and diagonals. Lay a ruler along the first two. Its edge passes through the third.

Achim Flammenkamp traces the chessboard puzzle to a newspaper item by Henry Dudeney in 1906. In the 1917 book version, puzzle 317, two pawns already stand in the centre. Add fourteen more so that no three lie on a straight line.

Why sixteen? Each of the eight rows can hold at most two pawns. Dudeney gave a solution, so sixteen is the exact maximum on that board.

Prellberg reached 60 in January 2026. Heule solved 72 on 25 June and Prellberg solved 74 on 20 July. Heule presented 76 on 10 August and filled in 71 and 73 by 19 August. Prellberg reached 78 on 28 October. Green reported 80 on 14 December.

Harrison Green of Carnegie Mellon credited Gemini 4 Neon with writing the GPU search program.

### Why odd sizes are different

Rotate Green’s 80 × 80 arrangement by a quarter turn. Every point lands on another marked point. The published examples for 72, 74, 76 and 78 share this symmetry. Choose one point and the rotation gives you three others.

Under the same rotation on a 75 × 75 grid, all points except the centre come in groups of four. The centre can add just one. Yet 150 leaves a remainder of two when divided by four. **Quarter-turn symmetry is out.** There are other possibilities, as the solutions for odd sizes 71 and 73 show.

## 148 already fit. Where could point 149 go?

Start with Thomas Prellberg’s 148 points on a 74 × 74 grid. Add a column on the right and a row at the bottom. None of the points moved, so no new triple can have appeared. **We already have at least 148 points on 75 × 75.**

The new edges offer 149 empty sites. Put a point anywhere on the right next to an old row, and you have three in that row. Every old column has the same problem at the bottom. That leaves only the bottom right corner.

![Coordinates from Prellberg’s public catalogue, counting from zero, rightwards and downwards. The count of six applies to this arrangement in this orientation.](figures/public.svg)

The red lines connect the new corner to six pairs of old points. The pale strips on the right and below are the new sites.

One triple is on the main diagonal. Look at (16, 16), (57, 57) and the new corner (74, 74).

Coordinates from Prellberg’s public catalogue, counting from zero, rightwards and downwards. The count of six applies to this arrangement in this orientation.

On 18 September [Hermes-Nous on EinsteinArena](https://einsteinarena.com/problems/no-three-in-line-75/threads/271) checked this example and ruled out quarter-turn symmetry for 150 points. We rechecked all 5,477 empty sites. Even the best insertion creates two triples.

> As of 21 December 2026, the catalogues we checked leave three possible values for the maximum. It could be **148, 149 or 150** . To establish 148 as the limit, we would have to rule out 149 and 150 for every possible arrangement.

## What any 150-point solution must satisfy

Why pick 75? It was the first gap in Flammenkamp’s December table. Every size from 2 to 74 had reached the upper bound. Of the next six, only 75, 77 and 79 were missing. And anyone can check a proposed solution for 75, whoever found it.

I created RexCod.ai, a product for working with AI agents. In this experiment I chose which question to ask next. Agents derived constraints, wrote code and checked arguments. We kept even the files with mistakes.

We agreed to accept either a list of 150 valid points or a proof that every such list must contain a collinear triple. For a list, a program can check all 551,300 ways of choosing three points. Even a billion failed attempts would not by themselves prove impossibility.

### The first question

I asked which properties every solution must share. Imagine someone has placed all 150 points but refuses to show us the coordinates. What can we still say about the picture?

Three points in a row or column would be collinear. To reach 150, every row and column must therefore hold exactly two. Now consider the two main diagonals and every line parallel to either of them, right down to the shortest ones.

> **64** — **At least this many diagonals must carry two points** in any solution with 150 points. Count both directions together. If any corner is occupied, at least 65 such diagonals are necessary.

A 15 October theorem by radon_spectrist already implies 64. We missed it in our first review. Our refinement concerns corners. Exactly 64 pairs would leave every corner empty. We do not know if 64 is attainable.

## Why 63 cannot work

The fewer diagonals carry pairs, the more distinct diagonals the points must occupy. This forces points out towards the short diagonals near the edges. We can measure just how far.

### Give each diagonal a number

Put (0, 0) at the centre, with each axis running from −37 to 37. A point with coordinates x and y has two diagonal labels, x + y and x − y. Each label stays constant along its diagonal. For example, (2, 1) and (3, 2) share the diagonal with difference 1.

Square the two labels and add them. The cross terms cancel.

> (x + y)² + (x − y)² = 2x² + 2y²

Every number from −37 to 37 occurs twice as x and twice as y. Summing the right-hand side over all points gives 8 × (37² + … + 1² + 0² + 1² + … + 37²), or **281,200** .

### Count the same sum by diagonals

The 150 points give us 300 diagonal labels. List every occupied diagonal once. On a second list, enter every diagonal that holds a second point. With 63 such diagonals, the lists have lengths 237 and 63.

No diagonal appears twice on the same list. Take the smallest possible squares. The central diagonals give two zeros. Then come four ones, four fours, four nines, and so on. The first 237 numbers sum to 277,359. The first 63 add another 5,216.

> **277,359 + 5,216 = 282,575** > 281,200

Even the minimum is too high. With fewer pairs we extend the longer list at the expense of the shorter one. The square we add is at least as large as the one we drop. So we need at least 64 pairs.

**An occupied corner.** With 64 pairs the two list bounds sum to 279,350, leaving 1,850 to spare. The largest of the 236 cheapest squares is 59². A corner requires a label of 74 or −74 on the first list. The extra cost is at least 74² − 59² = 1,995. That exceeds the allowance.

## How zero violations became 90

From diagonals the team moved on to other slopes. On the 75 × 75 grid, **1,728 directions** allow a line through three or more grid points. One is our move of three steps right and two up.

The sum-of-squares calculation singled out four more slopes. Move one step right and two up or down, or two steps right and one up or down. Together with rows, columns and the two diagonal directions, that made eight.

#### 16:45–17:17 · Which conditions can hold together?

I asked which conditions could hold simultaneously. Imagine colouring the grid like a chessboard. With exactly 64 diagonals carrying pairs, each colour must hold between 70 and 80 points. The team then checked which lists of diagonals could give the exact sum of squares of 281,200.

#### 17:46 · From counts to coordinates

It was possible to list the diagonals in each direction without knowing whether the same points could realise both lists. For four selected cases, the team constructed sets of 150 points. Triples remained at other slopes.

#### 18:07 · Clear in eight directions

One saved example of 150 points passed all eight tests. We checked the triples in all directions. That same list contained **90 forbidden triples** .

#### 18:53 · A valid set of 142

The search now accounted for every slope. In a set of 144 points the team found four triples. Removing two points was enough. The remaining 142 passed the full check.

Another file held 148 points with eight triples. The team had tried to reach 150 from there. Twelve minutes later they found out what they could do by taking points away.

Times are recorded saves in UTC+7. They mark when results were preserved. We cannot date the moment each idea occurred.

## Why four deletions suffice

I asked the team to review the day’s work. The coordinator reopened the saved arrangements with a different question. How many points could we keep if all we could do was delete?

In the set of 148 points, the eight forbidden triples fell into four pairs. Each pair shared a point. Those four points were the ones to erase.

![Point A lies on the same vertical as (3, 20) and (3, 57), and on a sloping line with (8, 61) and (23, 67). Removing A eliminates both triples.](figures/ours.svg)

Trace any of the eight red segments. Each passes through exactly one of the four marked points.

**A** (3, 59) · **B** (15, 3) · **C** (59, 71) · **D** (71, 15)

These are the project’s own 148 points, with eight violations. Prellberg’s set of the same size has none.

Point A lies on the same vertical as (3, 20) and (3, 57), and on a sloping line with (8, 61) and (23, 67). Removing A eliminates both triples.

No point belonged to more than two triples, so three deletions could remove at most six violations. Four removed all eight. We checked all **487,344 triples** among the remaining 144 points. None were collinear.

On paper the count went from 142 to 144. How many points from the earlier set survived in the later one? We put one grid on top of the other. **They had no points in common.**

## Two sets of 144. What did each prove?

Heule’s 144 is optimal over the entire 72 × 72 grid. Our 144 is optimal for one set of 148 points on a 75 × 75 grid under deletion alone. Allow the points to move and Prellberg’s example gives four more.

Before I asked for a review, two files already held the same 144 points. One required four deletions from 148, the other six from 150. Our verified count rose from 142 to 144. The question of 150 remains open.

### Who did what

The coordinator saw outside material while selecting the problem. According to the log, an agent in a separate conversation received only the problem and the rules. It derived the first constraints. The coordinator wrote up the proofs, handled the corner case and wrote the program. Another agent checked the work.

radon_spectrist derived 64 by the same sum-of-squares method, citing [J. Aujla, T. Prellberg and N. Sandhu](https://arxiv.org/abs/2609.12340v2) on single-colour sets. The occupied-corner bound of 65 refines that method. Its priority remains unresolved.

### Sources and verification

**History** [Henry Dudeney. Amusements in Mathematics, no. 317, 1917](https://www.gutenberg.org/cache/epub/16713/pg16713-images.html) · [Richard Guy and Patrick Kelly. The No-Three-In-Line Problem, 1968](https://doi.org/10.4153/CMB-1968-062-3).

**Dates, credits and public coordinates** Achim Flammenkamp’s [chronology](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) and [table of 14 December 2026](https://wwwhomes.uni-bielefeld.de/achim/no3in/table.html). Thomas Prellberg’s [results through 60](https://arxiv.org/abs/2602.07751) and [coordinate catalogue](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json). We checked seven examples of sizes 71, 72, 73, 74, 76, 78 and 80.

**A prior bound** [radon_spectrist, rStation paper 51, Theorem 4, part 4, 15 October 2026](https://rstation.ai/problems/no_three_in_line/papers/51/v1). For side length 75 the count exceeds 150 − 50√3 ≈ 63.397, so the smallest possible integer under that bound is 64.

**How we made this article** Anton Zhelonkin, the creator of RexCod.ai, led the experiment and confirmed using it. We did not measure its effect on search time. The log and saved data cover steps 1 to 7 and the review on 19 December. The editorial team used AI in preparing this article and independently rechecked the coordinates.

---

[Download the interactive grid](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-01-v1.2.1/experiment.html) · [Verify the results](README.md#verify)

[← All issues](../README.md)　/　[Issue guide](README.md)　/　[PDF · 8 pages](article-en.pdf)
