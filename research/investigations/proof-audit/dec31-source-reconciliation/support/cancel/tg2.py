from red import *
from tan import tans
import contextlib, io
def test2(rs,gs):
 vv=set(); polys={}
 for p,(a,t) in rs.items():
  arr=[sum(gs[i] for i in m) for m,c in p]
  if arr.count(min(arr))<2:continue
  qq=clean(tuple(k for i,k in enumerate(p) if arr[i]==min(arr)))
  if qq not in polys:
   polys[qq]=(a,t,p)
 return polys
def showlist(ps,sq1,sq2):
 vv=[]
 for p in ps:
  c=[0]*4
  for m,d in p:
   i=m.count(sq1);j=m.count(sq2)
   if i>1 or j>1:break
   c[i+2*j]+=d
  else:
   vv.append(tuple(c))
 return vv
def tangents(L):
 for i,(a,b,c,d) in enumerate(L):
  if a*d==b*c:continue
  for j,(e,f,g,h) in enumerate(L[:i]):
   if g*f==e*h:continue
   r=a*g-c*e;s=a*h+b*g-c*f-d*e;t=b*h-d*f
   if r*t and s*s==4*r*t:
    u=-s; v=2*t; k=-a*v-b*u;l=c*v+d*u
    if k*l==0:continue
    allz=[k1 for k1,(aa,bb,cc,dd) in enumerate(L) if not ((aa*v+bb*u)*l+(cc*v+dd*u)*k)]
    yield (i,j),(u/v,k/l),allz
def search(rs,its):
 for j in range(its):
  # omit one or two monomials among those of G
  tri= random.choice(list(it.combinations('xyzw',3)))
  free=random.sample(tri,2)
  fs=[A.index(c*2) for c in free]
  zero=[A.index(''.join(c)) for c in it.combinations(tri,2)]+fs
  gs=[0 if i in zero else random.randint(-5000000,5000000) for i in range(10)]
  ps=test2(rs,gs);L=showlist(ps,*fs)
  for (i,k),point,allz in tangents(L):
   if len(allz)==2:
    print(j,gs,free,point,[L[jj] for jj in allz],flush=True)
    return gs,fs,point,ps,allz
if __name__=='__main__':
 random.seed(117)
 result=search(res,3000)
 if result:pickle.dump(result,open('found2.pkl','wb'))
