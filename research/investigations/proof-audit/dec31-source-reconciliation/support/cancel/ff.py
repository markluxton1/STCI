from fibration import *
def fterms(k):
 col=('x','y','z','w')
 p=Counter()
 for ff,tt in m.exterior(col).items():
  if ff|k!=k:continue
  sign=(-1)**sum(m.odd_crossings(ff,1<<j) for j in range(20) if k>>j&1 and not ff>>j&1)
  for f1,x in tt.items():
   for g1,y in m.exterior(col).get(ff^k,{}).items():
    if 0 not in g1 and 1 not in f1:p[f1,g1]+=sign*x*y
 return p
def full(u0,k):
 q=Counter()
 for (f,g),v in fterms(k).items():
  if v:q[(f,tuple(i for i in g if i in (1,4,5,9)))]+=v*u0**g.count(2)
 return any(q.values())
def cand(poly):
 nz=[(t,v) for t,v in poly if v]
 if not nz:return None
 y=min(sum(gs[i] for i in t) for t,v in nz)
 low=[(t,v) for t,v in nz if sum(gs[i] for i in t)==y]
 if len(low)<=1:return ()
 out=[]
 for u0 in (1,-1,Fr(1,2),2):
  q=Counter()
  for g,v in low:q[tuple(i for i in g if i in (1,4,5,9))]+=v*u0**g.count(2)
  if not any(q.values()):out.append(u0)
 return tuple(out)
if __name__=='__main__':
 m.WF=fw;m.f_groups.cache_clear();m.classify=cand
 t=Counter();candcase=Counter()
 for k,r in m.nonzero_minors(tuple('xyzw'),tuple('xyzw')):
  for u0 in r:
   candcase[u0]+=1
   if not full(u0,k):
    t[u0]+=1
    if t[u0]<4:print('force',u0,' '.join(q for j,q in enumerate(m.D) if k>>j&1))
 print(t,candcase)
