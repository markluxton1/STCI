"""Conditional reconstruction of a (6,6) pencil over 9[C] using QQ data.

Run 'python sextic_jets.py' for synthetic checks. Requires SymPy and
carrier_test.py in this directory. Interface:

    sizes = counts(6, 0, 0)
    data = {j: {r: 0 for r in range(1, n+1)} for j,n in sizes.items()}
    result = reconstruct(6, 0, 0, [1,0], [0,sp.Rational(-1,2)], data)

l,A,B denote the integer profile (l,deg D2,deg D3). Lists f,e give images of
the balanced coordinates f=y-r^3 and e=w-r^4-3rf/2 on the first quotient,
coefficients in increasing r-powers, with implicit zeros up to degree 7-l.
Set z=1, x=r. For h='f', input samples[j][r] is the ordinary coefficient
of h^j in e(h). For h='e', give the coefficient of h^j in f(h). Distinct
nonzero rational r within a row are required. Rows need not be nested.
Each sample must admit the chosen parameter h and a smooth carrier in the
actual pencil. The routine uses the power-layer interpolation bounds for
a genuine CI. It makes NO claim that arbitrary sampled data glue to those
layers or realize all the indicated divisors.

A returned pair is certified by the binary test and independent order-nine
generic contact. None rejects this trial, never the existence problem.
No search over the input parameters is performed.
"""
import sympy as sp
from carrier_test import z, x, y, w, contact_basis, _rational

EX = [(i,j,k) for j in range(7) for k in range(7-j) for i in range(7-j-k)]
MON = [z**(6-i-j-k)*x**i*y**j*w**k for i,j,k in EX]
C = sp.Rational(3, 2)


def counts(l, A, B):
    """Sizes using numerical superadditivity, not a realizability test."""
    l, A, B = map(_rational, (l, A, B))
    t = 4*l-17
    if (any(v.q != 1 for v in (l,A,B)) or l not in (5,6,7)
            or not (0 <= A <= B <= t and 2*A <= t and A+2*B <= 2*t)):
        raise ValueError("Invalid numerical profile.")
    degrees = [-2*l+A, -3*l+B, -17, 3*l-34-B, 2*l-34-A]
    return {j: int(25+d) for j,d in enumerate(degrees, 2)}


def _direction(l, f, e):
    n = 7-int(l)
    def pad(a):
        a = list(map(_rational, a))
        if len(a) > n+1:
            raise ValueError("A direction has degree at most 7-l.")
        return a + [sp.S.Zero]*(n+1-len(a))
    f, e = map(pad, (f,e))
    if not (f[-1] or e[-1]) or sp.gcd(sp.Poly.from_list(f[::-1],x),
                                      sp.Poly.from_list(e[::-1],x)).degree() != 0:
        raise ValueError("The two degree-(7-l) binary forms have a base point.")
    return f,e


def _null(M):
    basis = M.nullspace()
    return sp.Matrix.hstack(*basis) if basis else sp.zeros(M.cols, 0)


def _double(f,e):
    """Columns of sextics through the entire double, no sampling."""
    n = len(f)-1
    M = sp.zeros(25+22+n, len(EX))
    for c, (i,j,k) in enumerate(EX):
        d = i+3*j+4*k
        M[d,c] = 1
        for a, (F,E) in enumerate(zip(f,e)):
            if j or k:
                M[25+d-3+a,c] += (j+C*k)*F
            if k:
                M[25+d-4+a,c] += k*E
    return _null(M)


def _row(r, h, g):
    """Order j of the full sextic monomial list; g=(0,g1,...,gj)."""
    j = len(g)-1
    t = [sp.S.Zero, sp.S.One]+[sp.S.Zero]*(j-1)
    f,e = (t,g) if h == "f" else (g,t)
    Y = [r**3]+list(f[1:])
    W = [r**4]+[e[a]+C*r*f[a] for a in range(1,j+1)]
    def powers(U):
        p = [[sp.S.One]+[sp.S.Zero]*j]
        for _ in range(6):
            p.append([sum(p[-1][a-b]*U[b] for b in range(a+1))
                      for a in range(j+1)])
        return p
    Yp,Wp = powers(Y), powers(W)
    return sp.Matrix([[r**i*sum(Yp[a][b]*Wp[c][j-b] for b in range(j+1))
                       for i,a,c in EX]])


def _lower(K,r,h,j,tangent):
    """Recover g(h) mod h^j by implicit solution with a smooth pivot."""
    derivative = (_row(r,h,[0,1])-_row(r,h,[0,0]))*K
    idx = next((i for i,c in enumerate(derivative) if c), None)
    if idx is None:
        return None
    g = [sp.S.Zero,tangent]
    for a in range(2,j):
        image = _row(r,h,g+[sp.S.Zero])*K
        value = -image[idx]/derivative[idx]
        if any(image + value*derivative):
            return None
        g.append(value)
    return g


def _coeff(P):
    p = sp.Poly(P,z,x,y,w,domain=sp.QQ)
    return sp.Matrix([p.coeff_monomial((6-i-j-k,i,j,k)) for i,j,k in EX])


def _form(col):
    return sum(a*b for a,b in zip(col, MON) if a)


