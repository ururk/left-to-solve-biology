"""SAT exclusions for one four-block column in a seven-column test.
Run beside unique.py and splits.py from #3727, without any external files.
"""

import argparse
from itertools import combinations, pairwise, permutations
from time import monotonic

from pysat.formula import IDPool
from pysat.solvers import Solver

from unique import Mixed, distinct, low, profiles


class Twin(Mixed):
    def __init__(self, k, N, U, which, m, limit=True):
        # Last two columns are an unanchored split and the anchored four-block column.
        # U gives the counts of ordinary deletions choosing each orientation.
        self.k = k
        self.t = t = k - 2
        self.N = N
        self.prof = prof = profiles(k, [m], 1, [0])
        self.V = IDPool()
        self.cnf = []
        self.connected = {}
        self.true = self.V.id("true")
        self.add(self.true)
        col = self.col = []
        self.w = []
        for i, (d, b) in enumerate(prof):
            self.w.append(list(range(len(col), len(col) + d)))
            col.extend([i] * d)
        L = self.L
        gap = self.gap = []
        for i, (d, b) in enumerate(prof):
            w = self.w[i]
            g = []
            for r in range(N - 1):
                row = [L(v, r) for v in w]
                self.atmost(row, 1)
                g.append(self.conj(*[-a for a in row]))
            gap.append(g)
            self.atmost(g, 5 - d - b)
            for j, v in enumerate(w):
                self.atleast([L(v, r) for r in range(N - 1)], 2 - int(not b and not j))
        for r in range(N - 1):
            self.add(*[gap[i][r] for i in range(k)])
        for i in range(len(col)):
            for j in range(i):
                if col[i] == col[j]:
                    continue
                val = self.disj(
                    *[self.conj(L(i, r), L(j, r)) for r in range(-1, N - 1)]
                )
                self.add(-self.g(i, j), val)
                self.add(self.g(i, j), -val)
        A = [t, k - 1, *range(t)]
        for r in range(N - 2):
            self.lex(
                [L(v, r) for i in A for v in self.w[i]],
                [L(v, r + 1) for i in A for v in self.w[i]],
            )
        assign = [j for j, count in enumerate(U) for _ in range(count)]
        assert len(assign) == t
        for i in range(t - 1):
            if assign[i] == assign[i + 1] and (which == 0 or not assign[i]):
                self.lex(
                    [L(v, r) for r in range(N - 1) for v in self.w[i]],
                    [L(v, r) for r in range(N - 1) for v in self.w[i + 1]],
                )
        if limit:
            for i, (d, b) in enumerate(prof):
                for v in self.w[i]:
                    for r in range(-1, N - 1):
                        if r < 0 and not b:
                            continue
                        gate = gap[i][r] if r >= 0 else self.true
                        reject = [
                            self.conj(L(u, r), -self.g(u, v))
                            for u in range(len(col))
                            if col[u] != i
                        ]
                        self.add(-gate, *reject)
        _a, *B = self.w[k - 1]
        left = [w[1] for w in self.w[:t]]

        def conflict(cliques, side):
            links = self.conn(sum(1 << x for x in cliques))
            outgoing = []
            for v in cliques:
                prior = self.w[col[v]][0] if col[v] != t else self.w[t][1 - side]
                out = [self.g(w, prior) for w in cliques if w != v]
                outgoing.append(self.disj(*out))
            return self.conj(links, *outgoing)

        for r in range(2, 6):
            for S in combinations(left + B, r):
                self.add(-conflict(S, 0))
        for h in range(2):
            need = [left[i] for i, o in enumerate(assign) if bool(o) == bool(h)]
            admit = []
            for r in range(1, 5):
                for P in combinations(left + B, r):
                    z = conflict((*P, self.w[t][h]), h)
                    if (
                        (which == 1 and h == 1)
                        or any(v not in P for v in need)
                        or (h == 0 and which == 0 and not set(P) & set(B))
                    ):
                        self.add(-z)
                    else:
                        admit.append(z)
            if not (which == 1 and h == 1):
                self.add(*admit)


def order(G, J):
    for a, b in pairwise(J):
        G.lex([G.L(a, r) for r in range(G.N - 1)], [G.L(b, r) for r in range(G.N - 1)])
    return G


