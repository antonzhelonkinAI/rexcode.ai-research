"""Reproduce the numerical checks in The 75 × 75 Experiment, issue 01.
Python 3.9+, standard library only. Reads local JSON. Never uses the network.
"""
from collections import Counter
from itertools import combinations
from math import comb, gcd
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def check(ok, context):
    if not ok:
        raise ValueError(context)


def inspect(n, pts, size, count, name):
    check(len(pts) == size == len(set(pts)), name + " size or duplicate")
    check(all(len(p) == 2 and all(type(x) is int and 0 <= x < n for x in p)
              for p in pts), name + " coordinates")
    bad = []
    for a, b, c in combinations(pts, 3):
        dx, dy = b[0] - a[0], b[1] - a[1]
        if dx * (c[1] - a[1]) == dy * (c[0] - a[0]):
            bad.append((a, b, c))
    check(len(bad) == count, name + " triple count")
    print(f"{name:20} {len(pts):4} points  {comb(size,3):7} tested  {len(bad):3} collinear")
    return bad


def insertions(board):
    # An added point makes a triple for each pair on the same undirected line.
    free = {(x, y) for x in range(75) for y in range(75)} - set(board)
    counts = {}
    for x, y in free:
        slopes = Counter()
        for a, b in board:
            u, v = a-x, b-y
            g = gcd(u, v)
            if u < 0 or (u == 0 and v < 0):
                g = -g
            slopes[u//g, v//g] += 1
        counts[x, y] = sum(comb(k, 2) for k in slopes.values())
    best = min(counts.values())
    sites = sorted(q for q in counts if counts[q] == best)
    check(len(counts) == 5477 and best == 2 and sites == [(40,74),(74,33)],
          "one-point extensions of the embedded example")
    print("Empty sites", len(counts), "minimum new triples", best, "at", sites)


def run():
    boards = json.loads((HERE / "catalogue.json").read_bytes())
    samples = json.loads((HERE / "experiment.json").read_bytes())
    for n in (71, 72, 73, 74, 76, 78, 80):
        board = [(x, i // 2) for i, x in enumerate(boards['xs'][str(n)])]
        inspect(n, board, 2*n, 0, "catalogue-" + str(n))
        if n % 2 == 0:
            check({(n-1-y, x) for x, y in board} == set(board), "quarter turn")
        rotation = {(n-1-y, x) for x, y in board}
        check((rotation == set(board)) == (n % 2 == 0), "rotation of " + str(n))
        if n == 74:
            inspect(75, board, 148, 0, "embedded")
            insertions(board)
            triples = inspect(75, board + [(74, 74)], 149, 6, "add-corner")
            check(all((74, 74) in t for t in triples), "corner")
            check(any(set(t) == {(16, 16), (57, 57), (74, 74)} for t in triples),
                  "main diagonal")
        if n == 80:
            check(sum(y < 75 for x,y in board) == 150, "strip")
            check(sum(x < 75 and y < 75 for x,y in board) == 140, "crop")
    sizes = {"eight": (150,90), "base": (144,4), "clean142": (142,0),
             "raw": (148,8), "relaxed": (150,12), "clean144": (144,0)}
    check(samples.keys() == sizes.keys(), "sample selection")
    sets, conflicts = {}, {}
    for key, (size, count) in sizes.items():
        pts = [tuple(p) for p in samples[key]]
        conflicts[key] = inspect(75, pts, size, count, key)
        sets[key] = set(pts)
    for a, b, _ in conflicts['eight']:
        dx, dy = abs(a[0]-b[0]), abs(a[1]-b[1])
        check(dx*dy and dx != dy and dx != 2*dy and dy != 2*dx, "eight slopes")
    check(sets["clean142"] < sets["base"], "142 provenance")
    check(sets["clean144"] < sets["raw"] < sets["relaxed"], "144 provenance")
    check(sets["clean142"].isdisjoint(sets["clean144"]), "overlap")
    removed = sets["raw"] - sets["clean144"]
    check(sorted(removed) == [(3,59), (15,3), (59,71), (71,15)], "A-D")
    multiplicity = Counter(p for t in conflicts["raw"] for p in t)
    check(max(multiplicity.values()) == 2, "three deletions cannot suffice")
    check(all(len(removed.intersection(t)) == 1 for t in conflicts["raw"]),
          "four deletions suffice")
    illustrative = {(0, 30), (13, 44), (26, 58)}
    check(any(set(row) == illustrative for row in conflicts["eight"]), "illustration")
    for mask in range(16):
        deleted = {p for i, p in enumerate(sorted(removed)) if mask & (1 << i)}
        left = sum(deleted.isdisjoint(t) for t in conflicts["raw"])
        check(left == 8 - 2*len(deleted), "deletion order")
    print("All 16 subsets of A-D checked")
    print("Deleted points", sorted(removed))
    print("Intersection of 142 and 144: 0")
    squares = sorted(j*j for j in range(-74,75) for _ in range(2))
    def cost(pairs):
        return sum(squares[:pairs]) + sum(squares[:300-pairs])
    total = 8*sum(i*i for i in range(-37,38))
    # At most 298 distinct diagonals can go on the first list.
    check(total == 281200 and min(cost(d) for d in range(2,64)) == 282575 > total,
          "two-list bound")
    check((sum(squares[:237]), sum(squares[:63])) == (277359,5216), "lists")
    check(cost(64) == 279350 and squares[235] == 59**2 and
          74**2 - squares[235] == 1995 > total - cost(64) == 1850, "corner bound")
    check(cost(63) - total == 1375 and cost(64) + 1995 - total == 145, "gaps")
    check(3*(150-64)**2 < 150**2 < 3*(150-63)**2, "radon_spectrist corollary")
    directions = sum(1 for dx in range(38) for dy in range(-37,38)
                     if (dx > 0 or dy > 0) and gcd(dx, abs(dy)) == 1)
    check(directions == 1728, "directions")
    print("Projection total 281200 | 63 pairs 282575 | 64 pairs 279350 | corner adds >= 1995")
    print("Directions", directions)
    print("OK. These checks do not settle whether 150 points fit.")


if __name__ == "__main__":
    run()
