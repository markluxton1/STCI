"""Exact arithmetic for STCI-m5-hilbert-polynomials.md. Run with Python 3 and SymPy.

This executable proof supplement checks the finite exceptional cases, the two
eliminations and the examples. It is independent of the earlier m=4 script.
No numerical sampling or matrix rank calculations are used.
"""
from sympy import (QQ, Poly, S, cancel, expand, gcdex,
                   groebner, lcm, symbols)
from sympy.polys.rings import ring

z, u, x, y = symbols("z u x y")
R, r = ring("r", QQ)
ri = R.from_dict({(-1,): QQ.one})


def laurent(h):
    """A polynomial in z and z^(-1) with rational coefficients."""
    num, den = map(lambda t: Poly(t, z, domain=QQ), cancel(h).as_numer_denom())
    assert len(den.terms()) == 1
    return R.from_dict({(k-den.degree(),): QQ.convert(v/den.LC())
                        for (k,), v in num.terms()})


def opposite(h, degree):
    return cancel(z**degree * h.subs(z, 1/z))


def pair(p, h):
    if not p.has(z) and p:
        return 1/p, S.Zero
    if not h.has(z) and h:
        return S.Zero, 1/h
    i, j, g = gcdex(p, h, z)
    assert g == 1 and expand(i*p+j*h) == 1
    return i, j


def fraction(h):
    a, b = cancel(h).as_numer_denom()
    lc = Poly(b, z).LC()
    return expand(a/lc), expand(b/lc)


def poles(h):
    if h == 0:
        return 0
    a, b = fraction(h)
    return max(0, int(a.as_poly(z).degree()-b.as_poly(z).degree()))


class Jet:
    """Truncation modulo epsilon^5 over Q[r, r^(-1)]."""
    def __init__(self, t):
        if isinstance(t, Jet):
            self.q = t.q
        elif isinstance(t, list):
            self.q = t
        else:
            self.q = [R(t)] + [R.zero]*4

    def __add__(self, t):
        return Jet([a+b for a,b in zip(self.q, Jet(t).q)])

    __radd__ = __add__

    def __neg__(self):
        return Jet([-v for v in self.q])

    def __sub__(self, t):
        return self + -Jet(t)

    def __mul__(self, t):
        v = Jet(t).q
        return Jet([sum(self.q[j]*v[k-j] for j in range(k+1)) for k in range(5)])

    __rmul__ = __mul__

    def __pow__(self, k):
        if k == -1:
            assert self.q[0] == r**4
            v = [ri**4]
            for j in range(1, 5):
                v.append(-v[0]*sum(self.q[i]*v[j-i] for i in range(1, j+1)))
            return Jet(v)
        return Jet(1) if k == 0 else self * self**(k-1)

    def apply(self, polynomial):
        v = Jet(0)
        for coef in Poly(polynomial, z, domain=QQ).all_coeffs():
            v = v*self + QQ.convert(coef)
        return v


