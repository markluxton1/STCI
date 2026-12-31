import sys
import stci_m4 as m
from stci_m4 import sp as s,r,rho
from sympy import expand, cancel as origcancel
def cancel(x):
    a,b=s.together(x).as_numer_denom()
    if x.has(rho) if hasattr(x,"has") else False:return origcancel(x)
    if b==1:return expand(a)
    a,b=[s.Poly(z,r,domain=s.QQ) for z in (a,b)]
    h=s.polys.euclidtools.dup_inner_subresultants(a.rep.to_list(),b.rep.to_list(),s.QQ)[0][-1]
    h=s.Poly.from_list(h,gens=r,domain=s.QQ)
    return a.exquo(h).as_expr()/b.exquo(h).as_expr()
class J:
 def __init__(self,t):
  self.q=[s.sympify(a) for a in t] if isinstance(t,list) else (t.q if isinstance(t,J) else [s.sympify(t)]+[s.S(0)]*4)
 def __add__(self,t):
  return J([cancel(a+b) for a,b in zip(self.q,J(t).q)])
 __radd__=__add__
 def __neg__(self):
  return J([-a for a in self.q])
 def __sub__(self,t):
  return self+-J(t)
 def __rsub__(self,t):
  return J(t)+(-self)
 def __mul__(self,t):
  u=J(t).q
  return J([cancel(sum(self.q[j]*u[i-j] for j in range(i+1))) for i in range(5)])
 __rmul__=__mul__
 def __pow__(self,t):
  if t==-1:
   a=self.q[0]
   rhs=[1/a]
   for i in range(1,5):
    rhs.append(cancel(-sum(self.q[j]*rhs[i-j] for j in range(1,i+1))/a))
   return J(rhs)
  if t==0:return J(1)
  if t==1:return self
  if t%2==0:
   v=self**(t//2);return v*v
  return self*self**(t-1)
 def fun(self,f):
  v=J(0)
  for a in s.Poly(f,rho).all_coeffs():v=v*self+a
  return v
def quint(p,h,k,th):
 data=m._triple(p,h,k)
 p,h,i,j,d,ell,A,B,Ai,Bi=data
 u,v=m._pair(A,B,r)
 w=m._psi(*data)
 thi=cancel(r**(14-4*d-2*ell)*(th+w))
 gamma=m._pole_degree(th,thi)
 C,D=cancel(th).as_numer_denom()
 lc=s.Poly(D,r).LC()
 D,C=expand(D/lc),expand(C/lc)
 Di=expand((D*r**(-gamma)).subs(r,1/rho))
 Ci=cancel((D*r**(-gamma)*thi).subs(r,1/rho))
 pi,hi=[expand(rho**d*q.subs(r,1/rho)) for q in (p,h)]
 ii,ji=m._pair(pi,hi,rho)
 ui,vi=m._pair(Ai,Bi,rho)
 tau=cancel(C/(A**2*D))
 sig=cancel(C*v*tau/(D*A))
 U=J([0,p,-j*k,-j*tau,-j*sig])
 V=J([0,h,i*k,i*tau,i*sig])
 W=(r**4+3*r*U+V)**-1
 R=(r**3+2*U)*W
 Vi=(r*W-R**3)*s.Rational(1,2)
 Ui=W-R**4-3*R*Vi
 Fi=R.fun(pi)*Vi-R.fun(hi)*Ui
 Gi=R.fun(ii)*Ui+R.fun(ji)*Vi
 H=R.fun(Ai)*Fi-R.fun(Bi)*Gi**2
 T=R.fun(ui)*Gi**3+R.fun(vi)*Fi*Gi
 H4=R.fun(Di)*H-R.fun(Ci)*T
 assert not any(H4.q[:4]),H4.q
 maxpoly=s.lcm(A,D)
 M=s.degree(maxpoly,r)+ max(ell-s.degree(A,r),gamma-s.degree(D,r))
 b=21-5*d-2*ell-gamma-M
 chi=10*d+3*ell+gamma+M-65
 xi=expand(cancel(r**(7+d+ell+gamma)*A*maxpoly*H4.q[4]))
 seq=[xi.coeff(r,-z) for z in range(1,b)]
 rank=s.Matrix(b//2,(b+1)//2,lambda i,j:seq[i+j]).rank() if b>=2 else 0
 print('d ell gamma max',d,ell,gamma,M,'inputs',p,h,k,th,'xi',xi,'b',b,'chi',chi,'seq',seq,'rank',rank,'min, tail',chi+rank,chi+b-rank,flush=True)
 return (xi,seq,rank)
if __name__=='__main__':
 for arg in [(0,1,0,0),(1,0,0,0),(1,1,3/(2*r*(r-1)),-1/r+1/(2*(r-1))),(1,1,3*(r**2-r+2)/(2*(r**2-r+1)**2),-(r**3-3*r**2+6*r-8)/2)]:
  quint(*arg)
