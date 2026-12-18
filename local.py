"""Compare the hand classification with both exhaustive enumerations."""

from collections import Counter
from itertools import combinations
from neighborhoods import allstars
from second import search, sub, digest


def masks(F):
    return tuple(sorted(sum(1 << i for i in s) for s in F))


def by_hand():
    P = set(range(8))
    yield masks(combinations(P, 2))
    for five in combinations(P, 5):
        z = set(five)
        yield masks(
            list(combinations(z, 4))
            + [e for e in combinations(P, 2) if not set(e) <= z]
        )
    for a in P:
        for k in (3, 7):
            for leaves in combinations(P - {a}, k):
                B = set(leaves)
                D = P - B - {a}
                F = [{a, j} for j in B]
                F += [P - {a, j} for j in B]
                F += [{a} | (D - {j}) for j in D]
                F += [B | {j} for j in D]
                yield masks(F)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    rows = sorted(by_hand())
    assert len(rows) == len(set(rows)) == 345
    assert rows == sorted(allstars()) == sorted(search([], sub(6) + sub(4)))
    print("Three identical lists:", len(rows), digest(rows))
    table = Counter()
    for s in rows:
        scores = tuple(
            sorted(sum(b.bit_count() - 1 for b in s if b & (1 << i)) for i in range(8))
        )
        m = sum(L in (15, 31) for L in scores)
        assert m % 2 or scores == (7,) * 8
        table[(scores, m)] += 1
    for (scores, m), count in sorted(table.items()):
        print(scores, "retained", m, "families", count)
