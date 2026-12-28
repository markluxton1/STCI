"""Exact mate test on a fixed carrier F over QQ. Requires SymPy.

Use x, y, z, w from this module. A mark (u, v, n) means the cycle term
n*[1:r:u*r**3:v*r**4]. Example:

    G = mate(z**2*y-x**3, 4, [(1, 1, 2), (1, -sp.Rational(1, 2), 1)])

Return one mate of the requested degree b or None. A negative result is for
this F and this cycle only. Invalid data, including a generically singular
carrier along any mark, raises ValueError. The lower-level contact_basis
returns a QQ-basis for all degree-b forms satisfying the contact conditions,
including multiples of F. Run 'python carrier_test.py' for exact controls.

At each generic point use x=r, y=u*r**3+U, w=v*r**4+V, z=1. Write g,h for
U,V in an order with d=F_g(0,0) nonzero in QQ[r]. Substitute g=d*Z, h=d**2*T
and divide F by d**2. The coefficient of Z is 1 and all remaining terms
have polynomial coefficients. Solve successively modulo T**n. This change
is invertible over QQ(r), so vanishing on this truncated series imposes
generic local intersection length >= n (or a common component). Avoiding
the projection line z=w=0 ensures a proper intersection. Bezout and purity
then give the specified full cycle and no residual curve. Every CI with this
cycle misses the line, so the test is also necessary.
"""
from fractions import Fraction
from math import comb

import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy.polys.rings import ring

z, x, y, w = sp.symbols("z x y w")
R, r = ring("r", sp.QQ)


def _rational(q):
    if isinstance(q, bool) or not isinstance(q, (int, Fraction, sp.Rational)):
        raise ValueError("Use exact rational inputs.")
    return sp.Rational(q)


def _positive(q):
    q = _rational(q)
    if q.q != 1 or q <= 0:
        raise ValueError("Expected a positive integer.")
    return int(q)


def _poly(F):
    if isinstance(F, sp.Poly):
        F = F.as_expr()
    if not isinstance(F, sp.Expr) or F.has(sp.Float):
        raise ValueError("Use a SymPy form with rational coefficients.")
    f = sp.Poly(F, z, x, y, w, domain=sp.QQ)
    if not f.is_homogeneous or f.total_degree() < 1:
        raise ValueError("F must be a nonconstant homogeneous form.")
    return f


def _mul(A, B):
    """Multiply equally truncated series over QQ[r]."""
    n = len(A)
    C = [R.zero]*n
    for i, a in enumerate(A):
        if a:
            for j, b in enumerate(B[:n-i]):
                if b:
                    C[i+j] = C[i+j] + a*b
    return C


def _powers(A, degree):
    out = [[R.one]+[R.zero]*(len(A)-1)]
    for _ in range(degree):
        out.append(_mul(out[-1], A))
    return out


def _jet(f, u, v, n):
    y0, w0 = R(u)*r**3, R(v)*r**4
    coeff = {}
    for (_, i, j, k), c in f.terms():
        for p in range(min(j, max(n-1, 1))+1):
            for q in range(min(k, max(n-1, 1)-p)+1):
                term = R(c)*r**i*comb(j,p)*comb(k,q)*y0**(j-p)*w0**(k-q)
                coeff[p,q] = coeff.get((p,q), R.zero) + term
    if coeff.get((0,0)):
        raise ValueError(f"F does not contain mark {(u, v)}.")
    coeff = {ij: c for ij, c in coeff.items() if c}
    swap = (1,0) not in coeff
    if swap:
        coeff = {(j,i): c for (i,j), c in coeff.items()}
    d = coeff.pop((1,0), R.zero)
    if not d:
        raise ValueError(f"F is generically singular along mark {(u, v)}.")
    terms = [(i, j, c*d**(i+2*j-2)) for (i,j), c in coeff.items() if i+j < n]
    max_power = max((i for i, j, c in terms), default=0)
    Z = [R.zero]*n
    for k in range(1, n):
        P = _powers(Z[:k+1], max_power)
        Z[k] = -sum((c*P[i][k-j] for i, j, c in terms if i+j <= k), R.zero)
    g = [d*c for c in Z]
    h = [R.zero]*n
    if n > 1:
        h[1] = d**2
    U, V = (h, g) if swap else (g, h)
    U[0], V[0] = y0, w0
    return U, V


