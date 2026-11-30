#!/usr/bin/env python3
"""Exact examples for ../first_jet_source_compatibility.md (proof owner).

Use only the standard library. Quotient traces are computed independently
of the first-layer formula: monic rewrites x^a=-F_tail, y^b=-G_tail lower
fiber degree followed by lexicographic x-degree. The relatively prime leading monomials give a
Groebner basis. Base order >2 may be discarded because traces of xy are
homogeneous of degree two. Sparse keys have order (z,w,x,y).
"""

from fractions import Fraction as Q
from random import Random


def mon(c=1, z=0, w=0, x=0, y=0):
    return {(z, w, x, y): Q(c)} if c else {}


def add(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, Q(0)) + value
    return {key: value for key, value in out.items() if value}


def mul(left, right):
    out = {}
    for e, c in left.items():
        for f, d in right.items():
            key = tuple(i + j for i, j in zip(e, f))
            out[key] = out.get(key, Q(0)) + c * d
    return {key: value for key, value in out.items() if value}


def scale(poly, value):
    return {key: value * c for key, c in poly.items() if value * c}


def normal(poly, F, G, a, b):
    tails = (add(F, mon(-1, x=a)), add(G, mon(-1, y=b)))
    assert F.get((0, 0, a, 0)) == G.get((0, 0, 0, b)) == 1
    for tail, degree, leading_x in zip(tails, (a, b), (a, 0)):
        assert all(sum(e) == degree and
                   (e[2] + e[3], e[2]) < (degree, leading_x) for e in tail)
    stack, out = list(poly.items()), {}
    while stack:
        e, c = stack.pop()
        if e[0] + e[1] > 2:
            continue
        which = 0 if e[2] >= a else 1 if e[3] >= b else None
        if which is None:
            out[e] = out.get(e, Q(0)) + c
            continue
        offset = list(e)
        offset[2 + which] -= (a, b)[which]
        for f, d in tails[which].items():
            key = tuple(i + j for i, j in zip(offset, f))
            stack.append((key, -c * d))
    return {key: value for key, value in out.items() if value}


def trace(F, G, a, b, x=1, y=1):
    out = {}
    for i in range(a):
        for j in range(b):
            image = normal(mon(x=i + x, y=j + y), F, G, a, b)
            diagonal = {(z, w, 0, 0): c for (z, w, k, l), c in image.items()
                        if (k, l) == (i, j)}
            out = add(out, diagonal)
    return out


def first(poly):
    return {e: c for e, c in poly.items() if e[0] + e[1] == 1}


def beta(F, G, a, b):
    out = {}
    for e, c in first(F).items():
        for f, d in first(G).items():
            if (e[2] + f[2], e[3] + f[3]) == (a - 1, b - 1):
                out = add(out, mon(c * d * (1 + 2 * f[2]),
                                   z=e[0] + f[0], w=e[1] + f[1]))
    return out


def jets(poly, axis):
    base = (1, 0) if axis == 0 else (0, 1)
    return {(0, 0, x, y): c for (z, w, x, y), c in poly.items()
            if (z, w) == base}


def theta(F, G, a, b):
    skew = add(mul(jets(F, 0), jets(G, 1)),
               scale(mul(jets(F, 1), jets(G, 0)), -1))
    return skew.get((0, 0, a - 1, b - 1), Q(0))


def dense(degree, rng, start=1):
    out = {}
    for order in range(start, degree + 1):
        for z in range(order + 1):
            for x in range(degree - order + 1):
                out = add(out, mon(Q(rng.randint(-4, 4), rng.randint(1, 4)),
                                   z=z, w=order-z, x=x, y=degree-order-x))
    return out


def check(F, G, a, b):
    actual, expected = trace(F, G, a, b), beta(F, G, a, b)
    assert actual == expected, (a, b, actual, expected)
    return actual


def main():
    count = 0
    for a, b in ((2, 2), (3, 4), (4, 3), (4, 4), (5, 6), (6, 5)):
        for i in range(a):
            for j in range(b):
                for f_axis, g_axis in ((0, 0), (0, 1), (1, 0), (1, 1)):
                    F = add(mon(x=a), mon(z=1-f_axis, w=f_axis, x=a-1-i, y=i))
                    G = add(mon(y=b), mon(z=1-g_axis, w=g_axis, x=b-1-j, y=j))
                    check(F, G, a, b)
                    count += 1
    rng = Random(20261123)
    for a, b in ((3, 4), (4, 4), (5, 6), (6, 5)):
        F, G = add(mon(x=a), dense(a, rng)), add(mon(y=b), dense(b, rng))
        expected = check(F, G, a, b)
        assert check(add(mon(x=a), first(F)), add(mon(y=b), first(G)), a, b) == expected
        assert check(add(F, dense(a, rng, 2)), add(G, dense(b, rng, 2)), a, b) == expected
    for a, b in ((4, 4), (4, 6), (6, 5)):
        lam, mu, c = Q(2, 3), Q(-5, 7), Q(3, 5)
        F = add(mon(x=a), mon(-lam, z=1, x=a-2, y=1))
        G = add(mon(y=b), mon(-mu, w=1, x=1, y=b-2))
        assert theta(F, G, a, b) == lam * mu
        assert check(F, G, a, b) == mon(3 * lam * mu, z=1, w=1)
        F = add(mon(x=a), mon(z=1, x=a-2, y=1), mon(z=1, x=a-3, y=2))
        G = add(mon(y=b), mon(3*c, w=1, x=1, y=b-2), mon(-c, w=1, x=2, y=b-3))
        assert theta(F, G, a, b) == 2*c
        assert check(F, G, a, b) == mon(4*c, z=1, w=1)
        assert trace(F, G, a, b, x=1, y=0) == trace(F, G, a, b, x=0, y=1) == {}
    quadric = add(mon(z=1, w=1), mon(-1, x=1, y=1))
    F = add(mon(x=4), mon(-1, z=3, w=1),
            scale(mul(mon(z=1), mul(quadric, add(mon(x=1), mon(y=1)))), -1))
    G = add(mon(y=4), mon(-1, z=1, w=3),
            mul(mon(w=1), mul(quadric, add(mon(-3, y=1), mon(x=1)))))
    assert theta(F, G, 4, 4) == 2 and check(F, G, 4, 4) == mon(4, z=1, w=1)
    assert trace(F, G, 4, 4, x=1, y=0) == trace(F, G, 4, 4, x=0, y=1) == {}
    assert first(F) == add(mon(z=1, x=2, y=1), mon(z=1, x=1, y=2))
    assert first(G) == add(mon(3, w=1, x=1, y=2), mon(-1, w=1, x=2, y=1))
    gradients = [tuple(sum(c * e[j] for e, c in poly.items()) for j in range(4))
                 for poly in (F, G)]
    assert all(sum(poly.values()) == 0 for poly in (F, G))
    assert any(gradients[0][i]*gradients[1][j] != gradients[0][j]*gradients[1][i]
               for i in range(4) for j in range(i+1, 4))
    print(f"Verified {count} matched/unmatched monomial cases and 12 dense rational cases.")
    print("Verified both all-degree controls; the compatible control has Tr(x)=Tr(y)=0.")
    print(f"Global quartic control: Theta=2, Tr(xy)=4zw; gradients in (z,w,x,y) order: {gradients}.")


if __name__ == "__main__":
    main()
