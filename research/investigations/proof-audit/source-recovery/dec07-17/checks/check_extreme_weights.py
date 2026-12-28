"""Exact checks for Extreme-weights-45.md. Run with Python 3 and SymPy."""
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
    print("PASS: a constant normal direction would require an endpoint defect")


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
    p=1
    h = x-p
    f = s.expand(-h*positive(P)-L1)
    g = s.expand(f+h*P)
    H = s.expand(h**2*(Q*f+Delta*R*h)-2*h*(T*h+f/x)*g
                 +Delta*J*x**2*(h**2*(g.diff(x)+4*g/x)-h*g))
    eq = [L2-p*L1, L3-p*L2]+[H.coeff(x, -i) for i in (1, 6)]
    eq = [s.expand(g0.subs(d, 1)) for g0 in eq]
    nz = s.expand((Delta*L1).subs(d, 1))
    base = s.groebner(eq, a, b, c, order="grevlex", domain=s.QQ)
    gb = s.groebner(list(base)+[t*base.reduce(nz)[1]-1], a, b, c, t,
                    order="grevlex", domain=s.QQ)

    def reduce_poly(poly):
        return gb.reduce(s.expand(poly))[1]


    params = {a: s.S.Half, b: s.Rational(1,4), c: s.S.Half, d: 1}
    for key in (a, b, c):
        assert reduce_poly((key-params[key])**3) == 0
    W = (a+b*x+x*(c+d*x)/2).subs(params)
    assert s.expand(2*(x-1)*W - (x**3-1)) == 0
    print("PASS: the two outer cubic overlap conditions and the quadratic ones force a trisecant")


def check_example():
    z=s.Symbol("z")
    Q=x*y-z*w
    H=z**2*y-x**3
    J=y**3-x*w**2
    F=z*H-w*J+Q*(x*y+z*w)
    G=(x**2+y*w)*H+(y**2+z*x)*J
    F1=F-Q**2
    pts={z:0,x:1,y:1,w:-1}
    assert [g.subs(pts) for g in (F,G,F1)] == [1,0,0]
    assert s.expand(F1.subs({z:1,y:x**3,w:-x**4})+4*x**8)==0
    assert s.expand(F1.subs({z:1,w:x*y})-(y-x**3)*(1-x*y**3))==0
    assert s.expand(G.subs({z:1,w:x*y})-(y-x**3)*(x+y**2)**2)==0
    for q in (z,x,y,w):
        assert (F-F1).diff(q).subs({z:1,y:x**3,w:x**4}).expand() == 0
    print("PASS: the changed quartic retains the first derivatives and removes the opposite orbit")


if __name__ == "__main__":
    check_example()
    check_constant()
    check_linear()
