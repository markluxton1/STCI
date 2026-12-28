"""Exact checks for the multiplicities and singleton appendix in Quartic-quintic-descent.md.

Run with Python 3 and SymPy. No data files, numerical root finding, or
computer algebra system other than SymPy are required. All calculations
are over QQ. The accompanying proof gives the geometric hypotheses.
"""
from itertools import product
import sympy as s

x, y, w, U, V, E = s.symbols("x y w U V E")
a, b, c, d, t = s.symbols("a b c d t")
Delta = a*d-b*c


def cut(f):
    """Taylor polynomial through ordinary degree three in the marker E."""
    return s.Poly(f, E).rem(s.Poly(E**4, E)).as_expr().expand()


def positive(f):
    """Include degree zero in the nonnegative Laurent part."""
    terms = s.expand(f).as_ordered_terms()
    return s.Add(*(g for g in terms if g.as_powers_dict().get(x, 0) >= 0))


# Finite chart y=x^3+V, w=x^4+U+(3/2)xV. Scale U and V by E.
iw = cut(sum((-E*(U+s.Rational(3, 2)*x*V)/x**4)**i/x**4 for i in range(4)))
X = cut((x**3+E*V)*iw)
Up = cut((x*iw-X**3)/2)
Vp = cut(2*iw+X**4-3*x*iw*X)
assert Up.coeff(E, 1) == U/x**7 and Vp.coeff(E, 1) == V/x**7


def check_constant():
    # Frame u=a e, v=b e to first order. m=a v-b u.
    D0, D1, D2, D3 = s.symbols("D0:4")
    D = D0+D1*x+D2*x**2+D3*x**3
    for aa, bb in [(1, 0), (0, 1), (-1, 1)]:
        P = (x**7*(aa*Vp-bb*Up).coeff(E, 2)).subs({U: aa, V: bb}).expand()
        neg = [(D*P).expand().coeff(x, -i) for i in (1, 2, 3)]
        sol = s.linsolve(neg, D0, D1, D2, D3)
        if (aa, bb) == (1, 0):
            assert sol == s.FiniteSet((D0, D1, 0, 0))
            assert P == 3/x**5
        elif (aa, bb) == (0, 1):
            assert sol == s.FiniteSet((0, 0, D2, D3))
            assert P == 3/(8*x**2)
        else:
            assert sol == s.FiniteSet((0, 2*D2, D2, 0))
            assert positive(P*x*(x+2)) == s.Rational(3, 8)
    print("PASS: defect divisors and quadratic transitions for constant directions")

    # v=e, u=-e-m, m=-3 e^2/(8x(x+2)) through degree two.
    # A quartic through the triple has zero coefficients through E^2.
    # The derivative in the m direction must also vanish through x^1 at x=0.
    mon = [x**i*y**j*w**k for i, j, k in product(range(5), repeat=3) if i+j+k <= 4]
    assert len(mon) == 35
    rows = {}
    for col, monomial in enumerate(mon):
        jet = monomial.subs({y: x**3+E, w: x**4+(-1+3*x/2)*E+3*E**2/(8*x*(x+2))})
        jet = s.Poly(jet, E)
        for i in (0, 1, 2):
            poly = s.Poly(s.cancel(8*x*(x+2)*jet.nth(i)), x)
            for (j,), coef in poly.terms():
                rows.setdefault((i, j), [0]*35)[col] = coef
        deriv = -monomial.diff(w).subs({y: x**3, w: x**4})
        for j in (0, 1):
            rows.setdefault((3, j), [0]*35)[col] = deriv.expand().coeff(x, j)
    mat = s.Matrix(list(rows.values()))
    assert mat.rank() == 34
    unique = sum(k*g for k, g in zip(mat.nullspace()[0], mon))
    A = 4*x**2+(x+4)*y
    B = (x+4)**2*w-8*x**3-2*(x+4)*(x-2)*y
    ratio = s.cancel(unique*(x+4)**2/(B**2-A**3))
    assert ratio.is_Rational and ratio != 0
    assert s.expand(A.subs(y, x**3)-(x*(x+2))**2) == 0
    assert s.expand(B.subs({y: x**3, w: x**4})-(x*(x+2))**3) == 0
    print("PASS: 35 quartic coefficients, rank 34, cuspidal equation and marked point")


