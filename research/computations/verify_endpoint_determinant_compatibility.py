"""Exact symbolic identities and finite cost-table checks for determinant triples.

The polynomial relations use independent formal row entries, so are identities;
the finite enumeration is only a control on the general monomial argument.
"""
from itertools import combinations
import sympy as sp


def check_triple():
    z, x, y, w, u, v = sp.symbols("z x y w u v", nonzero=True)
    lam = v / u
    B = sp.Matrix([[x, 0, y, w, 0], [-z, x, 0, -lam*y, w],
                   [0, -z, -u*x, 0, -lam*y]])
    h = sp.Matrix([w, -lam*y, 0, -x, z])
    k = sp.Matrix([lam*y*y, -u*x*w, z*w-lam*x*y, -z*y, u*x*x])
    assert sp.simplify(B*h) == sp.zeros(3, 1)
    assert sp.simplify(B*k) == sp.zeros(3, 1)
    for i, j in combinations(range(5), 2):
        D = h[i]*k[j] - h[j]*k[i]
        minor = B[:, [n for n in range(5) if n not in (i, j)]].det()
        assert sp.simplify(D-(-1)**(i+j+1)*minor) == 0
    a, b, c, d = sp.symbols("a b c d")
    Y, W = y-u*x**3, w-v*x**4
    F, G = a*Y+b*W, c*Y+d*W
    R = (a*d-b*c)*sp.Matrix([[1, x, x*x]])
    U = sp.Matrix([[0, 0, d, -c-lam*x*d, -x*c-lam*x*x*d]])
    V = sp.Matrix([[0, 0, -b, a+lam*x*b, x*a+lam*x*x*b]])
    assert sp.simplify(R*B.subs(z, 1)-F*U-G*V) == sp.zeros(1, 5)
    assert sp.simplify(U*k.subs(z, 1))[0] == sp.expand(G)
    assert sp.simplify(V*k.subs(z, 1)+sp.Matrix([[F]])) == sp.zeros(1, 1)


def check_costs():
    # Characters in u,v: q=(1,-1), h+=(0,-1), h-=(4,-3).
    for r in range(9):
        direct = {(p, b-r) for p in range(4*r+1) for b in range(r+1)
                  if 3*p+4*b <= 4*r}
        normal = {(i, -i-j) for i in range(r+1) for j in range(r+1)
                  if i+j <= r}
        normal |= {(i+4*j, -i-3*j) for i in range(r+1)
                   for j in range(r+1) if i+3*j <= r}
        assert direct == normal
        for s in range(9):
            # Degree r+s, weight 4r; divide by z^s w^r.
            numerator = {(j, h-r)
                         for i in range(r+s+1) for j in range(r+s+1-i)
                         for h in range(r+s+1-i-j) if i+3*j+4*h == 4*r}
            intersection = {(i, -i-j) for i in range(r+1) for j in range(r+1)
                            if i+j <= r and i+3*j <= s}
            intersection |= {(i+4*j, -i-3*j) for i in range(r+1)
                             for j in range(r+1) if i+3*j <= r and i+j <= s}
            assert numerator == intersection


if __name__ == "__main__":
    check_triple()
    check_costs()
    print("Endpoint determinant identities and finite cost controls passed")
