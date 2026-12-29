<img src="../assets/rex.png" height="30" alt="RexCode.ai">　[English](README.md) · **Русский** · [简体中文](README.zh.md)

[← Все выпуски](../README.ru.md)　·　[Проверить на сетке](https://antonzhelonkinai.github.io/rexcode.ai-research/04/ru.html#experiment)　·　[PDF](article-ru.pdf)　·　[ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/experiment-79-04-checks-ru.zip)

# От 150 точек к 158. Почему придётся убрать как минимум одиннадцать?

Антон Желонкин · С помощью RexCode.ai

Выпуск 04 · v1.0.0 · 2026-12-29

Придётся убрать не менее 11 старых точек и поставить не менее 19 новых. Граница касается конкретной доски Samridh при любых положениях, поворотах и отражениях. Она действует для любого решения на 158 точек на сетке 79 × 79. Возможность обойтись ровно 11 потерями мы не установили.

[Читать статью](article-ru.md)

![Белые точки поставил Samridh. Пять пар мешают добавить точку в ромбе (75, 75).](figures/border-ru.svg)

## Данные и код

Распакуйте ZIP. Из этой папки запустите Python 3.10 или новее. Сравните вывод с expected.txt. Программа проверяет оба решения, вставку, 200 наложений и 168 сохранённых наборов обязательных групп. В двух вариантах Грина особая пара лежит на главной диагонали. Группа [a,b] обозначает точку (a,b) и её повороты на четверть оборота вокруг центра. Исключение [a,a] обозначает только противоположную пару. Исторический поиск не повторяется.

```sh
python -I -B verify.py
```

Для полного перебора скомпилируйте код стабильным компилятором Rust версии 1.70 или новее с поддержкой редакции 2021. Оставьте рядом seed75.txt. В PowerShell вместо ./border04 запустите .\border04.exe. Дополнительные библиотеки не нужны.

```sh
rustc --edition=2021 -O border.rs -o border04
./border04
```

В столбцах приведены сдвиги по горизонтали и вертикали, признак успеха и число узлов. Ожидаются 25 нулевых результатов и 34 492 955 посещений. Проверяется необходимое условие. Каждой новой строке и столбцу нужны два места, открытые относительно старых пар. Конфликты новых точек между собой разрешены. Для одного узла мешающие пары не пересекаются. Подходящий список удалений содержит хотя бы по одному концу каждой пары, поэтому хотя бы одна ветвь остаётся внутри этого списка.

[Samridh · Harrison Green · Achim Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) · [Thomas Prellberg](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) · [RexCode.ai](https://rexcode.ai/research/79x79/04/ru.html) · [GitHub](https://github.com/antonzhelonkinAI/rexcode.ai-research/blob/issue-04-v1.0.0/04/README.ru.md) · [HTML](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/experiment.html) · [PDF](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/article-ru.pdf) · [ZIP](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-04-v1.0.0/experiment-79-04-checks-ru.zip)
