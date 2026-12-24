import sympy as s
t,v=s.symbols('t v')
B,C,D,F,B1,B2,B3,C1,C2,D1=s.symbols("B C D F B1 B2 B3 C1 C2 D1")
def transition(theta):
    w=t**4+(3*t/2-theta)*v+B*v**2+C*v**3+D*v**4+F*v**5
    T=(t**3+v)/w
    a=t/w-T**3
    V=2/w+T**4-3*T*t/w
    M=a/2+theta*V
    def coeff(g,n):
        return s.factor(s.series(g,v,0,n+1).removeO().expand().coeff(v,n))
    def dot(g):
        return s.factor(-t**2*(g.diff(t)+g.diff(B)*B1+g.diff(B1)*B2+g.diff(C)*C1+g.diff(B2)*B3+g.diff(C1)*C2+g.diff(D)*D1))
    u1,u2,u3=map(lambda n:coeff(T,n),[1,2,3])
    v1,v2,v3,v4=map(lambda n:coeff(V,n),[1,2,3,4])
    f=coeff(M,2)/v1**2
    g=s.factor((coeff(M,3)-2*v1*v2*f-v1**2*u1*dot(f))/v1**3)
    p3=(g-t**14*C).expand()
    h=s.factor((coeff(M,4)-f*(v2**2+2*v1*v3)
       -2*v1*v2*u1*dot(f)-v1**2*(u2*dot(f)+u1**2*dot(dot(f))/2)
       -3*v1**2*v2*g-v1**3*u1*dot(g))/v1**4)
    j=s.factor((coeff(M,5)-f*2*(v1*v4+v2*v3)
        -(v2**2+2*v1*v3)*u1*dot(f)-2*v1*v2*(u2*dot(f)+u1**2*dot(dot(f))/2)
        -v1**2*(u3*dot(f)+u1*u2*dot(dot(f))+u1**3*dot(dot(dot(f)))/6)
        -(3*v1**2*v3+3*v1*v2**2)*g-3*v1**2*v2*u1*dot(g)-v1**3*(u2*dot(g)+u1**2*dot(dot(g))/2)
        -4*v1**3*v2*h-v1**4*u1*dot(h))/v1**5)
    return p3,(h-t**21*D).expand(),(j-t**28*F).expand()
