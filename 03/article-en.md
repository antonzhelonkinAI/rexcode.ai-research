<img src="../assets/rex.png" height="30" alt="RexCode.ai">　**English** · [Русский](article-ru.md) · [简体中文](article-zh.md)

[← All issues](../README.md)　·　[Explore the grid](https://antonzhelonkinai.github.io/rexcode.ai-research/03/index.html)　·　[PDF](article-en.pdf)　·　[ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/experiment-75-03-checks-en.zip)

Issue 03　·　v1.0.0　·　2026-12-28

# 75 × 75. Why could we describe the answer but never find it?

Anton Zhelonkin · With the help of RexCode.ai

Can you place exactly 150 points on a 75 × 75 grid so that no three lie on a straight line?

Yes. [Achim Flammenkamp’s catalogue at Bielefeld University](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#06) credits Samridh with the first solution, dated 24 December 2026. We didn’t get there in time. Our two articles had covered just the first evening. The team completed 50 research steps before examining the published coordinates. With a solution in hand, we can now put it through our earlier experiments and ask where it would have survived.

| Grid | Points | Author or source |
| --- | ---: | --- |
| 72 × 72 | 144 | Marijn Heule · 25 June 2026 |
| 74 × 74 | 148 | Thomas Prellberg · 20 July |
| 75 × 75 | ≥ 148 | Prellberg’s points with one more row and column |
| 76 × 76 | 152 | Marijn Heule · 10 August |
| 78 × 78 | 156 | Thomas Prellberg · 28 October |
| 80 × 80 | 160 | Harrison Green · 14 December |
| 75 × 75 | 144 | Our verified configuration · 19 December |
| 75 × 75 | **150** | **Samridh · 24 December** |

![Samridh’s solution, 37 groups of four and one diagonal pair.](figures/solution-en.svg)

*Samridh’s solution, 37 groups of four and one diagonal pair.*

Why did we choose 75? Larger grids already had examples with two points in every row and column, the most either can hold. Here, the known 148 and the ceiling of 150 were just two points apart. The 148 points fit unchanged on a larger grid. Going the other way, trimming a 152-point example to fit a smaller grid could cost us more than two.

I chose which questions to pursue and when to change direction. I used RexCode.ai, the platform I created. Members of our team built configurations and checked proofs and computations. A separate editorial archive lets us distinguish the ideas we had during the search from the things we learned after seeing the solution.

## 19 December. Where do the last two points go?

Mark a point away from the centre of the square. Rotate it a quarter turn, mark the new position and repeat twice more. That gives a group of four. With 37 groups we have 148 points. Where do the other two go?

In one early experiment we placed the pair separately, opposite each other across the centre on a long diagonal. A half turn preserves the pair. A quarter turn moves it to the other diagonal.

Days later, we saw this very pattern in the published solution. It has 37 complete groups and the pair (5, 5) and (69, 69), counting from zero. The symmetry has a name. Flammenkamp [described the class rct4 in 1997](https://wwwhomes.uni-bielefeld.de/achim/no3in/symmetry_remarks.html). [His account of the discovery](https://wwwhomes.uni-bielefeld.de/achim/no3in/odd_results.html) begins with smaller odd grids.

[Issue 01](https://rexcode.ai/research/75x75/01/) followed a different attempt. One discarded set of 148 points contained eight collinear triples. When I asked the team to revisit the day’s results, we found four deletions that eliminated all eight. That left 144 points. In [Issue 02](https://rexcode.ai/research/75x75/02/) we proved that reaching 145 from this particular set would require removing at least eight points and adding at least nine. Whether those changes would suffice remained open.

That’s where our published account ended.

## 20 December. I lifted a restriction we had imposed on ourselves

Our next target had been to improve our own result to 145. I gave the team freedom to start from any configuration and lose as many points as necessary on the way to 150.

Today we can measure the cost of keeping our old points. Overlay our 144 on Samridh’s solution. In the original orientation there are no matches. Try all eight rotations and reflections of the square. At best, 12 points coincide. Reaching that particular solution would require removing 132 points and adding 138. Another solution might lie closer.

![White dots show our 144. Blue rings mark Samridh’s 150. Orange marks the 12 shared points.](figures/overlay-en.svg)

*White dots show our 144. Blue rings mark Samridh’s 150. Orange marks the 12 shared points.*

That day, at step 22, we developed a convenient way to specify configurations. Imagine 37 cards numbered 1 to 37. Put them in some order and give each a sign. Start with zero. Use the previous card’s absolute value for the horizontal offset from the centre and the current signed number for the vertical offset. Three successive quarter turns complete the group. The last card’s absolute value gives the offset along both axes for the opposite pair.

After the solution appeared, we recovered the order and signs from it. Our old rule reproduced all 150 points exactly. We had been unable to find those 37 signed numbers on our own.

## Two points can reverse a decision

Here are two actual attempts from 19 December. The last pair is the same in both, at (9, 9) and (65, 65). Fewer triples are better. Which attempt would you pursue?

| Attempt | Among the 148 points | With the pair restored |
| --- | ---: | ---: |
| A | **20** | 26 |
| B | 24 | **24** |

The pair created six new triples in A and none in B. Choosing a move on the strength of 148 points can favour the worse of two full boards. Our final check covered all 150. Our move selection gave incomplete weight to the last pair.

Did that cost us the solution? The evidence cannot tell us. The team replaced one group of four in the published solution and recalculated the diagonal pair. The pair moved in 140 of the 176 tests. Would our old code allow the move back to the solution? In 176 selected cases, every row and column still held exactly two points and neither long diagonal contained points from the groups of four. In 16 of those cases both filters discarded the right move. All 16 came from the 36 tests in which the pair stayed put. In one of these, moving four points back removed all eight collinear triples. The tests were designed around a known answer. They cannot measure the failure rate during the search.

![Test board with eight violations](figures/control-en.svg)

*The orange dots are the only four points that move. Each lies on two marked lines. Move them back and the eight triples disappear. The diagonal pair stays put.* [Explore the grid](https://rexcode.ai/research/75x75/03/#return-test)

After seeing the solution, the team changed the order of operations. The program now checks whether a move solves the entire problem before ranking it. The team reports that it saved the same known solution in all 176 cases. The editors reconstructed every input and checked the reverse moves without running the team’s code.

How often did we get that close in actual runs? To be one move away in the four replayed runs of step 7, we would have needed at least 36 of the solution’s 37 groups. The highest count in 600,004 observations was eight. The editorial team recounted the research team’s tables. The observations include repeats. The comparison covers only those runs and that particular solution.

## 21 December. Eight violations again

A parallel effort placed all 150 points with eight collinear triples. Seven were horizontal or vertical. One was oblique. On the first evening we had resolved eight triples by deleting just four points.

This time we could pick six of the eight triples with no points in common. At least one point had to go from each. We checked all 6,561 ways of choosing one point per triple, allowing repeated choices. Exactly 81 distinct sets of six deletions eliminated every violation. Once again, the largest subset we could keep had 144 points.

Another team explored how to weight moves. In one attempt all 14 triples among 150 points were disjoint. At most 136 points could survive deletion. In a separate series on 22 December, the team found nine different valid sets of 141 points. The initial point count alone told us very little.

## 22 December. What our own conditions ruled out

In the last stages we fixed the number of pairs sharing a diagonal at 64. Why 64? For a valid set of 150, a [bound by radon_spectrist](https://rstation.ai/problems/no_three_in_line/papers/51/v1) from 15 October gives at least 64 such pairs. Equality was our choice. The team found examples for 636 different distributions along the diagonals that also passed checks in four more directions. Rotations and reflections of 130 examples suffice to cover that list.

Yet one of the best boards in this series still had 248 triples in other directions. Samridh’s solution has **107 pairs** sharing a diagonal. No search restricted to exactly 64 could have produced that solution. Another solution with 64 pairs remains possible.

## 24 December. A proof you can check

At most two points fit in each of 75 rows. That rules out 151. It remains to exhibit 150 and test every triple. We decoded the [coordinates from the catalogue](https://wwwhomes.uni-bielefeld.de/~achim/no3in/download/configurations/n75_rct4.few). All 150 points are distinct. None of the 551,300 triples is collinear. **The exact maximum is 150.**

Flammenkamp reports that Samridh used Claude Opus 5.6, simulated annealing and GPUs on Modal. We can check the configuration independently. We have no comparable run logs from both teams. The coordinates cannot tell us which technique made the difference or how much longer we would have needed.

## The next experiment

I will continue developing RexCode.ai and take on another mathematical problem. I have a specific question about the platform. Given the same models, time and computing resources, does our way of organising research help teams reach correct answers more often?

I want to set the success criterion in advance, run independent trials and keep the failures alongside the successes. We will measure how often a shortcut discards a move known to work. We will also measure the time it takes to reach an independently verified answer.

On the 75 × 75 grid we learned to ask a useful question at every stage. If the right answer were in front of us, would we let it through?

## What the evidence establishes

**One unchecked slope.** On this grid a triple can lie in 1,726 directions other than the two axes. At step 42 the team built a set with no triples in 1,725 of them. In the one remaining direction, one unit right and three down, there were 13,524 triples. Five parallel lines contain 25 points each and a sixth contains 24. Count the ways to choose three points on each line and add them up. The result is 5 × 2,300 + 2,024.

**How many of our 144 could survive?** The team’s step 43 report gives an upper bound of 123 points shared with any valid set of 150. This would require at least 21 removals and 27 additions. The editors checked the argument and the recorded counts. We did not independently repeat the full enumeration of 95,139,705 tests. Whether 123 is attainable remains unknown. The 12 matches in the illustration describe just one solution.

**Which conditions did the answer satisfy?** At step 44 the team expressed some of the requirements as 150 equations and 183,119 inequalities. Assign one to every occupied cell and zero to the others. We substituted Samridh’s coordinates into this system. Every condition held. That establishes feasibility. A check of the remaining lines is still required.

[Marijn Heule](https://www.cs.cmu.edu/~mheule/) and Harrison Green are affiliated with Carnegie Mellon University, [Thomas Prellberg](https://www.qmul.ac.uk/maths/profiles/prellbergt.html) with Queen Mary University of London. Configuration credits and dates follow Flammenkamp’s catalogue. Priority for the team’s methods has not been established.

---

[Catalogue and dates](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) · [Thomas Prellberg’s exact search](https://arxiv.org/abs/2602.07751) · [Other grid sizes](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) · [Interactive article](https://rexcode.ai/research/75x75/03/) · [Data and verifier (ZIP)](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/experiment-75-03-checks-en.zip)
