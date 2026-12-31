from ff import *
u,v,h=s.symbols('u v h')
from functools import lru_cache
@lru_cache(maxsize=None)
def poss(r):
 t=defaultdict(int)
 for mon,k in r:
  t[mon.count(1)]+=k*u**mon.count(2)*v**mon.count(5)*h**mon.count(9)
 p=s.gcd_list(list(t.values()))
 return tuple(i for i,n in s.factor_list(p)[1] if i not in (u,v,h))
def cand2(poly):
 nz=[(t,v0) for t,v0 in poly if v0]
 if not nz:return None
 y=min(sum(gs[i] for i in t) for t,v0 in nz)
 low=[(t,v0) for t,v0 in nz if sum(gs[i] for i in t)==y]
 if len(low)<=1:return ()
 return poss(clean(tuple(low)))
def full2(p):
 q=defaultdict(int)
 for (f,g),t in p.items():
  if t and 0 not in g and 1 not in f:q[(f,tuple(i for i in g if i in (1,4)))]+=t*u**g.count(2)*v**g.count(5)*h**g.count(9)
 return [z for z in q.values() if z!=0]
def tester(T=True):
 m.WF=fw;m.f_groups.cache_clear();m.classify=cand2
 if T:
  for k,r in m.nonzero_minors(tuple('xyzw'),tuple('xyzw')):
   if r:yield ' '.join(q for j,q in enumerate(m.D) if k>>j&1),r,fterms(k)
 else:
  for n in range(2,5):
   for C in it.combinations(range(4),n):
    for row in it.combinations(it.product(range(10),range(4)),n):
     p=prodij(row,C)
     w=initp(p,fw)
     if not w:continue
     r=cand2(w)
     if r:yield (row,C),r,p
def investigate(T):
 st=Counter();dt=Counter();cases={}
 for k,r,pp in tester(T):
  st.update(r)
  z0=full2(pp)
  assert z0
  for x in r:
   w=s.Poly(x,u,v,h)
   if all(s.Poly(y,u,v,h).rem(w).is_zero for y in z0):
    dt[x]+=1;cases.setdefault(x,k)
 print('potentials',st,flush=True)
 print('successes',dt,cases,flush=True)
if __name__=='__main__':investigate(sys.argv[1]=='T')
