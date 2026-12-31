from searchF import *
def allG(hg,lf):
 # full grouping by F monomials without restricting to any weight
 d=mult()
 rr=[(m,p) for m,p in d.items()]
 f=defaultdict(list)
 for m,p in rr:
  for t,s in p.items():f[t].append((m,s))
 res={}
 count=0
 for t in f:
  if lf<4 and len(set(t))>lf:continue
  cur={}
  for m,s in f[t]:
   inv=sum(1<<i for i in range(20) if (m>>(i+1)).bit_count()%2)
   for n,p in rr:
    if m&n:continue
    sign=-s if (inv&n).bit_count()%2 else s
    if (m|n) not in cur:cur[m|n]=(p,sign)
    else:
     a,e=cur[m|n]
     cp={k:e*v for k,v in a.items()}
     for k,v in p.items():cp[k]=cp.get(k,0)+sign*v
     cur[m|n]=(cp,1)
  for a,(p,s) in cur.items():
   count+=1
   pp=clean(tuple(p.items()))
   if pp:res.setdefault(pp,(a,t))
 print('total',count,'polys',len(res),flush=True)
 r=test2(res,hg)
 z={q:a for q,a in r.items() if not sum(evvar(k,J)*d for k,d in q)}
 print('tied',len(r),'vanish',len(z),flush=True)
 for q,a in z.items():
  print(show(q),coord_m([a]))
 return res,r,z
if __name__=='__main__':
 res,r,z=allG([25,1,0,0,5,0,0,0,0,0],4)
 pickle.dump(res,open('possible.pkl','wb'))
