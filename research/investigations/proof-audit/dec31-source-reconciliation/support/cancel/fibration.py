from swap import *
def byu(rs):
 groups=lead(rs,gs)
 U=s.Symbol('u')
 out=set()
 items=[]
 for r in groups:
  t=defaultdict(int)
  for mon,k in r:
   key=tuple(mon.count(i) for i in [A.index(y) for y in ['xy','yz','ww']])
   t[key]+=k*U**mon.count(A.index('xz'))
  p=s.gcd_list(list(t.values()))
  if p.has(U) and s.factor(p) not in out:
   print('potential',s.factor(p),show(r),groups[r][0])
   items.append((r,groups[r][0]));out.add(s.factor(p))
 return out
for P in 'TP':
 print(P)
 ps=pickle.load(open('swap'+P+'.pkl','rb'))
 byu(ps)
 print(len(ps),len(lead(ps,gs)))
