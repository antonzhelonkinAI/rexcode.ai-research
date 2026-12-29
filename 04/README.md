<img src="../assets/rex.png" height="30" alt="RexCode.ai">　**English** · [Русский](README.ru.md) · [简体中文](README.zh.md)

[← All issues](../README.md)　·　[Try it](https://antonzhelonkinai.github.io/rexcode.ai-research/04/index.html#experiment)　·　[PDF](article-en.pdf)　·　[ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/experiment-79-04-checks-en.zip)

# From 150 points to 158. Why must at least eleven go?

Anton Zhelonkin · With the help of RexCode.ai

Issue 04 · v1.0.0 · 2026-12-29

At least 11 old positions must change. At least 19 new points are needed. The bound concerns the specific board by Samridh, under all placements and symmetries. It holds for every 158-point solution on 79 × 79. Whether exactly 11 losses are possible remains unresolved here.

[Read the article](article-en.md)

![The white points are Samridh’s. The diamond at (75, 75) is blocked by five pairs.](figures/border-en.svg)

## Data and code

Extract the ZIP. From that folder run Python 3.10 or later. Compare the output with expected.txt. This checks both examples, the single insertion, the 200 overlays and the 168 recorded sets of required groups. The two versions of Green’s board put its exceptional pair on the main diagonal. A group [a,b] denotes (a,b) and its quarter turns about the centre, except that [a,a] denotes just the opposite pair. No search history is replayed.

```sh
python -I -B verify.py
```

For the full exclusion, compile the included Rust source with a stable Rust compiler supporting edition 2021 (1.70 or later). Keep seed75.txt beside it. In PowerShell run .\border04.exe instead of ./border04. No library downloads are needed.

```sh
rustc --edition=2021 -O border.rs -o border04
./border04
```

Output columns give horizontal shift, vertical shift, feasibility and recursion nodes. Expect 25 rows with feasibility zero, and 34,492,955 visits in total. The search tests a necessary condition. It opens two positions on each new line against the surviving old pairs and allows conflicts among additions. For one blocked position the old pairs are disjoint. Any feasible deletion set removes an endpoint from each pair, so at least one branch stays within that set.

[Samridh · Harrison Green · Achim Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) · [Thomas Prellberg](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) · [RexCode.ai](https://rexcode.ai/research/79x79/04/) · [GitHub](https://github.com/antonzhelonkinAI/rexcode.ai-research/blob/issue-04-v1.0.0/04/README.md) · [HTML](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/experiment.html) · [PDF](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/article-en.pdf) · [ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/experiment-79-04-checks-en.zip)
