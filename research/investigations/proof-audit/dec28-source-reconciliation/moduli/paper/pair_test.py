"""Check the full cycle of a supplied homogeneous pair over QQ, even if singular.

Requires SymPy. Run 'python pair_test.py' for controls, or import verify_pair
and z, x, y, w. Each (u, v, n) stands for n copies of [1:r:u*r**3:v*r**4].
For example, with H=z**2*y-x**3 and K=2*z*w**3-3*x*y*w**2+y**4, call

    verify_pair(H**2, K**2, [(1, 1, 8), (1, -sp.Rational(1,2), 4)])

The line z=w=0 is disjoint from every mark, so the binary restrictions of
a realizing pair must be coprime. This also guarantees properness. At each
mark take the quotient of QQ(r)[U,V]/(U,V)**n by both transverse equations.
The rank of their combined multiplication matrix gives its exact dimension.
Dimension >= n is equivalent to generic local length >= n, since powers of
the maximal ideal strictly decrease to zero in the local Artinian algebra.
If deg(F)*deg(G)=4*sum(n_i), Bezout forces all inequalities to be equalities.
This checks one specified pair, without solving for its coefficients.
"""
from fractions import Fraction

import sympy as sp
from sympy.polys.matrices import DomainMatrix

z, x, y, w, r, U, V = sp.symbols("z x y w r U V")
R = sp.QQ.poly_ring(r)


def _rational(q):
    if isinstance(q, bool) or not isinstance(q, (int, Fraction, sp.Rational)):
        raise ValueError("Use exact rational inputs.")
    return sp.Rational(q)


def _poly(F):
    if isinstance(F, sp.Poly):
        F = F.as_expr()
    if not isinstance(F, sp.Expr) or F.has(sp.Float):
        raise ValueError("Use SymPy forms with rational coefficients.")
    f = sp.Poly(F, z,x,y,w, domain=sp.QQ)
    if not f.is_homogeneous or f.total_degree() < 1:
        raise ValueError("Both forms must be nonconstant and homogeneous.")
    return f


def _local_dimension(forms, u, v, n):
    # Fraction-free elimination over QQ[r] computes rank over QQ(r).
    mon = {(i, d-i): d*(d+1)//2+i for d in range(n) for i in range(d+1)}
    rows = {}
    for form in forms:
        f = form.as_expr().subs({z: 1, x: r, y: u*r**3+U, w: v*r**4+V})
        terms = sp.Poly(f, U,V, domain=R).rep.to_dict()
        for i, j in mon:
            row = {mon[i+p,j+q]: c for (p,q), c in terms.items() if i+j+p+q < n}
            if row:
                rows[len(rows)] = row
    if not rows:
        return len(mon)
    A = DomainMatrix(rows, (len(rows),len(mon)), R)
    _, _, pivots = A.rref_den(method="FF")
    return len(mon)-len(pivots)


def verify_pair(F, G, cycle, *, verbose=False):
    """Return True iff this proper pair has the specified full cycle."""
    forms = [_poly(F), _poly(G)]
    marks = [tuple(map(_rational, p)) for p in cycle]
    if any(not u*v or n.q != 1 or n <= 0 for u,v,n in marks):
        raise ValueError("Use nonzero coordinates and positive integer multiplicities.")
    if len({(u,v) for u,v,n in marks}) != len(marks):
        raise ValueError("Combine repeated marks before calling verify_pair.")
    if forms[0].total_degree()*forms[1].total_degree() != 4*sum(n for u,v,n in marks):
        if verbose:
            print("Degree mismatch.")
        return False
    f,g = [sp.Poly(p.as_expr().subs({z: 0, w: 0}), x,y, domain=sp.QQ) for p in forms]
    if f.is_zero or g.is_zero or f.gcd(g).total_degree() > 0:
        if verbose:
            print("Pair meets the projection center.")
        return False
    result = True
    for u,v,n in marks:
        length = _local_dimension(forms, u,v,int(n))
        if verbose:
            print(f"mark ({u}, {v}): truncated dimension {length}, required >= {n}")
        result &= length >= int(n)
    return result


def _self_test():
    H, J = z**2*y-x**3, y**3-x*w**2
    K = 2*z*w**3-3*x*y*w**2+y**4
    F = z*H-w*J+x**2*y**2-z**2*w**2
    G = (x**2+y*w)*H+(y**2+z*x)*J
    s = -sp.Rational(1,2)
    tests = [
        ("quartic and quintic", F, G, [(1,1,3), (1,-1,2)], True),
        ("both generators singular", H**2, K**2, [(1,1,8), (1,s,4)], True),
        ("wrong multiplicities", H**2, K**2, [(1,1,7), (1,s,5)], False),
        ("singular sextics", H**2, J**2, [(1,1,9)], False),
        ("common factor", H**2, H*J, [(1,1,9)], False),
    ]
    for name, P, Q, marks, expected in tests:
        print(name)
        ok = verify_pair(P,Q,marks,verbose=True)
        if ok != expected:
            raise ArithmeticError(f"Unexpected result for {name}")
        print("accepted" if ok else "rejected")


if __name__ == "__main__":
    _self_test()