def check_linear():
    # m=(a+bx)v-(c+dx)u and e=(du-bv)/Delta.
    mp = cut((b+a*X)*Vp-(d+c*X)*Up)
    lp = s.expand(-c*Up+a*Vp)  # Delta times the other generator e'

    def sub(f):
        return s.expand(f.subs({U: a+b*x, V: c+d*x}))

    assert sub(mp.coeff(E, 1)) == 0
    assert s.expand(sub(lp.coeff(E, 1))-Delta*x**-6) == 0
    P = sub(mp.coeff(E, 2)*x**8)
    Q = sub(x**8*(b*mp.coeff(E, 2).diff(U)+d*mp.coeff(E, 2).diff(V)))
    R = sub(x**8*mp.coeff(E, 3))
    T = sub(x**6*lp.coeff(E, 2))
    J = sub(X.coeff(E, 1))
    L1, L2, L3 = [P.coeff(x, -i) for i in (1, 2, 3)]
    assert s.factor(L1-d*(2*a*d+12*b**2+16*b*c+9*c**2)/8) == 0
    # A genuine pole implies L1 != 0, hence d != 0. Set d=1.
    for p in (0, 1):
        h = x-p
        f = s.expand(-h*positive(P)-L1)
        g = s.expand(f+h*P)
        H = s.expand(h**2*(Q*f+Delta*R*h)-2*h*(T*h+f/x)*g
                     +Delta*J*x**2*(h**2*(g.diff(x)+4*g/x)-h*g))
        eq = [L2-p*L1, L3-p*L2]+[H.coeff(x, -i) for i in range(1, 7)]
        eq = [s.expand(g0.subs(d, 1)) for g0 in eq]
        nz = s.expand((Delta*L1).subs(d, 1))
        base = s.groebner(eq, a, b, c, order="grevlex", domain=s.QQ)
        gb = s.groebner(list(base)+[t*base.reduce(nz)[1]-1], a, b, c, t,
                        order="grevlex", domain=s.QQ)

        def reduce_poly(poly):
            return gb.reduce(s.expand(poly))[1]

        if p == 1:
            # The interior case also forces a cubic through the triple.
            params = {a: s.S.Half, b: s.Rational(1,4), c: s.S.Half, d: 1}
            for key in (a, b, c):
                assert reduce_poly((key-params[key])**3) == 0
            mf = -3*x*(x+1)/8
            assert s.expand(f.subs(params)-mf) == 0
            m = mf*E**2/h
            u = (s.S.Half+x/4)*E+2*m/3
            v = (s.S.Half+x)*E+8*m/3
            yy = x**3+v
            ww = x**4+u+3*x*v/2
            K = -(yy-x**3)-(yy**3-x*ww**2)+2*(yy**2-x**2*ww)+(-1-x+yy+ww)*(x*yy-ww)
            assert all(s.cancel(s.expand(K).coeff(E,i)) == 0 for i in (0,1,2))
            print("PASS: an interior simple defect forces a cubic through the triple")
        else:
            assert reduce_poly(a) == reduce_poly(2*b+c) == reduce_poly(c**4*t-4) == 0
            mf = -(4*c**2+6*c*x+3*x**2)/8
            assert s.expand(f.subs({d: 1, b: -c/2, a: 0})-mf) == 0
            m = mf*E**2/x
            u = -c*x*E/2-m/c
            v = (c+x)*E+2*m/c**2
            yy = x**3+v
            ww = x**4+u+3*x*v/2
            test = s.Poly(yy**3-x*ww**2+2*c*ww*(x*yy-ww), E)
            assert all(test.nth(i) == 0 for i in (0, 1, 2))
            print("PASS: an endpoint defect forces a cubic through the triple")


def check_contact():
    # After eliminating the coefficient g of y in M, the line x=z=0 forces
    # the coefficient of yw in B to vanish. The expressions below are on z=1.
    r, g, m, l, j, beta, alpha = s.symbols("r g m l j beta alpha")
    aa = s.symbols("a1:9")
    bb = s.symbols("b1:7")
    L = l*x+b*y+c*w
    M = 1+m*x+g*y
    A = sum(u*v for u,v in zip(aa,(x,y,w,x*x,x*y,x*w,y*y,y*w)))+alpha*w*w
    B = sum(u*v for u,v in zip(bb,(1,x,y,w,x*x,x*y)))+beta*y*y+j*x*w
    k = s.Symbol("k")
    subst = lambda poly, sign: poly.subs({x:r,y:r**3,w:sign*r**4})
    det = L*(B+k*y*w)-M*A+(L/x+x**5*M)*w
    dp, dm = (subst(det,i) for i in (1,-1))
    odd = s.expand((dp-dm)/2)
    assert odd.coeff(r,12)==1*g
    odd = odd.subs({g:0,k:0}).expand()
    even = s.expand(((dp+dm)/2).subs({g:0,k:0}))
    assert s.expand(odd.coeff(r,10)-m-beta*c)==0
    assert odd.coeff(r,9)==1
    assert s.expand(even.coeff(r,9)-b*beta-c*j+m*alpha)==0
    M=M.subs(g,0)
    H,J,D=y-x**3,y**3-x*w**2,x**2*y**2-w**2
    F,G=L*H+M*J,A*H+B*J+w*D
    f0,g0=(subst(expr,1) for expr in (F,G))
    assert f0.expand()==g0.expand()==0
    U,V=(-subst(F.diff(w),1),subst(F.diff(y),1))
    # Taylor coefficient along the tangent vector. Use the product rule
    # first to remove the J terms with a denominator.
    at=lambda p: subst(p,1)
    taylor=lambda p: (at(p.diff(y,2))*U**2+2*at(p.diff(y,w))*U*V+at(p.diff(w,2))*V**2)/2
    direct=s.cancel(taylor(G)-((at(B)+r**3)/at(M))*taylor(F))
    W=(at(A.diff(y))*U+at(A.diff(w))*V)*U-2*r**5*at(L)*(at(B.diff(y))*U+at(B.diff(w))*V)-2*r**5*(at(B)+r**3)*(b*U+c*V)-2*r**6*U**2+2*r**5*U*V-2*r**4*V**2
    assert s.expand(W-direct) == 0
    assert s.expand(W.expand().coeff(r,17)-12*m*(alpha*m-beta*b-c*j)+14*beta*c+28*m)==0
    assert s.expand(W.subs({m:0,c:0}).expand().coeff(r,16)+12*b*beta+14)==0
    print("PASS: first and second contact coefficients excluding weights (4,1)")


if __name__ == "__main__":
    check_constant()
    check_linear()
    check_contact()