def exact(G, p, which):
    t = G.t
    w = G.w
    L = G.L
    z0, z1 = w[t]
    a, *B = w[-1]
    ordinary = [j for i, j in w[:t]]
    orders = list(permutations(B))
    if which:
        G.add(-G.g(z1, a))
        for v in ordinary[p:]:
            G.add(-G.g(v, a))
        G.atmost([L(a, r) for r in range(G.N - 1)], 9)
    selected = []
    for i in range(t):
        U = [G.V.id(("o", i, o)) for o in range(len(orders))]
        G.add(*U)
        G.atmost(U, 1)
        selected.append(U)
        if i > p and which:
            for h in range(len(orders)):
                for f in range(h):
                    G.add(-selected[i - 1][h], -U[f])
    use = [G.true if i >= p else G.V.id(("use", i)) for i in range(t)]
    G.atmost(use[:p], 4 - (t - p))
    for i in range(t):
        G.add(-use[i], -G.g(ordinary[i], a))
    G.add(*[G.conj(use[i], -G.g(w[i][0], z0)) for i in range(t)])
    G.atmost([G.conj(L(a, r), L(z0, r)) for r in range(G.N - 1)], 3)
    fail = [[] for o in orders]
    for sj in (None, z0, z1):
        for q in range(1, 5):
            for P in combinations(ordinary, q - int(sj is not None)):
                if sj is not None:
                    P = P + (sj,)
                for c in range(1, min(len(B) - 1, 5 - q) + 1):
                    for C in combinations(B, c):
                        v = P + C
                        base = G.conj(
                            G.conn(sum(1 << i for i in v)),
                            *[
                                G.disj(
                                    *[
                                        G.g(
                                            z0
                                            if i == z1
                                            else z1
                                            if i == z0
                                            else w[G.col[i]][0],
                                            j,
                                        )
                                        for j in v
                                        if i != j
                                    ]
                                )
                                for i in P
                            ],
                        )
                        for b in B:
                            if b in C:
                                continue
                            bad = G.conj(base, G.disj(*[G.g(j, b) for j in P]))
                            for oi, O in enumerate(orders):
                                if any(O.index(i) < O.index(b) for i in C):
                                    continue
                                if oi == 0 and sj == None:
                                    G.add(-bad)
                                if which and sj != z0:
                                    fail[oi].append(
                                        G.conj(
                                            bad, *[use[G.col[u]] for u in P if u != z1]
                                        )
                                    )
                                for i in range(t):
                                    if (
                                        ordinary[i] in P
                                        or sj is not None
                                        and sj != (z0 if i < p else z1)
                                    ):
                                        continue
                                    G.add(-bad, -selected[i][oi])
    if which:
        for f in fail:
            G.add(*f)
    return G


def helly(G):
    # If all anchored block hulls meet pairwise even after deleting x,
    # a display on the remaining taxa extends to x by subtree Helly.
    options = []
    for i, j in combinations(range(G.k), 2):
        if G.prof[i][1] or G.prof[j][1]:
            continue
        a, b = G.w[i][0], G.w[j][0]
        options.append(G.conj(*[-G.conj(G.L(a, y), G.L(b, y)) for y in range(G.N - 1)]))
    G.add(*options)
    return G


def essential(G):
    t = G.t
    w = G.w
    L = G.L
    z0, z1 = w[t]
    a, *B = w[-1]
    ordinary = [j for i, j in w[:t]]
    for r in range(min(9, G.N - 1)):
        mark = L(a, r)
        active = ordinary + [z0] + B

        def rank(i, j, r=r):
            return G.V.id(("rank", r, i, j)) if i < j else -G.V.id(("rank", r, j, i))

        def live(i, j, r=r):
            return G.V.id(("reach", r, i, j)) if i != j else G.true

        def meet(i, j, r=r):
            if G.col[i] == G.col[j]:
                return -G.true
            return G.disj(*[G.conj(L(i, q), L(j, q)) for q in range(G.N - 1) if q != r])

        for i, j, z in permutations(active, 3):
            G.add(-rank(i, j), -rank(j, z), rank(i, z))
        for i in active:
            opp = z1 if i == z0 else G.w[G.col[i]][0]
            for j in active:
                if j == i:
                    continue
                G.add(-mark, -live(i, j), -meet(opp, j))
                adj = meet(i, j)
                G.add(-mark, -rank(i, j), -adj, live(i, j))
                for v in active:
                    if v in (i, j):
                        continue
                    G.add(-mark, -live(i, v), -rank(i, j), -meet(v, j), live(i, j))
    return G


def instance(n, which, p):
    G = distinct(Twin(7, n, (p, 5 - p), which, 4))
    if which:
        low(G)
        exact(G, p, 1)
        helly(G)
        essential(G)
    else:
        order(G, G.w[-1][1:])
        low(G)
    return G


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--solver", default="cadical195")
    ap.add_argument("--start", type=int, default=10)
    ap.add_argument("--end", type=int, default=18)
    ap.add_argument("--only", choices=["one", "two"])
    args = ap.parse_args()
    total = 0
    if not 10 <= args.start <= args.end <= 18:
        ap.error("Rows must lie between 10 and 18")
    for which, name in enumerate(["two", "one"]):
        if args.only and args.only != name:
            continue
        for n in range(args.start, args.end + 1):
            for p in range(1, 4 + which):
                start = monotonic()
                G = instance(n, which, p)
                with Solver(name=args.solver, bootstrap_with=G.cnf) as solver:
                    result = solver.solve()
                if result is not False:
                    raise ValueError((n, name, p, result))
                print(n, name, p, "UNSAT", round(monotonic() - start, 2), flush=True)
                total += 1
    print("PASS", total, flush=True)
