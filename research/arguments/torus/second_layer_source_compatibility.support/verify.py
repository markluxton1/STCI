#!/usr/bin/env python3
"""Exact source controls for ../second_layer_source_compatibility.md.

Replay from the repository root:
  python3 research/arguments/torus/second_layer_source_compatibility.support/verify.py

Reuse the independent quotient-trace and generic binary-residue helpers.
The generic centers are x^a+x^(a-1)y,y^b; the final sextic controls use
x^6,y^6. All residues use the generic routine, without a monomial-center
shortcut. These are actual homogeneous containing pairs, not whole translated
cycle realizations. Leading spectral-Jacobian compatibility does not imply
its full ideal membership. Only the standard library is required.
"""

import importlib.util
from pathlib import Path
import sys

sys.dont_write_bytecode = True


def load(name, relative):
    path = Path(__file__).resolve().parents[1] / relative
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


v = load("source_trace", "first_jet_source_compatibility.support/verify.py")
r = load("binary_residue", "residue_cycle_and_scheme.support/compute.py")
Q, mon, add, mul, scale = v.Q, v.mon, v.add, v.mul, v.scale


def binary(poly, degree, base):
    out = [Q(0)] * (degree + 1)
    for (z, w, x, y), coefficient in poly.items():
        if (z, w) == base:
            assert x + y == degree
            out[x] += coefficient
    return out


def theta(F, G, a, b):
    return r.first_jet_residue(
        binary(F, a, (0, 0)), binary(G, b, (0, 0)),
        binary(F, a-1, (1, 0)), binary(F, a-1, (0, 1)),
        binary(G, b-1, (1, 0)), binary(G, b-1, (0, 1)))


def twojet(poly):
    return {e: c for e, c in poly.items() if e[0] + e[1] <= 2}


def translated_restriction(poly):
    """Substitute (z,w,x,y)=(s^4,v*t^4,s^3*t,u*s*t^3)."""
    out = {}
    for (z, w, x, y), c in poly.items():
        key = (4*z + 3*x + y, 4*w + x + 3*y, y, w)
        out[key] = out.get(key, Q(0)) + c
    return {e: c for e, c in out.items() if c}


