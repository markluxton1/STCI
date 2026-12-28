"""Successive minima of a moving moment space on the rational quartic.

Use splitting(rows), where rows is a list of m independent dictionaries
(i,j) -> lambda((u-1)**i*(v-1)**j), valued in QQ(r). Missing entries vanish.
Use r from this module. Input is in ordinary, not binomially rescaled, moments.
Run directly to reproduce the checks. Tested with Python 3 and SymPy 1.14.0.
The mathematical construction works in all lengths. This exact reference
implementation is intended for small computations over the rationals.
"""
from functools import lru_cache
from math import comb

import sympy as s
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

r, t = s.symbols("r t")


def _smith(A, z):
    D, U, V = smith_normal_decomp(
        DomainMatrix.from_Matrix(A).convert_to(s.QQ.poly_ring(z)))
    rank = sum(x != 0 for x in D.to_Matrix().diagonal())
    return int(rank), U.to_Matrix(), V.to_Matrix()


def _clear(A, z):
    # Clear denominators column by column. Only the generic span matters.
    def clear_column(col):
        denom = s.lcm([s.cancel(v).as_numer_denom()[1] for v in col], z)
        return (denom * col).applyfunc(s.cancel)
    return s.Matrix.hstack(*(clear_column(c) for c in A.columnspace()))


def _shift(pairs, axis):
    M = s.zeros(len(pairs))
    idx = {p: i for i, p in enumerate(pairs)}
    for j, p in enumerate(pairs):
        if p[axis]:
            q = list(p)
            q[axis] -= 1
            M[idx[tuple(q)], j] = 1
    return M


def _transport(pairs, physical):
    # Input columns in G=r^3(u-1), F=r^4(v-1). Return columns in the
    # reversed physical variables. Each Laurent mode r^n contributes q^n.
    @lru_cache(None)
    def coefficient(n, a, b, i, j):
        # [x^i y^j] q^n (v^2/u^3-1)^a (v^3/u^4-1)^b, x=u-1, y=v-1.
        if i+j < a+b:
            return 0
        return sum((-1)**(a+b-h-k) * comb(a, h) * comb(b, k)
                   * s.binomial(n-3*h-4*k, i) * s.binomial(-n+2*h+3*k, j)
                   for h in range(a+1) for k in range(b+1))

    result = s.zeros(*physical.shape)
    for col in range(physical.cols):
        for row, (i, j) in enumerate(pairs):
            if physical[row, col] == 0:
                continue
            for (power,), value in s.Poly(physical[row, col], r).terms():
                n = power-3*i-4*j
                for out, (a, b) in enumerate(pairs):
                    result[out, col] += (value * t**(3*a+4*b-n)
                                         * coefficient(n, a, b, i, j))
    return result.applyfunc(s.expand)


def _heights(A):
    # Work in a free ambient quotient at t=0. The new directions form
    # a saturated submodule, so their orders are computed componentwise.
    while True:
        lengths, leads = [], []
        for j in range(A.cols):
            col = A[:, j]
            parts = [s.expand(v).as_coefficients_dict() for v in col]
            exps = [int(mon.as_powers_dict()[t])
                    for d in parts for mon, c in d.items() if c]
            if not exps:
                raise ValueError("lost an independent column")
            n = min(exps)
            lengths.append(-n)
            leads.append(s.Matrix([d.get(t**n, 0) for d in parts]))
        relations = s.Matrix.hstack(*leads).nullspace()
        if not relations:
            return sorted(lengths)
        v = relations[0]
        active = [i for i, x in enumerate(v) if x]
        j = max(active, key=lambda i: lengths[i])
        A[:, j] = sum((v[i]/v[j] * t**(lengths[i]-lengths[j]) * A[:, i]
                       for i in active), s.zeros(A.rows, 1)).applyfunc(s.expand)


def splitting(rows):
    """Return the sorted degrees of (I_X / I_C I_X)_tf on P^1."""
    m = len(rows)
    if not m or any(i < 0 or j < 0 or i+j >= m for row in rows
                    for (i, j), val in row.items() if val != 0):
        raise ValueError("use m>0 and moments of total degree < m")
    # One order above the last nonzero moment always suffices.
    order = 1 + max((i+j for row in rows for (i, j), val in row.items()
                     if val != 0), default=0)
    pairs = [(a, d-a) for d in range(order+1) for a in range(d+1)]
    X, Y = (_shift(pairs, k) for k in (0, 1))
    W = s.Matrix([[row.get((i, j), 0)*r**(3*i+4*j)
                   for row in rows] for i, j in pairs])
    if W.rank() != m:
        raise ValueError("dependent moment rows")
    _, U, _ = _smith(_clear(W, r), r)
    P = U[m:, :]
    B = U.inv(method="DM")
    old, lifts = B[:, :m], B[:, m:]
    if any(any(s.expand(u) != 0 for u in P*S*old) for S in (X, Y)):
        raise ValueError("the input space is not stable under both shifts")
    # Compute polynomial kernel on the finite chart, modulo old moments.
    constraints = (P*X*lifts).col_join(P*Y*lifts).applyfunc(s.expand)
    rank, _, V = _smith(constraints, r)
    new = (lifts * V[:, rank:]).applyfunc(s.expand)
    transported = _transport(pairs, old.row_join(new))
    Winf, newinf = transported[:, :m], transported[:, m:]
    # Close the transforms under transverse shifts, since transport is
    # scalar-linear only on the new quotient. Saturate over QQ[t].
    while True:
        Winf = s.Matrix.hstack(*Winf.columnspace())
        if Winf.cols >= m:
            break
        extended = Winf.row_join(X*Winf).row_join(Y*Winf)
        if extended.rank() == Winf.cols:
            raise ValueError("wrong rank at infinity")
        Winf = extended
    if Winf.cols != m:
        raise ValueError("wrong rank at infinity")
    _, Uinf, _ = _smith(_clear(Winf, t), t)
    return _heights((Uinf[m:, :] * newinf).applyfunc(s.expand))


def pencil(c):
    """Moment rows from the length-four pencil, in ordinary x=u-1,y=v-1."""
    z = s.Symbol("z")
    x = 2*z
    y = (3+r)*z + (r**4+r**3)*z**2 + (2*r**7+4*r**6+c*r**5)*z**3
    return [{(i,j): s.expand(x**i*y**j).coeff(z,k)
             for i in range(k+1) for j in range(k+1-i)} for k in range(4)]


if __name__ == "__main__":
    for h in (1, 2, 3):
        powers = [{(a, j-a): 1} for j in range(h) for a in range(j+1)]
        answer = splitting(powers)
        print("I_C power", h, answer)
        assert answer == [-7*h]*(h+1)
    mixed = [{(0,0): 1}, {(1,0): 1}, {(0,1): 1},
             {(2,0): 1, (1,1): r, (0,2): r**2}]
    answer = splitting(mixed)
    print("Moving length four, rank three", answer)
    assert answer == [-16, -16, -15]
    # Generic changes of basis must have no effect, even with finite poles.
    double = [{(0,0): 1}, {(1,0): 1, (0,1): r+2}]
    alternate = [{(0,0): r/(r-5)},
                 {(0,0): r**7, (1,0): 1/(r-2), (0,1): (r+2)/(r-2)}]
    assert splitting(double) == splitting(alternate) == [-10, -9]
    for c, expected in [(0, [-13, -13]), (s.Rational(1,10), [-14,-12])]:
        answer = splitting(pencil(c))
        print("Pencil", c, answer)
        assert answer == expected

