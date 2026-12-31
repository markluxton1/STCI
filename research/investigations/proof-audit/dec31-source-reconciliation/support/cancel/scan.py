from tg3 import *
import os
def norm_vars(tri,all):
 c=[''.join(x) for x in it.combinations(tri,2)]
 return [A.index(i) for i in A if i not in c and i in all]
def var_basis(all):
 # row normalization variables in all, return first pivots for weight basis
 a=s.Matrix([[k.count(i) for k in all] for i in 'xyzw'])
 piv=a.rref()[1]
 return [A.index(all[j]) for j in range(len(all)) if j not in piv]
def mkpts(n,M):
 L=sorted(set(Fr(i,j) for j in range(1,M+1) for i in range(-M,M+1) if i))
 # monomial coordinate order, random product
 z=[(k.numerator,k.denominator) for k in L]
 pts=np.array(list(it.product(z,repeat=n)),dtype='int64')
 return pts
def compute(ps,fs,maxweights=True):
 D={};pheads=[]
 for p in ps:
  t=tuple((tuple(m.count(k) for k in fs),d) for m,d in p)
  assert len(set(m for m,d in t))==len(t)
  D[t]=p
 X=sorted({m for t in D for m,d in t});xx={m:i for i,m in enumerate(X)}
 Y=np.zeros((len(D),len(X)),dtype=np.int64)
 for i,t in enumerate(D):
  for m,d in t:Y[i,xx[m]]=d
 return list(D.values()),np.array(X),Y
def table(pts,exps,V):
 n=len(pts[0])
 z=np.max(exps,axis=0)
 m=np.ones((len(pts),len(exps)),dtype='int64')
 for j in range(n):
  m*=pts[:,j,0:1]**exps[None,:,j]*pts[:,j,1:2]**(z[j]-exps[None,:,j])
 # matrix
 C=m@V.T
 return m,C
def findgood(pts,P,exps,V,limit=5):
 n=len(pts[0]); numcan=0
 for z in range(0,len(pts),15000):
  pp=pts[z:z+15000]
  m,C=table(pp,exps,V)
  zero=C==0
  mask=(zero.sum(axis=1)<=n)
  mask &=zero[:,(V!=0).sum(axis=1)>=3].any(axis=1)
  if not mask.any(): continue
  unpack=np.packbits(zero[mask],axis=-1)
  l,ind=np.unique(unpack.view(np.dtype((np.void,unpack.dtype.itemsize*unpack.shape[1]))),return_index=True)
  take=np.nonzero(mask)[0][ind]
  keys=zero[take]
  for j in range(1,n+1):
   t=take[keys.sum(axis=1)==j]
   if len(t)==0:continue
   idx=np.nonzero(zero[t])[1].reshape(len(t),j)
   sel=V[idx]
   grads=(sel*m[t,None,:])@exps
   mat=grads.astype(np.float64)
   cand=np.nonzero((np.linalg.matrix_rank(mat)<j) & (np.linalg.matrix_rank(sel.astype(np.float64))==j))[0]
   for i in cand:
    g=grads[i]
    if np.linalg.matrix_rank(g)!=j-1:continue
    y0=np.linalg.svd(g.T)[2][-1];y1=np.linalg.svd(g)[2][j-1:]
    H=exps.T@np.diag(y0@(sel[i]*m[t[i]]))@exps
    if np.abs(y1@H@y1.T).max()<0.00001:continue
    yield [Fr(*p) for p in pp[t[i]]], [P[k] for k in idx[i]],g
def run(iters=100,ms=6,size=7):
 global res
 pts=mkpts(size-4,ms)
 for j in range(iters):
  s0=random.sample(A,size)
  if 'xx' in s0:continue
  fs=var_basis(s0)
  if len(fs)!=size-4:continue
  gs=[0 if k in s0 else random.randint(-100000,100000) for k in A]
  ps=red(gs)
  P,exps,V=compute(ps,fs)
  for pt,ls,g in findgood(pts,P,exps,V):
   print('hit',j,gs,[A[i] for i in fs],pt, [show(p) for p in ls],g,flush=True)
   yield gs,fs,pt,ls,g
if __name__=='__main__':
 import sys
 random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 2)
 out=[]
 for r in run(*map(int,sys.argv[2:])):
  out.append(r)
  pickle.dump(out,open('hit'+str(sys.argv[1])+'.pkl','wb'))
  if len(out)>=10:break