def main():
    for a, b, c, T in ((2, 2, Q(1), mon(z=1, w=1)),
                        (4, 5, Q(2, 3), mon(z=2)),
                        (6, 6, Q(-3, 5), mon(w=2))):
        F = add(mon(x=a), mon(c, x=a-1, y=1))
        G = add(mon(y=b), mul(T, mon(y=b-2)))
        assert v.trace(F, G, a, b) == scale(T, 2*c)
        assert theta(F, G, a, b) == 0
    print("Second-layer witness: Tr(xy)=2*c*T with fixed zero first jets (three centers).")

    quadric = add(mon(z=1, w=1), mon(-1, x=1, y=1))
    U, V = add(mon(z=2, y=1), mon(-1, x=3)), add(mon(y=3), mon(-1, x=1, w=2))
    for a, b, lam in ((5, 5, Q(1)), (5, 6, Q(7, 3)),
                       (6, 5, Q(-2, 5)), (6, 6, Q(1))):
        k, h = Q(1, a), -Q(a-1, a*b)
        coefficient = (1-k)**2 + h*(3-k)
        T = add(mon(-lam/2, z=1, w=1), mon(coefficient/2, w=2))
        H = add(mon(x=2), mon(x=1, y=1), mon(lam, z=1, y=1), mon(h, w=1, x=1))
        K = add(mon(y=2), mon(w=1, x=1), mon(k, w=1, y=1), T)
        toy_F, toy_G = mul(mon(x=a-2), H), mul(mon(y=b-2), K)
        F = mul(mon(x=a-5), add(scale(mul(U, H), -1),
                scale(mul(mon(z=2), mul(quadric, add(mon(x=1), mon(y=1)))), -1)))
        G = mul(mon(y=b-5), add(mul(V, K), scale(mul(mon(w=2, y=1), quadric), -1)))
        assert twojet(F) == twojet(toy_F) and twojet(G) == twojet(toy_G)
        assert theta(F, G, a, b) == theta(toy_F, toy_G, a, b) == lam
        assert v.trace(F, G, a, b) == v.trace(toy_F, toy_G, a, b) == mon(2*lam, z=1, w=1)
        assert v.trace(F, G, a, b, x=1, y=0) == v.trace(F, G, a, b, x=0, y=1) == {}
        gradients = [tuple(sum(c*e[j] for e, c in poly.items()) for j in range(4))
                     for poly in (F, G)]
        assert all(sum(poly.values()) == 0 for poly in (F, G))
        assert any(gradients[0][i]*gradients[1][j] != gradients[0][j]*gradients[1][i]
                   for i in range(4) for j in range(i+1, 4))
        # Four distinct intrinsic weights force v=1 and then u=1 (h != 0).
        restriction = {(3*a, a, 0, 0): Q(1), (3*a, a, 0, 1): Q(-1),
                       (3*a-1, a+1, 1, 0): lam, (3*a-1, a+1, 2, 0): -lam,
                       (3*a-2, a+2, 1, 0): Q(1), (3*a-2, a+2, 1, 1): Q(-1),
                       (3*a-3, a+3, 0, 1): h, (3*a-3, a+3, 1, 1): -h}
        assert translated_restriction(F) == restriction and h != 0
        print(f"Containing pair ({a},{b}): Theta={lam}, Tr(xy)={2*lam}zw; linear traces zero.")
    # Sextics passing all linear/quadratic tests, including the sole-support value.
    for c in (Q(1), Q(9)):
        F = add(mon(x=6), mon(-1, z=3, w=1, x=2),
                scale(mul(mon(z=1), mul(quadric, add(mon(x=3), mon(x=2, y=1)))), -1),
                scale(mul(mon(z=1, w=1, x=1), U), -c))
        G = add(mon(y=6), mon(-1, z=1, w=3, y=2),
                scale(mul(mon(w=1), mul(quadric, add(mon(-3, y=3), mon(x=1, y=2)))), c),
                scale(mul(mon(z=1, w=1, y=1), V), -c/3))
        assert theta(F, G, 6, 6) == 2*c and v.trace(F, G, 6, 6) == mon(4*c, z=1, w=1)
        for x, y in ((1, 0), (0, 1), (2, 0), (0, 2)):
            assert v.trace(F, G, 6, 6, x=x, y=y) == {}
        gradients = [tuple(sum(d*e[j] for e, d in poly.items()) for j in range(4))
                     for poly in (F, G)]
        assert all(sum(poly.values()) == 0 for poly in (F, G))
        assert gradients == [(-5-2*c, Q(-3), 6+3*c, 2-c),
                             (-1-2*c, -3-4*c/3, 7*c/3, 4+c)]
        assert gradients[0][0]*gradients[1][1] != gradients[0][1]*gradients[1][0]
        assert translated_restriction(F) == {
            (18, 6, 0, 0): Q(1), (18, 6, 0, 1): Q(-1),
            (17, 7, 0, 1): Q(-1), (17, 7, 1, 0): Q(1),
            (16, 8, 0, 1): c, (16, 8, 1, 1): -c,
            (15, 9, 1, 1): Q(-1), (15, 9, 2, 0): Q(1)}
        if c == 9:
            assert add(mon(36, z=1, w=1), scale(v.trace(F, G, 6, 6), -1)) == {}
        print(f"Sextic c={c}: Theta={2*c}; Tr(x)=Tr(y)=Tr(x²)=Tr(y²)=0; Tr(xy)={4*c}zw.")
    print("At c=9, Theta=ab/2=18 and Tr(Q)=0; residual degree 32 remains outside the translated family.")
    print("All global/toy 2-jets and generic binary residues agree; gradients have rank two.")
    print("Each checked global pair has residual support outside the translated family.")
    print("These checks do not establish full spectral-Jacobian membership or a full translated cycle.")


if __name__ == "__main__":
    main()
