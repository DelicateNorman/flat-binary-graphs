"""Rooted radius two minus the root at degree eight. No group-generation package."""

from itertools import combinations
from collections import Counter

pc = int.bit_count


def bases(rows=(), pool=tuple(a for a in range(128) if pc(a) in (1, 3, 5))):
    if len(rows) == 7:
        yield rows
        return
    for i, x in enumerate(pool):
        yield from bases(
            rows + (x,), tuple(y for y in pool[i + 1 :] if not pc(x & y) % 2)
        )


def compat(x, y):
    return not (x & y) or pc(x & y) % 2


def fill(rows, more):
    deficits = [7 - sum(x >> i & 1 for x in rows) for i in range(7)]
    if min(deficits) < 0:
        return
    if not any(deficits):
        if all(sum(x & t == t for x in rows) % 2 == 0 for t in triples):
            yield tuple(sorted(rows))
        return
    choices = []
    for i, d in enumerate(deficits):
        if d:
            c = [x for x in more if x >> i & 1]
            if len(c) < d:
                return
            choices.append((len(c) - d, i, d, c))
    _, i, d, c = min(choices)
    other = [x for x in more if not x >> i & 1]
    for sub in combinations(c, d):
        if all(compat(x, y) for x, y in combinations(sub, 2)):
            yield from fill(
                rows + sub, [x for x in other if all(compat(x, y) for y in sub)]
            )


triples = [x for x in range(256) if pc(x) == 3]


def allstars():
    for a in bases():
        rows = tuple(x | 128 for x in a)
        rest = [
            y
            for y in range(1, 128)
            if pc(y) % 2 == 0 and all(compat(x, y) for x in rows)
        ]
        yield from fill(rows, rest)


def profile(rows):
    return (
        len(rows),
        tuple(sum(pc(x) == i for x in rows) for i in (2, 4, 6)),
        sum(255 ^ x in rows for x in rows),
    )


if __name__ == "__main__":
    print("bases", sum(1 for _ in bases()))
    print(Counter(profile(s) for s in allstars()))
