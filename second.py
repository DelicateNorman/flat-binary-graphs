"""Independent classification by small subsets, not by the link at a marked point."""

from itertools import combinations
from collections import Counter
from hashlib import sha256

P = tuple(range(8))


def sub(k):
    return tuple(map(frozenset, combinations(P, k)))


pairs, triples = sub(2), sub(3)


def search(chosen, possible):
    # A pair not covered by a large block must occur itself, once.
    if all(sum(t <= b for b in chosen) % 2 == 0 for t in triples):
        edges = [e for e in pairs if not any(e <= b for b in chosen)]
        family = chosen + edges
        if all(sum(i in b for b in family) == 7 for i in P) and all(
            sum(e <= b for b in family) % 2 == 1 for e in pairs
        ):
            yield tuple(sorted(sum(2**i for i in b) for b in family))
    for j, b in enumerate(possible):
        yield from search(
            chosen + [b], [z for z in possible[j + 1 :] if len(b & z) in (0, 1, 3, 5)]
        )


def digest(stars):
    return sha256(str(sorted(stars)).encode()).hexdigest()


if __name__ == "__main__":
    b = list(search([], sub(6) + sub(4)))
    print("all", len(b), "distinct", len(set(b)), digest(b))
    from neighborhoods import allstars

    a = list(allstars())
    assert sorted(a) == sorted(b) and len(set(a)) == len(a)

    def cycles(s, i):
        return sum(
            sum((e & x) == e for x in s) for e in (2**i + 2**j for j in P if j != i)
        )

    print(Counter(tuple(sorted(cycles(s, i) for i in P)) for s in b))
