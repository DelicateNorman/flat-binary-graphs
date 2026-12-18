"""Check a proposed odd-order counterexample to Majid 4.7. No order/degree shortcut."""

import json
import sys
from itertools import combinations
from pathlib import Path


def adjacency(rows):
    if type(rows) is not list or not rows:
        raise ValueError("expected a nonempty matrix")
    n = len(rows)
    for row in rows:
        if type(row) is not list or len(row) != n:
            raise ValueError("matrix must be square")
        if any(type(a) is not int or a not in (0, 1) for a in row):
            raise ValueError("only integer entries 0 and 1 are allowed")
    g = [{j for j, a in enumerate(row) if a} for row in rows]
    for i, s in enumerate(g):
        if i in s or any(i not in g[j] for j in s):
            raise ValueError("graph must be simple and undirected")
    todo = [0]
    seen = {0}
    while todo:
        new = g[todo.pop()] - seen
        seen.update(new)
        todo.extend(new)
    if len(seen) != n:
        raise ValueError("disconnected")
    return g


def co_eulerian(g):
    return all(len(a & b) % 2 == 0 for a, b in combinations(g, 2))


def obstruction(g):
    # Majid (4.3), all oriented edge pairs, including coincident endpoints.
    for x, near in enumerate(g):
        for b in {b for v in near for b in g[v]}:
            shared = near & g[b]
            if len(shared) < 2:
                continue
            for y in near:
                for c in g[b]:
                    yc = g[y] & g[c]
                    first = None
                    for v in shared:
                        a = int(v == y)
                        if v != c:
                            a ^= (len(g[v] & yc) + int(c in near)) % 2
                        if first is None:
                            first = (a, v)
                        elif first[0] != a:
                            return (x, y, b, c, first[1], v)
    return None


def verify(rows):
    g = adjacency(rows)
    if len(g) <= 3 or len(g) % 2 == 0:
        raise ValueError("need odd order greater than three")
    if all(len(s) == 2 for s in g):
        raise ValueError("cycle")
    if not co_eulerian(g):
        raise ValueError("odd off-diagonal codegree")
    bad = obstruction(g)
    if bad is not None:
        raise ValueError(f"curvature: (x,y,b,c,v,w)={bad}")
    return len(g)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python3 verify.py matrix.json")
    try:
        n = verify(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    except (ValueError, OSError, RecursionError) as err:
        sys.exit(f"REJECT: {err}")
    print("PASS: odd connected noncycle meeting both tests; order", n)
