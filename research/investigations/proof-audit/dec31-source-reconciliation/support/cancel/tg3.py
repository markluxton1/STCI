from tg2 import *
import numpy as np
from fractions import Fraction as Fr
def mkpts(M=6):
 L=sorted(set(Fr(i,j) for j in range(1,M+1) for i in range(-M,M+1) if i))
 z=[(k.numerator,k.denominator) for k in L]
 pts=np.array(list(it.product(z,z,z)),dtype='int64')
 exps=np.array(list(it.product((0,1),repeat=3)))
 m=np.array([[p[0,1-a]*p[1,1-b]*p[2,1-c] for a,b,c in exps] for p in pts])
 return pts,m,exps
def asys(ps,fs,more=True):
 V=[];P=[]
 for p in ps:
  c=[0]*8
  for m,d in p:
   i,j,k=[m.count(kk) for kk in fs]
   if max(i,j,k)>1:break
   c[4*i+2*j+k]+=d
  else:
   if sum(1 for v in c if v)<2:continue
   V.append(c); P.append(p)
 if more:
  for i in (1,2,4,3,5,6):
   for a in ([1] if i in (1,2,4) else [2]):
    c=[0]*8;c[0]=1;c[i]=a
    V.append(c);P.append('extra'+str(i))
 return np.array(V),P
def test3(V,P,X):
 pts,m,exps=X
 out=(m@V.T==0)
 counts=out.sum(axis=1)
 mask=(counts>=1)&(counts<=3)
 for i in np.nonzero(mask & out[:,((V!=0).sum(axis=1)>2)].any(axis=1))[0]:
  a=V[out[i]]
  j=(a*m[i])@exps
  if len(j)==1:sing=not j[0].any()
  elif len(j)==2:
   (x,y,z),(b,c,d)=j
   sing=x*c==y*b and y*d==z*c and x*d==z*b
  else:
   (x,y,z),(b,c,d),(l,r,k)=j
   sing=x*(c*k-r*d)+y*(d*l-b*k)+z*(b*r-c*l)==0
  if sing:
   ids=np.nonzero(out[i])[0]
   if np.linalg.matrix_rank(a)<len(ids):continue
   y0=np.linalg.svd(j.T)[2][-1]
   y1=np.linalg.svd(j)[2][len(ids)-1:]
   h0=exps.T@np.diag(y0@(a*m[i]))@exps
   if np.abs(y1@h0@y1.T).max()<.00001:continue
   yield [Fr(*p) for p in pts[i]],a,j,[P[k] for k in ids]
def search3(rs,its,X):
 for j in range(its):
  tri= random.choice(list(it.combinations('xyzw',3))) if j else 'yzw'
  fs=[A.index(c*2) for c in tri]
  gs=[0 if set(a)<=set(tri) else random.randint(-5000000,5000000) for a in A]
  ps=test2(rs,gs);V,P=asys(ps,fs)
  for pt,a,j1,orig in test3(V,P,X):
   print('candidate',j,gs,tri,pt, [show(p) if type(p)!=str else p for p in orig],a,j1,flush=True)
   return gs,fs,pt,ps,orig
if __name__=='__main__':
 random.seed(3)
 X=mkpts(5)
 print('mkpts',len(X[0]))
 r=search3(res,30,X)
 if r:pickle.dump(r,open('found3.pkl','wb'))
