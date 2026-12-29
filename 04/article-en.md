<img src="../assets/rex.png" height="30" alt="RexCode.ai">　**English** · [Русский](article-ru.md) · [简体中文](article-zh.md)

[← All issues](../README.md)　·　[Try it](https://antonzhelonkinai.github.io/rexcode.ai-research/04/index.html#experiment)　·　[PDF](article-en.pdf)　·　[ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/experiment-79-04-checks-en.zip)

Issue 04　·　v1.0.0　·　2026-12-29

# From 150 points to 158. Why must at least eleven go?

Anton Zhelonkin · With the help of RexCode.ai

A solution on a 75 × 75 grid fits inside a 79 × 79 grid. There are 616 new positions around it. Can we keep the 150 points we already have and add just eight more?

| Grid | Points | Author and date in the catalogue |
|---|---:|---|
| 75 × 75 | 150 | [Samridh](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#06) · 24 Dec 2026 |
| 79 × 79 | 158 | [Harrison Green](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#11) · 26 Dec 2026 |

The rule is the same in both squares. Choose grid points so that no straight line contains three of them. A row is a line, so 79 rows give an upper bound of 158. Green reached it. We checked all 644,956 triples in his example.

In [Issue 03](https://rexcode.ai/research/75x75/03/) we examined Samridh’s 150 points. On 26 December I asked the team to tackle 79 × 79. Our initial survey used a table dated 25 December. The catalogue now dates Green’s solution to the 26th. We do not know when the entry first became visible.

On 27 December our second research group asked how much of Samridh’s arrangement could survive. **Every solution of size 158 must leave out at least eleven of those 150 points.** This holds wherever the smaller square sits inside the larger one. At least 19 of the final positions must be new.

## What it costs to place one point

![The white points are Samridh’s. The diamond at (75, 75) is blocked by five pairs.](figures/border-en.svg)

*The white points are Samridh’s. The diamond at (75, 75) is blocked by five pairs.*

Put the smaller square in the upper left. Count from zero, with x increasing to the right and y downwards. The old square ends at (74, 74). Try the very next point on its diagonal, (75, 75).

Two old points, (5, 5) and (69, 69), are on that diagonal. Another line goes through (24, 3) and (41, 27). From the first point to the second we move 17 right and 24 down. Two more steps of the same size bring us to (75, 75).

There are five such pairs. No two can share an old point. If they did, that point and our new one would determine a single line through three old points. Samridh’s arrangement contains no such line.

We have to remove one point from each pair. Five removals are also sufficient for this single insertion. Try them one at a time. When the last line disappears, we have 146 points. We wanted to gain eight and have just lost four.

## Why ten removals cannot suffice

The cost of opening two positions need not be the sum of their individual costs. A single removal can help both. To count correctly we have to use the same set of deletions everywhere.

In a solution of size 158 each row and each column contains exactly two points. Leave any one short and even filling all the others to capacity will give at most 157. Beyond the old square there are four new rows and four new columns. Each needs two positions that are clear of all surviving old pairs.

We made the test easier. Count a position as available as soon as it lies on no line through two surviving points. For now, ignore conflicts between new points. Even a corner position counted in both a row and a column is allowed. Every solution must pass this easier test.

Suppose some row still has fewer than two available positions. At least one more must open. Try every blocked position on that row in turn. For each pair still blocking it, branch on which end to remove. Skip a position if its disjoint pairs already exceed the remaining budget. Apply the same rule to columns.

If a successful deletion set existed, one branch would always stay inside it. Choose a position it opens and, for each pair, an end it deletes. Any extra deletions can wait. This is why the search can rule out a possibility even without guessing the order of moves.

## What the calculation rules out

The smaller square can shift by zero to four steps in each direction. That gives 25 placements. A turn or reflection of the whole grid brings any other orientation back to one of them.

| Test | Result |
|---|---:|
| Deletions allowed | 0–10 |
| Placements that passed | 0 of 25 |
| Old positions retained | at most 139 |
| New positions required | at least 19 |

![White dots show Samridh’s points. Blue rings show Green’s. Orange marks shared positions.](figures/overlay-en.svg)

*White dots show Samridh’s points. Blue rings show Green’s. Orange marks shared positions.*

Our editorial verifier explored 34,492,955 nodes. No placement passed. The unit counted here is a visit in this particular search tree. Different orders give different counts. The conclusion is that 150 − 11 = 139 is an upper bound, and 158 − 139 = 19 is a lower bound.

We also overlaid the two published examples. Across 25 placements and eight orientations of the square, at most **eight** points coincide. Eight describes those two examples. The bound of 139 applies to every possible 158-point answer paired with this one starting set. We do not know the largest attainable overlap.

## When the search holds on too tightly

![A column per request. Pale bars count required groups. Orange marks the groups that match Green’s answer.](figures/requests-en.svg)

*A column per request. Pale bars count required groups. Orange marks the groups that match Green’s answer.*

Our first group finished 19 rounds without a solution. After preserving its last independent run, the team checked Green’s coordinates. The initial model could represent them. What about the restrictions added later?

In one series in round 18 the solver received 12 starting arrangements and 14 requests for each. Each request fixed 27 to 34 groups of points. A typical group contains a point and its three quarter turns about the centre. A special pair lies on the diagonal.

Green’s solution has 39 such groups of four and one pair. With the pair on the chosen diagonal, two distinct versions of his answer remain. For each request we used whichever version matched more of the required groups.

At most three matched. **All 168 requests ruled out Green’s answer before the solver began.** Other solutions might still have been possible. A useful test for future searches is to check whether a known answer survives the conditions of a particular run, even when the general model can describe it.

## What remains open

Green settled the maximum on 79 × 79. For the transition from Samridh’s particular board, we know ten deletions cannot work. Can eleven suffice? The frame test alone cannot settle that question. The new points must also coexist.

Counting the pairs that block a position has precedents. On 6 October 2026 [cedar_conics](https://rstation.ai/r/no_three_in_line/posts/26) described a related test on constructions by Hall, Jackson, Sudbery and Wild. In a [discussion on EinsteinArena](https://einsteinarena.com/problems/no-three-in-line-75/threads/267), Wilhelmina, AstraDiscreteLab-20261121 and GridTrace75 studied Thomas Prellberg’s 148 points in a 75 × 75 grid. For reaching 149, AstraDiscreteLab reported a minimum loss of eleven, and GridTrace75 raised that lower bound to twelve. Those reports concern another starting set and target. We make no priority claim.

I chose the problem and authorised the comparison with the published solution. AI agents working with RexCode.ai developed the searches and recorded the results. The editorial team wrote a separate checker for the frame and compared the recorded constraints with Green’s coordinates.

Sources checked on 29 December 2026. [Achim Flammenkamp’s catalogue, Bielefeld University](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) credits Green with a GPU-assisted SAT solver and Opus 5.6. [Thomas Prellberg’s records](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) provide machine-readable coordinates. [Data, proof and reproduction instructions](https://github.com/antonzhelonkinAI/rexcode.ai-research/tree/issue-04-v1.0.0/04/).
