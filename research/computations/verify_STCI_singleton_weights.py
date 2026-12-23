"""Exact checks for STCI-singleton-weights.md. Run with Python 3.9+.
Only the Python standard library is needed. All elimination is over Q via
primitive integer rows. No random choices or reductions modulo primes.
"""
from math import comb, gcd
from functools import lru_cache


def forbidden(e, rho):
    """Exponent pairs in the two forbidden triangles of the given character."""
    beta = 4*e-rho
    for i in range(max(rho, beta)):
        stop = max((rho-i+2)//3, beta-3*i)
        for j in range((i-rho) % 4, stop, 4):
            yield i, j


@lru_cache(None)
def eval_row(i, j, r):
    return tuple(comb(i, n-k)*comb(j, k) for n in range(r+1) for k in range(n+1))


def rank(rows):
    pivots = {}
    for original in rows:
        row = list(original)
        for c in range(len(row)):
            a = row[c]
            if a == 0:
                continue
            if c not in pivots:
                pivots[c] = row
                break
            old = pivots[c]
            b = old[c]
            tail = [b*u-a*v for u, v in zip(row[c+1:], old[c+1:])]
            factor = gcd(*tail) or 1
            row[c+1:] = [u//factor for u in tail]
    return len(pivots)


def nullity(e, rho, r, with_central=False):
    points = list(forbidden(e, rho))
    if with_central:
        assert e <= rho <= 3*e and (rho-e) % 2 == 0
        j = (rho-e)//2
        points.append((e-j, j))
    return comb(r+2, 2) - rank(eval_row(i, j, r) for i, j in points)


def check_base():
    e, r = 10, 6
    dims = [nullity(e, rho, r) for rho in range(13, 21)]
    assert dims == [0, 1, 1, 1, 2, 3, 3, 3], dims
    h1 = 2*sum(dims)-dims[-1]
    chi = sum((i+1)*(33-7*i) for i in range(r+1))
    assert (h1, chi, h1+chi) == (25, 140, comb(11, 3))
    print("W_7(8) base:", dims, "h1 =", h1, "chi =", chi)


def check_small_band():
    for e in [12, 15, 18, 21]:
        r = 2*e//3-1
        dims = [nullity(e, 2*e+u, r) for u in range(6)]
        assert not any(dims[3:]), (e, dims)
        print("h = 1, e =", e, "nullities for u = 0,...,5:", dims)


def check_example():
    e, r = 10, 8
    dims = [nullity(e, rho, r) for rho in range(4, 37)]
    assert dims[0] == dims[-1] == 0 and all(dims[1:-1])
    for j in range(e+1):
        rho = e+2*j
        assert nullity(e, rho, r-1) - nullity(e, rho, r-1, True) == 1
    assert sum(dims)-sum(nullity(e, rho, r-1) for rho in range(4,37)) == 9*23
    print("(6,6): weights 5 through 35, all 11 central entries, top dimension 207.")


if __name__ == "__main__":
    check_base()
    check_small_band()
    check_example()
