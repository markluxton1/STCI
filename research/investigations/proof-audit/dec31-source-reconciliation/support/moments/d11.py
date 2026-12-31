from sympy.polys.rings import ring
from sympy import QQ, symbols,groebner, factor
import itertools,sys
R,c,f,r=ring('c,f,r',QQ)
S=R.drop(r)
v=R.from_dict({(0,0,-1):QQ.one})
def part(h,exp):
 return S.from_dict({(c,f):z for (c,f,u),z in h.items() if u==exp})
def cut(h,low=True):
 return R.from_dict({k:z for k,z in h.items() if (k[-1]>=0)==low})
def test(aa):
 a=aa*R.one
 p=a+r;h=c+f*r
 det=a*f-c
 phi=-(r*p+h)*(3*(r*r*p*p+h*h)+2*r*r*det)*v**5/2
 X,Y,Z=[part(phi,-i).set_ring(R) for i in [1,2,3]]
 T=part(-4*(X*Z-Y**2),0)
 print('T',T,flush=True)
 A=X*r-Y
 B=-cut(A*phi)
 Ai=A*v; Bi=r**3*(B+A*phi)-(X*Z-Y**2)*r
 assert all(k[-1]<=0 for k in Bi)
 D=Ai*p*v;E=Ai*h*v
 def jet(x,y):
  m=-(r*x+y)*v**5
  k=(r*x+y)*(3*r*x+y)*v**9
  u1=x*v**7;v1=y*v**7
  u2=(-9*r**2*x*x-2*r*x*y+3*y*y)*v**12/2
  v2=-(3*r*r*x*x+12*r*x*y+5*y*y)*v**11/2
  u3=(r*x-y)*(16*r*r*x*x+19*r*x*y+5*y*y)*v**16
  v3=(19*r**3*x**3+63*r*r*x*x*y+45*r*x*y*y+9*y**3)*v**15/2
  def coeff(L):
   L1=-r*r*L.diff(r)
   L2=-r*r*L1.diff(r)
   return L,m*L1,k*L1+m*m*L2/2
  d0,d1,d2=coeff(D);e0,e1,e2=coeff(E);b0,b1,_=coeff(Bi)
  g1=-c*u1+a*v1
  g2=-c*u2+a*v2
  h2=(d0*v2-e0*u2+d1*v1-e1*u1)*det**2-b0*g1**2
  h3=(d0*v3-e0*u3+d1*v2-e1*u2+d2*v1-e2*u1)*det**2-2*b0*g1*g2-b1*g1**2
  return h2,h3
 h2,h3=jet(p,h)
 assert all(part(h2+r**0*v**9*B*det**2,i)%T==0 for i in range(-20,3))
 mix=jet(p+1,h+f)[0]-h2-jet(R.one,f)[0]
 xi=(A*det*h3+B*mix)*r**9
 s=[part(xi,-i)%T for i in range(1,8)]
 Q=part(X*det,0)
 print('q',Q,'lens', [len(x) for x in s],flush=True)
 W=[part(A*xi,-i)%T for i in range(1,7)]
 def calc(W):
  def det3(i,j,k):
   a,b,c=W[i:i+3];d,e,f=W[j:j+3];g,h,l=W[k:k+3]
   return (a*(e*l-f*h)-b*(d*l-f*g)+c*(d*h-e*g))%T
  polys=[det3(*I) for I in itertools.combinations(range(len(W)-2),3)]
  print('sizes', [len(x) for x in polys],flush=True)
  # eliminate c on T
  gg=None
  for x in polys:
   v=T.resultant(x)
   gg=v if gg is None else gg.gcd(v)
  guard=T.resultant(Q)
  print("res",factor(gg.as_expr()),"guard",factor(guard.as_expr()),flush=True)
  while gg.gcd(guard).degree()>0:gg=gg.exquo(gg.gcd(guard))
  print("left",factor(gg.as_expr()),flush=True)
  if aa and gg.degree()>0:
   u,b,z=symbols('c f z');L=[x.as_expr() for x in polys+[T]]+[z*Q.as_expr()-1]
   print('basis',groebner(L,u,z,b,order='grevlex'),flush=True)
 calc(W)
if __name__=='__main__':
 test(1);test(0)
