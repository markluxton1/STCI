"""Two excess units. Only univariate resultants and small specializations."""
from core import *
def test(same):
    delta=(t-p)**4*(t-q) if same else (t-p)**3*(t-q)**2
    H=(t-p)**3 if same else (t-p)*(t-q)**2
    C=delta.subs(t,0)-delta.subs(t,-2)-32
    G=delta.div(t*(t+2))[0]
    f=G*3/8
    levels=obs(delta,f,H,hr=2)
    X,Y,Z=[x[1] for x in levels]
    assert Y.coeff_wrt(t,0)==0 and Z.coeff_wrt(t,0)==Z.coeff_wrt(t,1)==0
    fp=f.compose(t,p)
    U=X.compose(t,p)**2-fp*Y.compose(t,p)
    D1=f*(fp*Y+U)-fp*X**2
    C1=D1.diff(t).compose(t,p) if same else D1.compose(t,q)
    D2=3*f*X*(fp*Y+U)-2*fp*X**3-fp*f**2*Z
    C2=(D2.diff(t).diff(t)*f**2-4*D2.diff(t)*f.diff(t)*f+
        6*D2*f.diff(t)**2-2*D2*f*f.diff(t).diff(t)).compose(t,p)
    def univ(expr):return s.resultant(C.as_expr(),expr.as_expr(),q.as_expr())
    U1,U2=map(univ,[C1,C2])
    P=s.Poly(s.gcd(U1,U2),p.as_expr(),domain=QQ).monic().as_expr()
    print(same,s.degree(U1),s.degree(U2),s.factor(P),flush=True)
    assert P==((p**7 if same else p**7*(p**2+2*p+4)**5).as_expr())
    for poly in ([p] if same else [p,p**2+2*p+4]):
        vals=[poly]+[u.rem(poly) for u in (C,C1,C2)]
        gb=s.groebner([u.as_expr() for u in vals],q.as_expr(),p.as_expr(),domain=QQ)
        print(gb)
        assert gb.reduce(X.compose(t,p).as_expr())[1]==0

if __name__=='__main__':
    test(True)
    test(False)
    print("r = 2 passed")
