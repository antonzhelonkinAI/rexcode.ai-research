# Эксперимент 75 × 75 · 01. Две недостающие точки

**The 75 × 75 Experiment · 01. The two missing points**  
Антон Желонкин · С помощью RexCod.ai  
Anton Zhelonkin · With the help of RexCod.ai  
Математика. Редакция / Mathematics Desk · 2026-12-21 · v1.1.0

## Проверка за один запуск

Распакуйте архив. В этой папке выполните `python -B verify.py` или `python3 -B verify.py`. Нужен Python 3.9 или новее. Библиотеки из интернета и доступ к исследовательскому проекту не нужны. Ожидаемый вывод находится в [expected.txt](expected.txt). При несовпадении программа завершится с ошибкой.

В [catalogue.json](catalogue.json) хранятся номера столбцов семи опубликованных примеров, по два на строку. Нумерация начинается с нуля в левом верхнем углу. Ось x идёт вправо, ось y вниз. Для элемента с индексом i точка имеет вид (xs[i], i // 2). В [experiment.json](experiment.json) каждый элемент — пара [x, y]. Два набора с 148 точками имеют разное происхождение.

| Набор | Размер сетки | Точек | Троек на одной прямой | Что проверяем |
|---|---|---:|---:|---|
| catalogue-74 | 74 × 74 | 148 | 0 | Пример Т. Преллберга |
| embedded | 75 × 75 | 148 | 0 | Тот же пример после добавления краёв |
| add-corner | 75 × 75 | 149 | 6 | Добавлен узел (74, 74) |
| eight | 75 × 75 | 150 | 90 | Ни одной тройки в восьми выбранных направлениях |
| base | 75 × 75 | 144 | 4 | Исходный набор до двух удалений |
| clean142 | 75 × 75 | 142 | 0 | Первый проверенный набор |
| raw | 75 × 75 | 148 | 8 | Промежуточный набор команды |
| relaxed | 75 × 75 | 150 | 12 | Второй источник тех же 144 точек |
| clean144 | 75 × 75 | 144 | 0 | Итог пересмотра |

Программа перебирает неупорядоченные тройки и сравнивает целые произведения. Для тройки A, B, C равенство (Bx − Ax)(Cy − Ay) = (By − Ay)(Cx − Ax) означает, что все три лежат на одной прямой. На прямой из четырёх точек это даёт четыре тройки. Скрипт сверяет арифметику доказательства про 64 и 65 диагоналей. Само доказательство приведено в статье. Поисковые программы, другие этапы и журналы в пакет не входят.

## Reproduce the checks

Extract the ZIP and run `python3 -B verify.py` (or `python -B verify.py`) from this directory with Python 3.9 or later. The script uses only the standard library, reads two local JSON files and exits with an error on a failed check. See [expected.txt](expected.txt) for the expected output.

In the catalogue file each list gives the x coordinates in row order, two per row. Entry i represents (xs[i], i // 2). The experiment file uses [x, y] pairs. Both use a zero-based origin at top left, x to the right and y downwards. The checker tests every unordered triple using an exact integer determinant. A line of four points contributes four triples.

The catalogue’s 148 points have no collinear triple. The team’s 148-point working set has eight. Four deletions are necessary and sufficient for that specific set. The script checks coordinates and the arithmetic behind the diagonal bounds. It does not reproduce the search, validate every intermediate result or decide whether 150 points fit.

## Проверка добавления точки / Single-point insertion

В перенесённом примере Преллберга программа проверяет все 5 477 свободных мест. Минимум две новые тройки достигается в (40, 74) и (74, 33). Для каждой свободной позиции программа группирует исходные точки по проходящим через неё прямым.

For each of the 5,477 empty sites in the embedded example, the checker groups the original points by undirected slope from that site. Each pair in a group creates a triple. The minimum is two new triples, attained at (40, 74) and (74, 33). See [Hermes-Nous, EinsteinArena](https://einsteinarena.com/problems/no-three-in-line-75/threads/271).

## Источники / Sources

- [Thomas Prellberg’s catalogue](https://github.com/ThomasPrellberg/ntil/blob/main/data/records.json), seven numerical examples checked on 21 December 2026. Marijn Heule (71, 72, 73, 76), Thomas Prellberg (74, 78), Harrison Green (80). [Chronology by Achim Flammenkamp](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html).
- [radon_spectrist, rStation paper 51, Theorem 4(4)](https://rstation.ai/problems/no_three_in_line/papers/51/v1). The prior general bound gives at least 64 at n = 75. We make no priority claim for the corner refinement.
- Six coordinate lists preserved during the experiment on 19 December 2026. No research code is included. This verification script was prepared by the editorial team with AI assistance.
