"""Exact finite checks of normalized_contacts §§4–5. Geometry is proved separately."""

from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd


def determinant(A):
    if not A:
        return 1
    if len(A) == 1:
        return A[0][0]
    if len(A) == 2:
        return A[0][0]*A[1][1] - A[0][1]*A[1][0]
    return sum((-1)**j * c * determinant([r[:j]+r[j+1:] for r in A[1:]])
               for j, c in enumerate(A[0]) if c)


def graphs():
    good = chains = crepant = 0
    # Mark vertex zero. Entries 0,1,2 include missing and multiple edges.
    for n in range(1, 5):
        idx = range(n)
        edges = list(combinations(idx, 2))
        for weights in product(range(3), repeat=len(edges)):
            E = [[0]*n for _ in idx]
            for (i, j), w in zip(edges, weights):
                E[i][j] = E[j][i] = w
            seen = {0}
            for _ in idx:
                seen |= {i for i in idx if any(E[i][j] for j in seen)}
            if len(seen) < n:
                continue
            degrees = list(map(sum, E))
            end = (degrees[0] <= 1 and max(degrees) <= 2
                   and sum(weights) == n-1)
            for data in product(((1, 1), (2, 0), (3, 0), (4, 0)), repeat=n):
                M = [[d if i == j else -E[i][j] for j in idx]
                     for i, (d, g) in enumerate(data)]
                if any(determinant([row[:k] for row in M[:k]]) <= 0
                       for k in range(1, n+1)):
                    continue
                D = determinant(M)
                eta = [d-2+2*g for d, g in data]
                R = [(-1)**i * determinant([row[1:] for j, row in enumerate(M)
                                            if j != i]) for i in idx]
                assert min(R) > 0
                delta, eps = Q(R[0], D), Q(R[0]+sum(u*v for u,v in zip(eta,R)), D)
                assert (eps < 1) == (end and all(g == 0 for d,g in data))
                assert eps >= 1-Q(1, delta.denominator)
                if eps < 1:
                    chains += 1
                    assert delta.denominator == D and eps == 1-Q(1,D)
                    assert gcd(R[0],D) == 1
                    if eps == delta:
                        crepant += 1
                        assert all(d == 2 for d,g in data) and D == n+1
                good += 1
    return good, chains, crepant


def inequality():
    # Include synthetic values without asserting geometric realizability.
    count = 0
    for a in range(5, 31):
        for b in range(a, 101):
            if a*b % 4:
                continue
            m = a*b//4
            d = a-1
            marks = [r for r in range(2, m) if m % r == 0]
            n = len(marks)
            # Eliminate ell with the exact top-socle budget.
            ell = Q(sum(m//r-1 for r in marks)+4*(a+b)-14, m-1)
            D0 = 4*a-14+ell-n
            losses = sum((r-1)*(m//r-1) for r in marks)
            W = b*(a*a-Q(7*a, 2)+4)-losses
            for g in (0, (a-1)*(a-2)//2):
                J = 8*(g-1)-a*(n+2-ell)
                for L in (d+2*g, d*d):
                    U = L-d-2*g
                    assert W-b*(d*d-L) == Q(b,4)*J+b*U+sum(r-1 for r in marks)-D0
                    count += 1
    return count


if __name__ == "__main__":
    print("graphs, end chains, crepant end chains", graphs())
    print("checks of (10)", inequality())
