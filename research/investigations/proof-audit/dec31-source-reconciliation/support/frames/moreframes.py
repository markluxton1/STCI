from extpairs import *
from collections import Counter
B=C2.subs(dict(zip([u,v,w],[7,19,47])))
n=0
sel=Counter()
new=defaultdict(list)
subs={A[x]:C[x] for x in labels}
for i,j in combinations(range(11),2):
 for k in range(11):
  def six(M):
   return [(M[i,a]*M[j,b]-M[i,b]*M[j,a])*S.prod(M[k,m] for m in II if m not in (a,b)) for a,b in ed]
  vals0=six(B)
  for r,s in combinations(range(6),2):
   for sign in (1,-1):
    n+=1
    if vals0[r]+sign*vals0[s]:continue
    vals1=six(C2)
    if S.expand(vals1[r]+sign*vals1[s]):continue
    ff=six(T2)
    P=ff[r]+sign*ff[s]
    if not S.expand(P):sel['ident']+=1;continue
    for g,m in S.factor_list(P)[1]:
     if S.expand(g.subs(subs)):continue
     sel[g]+=1; new[g].append((i,j,k,r,s,sign))
print(n)
for h,m in sel.items():print(m,h,new[h][:1])
