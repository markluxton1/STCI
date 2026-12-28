"""Exact checks for STCI-Quadric-Products. Run with Python 3 and SymPy.

The final check independently tests the combination of the two leading
coefficients, the determinant and the vanishing subsum for three distinct
off-target labels. It does not verify the geometric implication from the
sextic equations to that subsum.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb, factorial, prod
import sympy as sp

T, X, t, h, u = sp.symbols("T X t h u")


def check_quartics():
    # Generic plane x=t*z and line w=t*T*y. Dehomogenize z=1.
    # Keep the prescribed binary degrees so any roots at infinity are counted.
    y = sp.symbols("y")
    F = t**4-t*T*y
    G = y**4-h*t*y*(t*T*y)**2+(h-1)*(t*T*y)**3

    def rows(poly):
        f = sp.Poly(poly, y)
        c = [f.nth(j) for j in range(4, -1, -1)]
        return [[0]*j+c+[0]*(3-j) for j in range(4)]
    D = sp.Matrix(rows(F)+rows(G)).det(method="domain-ge")
    assert D.subs(T, 0) != 0
    assert sp.cancel(D/D.subs(T, 0) - (1-h*T**3+(h-1)*T**4)) == 0
    H = sp.Poly(T**4-h*T+(h-1), T)
    assert H.eval(1) == 0 and H.eval(0) == h-1
    for value in (0, 2):
        assert sp.Poly(H.as_expr().subs(h, value), T).is_sqf
    print("Quartic pencil: Sylvester determinant and both squarefree cases checked.")


def check_example():
    # A formal spectrum, not a CI example.
    H = sp.Poly((T-1)**5*(T+sp.Rational(1,3))**2 *
                (T**2-sp.Rational(14,3)*T+9), T)
    assert (H.nth(8), H.nth(7), H.nth(0)) == (-9, 36, -1)
    centered = X**9*H.as_expr().subs(T,(1+X)/X)
    assert sp.cancel(centered-1-sp.Rational(256,27)*X**3*(X+1)) == 0
    print("The formal degree-nine example passes all three coefficient tests.")


def check_three_labels():
    # The labels have weights a, b, c and the remaining 9-n copies have label 1.
    # Write the three displacements as t*(1,u,v), t != 0. The first two
    # coefficient conditions are a+b*u+c*v = a+b*u^2+c*v^2 = 0.
    totals = Counter()
    for a,b,c in combinations_with_replacement(range(1,7), 3):
        n = a+b+c
        if n > 8:
            continue
        v = -(a+b*u)/c
        quad = sp.Poly(a+b*u**2+c*v**2, u, domain=sp.QQ)
        assert quad.is_irreducible
        # One calculation over this quadratic field tests both conjugates.
        K = sp.QQ.alg_field_from_poly(quad, "alpha")
        alpha = K.convert(K.ext)
        ds = (K.one, alpha, -(a+b*alpha)/c)
        assert all(ds) and len(set(ds)) == 3
        R = K.poly_ring(t)
        tau = R.gens[0]
        roots = [1+tau*R.ring.ground_new(d) for d in ds]
        delta = prod(x**w for x,w in zip(roots,(a,b,c)))
        allowed = R.exquo(delta-1, tau**3)
        assert allowed.degree() == n-3 and allowed.coeff(1) != 0
        assert allowed.gcd(allowed.diff(tau)).degree() == 0
        for size in (2,3,4):
            for subset in combinations([R.one]+roots, size):
                subsum = sum(subset, R.zero)
                # No root of Delta-1 away from t=0 annihilates this subsum.
                assert allowed.gcd(subsum).degree() == 0
        labelled = 2*allowed.degree()
        stabilizer = prod(factorial(k) for k in Counter((a,b,c)).values())
        assert labelled % stabilizer == 0
        totals[n] += labelled//stabilizer
    for n in range(3,9):
        assert totals[n] == comb(n-1,3)
        print(f"Mass away from 1: {n}. Unordered spectra: {totals[n]}.")
    assert sum(totals.values()) == 70
    print("70 formal spectra. None has a zero subsum of distinct labels.")


if __name__ == "__main__":
    check_quartics()
    check_example()
    check_three_labels()
