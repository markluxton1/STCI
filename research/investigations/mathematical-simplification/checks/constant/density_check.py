"""Reproduce the three specialization tests of density.md over Q."""
import sympy as s

t,v,B,C,D,B1,B2,C1=s.symbols("t v B C D B1 B2 C1")
def transition(theta,order):
    w=t**4+(3*t/2-theta)*v+B*v**2+C*v**3+D*v**4
    T=(t**3+v)/w
    a=t/w-T**3
    V=2/w+T**4-3*T*t/w
    M=a/2+theta*V
    def coeff(g,n):
        return s.factor(s.series(g,v,0,n+1).removeO().expand().coeff(v,n))
    def dot(g):
        return s.factor(-t**2*(g.diff(t)+g.diff(B)*B1+g.diff(B1)*B2+g.diff(C)*C1))
    u1,v1,v2=coeff(T,1),coeff(V,1),coeff(V,2)
    f=coeff(M,2)/v1**2
    g=s.factor((coeff(M,3)-2*v1*v2*f-v1**2*u1*dot(f))/v1**3)
    p3=(g-t**14*C).expand()
    if order==3:
        return p3,None
    h=(coeff(M,4)-f*(v2**2+2*v1*coeff(V,3))
       -2*v1*v2*u1*dot(f)-v1**2*(coeff(T,2)*dot(f)+u1**2*dot(dot(f))/2)
       -3*v1**2*v2*g-v1**3*u1*dot(g))/v1**4
    return p3,(h-t**21*D).expand()

def substitute(p,b,c=0):
    return p.subs({B:b,B1:b.diff(t),B2:b.diff(t,2),C:c,C1:s.sympify(c).diff(t)})

def run():
    mixed=transition(1,4)
    axis=transition(0,3)
    for label,(p3,p4),delta,beta_num in [
        ("mixed A=4",mixed,16+t**3*(t+2),3*t**2/8),
        ("mixed A=5",mixed,16+t**5,3*(t**3-2*t**2+4*t-8)/8),
        ("axis A=5",axis,1+t**2+t**5,3*(1+t**3)/8)
    ]:
        assert s.discriminant(delta,t)!=0 and s.gcd(delta,beta_num)==1
        beta=beta_num/delta
        if delta.as_poly(t).degree()==5:
            J=s.cancel(delta**2*substitute(p3,beta)/t**10).expand()
            h=[J.coeff(t,i) for i in (1,2,3)]
            print(label, h)
            assert h[0]*h[2]!=h[1]**2
            continue
        J=s.cancel(delta**2*substitute(p3,beta)/t**11).expand()
        L=s.Matrix([[J.coeff(t,i-j) for j in range(4)] for i in (1,2)])
        print(label,L)
        x,y=s.symbols("x y")
        q=s.Matrix([156*x+104*y,-50*x+276*y,29*x,29*y])
        assert L*q==s.zeros(2,1) and L.rank()==2
        E=sum(u*t**j for j,u in enumerate(q))
        R=(E*J).expand()
        X=-sum(u/t**3 for u in s.Add.make_args(R) if u.as_powers_dict().get(t,0)>=3)
        # Clear the two gamma terms before symmetric expansion.
        m=s.cancel(delta**3*substitute(p4,beta)/t**18)
        K=(E**2*m+p4.coeff(C)*X*delta*E/t**18
            +p4.coeff(C1)*(delta*E*X.diff(t)-X*(2*delta.diff(t)*E+delta*E.diff(t)))/t**18).expand()
        U,V=[s.factor(K.coeff(t,i)) for i in (1,2)]
        print("quadrics",U,V)
        assert U.subs({x:1,y:0})!=0 and s.gcd(U,V,domain=s.QQ)==1

if __name__=="__main__":
    run()
