"""Exact checks for the minimal extra-ramification cover.

These are local embedded plane controls, not homogeneous singleton CIs.
"""
import sympy as S

X, Y, t, lam, u, v = S.symbols("X Y t lambda u v")


def coefficients(P, H, n):
    remainder = S.Poly(S.rem(P, H - t, X), X)
    return [S.expand(remainder.nth(i)) for i in range(n)]


def quotient_length(rows, H, n, value=None):
    # Work in k[u,v]/(u,v)^2, with basis 1,u,v.
    # The rows all vanish at the mark; multiplying by the maximal ideal
    # therefore contributes zero. Their linear coefficient rank suffices.
    coeffs = [q for P in rows for q in coefficients(P, H, n)]
    matrix = S.Matrix([[q.coeff(u), q.coeff(v)] for q in coeffs])
    if value is not None:
        matrix = matrix.subs(t, value)
    return 3 - matrix.rank()


for n in range(2, 9):
    H = X**(n - 1) * (X - 1)
    c = S.Rational(n - 1, n)
    tc = H.subs(X, c)
    assert S.factor(S.diff(H, X) - X**(n - 2) * n * (X - c)) == 0
    # The off-diagonal coincidence equation.
    x = sum(lam**i for i in range(n - 1)) / sum(lam**i for i in range(n))
    assert S.cancel(H.subs(X, x) - H.subs(X, lam * x)) == 0
    assert x.subs(lam, 0) == 1 and x.subs(lam, 1) == c

    # Test recurrence and stationarity by quotient length, including the
    # whole nonreduced target fibers, not just values at the critical points.
    descended = (u - H * v, v**2)
    special_only = (u - H * (H - tc) * X * v, v**2)
    assert quotient_length(descended, H, n) == 2
    assert quotient_length(special_only, H, n) == 1
    for value in (0, tc):
        assert quotient_length(descended, H, n, value) == 2
        assert quotient_length(special_only, H, n, value) == 2
    print(f"n={n}: descended length 2; special-only generic length 1, both special lengths 2")
