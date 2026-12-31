from inspectn import *
from fvar import F3
fw=[-5**(12-F3.index(k)) for k in A]
(gs,fs,pt,ls,g),gv,ks,bs=getd(13,0,'init3')
def stat(t):
 seq=lead(t,gs)
 va=s.symbols('a b c')
 vv=gv.copy()
 for j,z in zip(fs,va):vv[j]=z
 for r in seq:
  if sum(math.prod(gv[i] for i in mon)*coef for mon,coef in r)==0:
   ss=s.factor(sum(math.prod(vv[i] for i in mon)*coef for mon,coef in r))
   print(show(r),ss,seq[r][0],flush=True)
if __name__=='__main__':
 for wt0,group,k,l,W,cols,h in checkall(coords(2),fw,gs,[1]*10,gv): print(wt0,group,k,l,W,cols,h)
 for r in ls:
  print(show(r))
  if r in bs[0]: print(' '.join(q for j,q in enumerate(m.D) if bs[0][r][0][0]>>j&1))
 for w in bs:
  print('size',len(w))
 print('starting mixed',flush=True)
 pd=calcP(fw,4);pickle.dump(pd,open('polar3.pkl','wb'));stat(pd)
