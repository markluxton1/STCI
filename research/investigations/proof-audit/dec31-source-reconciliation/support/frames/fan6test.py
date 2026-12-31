from itertools import combinations
import numpy as np
I=range(6)
pairs=list(combinations(I,2))
def match(L):
    if not L:
        yield frozenset()
        return
    for k in L[1:]:
        for rest in match(tuple(x for x in L if x not in (L[0],k))):
            yield rest | {(L[0],k)}
M=list(match(tuple(I)))
D=[set((0,)+a) for a in combinations(range(1,6),2)]
v=np.array([[int((i in d)==(j in d)) for (i,j) in pairs] for d in D])
w=np.array([[int(p not in m) for p in pairs] for m in M])
t=np.concatenate([v,w])
C=[]
for p in pairs:
    e=[i+10 for i,m in enumerate(M) if p in m]
    C.append(tuple(e))
    for f,g in combinations(e,2):
        for k in range(10):
            if np.all(v[k]<=w[f-10]) and np.all(v[k]<=w[g-10]):
                C.append((k,f,g))
print(len(C),len(set(C)),'maximal cones')
print(np.unique(v@v.T),np.linalg.matrix_rank(t))
for c in C:
    cs=t[list(c)]
    assert min(abs(round(np.linalg.det(cs[:,s]))) for s in combinations(range(15),3) if abs(np.linalg.det(cs[:,s]))>.5)==1
print('smooth')
from collections import Counter
ranks=Counter()
bad=[]
for c,d in combinations(C,2):
    common=tuple(set(c)&set(d))
    l=list(set(c)-set(d))
    r=list(set(d)-set(c))
    mat=np.concatenate([t[l],-t[r],t[list(common)]])
    a,b,z=np.linalg.svd(mat)
    rk=(b>1e-6).sum()
    n=len(mat)-rk
    ranks[n]+=1
    if n==0: continue
    if n==1:
        s=a[:len(r)+len(l),-1]
        if s.min() < -1e-7 and s.max() > 1e-7: continue
    bad.append((c,d,n))
print(ranks,len(bad),bad[:4])
