"""Independent curvature test via (4.1); exercise the public verifier, not a search proof."""

from collections import Counter
from itertools import combinations
from verify import adjacency, co_eulerian, obstruction, verify


def paths(A):
    # Compose the two transports over F2 along x-v-b, comparing all intermediates.
    N = [[y for y, a in enumerate(row) if a] for row in A]
    P = {}
    for x, neighbours in enumerate(N):
        for v in neighbours:
            P[x, v] = [
                [int(v == y) ^ ((x != z) * A[y][z]) for y in neighbours] for z in N[v]
            ]
    for x, neighbours in enumerate(N):
        results = {}
        for v in neighbours:
            for b in N[v]:
                comp = tuple(
                    sum(a * t for a, t in zip(row, col)) % 2
                    for row in P[v, b]
                    for col in zip(*P[x, v])
                )
                if b in results and comp != results[b]:
                    return False
                results[b] = comp
    return True


def compare(A, stats):
    g = adjacency(A)
    slow = all(
        sum(A[i][k] * A[k][j] for k in range(len(A))) % 2 == 0
        for i, j in combinations(range(len(A)), 2)
    )
    assert co_eulerian(g) == slow
    if slow:
        flat = paths(A)
        assert (obstruction(g) is None) == flat
        stats["flat" if flat else "curved"] += 1
    else:
        stats["not co-Eulerian"] += 1


def small():
    for n in range(2, 7):
        pairs = list(combinations(range(n), 2))
        stats = Counter()
        for m in range(1 << len(pairs)):
            A = [[0] * n for _ in range(n)]
            for j, (x, y) in enumerate(pairs):
                A[x][y] = A[y][x] = (m >> j) & 1
            # Independently require every proper cut containing zero to have an edge.
            if any(
                all(not A[i][j] for i, j in pairs if ((s >> i) ^ (s >> j)) & 1)
                for s in range(1, (1 << n) - 1, 2)
            ):
                stats["disconnected"] += 1
                continue
            compare(A, stats)
        print("labelled", n, dict(stats))


def symplectic():
    # Nonzero four-bit vectors; standard alternating form, two hyperbolic pairs.
    def pairing(x, y):
        return ((x & 5) & (y >> 1)).bit_count() % 2 ^ (
            (y & 5) & (x >> 1)
        ).bit_count() % 2

    return [[pairing(i, j) for j in range(1, 16)] for i in range(1, 16)]


def reject(name, A, reason):
    try:
        verify(A)
    except ValueError as err:
        assert str(err).startswith(reason)
        print("reject", name, err)
    else:
        raise AssertionError(name)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    small()
    stats = Counter()
    for extra in combinations([i for i in range(1, 16) if i not in (1, 2, 4, 8)], 3):
        S = {1, 2, 4, 8, *extra}
        compare([[int(i ^ j in S) for j in range(16)] for i in range(16)], stats)
    print("Cayley, degree 7", dict(stats))
    A = symplectic()
    assert {sum(r) for r in A} == {8}
    assert {sum(x * y for x, y in zip(s, t)) for s, t in combinations(A, 2)} == {4}
    assert not paths(A)
    reject("Sp4", A, "curvature")
    reject("Sp4 relabelled", [row[::-1] for row in A[::-1]], "curvature")
    for name, value in [
        ("float", 0.0),
        ("bool", False),
        ("negative", -1),
        ("two", 2),
        ("string", "0"),
    ]:
        B = [r[:] for r in A]
        B[0][0] = value
        reject(name, B, "only integer")
    reject("ragged", A[:-1], "matrix must be square")
    B = [r[:] for r in A]
    B[0][0] = 1
    reject("loop", B, "graph must be simple")
    B = [r[:] for r in A]
    B[0][1] ^= 1
    reject("asymmetry", B, "graph must be simple")
    reject("disconnected", [[0] * 5 for _ in range(5)], "disconnected")

    def K(n):
        return [[int(i != j) for j in range(n)] for i in range(n)]

    reject("triangle", K(3), "need odd")
    assert paths(K(8))
    reject("even flat K8", K(8), "need odd")
    reject("odd K5", K(5), "odd off-diagonal")
    reject(
        "cycle",
        [[int((i - j) % 5 in (1, 4)) for i in range(5)] for j in range(5)],
        "cycle",
    )
