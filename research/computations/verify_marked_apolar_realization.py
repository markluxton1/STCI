"""Exact marked-curve apolarity checks. Run with Python 3 and SymPy.

The functions endpoint_space, central and local_block accept other rational
(q,h) labels and positive caps. The examples perform the nonlinear rank
checks for the opposite pair. This is not a general elimination package.
"""
from functools import lru_cache
import sympy as sp


def jets(d):
    """Exponents of Q=XY-q and H=X^4-h, in increasing total degree."""
    return [(r, k-r) for k in range(d) for r in range(k+1)]


def endpoint_space(points, caps, a, b):
    """A basis (rho, vector) of the residue space in the note, section 4."""
    assert len(points) == len(caps) == len(set(points))
    assert 1 <= a <= b and all(d > 0 for d in caps)
    points = [(sp.Rational(q), sp.Rational(h)) for q, h in points]
    assert all(q*h for q, h in points)
    e = a+b-2
    index = [(n, r, s) for n, d in enumerate(caps) for r, s in jets(d)]

    @lru_cache(None)
    def mon(i, j):
        # X^i Y^j = X^gamma (XY)^j (X^4)^k, including negative k.
        k = (i-j)//4
        return sp.Matrix([[sp.binomial(j, r)*sp.binomial(k, s)
                           * points[n][0]**(j-r)*points[n][1]**(k-s)
                           for n, r, s in index]])

    bound = 4*sum(caps) - 1
    basis = []
    for rho in range(4*e-bound, bound+1):
        # Only the forbidden monomials in the indicated residue class
        # contribute rows. The two strict inequalities imply i,j < bound.
        rows = [mon(i, j) for i in range(bound+1)
                for j in range((i-rho) % 4, bound+1, 4)
                if i+3*j < rho or 3*i+j < 4*e-rho]
        mat = sp.Matrix.vstack(*rows) if rows else sp.zeros(0, len(index))
        basis.extend((rho, vec) for vec in mat.nullspace())
    return dict(basis=basis, index=index, mon=mon, e=e, a=a, b=b,
                points=points, caps=caps)


def central(space, coeff):
    e = space['e']
    assert len(coeff) == len(space['basis'])
    l = [sum(c*(space['mon'](e-j, j)*v)[0]
             for (rho, v), c in zip(space['basis'], coeff) if rho == e+2*j)
         for j in range(e+1)]
    return l, sp.Matrix(space['a'], space['b'], lambda i,j: l[i+j])


def local_block(space, coeff, n, s):
    """One geometric branch. Use t^{-1}=s*h_n^(1/4) and omit a factor 1/4.
    This reparametrization keeps all coefficients rational for rational marks.
    """
    d = space['caps'][n]
    h = space['points'][n][1]
    ix = {p:j for j,p in enumerate(space['index'])}
    assert len(coeff) == len(space['basis'])

    @lru_cache(None)
    def moment(i, j):
        if i+j >= d:
            return sp.Integer(0)
        value = 0
        for (rho, v), c in zip(space['basis'], coeff):
            k, gamma = divmod(rho, 4)
            # In the local quotient multiply by (1+H/h)^(-gamma/4).
            value += c*s**rho*h**k * sum(
                sp.binomial(-sp.Rational(gamma, 4), r)*h**(-r) *
                v[ix[n,i,j+r]] for r in range(d-i-j))
        return sp.expand(value)

    return sp.Matrix([[moment(i+k, j+l) for k,l in jets(d)]
                      for i,j in jets(d)])


def annihilator(space, coeff, d):
    """Recover degree-d equations by pairing with binary monomials through e."""
    z,x,y,w = sp.symbols("z x y w")
    @lru_cache(None)
    def output(i,j):
        return [(i+3*j-rho, c*(space['mon'](i,j)*v)[0])
                for c,(rho,v) in zip(coeff,space['basis']) if (i-j-rho)%4==0]
    terms=[(i,j,k) for i in range(d+1) for j in range(d+1-i)
           for k in range(d+1-i-j)]
    polys=sp.Matrix([z**(d-i-j-k)*x**i*y**j*w**k for i,j,k in terms])
    rows={}
    e=space['e']
    for u in range(e+1):
        for v in range(e+1-u):
            for col,(i,j,k) in enumerate(terms):
                for power,val in output(i+u,j+v):
                    if val:
                        key=(u,v,power+4*k)
                        rows.setdefault(key, [0]*len(terms))[col] += val
    M=sp.Matrix(list(rows.values()))
    return [polys.dot(f) for f in M.nullspace()]