def trace(p, h, kappa, theta, expected):
    """Check the layer degrees and the fourth-order obstruction on two charts."""
    p, h, kappa, theta = map(S, (p, h, kappa, theta))
    d = max(Poly(p,z).degree(), Poly(h,z).degree())
    i, j = pair(p,h)
    pi, hi = opposite(p,d), opposite(h,d)
    ii, ji = pair(pi,hi)
    phi = -(z*p+h)*(3*(z*z*p*p+h*h)+2*z*z*(p*h.diff(z)-h*p.diff(z)))/(2*z**5)
    B,A = fraction(kappa)
    kinf = cancel(z**(7-3*d)*(kappa+phi))
    ell = Poly(A,z).degree()+poles(kinf)
    Ai, Bi = opposite(A,ell), cancel(opposite(A*kinf,ell))
    _, v = pair(A,B)
    ui,vi = pair(Ai,Bi)

    def relations(D,C):
        # G=AD epsilon clears all finite denominators. H4 vanishes through order 4
        # on this chart when D,C specify the quadruple.
        G = Jet([R.zero, laurent(A*D), R.zero, R.zero, R.zero])
        F = Jet([R.zero, R.zero]+[laurent(A*D**2*w) for w in [B,C,C*C*v]])
        U = G*laurent(p)-F*laurent(j)
        V = G*laurent(h)+F*laurent(i)
        inv = (Jet(r**4)+U*(3*r)+V)**-1
        rho = (Jet(r**3)+U*2)*inv
        Vp = (inv*r-rho**3)*QQ(1,2)
        Up = inv-rho**4-rho*Vp*3
        Fp = rho.apply(pi)*Vp-rho.apply(hi)*Up
        Gp = rho.apply(ii)*Up+rho.apply(ji)*Vp
        Hp = rho.apply(Ai)*Fp-rho.apply(Bi)*Gp**2
        Tp = rho.apply(ui)*Gp**3+rho.apply(vi)*Fp*Gp
        return rho, Hp, Tp

    def expr(a):
        return sum(S(int(q.numerator))/int(q.denominator)*z**k for (k,),q in a.items())

    _, Hp, _ = relations(S.One, S.Zero)
    assert not any(Hp.q[:3])
    psi = cancel(expr(Hp.q[3])*z**(7+d+ell)/A**2)
    C,D = fraction(theta)
    tinf = cancel(z**(14-4*d-2*ell)*(theta+psi))
    gamma = Poly(D,z).degree()+poles(tinf)
    Di, Ci = opposite(D,gamma), cancel(opposite(D*tinf,gamma))
    rho,Hp,Tp = relations(D,C)
    Jp = rho.apply(Di)*Hp-rho.apply(Ci)*Tp
    assert not any(Jp.q[:4])
    W = Poly(lcm(A,D,z),z).monic().as_expr()
    m = Poly(W,z).degree()+max(ell-Poly(A,z).degree(),gamma-Poly(D,z).degree())
    gap = 21-5*d-2*ell-gamma-m
    base = 10*d+3*ell+gamma+m-65
    xi = laurent(expr(Jp.q[4])*z**(7+d+ell+gamma)*A*W/(A*D)**4)
    moments = [xi.get((-k,),QQ.zero) for k in range(1,gap)]
    result = (d,ell,gamma,m,base,gap,moments)
    assert result == expected, (p,h,result,expected)
    print("Verified", (p,h), "base",base,"gap",gap,"moments",[str(a) for a in moments])


