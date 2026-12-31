import itertools as it
from collections import Counter,defaultdict
import random, math, pickle, functools
duos=list(it.combinations_with_replacement('xyzw',2))
A=[''.join(k) for k in duos]
C=[''.join(k) for k in it.combinations_with_replacement('xyzw',3)]
def mult():
 d={0:Counter({():1})}
 for v in 'xyzw':
  e=defaultdict(Counter)
  for i,a in enumerate(A):
   row=C.index(''.join(sorted(v+a,key='xyzw'.index)))
   for m,B in d.items():
    if m&(1<<row): continue
    sign=(-1)**((m>>row).bit_count())
    p=e[m|(1<<row)]
    for t,s in B.items():
     p[tuple(sorted(t+(i,)))]+=sign*s
  d={k:{t:s for t,s in p.items() if s} for k,p in e.items() if any(p.values())}
 return d
@functools.lru_cache(None)
def clean(p):
 t=tuple(sorted((k,v) for k,v in p if v))
 if len(t)<2: return ()
 gcd=Counter(t[0][0])
 for k,v in t[1:]:
  gcd &= Counter(k)
 f=functools.reduce(math.gcd,(v for k,v in t))*(1 if t[0][1]>0 else -1)
 if not gcd: return tuple((k,v//f) for k,v in t)
 return tuple(sorted((tuple((Counter(k)-gcd).elements()),v//f) for k,v in t))
def show(p):return ' '.join(('%+d'%v)+''.join(A[x] for x in k) for k,v in p)
def listrows(m):return ','.join(r for i,r in enumerate(C) if (m>>i)&1)
def candidates(weights):
 d=mult()
 rr=[(m,p) for m,p in d.items()]
 f=defaultdict(list)
 for m,p in rr:
  for t,s in p.items():f[t].append((m,s))
 found=set()
 res={}
 for t in sorted(f,key=lambda l:sum(weights[i] for i in l)):
  cur={}
  for m,s in f[t]:
   # all row sets
   inv=[(m>>(i+1)).bit_count() for i in range(len(C))]
   sgn = [(-1)**sum(inv[i] for i in range(20) if (n>>i)&1) for n,p in []]
   for n,p in rr:
    if (m&n) or ((n|m) in found):continue
    sign=s*(-1)**sum(inv[i] for i in range(20) if (n>>i)&1)
    if (m|n) not in cur:cur[m|n]=(p,sign)
    else:
     a,e=cur[m|n]
     cp=Counter({k:e*v for k,v in a.items()})
     for k,v in p.items():cp[k]+=sign*v
     cur[m|n]=(cp,1)
  for a,(p,s) in cur.items():
   if any(p.values()):
    found.add(a)
    q=clean(tuple(p.items()))
    if q:res.setdefault(q,(a,t))
 print('maximal',len(found),'reduced polynomials',len(res),flush=True)
 return res
if __name__=='__main__':
 d=mult()
 print(A,C,len(d),len(set(clean(tuple(p.items())) for p in d.values())),flush=True)
 random.seed(42)
 weights=[0]+[random.randrange(10000000,100000000) for i in range(9)]
 print(weights)
 res=candidates(weights)
 pickle.dump(res,open('first.pkl','wb'))
 print(Counter(map(len,res)))
 for p,(a,t) in list(res.items())[:20]:
  print(show(p),listrows(a),[A[i] for i in t])
