"""The predecessor equation bundle using compatible pairs of old moments.

Input: m independent rows in ordinary centered transverse moments, as
dictionaries (i,j) -> value in QQ(r), with absent entries zero. Use r
from this module. The ideal of the pure predecessor is recovered implicitly
by saturation. No additional inverse-system row is supplied or chosen.
splitting(rows) returns all degrees sorted, minima(rows) the first two.
Run directly with SymPy 1.14 for exact checks on small examples.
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
            for (power,), value in _laurent(physical[row, col]):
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



def _laurent(p):
    for term in s.Add.make_args(s.expand(p)):
        k = int(term.as_powers_dict().get(r, 0))
        c = s.cancel(term / r**k)
        if c.has(r):
            raise ValueError("overlap requires Laurent entries")
        yield (k,), c


def _old_space(A, m, z):
    h, U, _ = _smith(_clear(A, z), z)
    if h != m:
        raise ValueError("wrong rank for the old moment space")
    return U.inv(method="DM")[:, :m], U[:m, :], U[m:, :]


def _operators(W, left, check, X, Y):
    def restrict(M):
        image = M * W
        if any(s.expand(u) != 0 for u in check*image):
            raise ValueError("moment space is not closed under shifts")
        return (left*image).applyfunc(s.expand)
    return restrict(X), restrict(Y)


def _classes(A, B, z):
    # B alpha = A beta. Divide by (A eta,B eta) in the cycle module.
    k, _, V = _smith(B.row_join(-A), z)
    cycles = V[:, k:]
    boundaries = (V.inv(method="DM")[k:, :] * A.col_join(B)).applyfunc(s.expand)
    if boundaries.is_zero_matrix:
        return cycles
    b, U, _ = _smith(boundaries, z)
    # Cokernel has no torsion because augmentation splits on this chart.
    return (cycles * U.inv(method="DM")[:, b:]).applyfunc(s.expand)


def _pair_change(pairs, W, C, X, Y):
    # (G lambda,F lambda) -> (U Tlambda,V Tlambda) via x',y'.
    m = W.cols
    alpha, beta = W*C[:m, :], W*C[m:, :]
    A, B = X/r**3, Y/r**4
    I = s.eye(X.rows)
    # Dual multiplication by (1+x)^n and (1+y)^n is polynomial
    # in the old nilpotent shifts, also for negative integers n.
    h = max(i+j for i,j in pairs)
    def power(M, n):
        return sum((s.binomial(n,j)*M**j for j in range(h+1)), s.zeros(I.rows))
    def row(k):
        cu = sum((power(A,j) for j in range(k)), s.zeros(I.rows))
        cv = sum((power(B,j) for j in range(k-1)), s.zeros(I.rows))
        # (v^(k-1)/u^k - 1) lambda, using only the two supplied components
        return (power(A,-k)*(-cu*alpha/r**3 + cv*beta/r**4)).applyfunc(s.expand)
    both = _transport(pairs, row(3).row_join(row(4)))
    return (t**3*both[:, :C.cols]).col_join(t**4*both[:, C.cols:]).applyfunc(s.expand)


def splitting(rows):
    m = len(rows)
    if not m or any(i < 0 or j < 0 or i+j >= m for row in rows
                    for (i,j),v in row.items() if v != 0):
        raise ValueError("use a nonempty input with total degrees below m")
    h = max((i+j for row in rows for (i,j),val in row.items() if val != 0),default=0)
    pairs = [(a,d-a) for d in range(h+1) for a in range(d+1)]
    X,Y = [_shift(pairs,i) for i in (0,1)]
    data = s.Matrix([[row.get((i,j),0)*r**(3*i+4*j)
                      for row in rows] for i,j in pairs])
    W, left, check = _old_space(data,m,r)
    A,B = _operators(W,left,check,X,Y)
    C = _classes(A,B,r)
    S = _transport(pairs,W)
    while S.rank() < m:
        more = S.row_join(X*S).row_join(Y*S)
        if more.rank() <= S.rank():
            raise ValueError("transport lost rank")
        S = s.Matrix.hstack(*more.columnspace())
    if S.rank() != m:
        raise ValueError("unexpected rank at infinity")
    T = _pair_change(pairs,W,C,X,Y)
    n = len(pairs)
    if any(s.expand(u) != 0 for u in Y*T[:n,:]-X*T[n:,:]):
        raise ValueError("transported pair fails compatibility")
    # The saturated opposite cycle quotient embeds as a saturated
    # submodule of the ambient pairs modulo the old boundaries.
    # Eliminate their generic span with unit pivots over QQ[t]_(t).
    S = _clear(S,t)
    return _heights(_quotient_at_zero((X*S).col_join(Y*S),T))


def _quotient_at_zero(boundaries, cols):
    M = boundaries.row_join(cols)
    for j in range(boundaries.cols):
        den = s.gcd_list(list(M[:,j]))
        if den == 0:
            continue
        v = (M[:,j]/den).applyfunc(s.cancel)
        i = next(i for i,x in enumerate(v) if x.subs(t,0)!=0)
        M = (v[i]*M - v*M[i,:]).applyfunc(s.expand)
        M.row_del(i)
    return M[:,boundaries.cols:]


def minima(rows):
    return splitting(rows)[:2]


def moving_quadratic(d,D):
    # e=F-3rG/2, f=G in the balanced conormal frame
    # values on e^2,ef,f^2 are 1,r^d,r^D
    a = r**D
    b = r**d + 3*r*a/2
    c = 1 + 3*r*r**d + 9*r**2*a/4
    return [{(0,0):1},{(1,0):1},{(0,1):1},
            {(2,0):a/r**6,(1,1):b/r**7,(0,2):c/r**8}]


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


    for d,D in [(3,10),(4,10)]:
        answer = minima(moving_quadratic(d,D))
        print("Balanced quadratic",d,D,answer)
        assert answer == [-14-D+d,-14-d]
