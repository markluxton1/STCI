from inspectn import *
from fvar import F1,F2,F3
def rankcontrol(seed,i,key):
 x,gv,ks,bs=getd(seed,i,key)
 gs,fs,pt,ls,g=x
 fw=m.WF if key=='init0' else [-5**(12-[0,F1,F2,F3][int(key[-1])].index(r)) for r in A]
 k0=s.Matrix(g).nullspace()[0]
 va=s.symbols('a b c d e')
 vv=gv.copy()
 for j,z in zip(fs,va):vv[j]=z
 ps=set()
 for wt0,group,k,l,W,cols,h in checkall(coords(2),fw,gs,[1]*10,gv):
  Z=W.row_join(cols*h)
  for z in Z.T.nullspace():
   p=s.expand(sum(a*math.prod(vv[j] for j in t[1]) for a,t in zip(z.T*cols,l)))
   if p!=0:
    d=sum(y*vv[j]*p.diff(vv[j]) for y,j in zip(k0,fs)).subs(dict(zip(va,gvv:= [gv[j] for j in fs])))
    ps.add((str(s.factor(p)),d))
 print('extra',ps)
if __name__=='__main__':
 for seed in map(int,sys.argv[1:]):
  if os.path.exists('nh'+str(seed)+'.pkl'):
   for i in range(len(pickle.load(open('nh'+str(seed)+'.pkl','rb')))):rankcontrol(seed,i,'init'+str(max(0,seed-10)))
