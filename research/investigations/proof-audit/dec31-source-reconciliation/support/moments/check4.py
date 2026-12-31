from sympy import *
r,t,u,v,z=symbols("r t u v z")
rho=(r**3+2*u*z)/(r**4+(3*r*u+v)*z)
V=(r/(r**4+(3*r*u+v)*z)-rho**3)/2
U=1/(r**4+(3*r*u+v)*z)-rho**4-3*rho*V
def vec(q,lo,n=4):
    return sum([factor(q.diff(z,i).subs(z,0)/factorial(i))*z**i for i in range(lo,n)])
U,V,rho=vec(U,1),vec(V,1),vec(rho,0,3)
print(U,V,rho)
def check(p,h,i,j,d,A,B,ell,ii=None,jj=None):
    p,h,i,j,A,B=map(sympify,[p,h,i,j,A,B])
    assert expand(i*p+j*h)==1
    if ii==None: ii=i
    if jj==None: jj=j
    pp=expand(t**d*p.subs(r,1/t))
    hh=expand(t**d*h.subs(r,1/t))
    assert expand(ii*pp+jj*hh)==1
    phi=-(r*p+h)*(3*(r**2*p**2+h**2)+2*r**2*(p*h.diff(r)-h*p.diff(r)))/(2*r**5)
    Ap=expand((A*r**(-ell)).subs(r,1/t))
    Bp=expand(((B+phi*A)*r**(7-3*d-ell)).subs(r,1/t))
    assert Ap.is_polynomial(t) and Bp.is_polynomial(t)
    assert gcd(Ap,Bp)==1 and gcd(A,B)==1
    Ff=(Ap*pp).subs(t,rho)*V-(Ap*hh).subs(t,rho)*U-Bp.subs(t,rho)*(ii*U+jj*V)**2
    T2,T3=[expand(Ff).coeff(z,i) for i in [2,3]]
    assert simplify(T2.subs({u:p,v:h})+r**(-7-d-ell)*B)==0
    D2=(i*T2.diff(v)-j*T2.diff(u)).subs({u:p,v:h})
    C3=T3.subs({u:p,v:h})
    psi=expand(r**(7+d+ell)*(B*D2+A*C3))
    k=7-2*d-ell
    M=Matrix(k,k,lambda i,j:psi.coeff(r,-1-i-j))
    print('p,h',p,h,'ell',ell,'Apr Bpr',Ap,Bp,'Psi',psi,'seq', [psi.coeff(r,-1-i) for i in range(2*k-1)],'rank',M.rank())
if __name__=="__main__":
    check(0,1,0,1,0,1,0,2)
    check(1,0,1,0,0,1,0,5)
    check(1,1,1,0,0,r*(r-1),Rational(3,2),3)
    check(1,1,1,0,0,(r**2-r+1)**2,Rational(3,2)*(r**2-r+2),4)
    check(1,-r,1,0,1,1,0,0,0,-1)
    p,h=1+r,-4-r
    phi=-(r*p+h)*(3*(r**2*p**2+h**2)+2*r**2*(p*h.diff(r)-h*p.diff(r)))/(2*r**5)
    B=-sum(expand(phi).coeff(r,i)*r**i for i in range(2))
    print('B',B)
    check(p,h,-S(1)/3,-S(1)/3,1,1,B,0,S(4)/3,S(1)/3)
