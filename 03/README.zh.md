<img src="../assets/rex.png" height="30" alt="RexCode.ai">　[English](README.md) · [Русский](README.ru.md) · **简体中文**

[← 全部期刊](../README.zh.md)　·　[重建答案](https://antonzhelonkinai.github.io/rexcode.ai-research/03/zh.html)　·　[PDF](article-zh.pdf)　·　[ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/experiment-75-03-checks-zh.zip)

# 75 × 75。我们能写出答案，为什么没能找到它？

Anton Zhelonkin · 借助 RexCode.ai 完成

第 03 期 · v1.0.0 · 2026-12-28

Samridh 在 75 × 75 的点阵上放下了 150 个点，任意三点都不共线。我们能用 37 个带符号的数表示这个解，为什么却没找到它？

[阅读文章](article-zh.md) · [重建答案](https://rexcode.ai/research/75x75/03/zh.html) · [HTML ↓](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/experiment.html)

![Samridh 的解由 37 组四点和一对对角线上的点组成。](figures/solution-zh.svg)

## 数据与代码

需要 Python 3.10 或更高版本。把五个文件放在同一目录中，执行以下命令，再将输出与 expected.txt 对照。无需安装第三方软件包或连接网络。

```sh
python -I -B verify.py
```

程序核验坐标、所有三点组、八种变换、还原的数列和 176 种回退操作。筛选结果根据研究团队保存的标记统计。程序不重现原始搜索、旧筛选算法或第 43 步的完整枚举。

[Samridh · 2026-12-24 · Achim Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#06) · [RexCode.ai](https://rexcode.ai/research/75x75/03/zh.html) · [GitHub](https://github.com/antonzhelonkinAI/rexcode.ai-research/blob/issue-03-v1.0.0/03/README.zh.md) · [PDF](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/article-zh.pdf) · [ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/experiment-75-03-checks-zh.zip)

可在线查看互动版，也可下载后离线阅读。
