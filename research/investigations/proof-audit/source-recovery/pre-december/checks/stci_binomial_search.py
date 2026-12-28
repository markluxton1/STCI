from math import gcd
from collections import defaultdict
u=(1,-1,-1,1);v=(-2,3,-1,0)
def supp(t):return frozenset(i for i,x in enumerate(t) if x>0)
def cands(B):
 out=[]
 for a in range(-B,B+1):
  for b in range(-B,B+1):
   if not(a or b):continue
   t=tuple(a*u[i]+b*v[i] for i in range(4)); d=sum(max(0,x) for x in t)
   if d>B:continue
   pos=supp(t);neg=supp(tuple(-x for x in t));
   # only one sign representative
   if t[next(i for i,x in enumerate(t) if x)]<0:continue
   mask=0
   for S in range(1,15):
    if S in (1,8):continue
    ss={i for i in range(4) if S>>i&1}
    if (pos<=ss) != (neg<=ss):mask|=1<<S
   out.append((d,a,b,mask,t))
 return sorted(out)
def run(B,primes=(2,3,5,7)):
 cc=cands(B);full=sum(1<<S for S in range(1,15) if S not in (1,8));results={p:None for p in primes}
 for i,c in enumerate(cc):
  for e in cc[i+1:]:
   if max(c[0],e[0])>B:break
   if c[3]|e[3]!=full:continue
   idx=abs(c[1]*e[2]-c[2]*e[1]);
   for p in primes:
    n=idx
    if not n:continue
    while n%p==0:n//=p
    if n==1 and (results[p] is None or (max(c[0],e[0]),c[0]+e[0])<results[p][0]):results[p]=((max(c[0],e[0]),c[0]+e[0]),c,e,idx)
 return len(cc),results
for B in (12,24,40):
 n,r=run(B);print('B',B,'candidates',n)
 for p,x in r.items():print(p, x and (x[0],x[1][:3],x[2][:3],x[3],x[1][4],x[2][4]))