def check_examples():
    half = S.Half
    trace(0,1,0,0,(0,2,1,2,-56,14,[0]*12+[QQ(-5,24)]))
    trace(1,1,3/(2*z*(z-1)),-1/z+half/(z-1),
          (0,3,3,3,-50,9,[QQ(5,8)]+[QQ(-5,24)]*6+[QQ(5,8)]))
    trace(1,1,3*(z*z-z+2)/(2*(z*z-z+1)**2),-(z**3-3*z**2+6*z-8)/2,
          (0,4,0,4,-49,9,[0]*8))
    trace(1,0,0,0,(0,5,0,5,-45,6,[0]*5))
    trace(1+z,z+4,(3*z**2+6*z)/(2*z-4),-(3*z**3+9*z**2+4*z-2)/2,
          (1,1,0,1,-51,13,[0]*12))
    trace(1+z,-z,(3*z**2+6*z+4)/(2*z),-(9*z**4+27*z**3+34*z**2+18*z+4)/(2*z),
          (1,1,1,1,-50,12,[-2]+[0]*10))
    trace(1+z,z+16,(3*z**2-12)/(2*z-8),
          (-3*z**5+3*z**4+64*z**3-54*z**2-288*z+8)/(10*(z**2-16)),
          (1,1,2,2,-48,10,[QQ([-312,-48][j%2]*16**(j//2),25) for j in range(9)]))
    for c in [S.Zero, S.One/10]:
        trace(1,z**2,z**2+z,2*z**2+4*z+c,
              (2,3,0,3,-33,2,[QQ.convert(half-5*c)]))


def cubic_moments(d,ell,p,h,i,j,A,B,Ai,Bi,ii,ji):
    # Coefficient test on the overlap. Primed polynomials here have variable u.
    def jets(s,t):
        a = -(z*s+t)/z**5
        b = (z*s+t)*(3*z*s+t)/z**9
        U1,V1 = s/z**7,t/z**7
        U2 = (-9*z*z*s*s-2*z*s*t+3*t*t)/(2*z**12)
        V2 = -(3*z*z*s*s+12*z*s*t+5*t*t)/(2*z**11)
        U3 = (z*s-t)*(16*z*z*s*s+19*z*s*t+5*t*t)/z**16
        V3 = (19*z**3*s**3+63*z*z*s*s*t+45*z*s*t*t+9*t**3)/(2*z**15)
        def co(q):
            q=S(q)
            g,k,l=[q.diff(u,n).subs(u,1/z) for n in range(3)]
            return g,a*k,b*k+a*a*l/2
        d0,d1,d2=co(Ai*opposite(S(p),d).subs(z,u))
        e0,e1,e2=co(Ai*opposite(S(h),d).subs(z,u))
        b0,b1,_=co(Bi)
        i0,i1,_=co(ii)
        j0,j1,_=co(ji)
        g1=i0*U1+j0*V1
        g2=i0*U2+j0*V2+i1*U1+j1*V1
        h2=d0*V2-e0*U2+d1*V1-e1*U1-b0*g1*g1
        h3=d0*V3-e0*U3+d1*V2-e1*U2+d2*V1-e2*U1-2*b0*g1*g2-b1*g1*g1
        return h2,h3
    h2,h3=jets(p,h)
    mix=jets(p-j,h+i)[0]-h2-jets(-j,i)[0]
    psi=expand(z**(7+d+ell)*(A*h3+B*mix))
    return [psi.coeff(z,-k) for k in range(1,14-4*d-2*ell)]


def check_previous_small_cases():
    # d=1, ell=0. Diagonal pairs use the displayed moments at the roots of
    # (f+1)(3 f^2+2 f+3), for which phi=0.
    f=symbols("f")
    w=cubic_moments(1,0,1,f*z,1,0,1,0,1,0,0,1/f)
    assert w[:4]==w[5:]==[0]*4
    assert w[4].subs(f,-1)==0
    assert Poly(w[4],f).gcd(Poly(3*f*f+2*f+3,f)).degree()==0
    w=cubic_moments(1,0,1+z,-4-z,-S.One/3,-S.One/3,1,3*z/2+3,
                    1,48+96*u,S(4)/3,S.One/3)
    assert w==[-1,3,-2,0,0,0,-32,192,-256]
    print("Verified the primitive triple functionals.")


def check_degree_four():
    # d=0, ell=4. Given A, the lift is unique since the relevant Hom vanishes.
    A=(z*z-z+1)**2 + x*(z**3-z)-y*z*(z-1)**2/2
    phi=-3*(z+1)*(z*z+1)/(2*z**5)
    B=3*(z*z+(x-1-y/2)*z+x+2+y/2)/2
    Ai=opposite(A,4).subs(z,u)
    Bi=opposite(B+A*phi,-3).subs(z,u)
    m=cubic_moments(0,4,1,1,1,0,A,B,Ai,Bi,1,0)
    # No nonzero evaluation, including infinity, satisfies these relations.
    m=[expand(-2*v) for v in m]
    def recover(v):
        a=(v[1]-v[3])/18
        b=(2*v[2]-v[1]-v[3])/5
        return a,b,(v[2]-2*b)/4,(v[4]-v[0])/4,v[2]-10*b-v[0]-v[4]
    assert list(map(expand,recover(m)))==[x,y,x*x,x*y,y*y]
    a,b,aa,ab,bb=recover([u**i for i in range(5)])
    P,Q=Poly(a*ab-b*aa,u),Poly(a*bb-b*ab,u)
    assert P.gcd(Q).monic()==Poly(u*(u-1),u,domain=QQ)
    for t in [0,1]:
        assert a.subs(u,t)==b.subs(u,t)==0
    assert recover([S.Zero]*4+[S.One])[:2]==(0,0)
    print("Verified the degree-four divisor test.")


def check_linear_pair(a0):
    # d=ell=1. Use two necessary evaluation identities on the functional A e_Y.
    # The Laurent ring avoids division by the parameters c,f.
    L,c,f,t=ring("c,f,t",QQ)
    V=L.drop(t)
    ti=L.from_dict({(0,0,-1):QQ.one})
    def part(h,k):
        return V.from_dict({(i,j):v for (i,j,w),v in h.items() if w==k})
    a=a0*L.one
    p=a+t
    h=c+f*t
    det=a*f-c
    phi=-(t*p+h)*(3*(t*t*p*p+h*h)+2*t*t*det)*ti**5/2
    X,Y,Z=[part(phi,-k).set_ring(L) for k in (1,2,3)]
    T=part(-4*(X*Z-Y**2),0)
    A=X*t-Y
    B=-L.from_dict({k:v for k,v in (A*phi).items() if k[-1]>=0})
    Ai=A*ti
    Bi=t**3*(B+A*phi)-(X*Z-Y**2)*t  # last term vanishes modulo T
    assert all(k[-1]<=0 for k in Bi)
    D=Ai*p*ti
    E=Ai*h*ti

    def jets(P,H):
        m=-(t*P+H)*ti**5
        k=(t*P+H)*(3*t*P+H)*ti**9
        u1=P*ti**7
        v1=H*ti**7
        u2=(-9*t**2*P*P-2*t*P*H+3*H*H)*ti**12/2
        v2=-(3*t*t*P*P+12*t*P*H+5*H*H)*ti**11/2
        u3=(t*P-H)*(16*t*t*P*P+19*t*P*H+5*H*H)*ti**16
        v3=(19*t**3*P**3+63*t*t*P*P*H+45*t*P*H*H+9*H**3)*ti**15/2
        def coeff(w):
            g=-t*t*w.diff(t)
            l=-t*t*g.diff(t)
            return w,m*g,k*g+m*m*l/2
        d0,d1,d2=coeff(D)
        e0,e1,e2=coeff(E)
        b0,b1,_=coeff(Bi)
        g1=-c*u1+a*v1
        g2=-c*u2+a*v2
        h2=(d0*v2-e0*u2+d1*v1-e1*u1)*det**2-b0*g1**2
        h3=(d0*v3-e0*u3+d1*v2-e1*u2+d2*v1-e2*u1)*det**2-2*b0*g1*g2-b1*g1**2
        return h2,h3

    h2,h3=jets(p,h)
    mix=jets(p+1,h+f)[0]-h2-jets(L.one,f)[0]
    psi=(A*det*h3+B*mix)*t**9  # scaled by det^3
    W=[part(A*psi,-k)%T for k in range(1,7)]
    tests=[(W[j]*W[j+2]-W[j+1]**2)%T for j in (0,3)]
    g=T.resultant(tests[0]).gcd(T.resultant(tests[1])).monic()
    C,F,q=symbols("c f q")
    if not a0:
        assert g.as_expr()==F**96
        assert T.as_expr().subs(F,0)==-C**3
        print("Verified the a=0 chart.")
        return
    P=3*F**2+10*F+11
    Q=F**6+3*F**5+3*F**4+F**3+3*F**2+3*F+1
    assert g.as_expr()==expand((F-1)**11*(F+1)**20*P**6*Q**5/729)
    equations=[w.as_expr() for w in [T]+tests]+[q*part(X*det,0).as_expr()-1]
    for w in [P,Q]:
        assert list(groebner(equations+[w],C,q,F,order='lex'))==[1]
    gb=groebner(equations+[F+1],C,q,F,order='lex')
    assert gb.reduce(C)[1]==0
    assert T.as_expr().subs(F,1)==expand(-(C-16)*(C-4)**2)
    print("Verified the a=1 chart. Remaining (c,f) are (0,-1), (4,1), (16,1).")


if __name__ == "__main__":
    check_examples()
    check_previous_small_cases()
    check_degree_four()
    check_linear_pair(0)
    check_linear_pair(1)
    print("All checks passed.")
