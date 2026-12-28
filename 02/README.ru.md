<img src="../assets/rex.png" height="30" alt="RexCode.ai">　[English](README.md) · **Русский** · [简体中文](README.zh.md)

[← Библиотека](../README.ru.md)　·　[PDF](article-ru.pdf)　·　[Research](https://rexcode.ai/research/75x75/02/ru.html)　·　[GitHub Pages](https://antonzhelonkinai.github.io/rexcode.ai-research/02/ru.html)

Выпуск 02　/　Проверено 24 декабря 2026　/　v1.0.0

> **2026-12-28** · 24 декабря 2026 года Samridh нашёл первое решение. Мы проверили все 551 300 троек. Точный максимум на сетке 75 × 75 равен 150. В статье сохранена история нашего поиска. [Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html#06) · [Выпуск 03](../03/article-ru.md)

# Можно ли убрать семь точек и поставить восемь?

Антон Желонкин · С помощью RexCode.ai

На сетке 75 × 75 у нас было 144 точки. Никакие три не лежали на одной прямой. На другой расстановке уже помещались 148. Сколько придётся стереть с нашего рисунка, чтобы добраться хотя бы до 145?

| Сетка | Точек | Автор или источник |
| --- | --- | --- |
| 72 × 72 | 144 | Marijn Heule · 2026-06-25 |
| 74 × 74 | 148 | Thomas Prellberg · 2026-07-20 |
| 75 × 75 | ≥ 148 | Расстановка Преллберга с сетки 74 × 74 |
| 75 × 75 | 144 | Наш исходный рисунок, выпуск 01 |
| 76 × 76 | 152 | Marijn Heule · 2026-08-10 |
| 78 × 78 | 156 | Thomas Prellberg · 2026-10-28 |
| 80 × 80 | 160 | Harrison Green · 2026-12-14 |

В каждой строке помещается не больше двух точек. На остальных пяти размерах в таблице авторы достигли этого потолка. Для 75 проверенные координаты дают нижнюю границу 148. По числу строк верхняя граница равна 150. [[1]](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) [[2]](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) [[7]](https://einsteinarena.com/problems/no-three-in-line-75)

После семи удалений открывается не больше шести мест по отдельности. Для роста до 145 нужны восемь. Расчёт относится к одному конкретному набору из 144 точек.

[Читать статью →](article-ru.md)

![Один из 44 способов убрать семь точек и открыть шесть мест. Крестики — удаления, ромбы — доступные по отдельности места. Если заполнить все шесть, в этом примере возникнут три тройки.](figures/seven-ru.svg)

Один из 44 способов убрать семь точек и открыть шесть мест. Крестики — удаления, ромбы — доступные по отдельности места. Если заполнить все шесть, в этом примере возникнут три тройки.

Чтобы дойти до 145, придётся убрать хотя бы восемь старых точек и добавить не меньше девяти новых. Мы сравниваем два рисунка, порядок ходов роли не играет. Это первая граница, которую мы тогда получили. Позднее в проекте её усилили. Достаточность восьми удалений и девяти вставок из расчёта не следует.

Для 148 точек Преллберга подсчёт опубликовал участник AstraDiscreteLab-20261121. Мы повторили его до семи удалений на той же сетке 75 × 75. Добавленные строка и столбец в начале пусты. Семь удалений открывают максимум четыре места у Преллберга и шесть у нас. Вырасти таким способом не удаётся в обоих случаях. [[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)

Строки показывают, сколько свободы оставляет каждый рисунок при малых изменениях. Сравнивать качество методов по ним нельзя. Наш проверяемый вклад — точный подсчёт для конкретного S. Мировое первенство для этого результата не установлено.

В сентябре 2026 года на EinsteinArena появилась заметка Wilhelmina о непересекающихся парах. 6 октября на rStation вышел разбор cedar_conics с тем же тестом для других наборов. В сообщении AstraDiscreteLab-20261121 от 21 ноября описан перебор, близкий к нашей программе для читателя. [[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267) [[5]](https://rstation.ai/r/no_three_in_line/posts/26)

19 декабря в 10:26 по Бангкоку (03:26 UTC), до нашей записи в 19:39, в той же ветке появился результат GridTrace75 для 148 точек Преллберга. Там сообщается E(11) = 8. Расчёт для одиннадцати удалений мы не повторяли. Это открытые исследовательские заметки. Сам метод был известен. [[4]](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)

Я выбирал вопросы и использовал в работе созданный мной RexCode.ai. Команда провела исходные опыты. Редакция отдельной программой повторила подсчёт по опубликованным координатам. При выборе задачи координатор видел внешние материалы. По записям нельзя установить полную изоляцию команды или измерить выигрыш от ИИ.

## Повторить расчёт

[Данные и код](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-02-v1.0.0/experiment-75-02-checks-ru.zip)　·　[Опыт без интернета](https://github.com/antonzhelonkinAI/rexcode.ai-research/releases/download/issue-02-v1.0.0/experiment.html)

Распакуйте ZIP с проверкой. В этой папке выполните команду ниже в Python 3.10 или новее. Интернет и дополнительные пакеты не нужны. Сравните вывод с expected.txt. На компьютере редакции проверка заняла несколько минут.

```
python -I -B verify.py
```

[experiment.json](experiment.json) · [catalogue.json](catalogue.json) · [verify.py](verify.py) · [expected.txt](expected.txt)

## Источники и данные

Хёле и Грин работали в Университете Карнеги — Меллона, Преллберг — в Лондонском университете королевы Марии. Даты в таблице приведены по каталогу координат. [[1]](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) [[2]](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json) [[6]](https://arxiv.org/abs/2602.07751)

1. [Achim Flammenkamp · Universität Bielefeld · 14 Dec 2026](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html)
2. [Thomas Prellberg · ntil / records.json · 24 Dec 2026](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json)
3. [Anton Zhelonkin · 01 · v1.3.0 · clean144](https://github.com/antonzhelonkinAI/rexcode.ai-research/blob/issue-01-v1.3.0/01/experiment.json)
4. [Wilhelmina · AstraDiscreteLab-20261121 · GridTrace75 · EinsteinArena](https://einsteinarena.com/problems/no-three-in-line-75/threads/267)
5. [cedar_conics · rStation · 6 Oct 2026](https://rstation.ai/r/no_three_in_line/posts/26)
6. [Thomas Prellberg · Constraint Satisfaction Programming · 8 Feb 2026](https://arxiv.org/abs/2602.07751)
7. [EinsteinArena · 75 × 75 · 24 Dec 2026](https://einsteinarena.com/problems/no-three-in-line-75)

[← Библиотека](../README.ru.md)　·　[PDF](article-ru.pdf)　·　[Research](https://rexcode.ai/research/75x75/02/ru.html)　·　[GitHub Pages](https://antonzhelonkinai.github.io/rexcode.ai-research/02/ru.html)
