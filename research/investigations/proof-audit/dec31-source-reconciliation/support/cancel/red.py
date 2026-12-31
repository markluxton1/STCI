from mon import *
import sympy as s
res=pickle.load(open('first.pkl','rb'))
def red(g,rs=res):
 pset={}
 for p,(a,t) in rs.items():
  arr=[sum(g[i] for i in m) for m,v in p]
  if arr.count(min(arr))<=1: continue
  q=clean(tuple(k for i,k in enumerate(p) if arr[i]==min(arr)))
  if q:pset.setdefault(q,(a,t,p))
 return pset
def gen(w):
 return [random.randrange(100000,999999)*w.get(n,0) for n in A]
u,v,w,l,r,q=s.symbols('u v w l r q')
def ss(p,variables=[u,1,1,l,v,1,r,w,q,1]):
 return sum(c*math.prod(variables[i] for i in k) for k,c in p)
if __name__=='__main__':
 random.seed(107)
 for gs in [gen({'xw':1,'yw':1,'zw':1,'ww':1}), gen({'xw':-1,'yw':1,'zw':-1,'ww':1}), gen({'xw':-1,'yw':-1,'zw':-1,'ww':-1}),gen({'xx':1,'xw':1,'ww':1})]:
  ps=red(gs)
  print(gs,len(ps))
  print(*[str(s.factor(ss(p))) for p in ps],sep='; ')
