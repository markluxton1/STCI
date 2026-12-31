import sympy as s
from sympy.polys.fields import field
from sympy.polys.domains import GF
def test(p,root,X,Y,v):
 K,r=field("r",GF(p))
 def R(t):
  return K(t)
 class J:
  def __init__(self,t):
   self.q=[R(a) for a in t] if isinstance(t,list) else (t.q if isinstance(t,J) else [R(t)]+[R(0)]*4)
  def __add__(self,t):
   return J([a+b for a,b in zip(self.q,J(t).q)])
  __radd__=__add__
  def __neg__(self):
   return J([-a for a in self.q])
  def __sub__(self,t):
   return self+-J(t)
  def __rsub__(self,t):
   return -self+t
  def __mul__(self,t):
   u=J(t).q
   return J([sum(self.q[j]*u[i-j] for j in range(i+1)) for i in range(5)])
  __rmul__=__mul__
  def __pow__(self,t):
   if t==-1:
    a=self.q[0]
    rhs=[1/a]
    for i in range(1,5):
     rhs.append(-sum(self.q[j]*rhs[i-j] for j in range(1,i+1))/a)
    return J(rhs)
   if t==0:return J(1)
   if t==1:return self
   if t%2==0:
    v=self**(t//2);return v*v
   return self*self**(t-1)
  def fun(self,f):
   t=R(f)
   assert t.denom.degree()==0
   v=J(0)
   for k in range(t.numer.degree(),-1,-1): v=v*self+int(t.numer.get((k,),K.domain.zero)/t.denom.LC)
   return v
 def laurent(f):
  assert len(f.denom)==1
  return {k[0]-f.denom.degree(): int(a/f.denom.LC) for k,a in f.numer.items()}
 def rev(f,d):return sum(r**(d-k)*a for k,a in laurent(f).items())
 A=(r*r-r+1)**2+X*(r**3-r)-Y*r*(r-1)**2/2
 B=R(3)/2*(r*r+(X-1-R(Y)/2)*r+X+2+R(Y)/2)
 Ai=rev(A,4); Bi=rev((B-A*3*(r+1)*(r**2+1)/(2*r**5))*r**3,0)
 D=(r-root)*(r-v)
 Di=rev(D,2)
 assert A.numer.gcd(D.numer).degree()==1
 def bez(a,b):
  f,g,h=s.gcdex(s.Poly(sum(s.Symbol("r")**k*v for k,v in laurent(a).items()),modulus=p),s.Poly(sum(s.Symbol("r")**k*v for k,v in laurent(b).items()),modulus=p))
  u=K.from_expr(f.as_expr()); w=K.from_expr(g.as_expr())
  assert not (u*a+w*b-1)
  return u,w
 u,w=bez(A,B);ui,wi=bez(Ai,Bi)
 kap=B/A
 def jets(tau=0,sig=0):
  U=J([0,1,0,0,0]);V=J([0,1,kap,tau,sig])
  W=(J(r**4)+U*(3*r)+V)**-1
  rho=(J(r**3)+U*2)*W
  Vi=(W*r-rho**3)*(R(1)/2)
  Ui=W-rho**4-rho*Vi*3
  Fi=Vi-Ui
  Gi=Ui
  H=rho.fun(Ai)*Fi-rho.fun(Bi)*Gi**2
  assert H.q[:3]==[0,0,0],H.q
  return rho,Fi,Gi,H
 psi=jets()[3].q[3]*r**11*A
 W=laurent(psi*D)
 assert not any(W.get(k,0) for k in (-1,-2,-3))
 C=-sum(r**k*a for k,a in W.items() if k>=0)
 Ci=rev((D*psi+C)*r**4,0)
 print('p,u,x,y,v',p,root,X,Y,v,'A',A,'B',B,'D',D,'C',C,'Ci',Ci,'psi',laurent(psi))
 assert C.numer.gcd(D.numer).degree()==0
 tau=C/(A*A*D);sig=C*w*tau/(D*A)
 rho,Fi,Gi,H=jets(tau,sig)
 T=rho.fun(ui)*Gi**3+rho.fun(wi)*Fi*Gi
 H4=rho.fun(Di)*H-rho.fun(Ci)*T
 assert H4.q[:4]==[0]*4
 xi=H4.q[4]*r**13*A**2*(r-v)
 print('xi',laurent(xi),'vals',[laurent(xi).get(-j,0) for j in range(1,6)])
for row in [(31,10,11,22,15),(31,-1,15,11,26)]:
 test(*row)