def contact_basis(F, b, cycle):
    """Basis for the linear space of possible mates before checking properness."""
    f, b = _poly(F), _positive(b)
    marks = [(_rational(u), _rational(v), _positive(n)) for u,v,n in cycle]
    if len({(u,v) for u,v,n in marks}) != len(marks) or any(not u*v for u,v,n in marks):
        raise ValueError("The marks must be distinct, with both coordinates nonzero.")
    if f.total_degree()*b != 4*sum(n for u,v,n in marks):
        raise ValueError("Require deg(F)*b = 4*sum(n_i).")
    exps = [(i,j,k) for j in range(b+1) for k in range(b-j+1) for i in range(b-j-k+1)]
    rows = {}
    for tag, (u,v,n) in enumerate(marks):
        Y, W = _jet(f,u,v,n)
        Yp, Wp = _powers(Y,b), _powers(W,b)
        products = {(j,k): _mul(Yp[j],Wp[k]) for j in range(b+1) for k in range(b-j+1)}
        for col, (i,j,k) in enumerate(exps):
            for order, coefficient in enumerate(products[j,k]):
                for (power,), value in coefficient.items():
                    rows.setdefault((tag,order,power+i), {})[col] = value
    A = DomainMatrix(dict(enumerate(rows.values())), (len(rows), len(exps)), sp.QQ)
    K = A.nullspace().to_Matrix()
    mons = [z**(b-i-j-k)*x**i*y**j*w**k for i,j,k in exps]
    return [sum(c*m for c,m in zip(row,mons) if c) for row in K.tolist()]


def mate(F, b, cycle, *, verbose=False):
    """Return G with the specified cycle for (F,G), or None for this carrier."""
    basis = contact_basis(F, b, cycle)
    if verbose:
        print(f"contact kernel dimension {len(basis)}")

    def central(P):
        return sp.Poly(P.subs({z: 0, w: 0}), x, y, domain=sp.QQ)

    f = central(_poly(F).as_expr())
    if f.is_zero:
        return None
    restricted = [(P, central(P)) for P in basis if not central(P).is_zero]
    common = f
    for _, p in restricted:
        common = common.gcd(p)
    if common.total_degree() > 0:
        return None
    # At each root of f, at most len(restricted)-1 parameter choices fail.
    for t in range(f.total_degree()*(len(restricted)-1)+1):
        g = sum((t**i*p for i, (_, p) in enumerate(restricted)), sp.Poly(0,x,y))
        if f.gcd(g).total_degree() == 0:
            return sum(t**i*P for i, (P, _) in enumerate(restricted))
    raise ArithmeticError("Binary avoidance bound failed.")


def _self_test():
    H, J, Q = z**2*y-x**3, y**3-x*w**2, z*w-x*y
    # STCI-R-0147 at lambda=1 and a cubic with two rational marks.
    controls = [
        (z*H-w*J+x**2*y**2-z**2*w**2, (x**2+y*w)*H+(y**2+z*x)*J,
         [(1,1,3), (1,-1,2)]),
        (H, 2*z*w**3-3*x*y*w**2+y**4, [(1,1,2), (1,-sp.Rational(1,2),1)])]
    for F, known, cycle in controls:
        b = sp.Poly(known, z,x,y,w).total_degree()
        G = mate(F,b,cycle,verbose=True)
        gb = sp.groebner([F, known], z,x,y,w, order="grlex", domain=sp.QQ)
        if G is None or gb.reduce(G)[1] != 0:
            raise ArithmeticError("Failed to recover known ideal.")
        print(f"({b-1},{b}): recovered the original ideal")
    F = x**3*H + y**3*J + (z**2+w**2)**2*Q
    if mate(F,6,[(1,1,9)],verbose=True) is not None:
        raise ArithmeticError("Unexpected mate for the test sextic.")
    print("(6,6): no mate for this carrier")


if __name__ == "__main__":
    _self_test()
