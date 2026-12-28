"""Pure quadruple structures on [s^4:s^3t:st^3:t^4], over the rationals.

Uses Python 3 and SymPy. Run this file for the examples and self-tests.
Use SymPy expressions in the exported variable r. Use Rational or S(1)/n
for fractions. p,h are the dehomogenized P(1,r),R(1,r), with d inferred.
The paper gives the classification over an algebraically closed field of
characteristic zero. This calculator specializes it to rational inputs.

    import stci_m4 as m
    r = m.r
    print(m.classify(1, -r, 0, theta=0))  # 4C on the quadric
    print(m.classify(0, 1, 0))            # one of the genus-17 triples

theta is in the local frame determined by the printed Bezout pair and A.
The free part of the restricted conormal is given in descending order.
The allowed degrees are {isolated_degree} (if present) union all integers
at least tail_from. The constant term of the Hilbert polynomial is called chi.
"""
import sympy as sp

r, rho, z, x, y, w = sp.symbols("r rho z x y w")
_Q = sp.QQ
_one = sp.Integer(1)
_zero = sp.Integer(0)


def _rat(expr):
    expr = sp.cancel(sp.sympify(expr))
    if expr.has(sp.Float) or expr.free_symbols - {r}:
        raise ValueError("Use an exact rational function in r")
    for term in expr.as_numer_denom():
        sp.Poly(term, r, domain=_Q)
    return expr


def _pol(expr, t=r):
    return sp.Poly(expr, t, domain=_Q)


def _pair(p, h, t):
    a, b = _pol(p,t), _pol(h,t)
    if a.is_zero and b.is_zero:
        raise ValueError("The pair must be nonzero")
    if a.degree() == 0:
        return 1/a.as_expr(), _zero
    if b.degree() == 0:
        return _zero, 1/b.as_expr()
    i, j, g = sp.gcdex(a,b)
    if g.degree() != 0:
        raise ValueError("P and R have a common zero")
    return i.as_expr()/g.as_expr(), j.as_expr()/g.as_expr()


def _check_homogeneous(form):
    if not sp.Poly(form, z,x,y,w,domain=_Q).is_homogeneous:
        raise ValueError("Test a homogeneous form")


def _pole_at_infinity(f):
    if f == 0:
        return 0
    num, den = sp.cancel(f).as_numer_denom()
    return int(max(0, _pol(num).degree()-_pol(den).degree()))


def _pole_degree(f, transformed):
    return int(_pol(sp.cancel(f).as_numer_denom()[1]).degree()) + _pole_at_infinity(transformed)


def _triple(p, h, kappa):
    p,h,kappa = map(_rat, (p,h,kappa))
    i,j = _pair(p,h,r)
    d = int(max(_pol(p).degree(),_pol(h).degree()))
    phi = -(r*p+h)*(3*(r*r*p*p+h*h)+2*r*r*(p*h.diff(r)-h*p.diff(r)))/(2*r**5)
    kappainf = sp.cancel(r**(7-3*d)*(kappa+phi))  # expressed using r=1/rho
    ell = _pole_degree(kappa,kappainf)
    B,A = kappa.as_numer_denom()
    lc = _pol(A).LC()
    A,B = sp.expand(A/lc),sp.expand(B/lc)
    Ainf = sp.expand((A*r**(-ell)).subs(r,1/rho))
    Binf = sp.cancel((A*r**(-ell)*kappainf).subs(r,1/rho))
    _pol(Ainf,rho)
    _pol(Binf,rho)
    return p,h,i,j,d,ell,A,B,Ainf,Binf


def _psi(p,h,i,j,d,ell,A,B,Ainf,Binf):
    """Evaluate the cubic coefficient via Taylor expansion on the second chart."""
    pp,hh = [sp.expand(rho**d*q.subs(r,1/rho)) for q in (p,h)]
    ii,jj = _pair(pp,hh,rho)

    # At U=u*epsilon, V=v*epsilon, compute the coefficients of orders 2
    # and 3 in H_infty. Retain the variation of rho=y/w in all polynomials.
    def jets(u,v):
        a = -(r*u+v)/r**5
        b = (r*u+v)*(3*r*u+v)/r**9
        U1 = u/r**7
        V1 = v/r**7
        U2 = (-9*r*r*u*u-2*r*u*v+3*v*v)/(2*r**12)
        V2 = -(3*r*r*u*u+12*r*u*v+5*v*v)/(2*r**11)
        U3 = (r*u-v)*(16*r*r*u*u+19*r*u*v+5*v*v)/r**16
        V3 = (19*r**3*u**3+63*r*r*u*u*v+45*r*u*v*v+9*v**3)/(2*r**15)

        def coeff(q):
            q = sp.sympify(q)
            q0,q1,q2 = (q.diff(rho,k).subs(rho,1/r) for k in range(3))
            return q0,a*q1,b*q1+a**2*q2/2

        D0,D1,D2 = coeff(Ainf*pp)
        E0,E1,E2 = coeff(Ainf*hh)
        B0,B1,_ = coeff(Binf)
        i0,i1,_ = coeff(ii)
        j0,j1,_ = coeff(jj)
        G1 = i0*U1+j0*V1
        G2 = i0*U2+j0*V2+i1*U1+j1*V1
        H2 = D0*V2-E0*U2+D1*V1-E1*U1-B0*G1**2
        H3 = (D0*V3-E0*U3+D1*V2-E1*U2+D2*V1-E2*U1
              -2*B0*G1*G2-B1*G1**2)
        return H2,H3

    c2,c3 = jets(p,h)
    assert sp.cancel(c2+r**(-7-d-ell)*B) == 0
    fg = jets(p-j,h+i)[0]-c2-jets(-j,i)[0]
    return sp.expand(r**(7+d+ell)*(B*fg+A*c3))


