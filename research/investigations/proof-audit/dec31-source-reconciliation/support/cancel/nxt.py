from new import *
def findnext(pts,P,exps,V):
 n=len(pts[0])
 for z in range(0,len(pts),15000):
  pp=pts[z:z+15000]
  m,C=table(pp,exps,V)
  zero=C==0
  mask=zero[:,(V!=0).sum(axis=1)>=3].any(axis=1)
  if not mask.any():continue
  unpack=np.packbits(zero[mask],axis=-1)
  l,ind=np.unique(unpack.view(np.dtype((np.void,unpack.dtype.itemsize*unpack.shape[1]))),return_index=True)
  take=np.nonzero(mask)[0][ind]
  keys=zero[take]
  for j in np.unique(keys.sum(axis=1)):
   t=take[keys.sum(axis=1)==j]
   if len(t)==0:continue
   idx=np.nonzero(zero[t])[1].reshape(len(t),j)
   sel=V[idx]
   grads=(sel*m[t,None,:])@exps
   mat=grads.astype(np.float64)
   cand=np.nonzero((np.linalg.matrix_rank(mat)==min(j,n)-1) & (mat!=0).any(axis=2).all(axis=1))[0]
   for i in cand:
    g=grads[i];r=min(j,n)-1
    y0s=np.linalg.svd(g.T)[2][r:];y1=np.linalg.svd(g)[2][r:]
    for y0 in y0s:
     H=exps.T@np.diag(y0@(sel[i]*m[t[i]]))@exps
     if np.abs(y1@H@y1.T).max()>0.00001:break
    else:continue
    yield [Fr(*p) for p in pp[t[i]]], [P[k] for k in idx[i]],g
def search(key='init0',seed=8,size=7,ms=4,nr=100,x0=0):
 t,p,ch=pickle.load(open(key+'.pkl','rb'))
 rs=t|p|ch
 random.seed(seed)
 pts=mkpts(size-4,ms)
 out=[];seen=set()
 for j in range(nr):
  s0=random.sample([v for v in A if v!=A[x0]],size)
  fs=var_basis(s0)
  if len(fs)!=size-4:continue
  oth=[v for v in A if v not in s0]
  random.shuffle(oth)
  gs=[0 if k in s0 else random.choice([1,-1])*5**oth.index(k) for k in A]
  ps=lead(rs,gs)
  if len(ps)<1:continue
  P,exps,V=compute(ps,fs)
  for pt,ls,g in findnext(pts,P,exps,V):
   if tuple(ls) in seen: continue
   seen.add(tuple(ls))
   print('hit',j,gs,[A[i] for i in fs],pt, [show(z) for z in ls],g,flush=True)
   out.append((gs,fs,pt,ls,g))
   pickle.dump(out,open('nh'+str(seed)+'.pkl','wb'))
   if len(out)>12:return
if __name__=='__main__':search(sys.argv[1],*map(int,sys.argv[2:]))
