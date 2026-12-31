from collections import Counter,defaultdict
from itertools import combinations,combinations_with_replacement
from math import prod
from functools import lru_cache
names='xyzw'
Q=[''.join(q) for q in combinations_with_replacement(names,2)]
D=[''.join(d) for d in combinations_with_replacement(names,3)]
forder='xx xw zw xz zz yw yz yy ww xy'.split()
gorder='xx yy xy'.split()
fw=[-5**(12-forder.index(q)) for q in Q]
gw=[5**(2-gorder.index(q)) if q in gorder else 0 for q in Q]
value=[12,12,24,12,12,-16,12,12,12,3]
def bitrow(v,q):
 return 1 << D.index(''.join(sorted(v+q,key=names.index)))
def minus(mask,b):
 return ((mask//(b<<1)).bit_count()%2)
@lru_cache(None)
def block(cols):
 if not cols:return {0:{():1}}
 x=cols[-1]
 result=defaultdict(Counter)
 for j,q in enumerate(Q):
  b=bitrow(x,q)
  for m,d in block(cols[:-1]).items():
   if m&b:continue
   s=1-2*minus(m,b)
   a=result[m|b]
   for term,c in d.items():a[tuple(sorted(term+(j,)))]+=s*c
 return {m:{t:s for t,s in d.items() if s} for m,d in result.items() if any(d.values())}
@lru_cache(None)
def fparts(cols):
 terms=defaultdict(list)
 for m,p in block(cols).items():
  flip=sum(1<<k for k in range(20) if minus(m,1<<k))
  for t,c in p.items():terms[t].append((m,c,flip))
 return sorted(terms.items(),key=lambda r:sum(fw[j] for j in r[0]))
@lru_cache(None)
def light(p):
 p=[(t,a) for t,a in p if a]
 if not p:return None
 w=min(sum(gw[i] for i in t) for t,a in p)
 p=[(t,a) for t,a in p if sum(gw[i] for i in t)==w]
 if len(p)==1:return 0
 if sum(a*prod(value[i] for i in t) for t,a in p):return 1
 pp=sorted(((t.count(2),t.count(5),t.count(9)),a) for t,a in p)
 off=list(map(min,zip(*(e for e,a in pp))))
 return tuple((tuple(e[i]-off[i] for i in range(3)),a/pp[0][1]) for e,a in pp)
def wedges(cf,cg):
 done=set()
 rr=block(cg)
 for t,rows in fparts(cf):
  temp={}
  for m,c,flip in rows:
   for n,p in rr.items():
    if m&n or m|n in done:continue
    r=m|n
    sign=c if (n&flip).bit_count()%2==0 else -c
    if r in temp:
     a,d=temp[r]; b={t0:x*d for t0,x in a.items()}
     for t0,x in p.items():b[t0]=b.get(t0,0)+x*sign
     temp[r]=(b,1)
    else:temp[r]=(p,sign)
  for r,(p,sign) in temp.items():
   test=light(tuple(p.items()))
   if test is not None:
    done.add(r)
    yield test, (r,t,p)
def nameset(mask):
 return ' '.join(q for i,q in enumerate(D) if mask>>i&1)
if __name__=='__main__':
 n=0; data=Counter()
 for size in reversed(range(1,9)):
  nums=Counter()
  for i in range(max(size-4,0),min(4,size)+1):
   for cf in combinations(names,i):
    for cg in combinations(names,size-i):
     for t,(r,m,p) in wedges(cf,cg):
      nums[t]+=1
      if t not in (0,1) and t not in data:
       print('first',cf,cg,t,nameset(r),' '.join(Q[i] for i in m),p,flush=True); data[t]=1
  print(size,sum(nums.values()),nums,flush=True);n+=sum(nums.values())
 print('total',n)
