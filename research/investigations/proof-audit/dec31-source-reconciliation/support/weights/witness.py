import sympy as S
from itertools import combinations, combinations_with_replacement
M=[''.join(m) for m in combinations_with_replacement("xyzw",2)]
F=S.symbols(' '.join('f'+m for m in M)); G=S.symbols(' '.join('g'+m for m in M))
wf=(0,95822412,24942603,13356886,46913810,42868828,39958838,28728463,23756669,83197857)
wg=(73456,19193,0,0,20851,0,0,0,0,0)
def rows(idx):
    T=S.zeros(8,8)
    for i in range(10):
        for j in range(4):
            m=''.join(sorted((M[i]+"xyzw"[j]),key="xyzw".index))
            if m in idx:
                T[idx.index(m),j]=F[i]
                T[idx.index(m),4+j]=G[i]
    return T
for target in ['xxx xxy xxz xxw xyz xzz xzw xww','xxx xxy xxz xxw xyz xzz yzw zww','xxy xyw xzw xww yyz yyw yzw zww']:
    T=rows(target.split())
    coeff={}; wgmin={}
    for A in combinations(range(8),4):
        B=[i for i in range(8) if i not in A]
        L=T[list(A),:4].det(method='berkowitz')
        R=T[B,4:].det(method='berkowitz')
        if L==0 or R==0: continue
        for m,v in S.Poly(L,*F).terms():
            wt=sum(a*b for a,b in zip(m,wf))
            sign=(-1)**sum(A)
            coeff[wt]=coeff.get(wt,0)+sign*v*S.prod(x**e for x,e in zip(F,m))*R
            wgmin.setdefault(wt,[]).append((A,sign*v,S.factor(R)))
    lo=min(k for k in coeff if S.expand(coeff[k]))
    print('Row set',target)
    print(lo,wgmin[lo],S.factor(coeff[lo]))
    grouped={}
    for m,v in S.Poly(coeff[lo],*G).terms():
        wt=sum(a*b for a,b in zip(m,wg))
        grouped[wt]=grouped.get(wt,0)+v*S.prod(x**e for x,e in zip(G,m))
    print(min(grouped),S.factor(grouped[min(grouped)]))
