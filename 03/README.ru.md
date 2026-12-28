<img src="../assets/rex.png" height="30" alt="RexCode.ai">　[English](README.md) · **Русский** · [简体中文](README.zh.md)

[← Все выпуски](../README.ru.md)　·　[Собрать решение](https://antonzhelonkinai.github.io/rexcode.ai-research/03/ru.html)　·　[PDF](article-ru.pdf)　·　[ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/experiment-75-03-checks-ru.zip)

# 75 × 75. Почему мы не нашли ответ, который умели записать

Антон Желонкин · С помощью RexCode.ai

Выпуск 03 · v1.0.0 · 2026-12-28

Samridh расставил 150 точек на сетке 75 × 75 без единой тройки на прямой. Мы умели описать это решение 37 числами со знаками. Почему же не смогли его найти?

[Читать статью](article-ru.md) · [Собрать решение](https://rexcode.ai/research/75x75/03/ru.html) · [HTML ↓](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/experiment.html)

![Решение Samridh из 37 четвёрок и диагональной пары.](figures/solution-ru.svg)

## Данные и код

Нужен Python 3.10 или новее. Сохраните пять файлов в одной папке, выполните команду ниже и сравните вывод с expected.txt. Интернет и дополнительные пакеты не нужны.

```sh
python -I -B verify.py
```

Программа проверяет координаты и все тройки, восемь совмещений, восстановленную последовательность и 176 обратных ходов. Она пересчитывает решения фильтров по сохранённым отметкам. Сам поиск, прежние алгоритмы отбора и полный перебор шага 43 не воспроизводятся.

[Samridh · 2026-12-24 · Achim Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#06) · [RexCode.ai](https://rexcode.ai/research/75x75/03/ru.html) · [GitHub](https://github.com/antonzhelonkinAI/rexcode.ai-research/blob/issue-03-v1.0.0/03/README.ru.md) · [PDF](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/article-ru.pdf) · [ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-03-v1.0.0/experiment-75-03-checks-ru.zip)

Откройте интерактивную версию или скачайте её для чтения без сети.
