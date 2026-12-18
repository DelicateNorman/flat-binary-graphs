"""Full graph controls for Majid (4.3). Input is the list of open-neighbour sets."""

from collections import Counter
from neighborhoods import allstars


def check(g, allowed):
    n = len(g)
    if not n or any(
        len(s) != 8 or x in s or any(y not in range(n) or x not in g[y] for y in s)
        for x, s in enumerate(g)
    ):
        raise ValueError("simple regular graph")
    seen = {0}
    while True:
        reached = seen.union(*(g[v] for v in seen))
        if reached == seen:
            break
        seen = reached
    if len(seen) != n:
        raise ValueError("connectedness")
    links = [{b for j in g[x] for b in g[j]} for x in range(n)]
    for x, B in enumerate(links):
        if any(len(g[x] & g[b]) % 2 for b in B - {x}):
            raise ValueError("co-Eulerian")
    scores = Counter()
    for x, B in enumerate(links):
        near = g[x]
        for b in B:
            shared = near & g[b]
            for y in near:
                for c in g[b]:

                    def value(v):
                        return (
                            (v == y)
                            + (v != c) * (len(g[v] & g[y] & g[c]) + (c in near))
                        ) % 2

                    if len({value(v) for v in shared}) > 1:
                        raise ValueError("curvature")
        fam = tuple(
            sorted(
                sum(1 << j for j, i in enumerate(sorted(near)) if i in g[b])
                for b in B - {x}
            )
        )
        assert fam in allowed
        # Directly list oriented closed walks with marked first edge.
        counts = tuple(
            sorted(
                sum(1 for b in g[i] - {x} for j in g[b] - {i} if j in near)
                for i in near
            )
        )
        scores[counts] += 1
    return scores


def cube_product(k, d):
    return [
        {a * (1 << d) + t for a in range(k) if a != i}
        | {i * (1 << d) + (t ^ (1 << j)) for j in range(d)}
        for i in range(k)
        for t in range(1 << d)
    ]


if __name__ == "__main__":
    allowed = set(allstars())
    for k, d in [(1, 8), (6, 3), (8, 1)]:
        g = cube_product(k, d)
        print("K%d x Q%d:" % (k, d), check(g, allowed))
    # 1,...,7 flip low bits within one K8 and 8 exchanges the two copies.
    order = [2 * (i % 8) + i // 8 for i in range(16)]
    assert all({order[i ^ j] for j in range(1, 9)} == g[order[i]] for i in range(16))
    bad = cube_product(8, 1)
    bad[0].remove(1)
    rewired = cube_product(8, 1)
    for i, j, k in [(0, 2, 3), (2, 0, 1), (1, 3, 2), (3, 1, 0)]:
        rewired[i].remove(j)
        rewired[i].add(k)
    for name, g in [
        ("missing arc", bad),
        (
            "disconnected",
            [s for s in cube_product(8, 1)]
            + [{j + 16 for j in s} for s in cube_product(8, 1)],
        ),
        ("switched edges", rewired),
        ("K8,8", [set(range(8 * (1 - i // 8), 8 * (2 - i // 8))) for i in range(16)]),
        (
            "Cayley 1..6,8,9",
            [{i ^ j for j in (1, 2, 3, 4, 5, 6, 8, 9)} for i in range(16)],
        ),
    ]:
        try:
            check(g, allowed)
        except ValueError as e:
            print("reject", name, ":", e)
        else:
            raise AssertionError(name)