def _certify(K):
    if K.cols != 2:
        return None
    pair = tuple(_form(v) for v in K.columnspace())
    f,g = [sp.Poly(P.subs({z:0,w:0}), x,y,domain=sp.QQ) for P in pair]
    if f.is_zero or g.is_zero or f.gcd(g).total_degree() != 0:
        return None
    for F in pair:
        if any(sp.diff(F,v).subs({z:1,y:x**3,w:x**4}).expand() for v in (y,w)):
            space = contact_basis(F, 6, [(1,1,9)])
            if not space:
                return None
            A = sp.Matrix.hstack(*map(_coeff, space))
            return pair if A.row_join(K).rank() == A.rank() else None
    return None


def _flag(l,A,B,f,e,samples,h,verbose):
    sizes = counts(l,A,B)
    f,e = _direction(l,f,e)
    if h not in ("f","e") or set(samples) != set(sizes):
        raise ValueError("Supply h='f' or 'e' and sample groups 2 through 6.")
    rows = {}
    for j,n in sizes.items():
        row = samples[j]
        items = row.items() if hasattr(row,'items') else row
        values = [(_rational(r),_rational(c)) for r,c in items]
        if len(values)!=n or len({r for r,c in values})!=n or any(r==0 for r,c in values):
            raise ValueError(f"Layer {j} needs {n} distinct nonzero rational positions.")
        rows[j] = []
        for r,c in values:
            a,b = [sum(v*r**i for i,v in enumerate(L)) for L in (f,e)]
            if h=='e':
                a,b = b,a
            if not a:
                raise ValueError(f"The selected parameter vanishes to first order at {r}.")
            rows[j].append((r,c,b/a))
    K = _double(f,e)
    if verbose:
        print("dim K2 =",K.cols)
    yield K
    for j in sizes:
        tests = []
        for r,c,tangent in rows[j]:
            g = _lower(K,r,h,j,tangent)
            if g is None:
                return
            tests.append(_row(r,h,g+[c])*K)
        if tests:
            K = K * _null(sp.Matrix.vstack(*tests))
        if verbose:
            print(f"dim K{j+1} =",K.cols)
        yield K
        if K.cols < 2:
            return


def reconstruct(l,A,B,f,e,samples,h='f',verbose=False):
    """Return a certified pair or None; see module docstring."""
    flag = list(_flag(l,A,B,f,e,samples,h,verbose))
    return _certify(flag[-1]) if len(flag)==6 else None


def _self_test():
    for l in (5,6,7):
        t=4*l-17
        for a in range(t//2+1):
            for b in range(a,t+1):
                if a+2*b<=2*t:
                    ns = counts(l,a,b)
                    assert sum(ns.values()) == 40 and min(ns.values())>=0 and max(ns.values())<=16
        assert _double(*_direction(l,[1],[0]*(7-l)+[1])).cols == 34+l

    Q,H = z*w-x*y, z**2*y-x**3
    F = z**4*Q+H**2+z*H*Q
    # F=0 gives e=−rf/2−f²/(1+f). Test exact nonzero lower coefficients.
    for r in (sp.Rational(2,3),sp.Rational(-5)):
        jet = _lower(_coeff(F),r,'f',7,-r/2)
        assert jet == [0,-r/2,-1,1,-1,1,-1]
        U = sp.Symbol('U')
        V = C*r*U + sum(c*U**i for i,c in enumerate(jet))
        test = F.subs({z:1,x:r,y:r**3+U,w:r**4+V}).expand()
        assert all(test.coeff(U,i)==0 for i in range(7))
        # h=e, f=0 is the graph on H=0.
        assert _lower(_coeff(z**3*H),r,'e',7,0)==[0]*7
    print("Balanced first directions and both implicit charts verified.")

    f,e = [1],[0,-sp.Rational(1,2)]
    ns=counts(6,0,0)
    rows={j:{1+(i+5*j)%16:0 for i in range(n)} for j,n in ns.items()}
    flag=list(_flag(6,0,0,f,e,rows,'f',True))
    assert len(flag)==6 and all(K.row_join(_coeff(z**4*Q)).rank()==K.cols for K in flag)
    assert [K.cols for K in flag] == [40,35,35,35,35,35]
    assert _certify(flag[-1]) is None
    # A manufactured continuation of the nonzero jets need not arise from
    # the prescribed global layers. The lower-order compatibility check fires.
    bad = {j: {r: (-1)**(j-1) for r in rows[j]} for j in rows}
    assert reconstruct(6,0,0,f,e,bad) is None
    print("Synthetic Q-jets retained the carrier across all nonnested samples; no CI.")
    try:
        reconstruct(6,0,0,f,e,{**rows,2:[]})
    except ValueError:
        pass
    else:
        raise AssertionError("Did not reject missing samples.")
    print("Invalid sample count rejected.")
    # The binary restrictions are -x^6 and y^6. Generic order-nine
    # contact still fails: the first directions are independent over QQ(r).
    J = y**3-x*w**2
    candidate = _coeff(x**3*H).row_join(_coeff(y**3*J))
    assert _certify(candidate) is None
    print("A base-point-free binary pencil failed the generic contact test.")


if __name__=='__main__':
    _self_test()