def classify(p, h, kappa, theta=None):
    """Return the splitting, degree options, and optionally the polynomial."""
    data = _triple(p,h,kappa)
    p,h,i,j,d,ell,A,B,Ainf,Binf = data
    lower,upper = 3*d-21+ell, -7-d-ell   # subline and quotient, not sorted
    gap = 7-2*d-ell
    psi = _psi(*data) if gap > 0 or theta is not None else None
    if gap > 0:
        matrix = sp.Matrix(gap,gap,lambda u,v:psi.coeff(r,-1-u-v))
        rank = matrix.rank()
        big,small = upper-rank,lower+rank
    else:
        matrix,rank = sp.zeros(0,0),0
        big,small = lower,upper
    isolated = small if gap>0 and small<big else None
    result = dict(d=d,ell=ell,bezout=(i,j),A=A,B=B,
                  A_infinity=Ainf,B_infinity=Binf,psi=psi,
                  matrix=matrix,rank=rank,splitting=(big,small),
                  torsion_length=ell,isolated_degree=isolated,
                  tail_from=big,chi_minus_degree=3*d+ell-17)
    if theta is not None:
        theta = _rat(theta)
        thetainf = sp.cancel(r**(2*gap)*(theta+psi))
        extra = _pole_degree(theta,thetainf)
        degree = lower+extra
        assert degree>=big or degree==isolated
        result.update(f=degree,extra_zeros=extra,chi=3*d+ell+degree-17)
    return result


def contains_curvilinear(form, p, h, kappa, theta):
    """Test one homogeneous form on a (1,1,1,1) structure."""
    _check_homogeneous(form)
    p,h,i,j,_,_,A,B,_,_ = _triple(p,h,kappa)
    eps = sp.Dummy("eps")
    F = B/A*eps**2+_rat(theta)/A**2*eps**3
    U,V = p*eps-j*F,h*eps+i*F
    value = sp.sympify(form).subs({z:1,x:r,y:r**3+2*U,w:r**4+3*r*U+V})
    for _ in range(4):
        if sp.cancel(value.subs(eps,0)) != 0:
            return False
        value = value.diff(eps)
    return True


def thick_chi(a,b,c):
    """Input three dehomogenized forms giving the (1,2,1) quotient."""
    P = [_pol(_rat(q)) for q in (a,b,c)]
    if P[0].gcd(P[1]).gcd(P[2]).degree() != 0:
        raise ValueError("The triple must have no common zero")
    return int(max(v.degree() for v in P))-24


def contains_thick(form, a,b,c):
    """Test one homogeneous form on a (1,2,1) structure."""
    _check_homogeneous(form)
    thick_chi(a,b,c)
    U,V = sp.symbols("U V")
    q = sp.sympify(form).subs({z:1,x:r,y:r**3+2*U,w:r**4+3*r*U+V})
    def at0(f):
        return f.subs({U:0,V:0})
    return all(sp.cancel(at0(v))==0 for v in (
        q, q.diff(U), q.diff(V),
        a*q.diff(U,2)+2*b*q.diff(U,V)+c*q.diff(V,2)))


if __name__ == "__main__":
    test = [
        (0,1,0,(-10,-18)),
        (1,0,3/(2*r**2),(-10,-18)),
        (1,1,3/(2*r*(r-1)),(-13,-15)),
        (1,1,3*(r**2-r+2)/(2*(r**2-r+1)**2),(-11,-17)),
        (1,0,0,(-12,-16)),
        (1,-r,0,(-8,-18)),
        (1+r,-4-r,3*r/2+3,(-13,-13)),
    ]
    for p,h,kappa,expected in test:
        answer = classify(p,h,kappa)
        print((p,h,kappa), "->", answer["splitting"])
        assert answer["splitting"] == expected
    assert classify(1,-r,0,0)["chi"] == -32
    assert classify(0,1,0,0)["chi"] == -33
    assert classify(1,1,3*(r**2-r+2)/(2*(r**2-r+1)**2),
                    -(r**3-3*r**2+6*r-8)/2)["chi"] == -30
    assert classify(1,0,0,0)["chi"] == -28
    assert classify(1+r**2,1+r**4,1)["splitting"] == (-7,-13)
    assert contains_curvilinear(z*w-x*y,1,-r,0,0)
    assert not contains_curvilinear(z*w-x*y,1,-r,0,1)
    assert thick_chi(1,0,1)==-24
    assert contains_thick((z*w-x*y)**3,1,0,1)
    assert not contains_thick((z*w-x*y)**2,1,0,1)
    print("All checks passed.")