def recover(space):
    """Reconstruct a pair, then check generic lengths independently."""
    quartics = annihilator(space, [1,2,1], 4)
    quintics = annihilator(space, [1,2,1], 5)
    z,x,y,w = sp.symbols('z x y w')
    assert (len(quartics), len(quintics)) == (1, 5)
    F = quartics[0]
    G, = [p for p in quintics if sp.rem(p, F, x,y,w,z) != 0]
    assert sp.gcd(F.subs({z:0,w:0}), G.subs({z:0,w:0})) == 1
    U,V = x**3-z**2*y, y**3-w**2*x
    assert sp.expand(F-(z*U+w*V+x**2*y**2-z**2*w**2)) == 0
    assert sp.expand(G-((x**2-w*y)*U+(z*x-y**2)*V)) == 0
    # Use independent normal coordinates y-t^3, w-sign*t^4 over QQ(t).
    t,p,q = sp.symbols('t p q')
    for sign, n in [(1,3),(-1,2)]:
        pt = {z:1,x:t,y:t**3+p,w:sign*t**4+q}
        fs = [f.subs(pt).expand() for f in [F,G]]
        assert all(f.subs({p:0,q:0})==0 for f in fs)
        # Compute colength modulo (p,q)^n. A lower bound suffices by Bezout.
        basis = jets(n)
        cols = [sp.Poly(f*p**i*q**j,p,q) for f in fs for i,j in basis]
        mat = sp.Matrix([[col.nth(i,j) for col in cols] for i,j in basis])
        assert len(basis)-mat.rank() == n
    print('Recovered quartic', F)
    print('Recovered quintic', G)


def main():
    points = [(1,1),(-1,-1)]
    A, B, C, s = sp.symbols("A B C s", nonzero=True)
    v32 = endpoint_space(points, [3,2], 4,5)
    v41 = endpoint_space(points, [4,1], 4,5)
    assert [k for k,_ in v32['basis']] == [9,14,19]
    assert [k for k,_ in v41['basis']] == [9,19]
    for space, co, k in [(v32,[A,B,C],-8), (v41,[A,C],16)]:
        l, mat = central(space, co)
        assert l == [0,k*A,0,0,0,0,k*C,0]
        assert sp.expand(mat[:,[0,1,3,4]].det() - k**4*A**2*C**2) == 0
        assert mat.subs(A,0).rank() == mat.subs(C,0).rank() == 2
        print('Caps', space['caps'], 'central coefficients', l)

    H = local_block(v32,[A,B,C],0,s)
    top = H[1:3,1:3]
    assert sp.expand(top.det() - 4*s**28*(4*A*C-B**2)) == 0
    # The entire local block has rank 2 + rank(top) when top != 0.
    # Verify both ranks symbolically on the conic for A,C nonzero.
    chart = [1,2*B,B**2]
    assert [local_block(v32,chart,i,s).rank() for i in range(2)] == [3,2]
    print('Triple quadratic determinant', sp.factor(top.det()))
    recover(v32)

    H = local_block(v41,[A,C],0,s)
    # The degree 1 x degree 2 submatrix is the cubic catalecticant.
    mixed = H[1:3,3:6]
    assert sp.expand(mixed[:,:2].det()-768*A*C*s**28) == 0
    assert H.rank() == 6
    print('Quartic-length candidate, cubic minor', sp.factor(mixed[:,:2].det()))
    assert endpoint_space(points,[3,1],4,4)['basis'] == []
    v22 = endpoint_space(points,[2,2],4,4)
    assert [r for r,_ in v22['basis']] == [10,14]
    assert central(v22,[1,1])[1].det() != 0
    assert [local_block(v22,[1,1],i,s).rank() for i in range(2)] == [2,2]

    # Reverse the labeled assignment without interchanging the point list.
    for caps, weights in [([2,3],[9,14,19]),([1,4],[9,19])]:
        rev = endpoint_space(points,caps,4,5)
        assert [r for r,_ in rev['basis']] == weights
    print('Opposite pair (4,4) admits (2,2) only.')
    print('Opposite pair (4,5) admits (3,2) and (2,3) only.')
    print('All checks passed.')


if __name__ == "__main__":
    main()
