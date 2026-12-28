<img src="../assets/rex.png" height="30" alt="RexCode.ai">　**English** · [Русский](README.ru.md) · [简体中文](README.zh.md)

[← All issues](../README.md)　·　[Explore the grid](https://antonzhelonkinai.github.io/rexcode.ai-research/03/index.html)　·　[PDF](article-en.pdf)　·　[ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/experiment-75-03-checks-en.zip)

# 75 × 75. Why could we describe the answer but never find it?

Anton Zhelonkin · With the help of RexCode.ai

Issue 03 · v1.0.0 · 2026-12-28

Samridh placed 150 points on a 75 × 75 grid with no three in a line. We could describe that solution with 37 signed numbers. Why couldn’t we find it?

[Read the article](article-en.md) · [Explore the grid](https://rexcode.ai/research/75x75/03/) · [HTML ↓](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/experiment.html)

![Samridh’s solution, 37 groups of four and one diagonal pair.](figures/solution-en.svg)

## Data and code

Use Python 3.10 or newer. Save all five files in one folder and run the command below. Compare the output with expected.txt. No packages or network connection are needed.

```sh
python -I -B verify.py
```

The program checks the coordinates, all triples, all eight orientations, the recovered sequence and 176 reversals. The filter decisions are recorded observations. The program recounts them. It does not reproduce the search, the historical filter logic or the full enumeration in step 43.

[Samridh · 2026-12-24 · Achim Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#06) · [RexCode.ai](https://rexcode.ai/research/75x75/03/) · [GitHub](https://github.com/antonzhelonkinAI/rexcode.ai-research/blob/issue-03-v1.0.0/03/README.md) · [PDF](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/article-en.pdf) · [ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/experiment-75-03-checks-en.zip)

Open the interactive edition or download it to run offline.
