from functools import lru_cache
from math import comb
from collections import defaultdict
p=1009

def add(P,Q,r=1):
 D=defaultdict(int,P)
 for i,c in Q.items():D[i]+=r*c
 return {i:c%p for i,c in D.items() if c%p}
def scale(P,r):return add({},P,r)
def times(*args):
 D={0:1}
 for Q in args:
  E=defaultdict(int)
  for i,c in D.items():
   for j,f in Q.items():E[i+j]+=c*f
  D={i:c%p for i,c in E.items() if c%p}
 return D
def shift(P,k):return {i+k:c for i,c in P.items()}
def rev(P,k):return {k-i:c for i,c in P.items()}
def divmodp(P,Q):
 R=P;S={}
 d=max(Q)
 while R and max(R)>=d:
  i=max(R)-d;c=R[i+d]*pow(Q[d],-1,p)%p
  S[i]=c
  R=add(R,shift(Q,i),-c)
 return S,R
def bezout(P,Q):
 if not Q:
  assert P and max(P)==0,'common factor'
  return {0:pow(P[0],-1,p)},{}
 D,R=divmodp(P,Q)
 x,y=bezout(Q,R)
 return y,add(x,times(D,y),-1)
def cocycle(a,b,c,d):
 A=add({0:a},{1:b}); B=add({0:c},{1:d})
 q=add(times(A,A),shift(times(B,B),2),pow(4,-1,p))
 q=add(scale(q,12),{2:-4*(a*d-b*c)})
 return scale(shift(times(add(scale(A,2),shift(B,1)),q),-5),-pow(8,-1,p))
class Jet:
 def __init__(self,x):
  self.terms={i:c%p for i,c in x.items() if c%p}
 def __add__(self,other):return Jet(add(self.terms,jet(other).terms))
 def __neg__(self):return Jet(scale(self.terms,-1))
 def __sub__(self,other):return self+(-other)
 def __rsub__(self,other):return other+(-self)
 def __mul__(self,other):
  other=jet(other)
  O=defaultdict(int)
  for (n,u,v),c in self.terms.items():
   for (m,w,j),d in other.terms.items():
    y=u+w
    if y>8:continue
    # u,w below denote total weights, j's are powers of the cubic generator
    i=v+j
    if (u-v)%2 and (w-j)%2:
     for k,f in g.items():O[n+m+k,y,i]+=c*d*f
     if y<8:
      for k,f in kp.items():O[n+m+k,y+1,i+1]-=c*d*f
    else:O[n+m,y,i]+=c*d
  return Jet(O)
 def __pow__(self,k):
  if k<0:
   a=Jet({(-4,0,0):1})
   v=1-self*a
   assert all(j>0 for i,j,k in v.terms)
   return a*sum(v**i for i in range(9))
  return jet(1) if k==0 else self*self**(k-1)
 def __truediv__(self,d):return self*pow(d,-1,p)
 __rmul__=__mul__
 __radd__=__add__
def jet(x):return x if isinstance(x,Jet) else Jet({(0,0,0):x})
def poly(x):return Jet({(i,0,0):c for i,c in x.items()})
def sub(P,X):return sum([c*X**i for i,c in P.items()],jet(0))
t=poly({1:1});e=Jet({(0,1,0):1});w0=Jet({(0,2,0):1});j0=Jet({(0,3,1):1})
def chart(direction,G,degree):
 global g,kp
 a,b,c,d=direction
 g=G
 delta=(a*d-b*c)%p
 assert delta
 P=cocycle(*direction)
 gp=rev(g,degree)
 U=times(g,P)
 f={i:(-c)%p for i,c in U.items() if i>=0}
 fp=rev(add(f,U),degree-4)
 assert not fp or min(fp)>=0,('obstruction',fp)
 al,kp=bezout(g,f);ap,kq=bezout(gp,fp)
 assert add(times(al,g),times(kp,f))=={0:1}
 assert add(times(ap,gp),times(kq,fp))=={0:1}
 m=poly(f)*w0+poly(al)*j0
 u=(a+b*t)*e-b*m/delta
 v=(c+d*t)*e-d*m/delta
 Y=t**3+v; W=t**4+u+3*t*v/2
 T=Y*W**(-1)
 U=(t*W**(-1)-T**3)/2
 V=2*W**(-1)+T**4-3*t*W**(-1)*T
 E=(-c*U+a*V)/delta
 M=(d+c*T)*U-(b+a*T)*V
 N=sub(gp,T)*M-sub(fp,T)*E**2
 XI=sub(ap,T)*E**2+sub(kq,T)*M
 return T,W,E,XI,N
def check(direction,G,degree,first=6,verbose=True):
 T,W,E,XI,N=chart(direction,G,degree)
 indices=[(a,b) for a in range(first,9) for b in range(a//3,-1,-1)]
 def d(a,b):
  i,j=divmod(a-3*b,2)
  return 32-(8+degree)*b-(12-degree)*i-6*j
 @lru_cache(None)
 def col(k,a,b):
  i,j=divmod(a-3*b,2)
  return col(k-1,a,b)*T if k else W**8*E**j*XI**i*N**b
 for a,b in indices:
  lead={(z,u,v):c for (z,u,v),c in col(0,a,b).terms.items() if (u,-v)<=(a,-b)}
  assert lead=={(d(a,b),a,b):1},(a,b,lead)
 gaps=[(z,a,b) for a,b in indices for z in range(d(a,b)+1,0)]
 free=[(k,a,b) for a,b in indices for k in range(d(a,b)+1)]
 def red(P):
  for a,b in indices:
   for (z,u,v),c in list(P.terms.items()):
    if (u,v)==(a,b) and z<0 and z<=d(a,b):
     P=P-c*col(d(a,b)-z,a,b)
  assert all(i in gaps for i in P.terms if i[0]<0)
  return [P.terms.get(i,0) for i in gaps]
 piv={};selected=[];det=1
 for j,index in enumerate(free):
  row=red(col(*index))
  for i,r0 in piv.items():row=[(a-row[i]*c)%p for a,c in zip(row,r0)]
  if any(row):
   i=next(i for i,k in enumerate(row) if k)
   selected.append(j);det=det*row[i]%p
   piv[i]=[k*pow(row[i],-1,p)%p for k in row]
  if len(piv)==len(gaps):break
 if verbose:print(direction,G,degree,len(free),len(gaps),len(piv),det,selected,flush=True)
 return len(gaps)-len(piv)
if __name__=='__main__':
 line=(3*pow(2,-1,p)%p,-pow(4,-1,p)%p,3*pow(2,-1,p)%p,1)
 plane=(2,1,3,4)
 test2={0:1,1:1,2:-1203*pow(508,-1,p)%p}
 test3={0:3,1:5,2:2,3:2}
 assert check(line,{0:-1,1:1},1)==0
 assert check(plane,test2,2)==0
 assert check(plane,test3,3)==0
 assert check(plane,test3,3,7)==0
