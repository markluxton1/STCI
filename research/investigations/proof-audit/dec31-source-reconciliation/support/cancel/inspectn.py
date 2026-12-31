from nxt import *
def getd(seed,i,key='init0',maximal=True):
 x=pickle.load(open('nh'+str(seed)+'.pkl','rb'))[i]
 gs,fs,pt,ls,g=x
 gv=[1]*10
 for j,v in zip(fs,pt):gv[j]=Fr(int(v.numerator),int(v.denominator))
 t,p,ch=pickle.load(open(key+'.pkl','rb'))
 if maximal:t={r:v for r,v in t.items() if len(v[1])+len(v[2])==8}
 bs=[lead(w,gs) for w in (t,p,ch)]
 ks={r:''.join(a for a,w in zip('TPC',bs) if r in w) for r in ls if any(r in w for w in bs)}
 print(seed,i,' '.join('%s:%s'%(A[j],v) for j,v in zip(fs,pt)),'gw',' '.join('%s:%s'%(A[j],v) for j,v in enumerate(gs) if v),len(ks),len(ls),''.join(ks.values()),'rk',s.Matrix([list(h) for r,h in zip(ls,g) if r in ks]).rank(), 'ker',s.Matrix(g).nullspace()[0].T)
 return x,gv,ks,bs
def dispn(seed,i,key='init0',maximal=True):
 from fvar import F1,F2,F3
 fw=m.WF if key=="init0" else [-5**(12-[0,F1,F2,F3][int(key[-1])].index(r)) for r in A]
 x,gv,ks,bs=getd(seed,i,key,maximal)
 gs,fs,pt,ls,g=x
 va=s.symbols('A B C D E F G')
 vv=gv.copy()
 for j,z in zip(fs,va):vv[j]=z
 for r,h in zip(ls,g):
  ss=s.factor(sum(math.prod(vv[i] for i in mon)*coef for mon,coef in r))
  print(ks.get(r,'-'),ss,[(w[r][0]) for w in bs if r in w])
 print('allChow',len(checkall(coords(2),fw,gs,[1]*10,gv)))
if __name__=='__main__':
 for seed in map(int,sys.argv[1:]):
  if os.path.exists('nh'+str(seed)+'.pkl'):
   for i in range(len(pickle.load(open('nh'+str(seed)+'.pkl','rb')))): getd(seed,i,'init'+str(max(0,seed-10)))
