"""Low-degree actual equation dimensions by direct generic chart substitution."""
from large import *
from functools import lru_cache
from sympy.polys.matrices import DomainMatrix
def chart_dims(theta,A,B,data,d=4,n=4,print_forms=False):
    F,G,H,J=[item[0] for item in data]
    # y scaled by A*B, m columns become polynomial by this scaling
    N=[R.zero]*n
    X2=[z**3,A*B]+[R.zero]*(n-2)
    X3=[z**4,(QQ(3,2)*z-theta)*A*B,A*B**2*F,A*B**2*G,A*B**2*H,A*B**2*J][:n]
    @lru_cache(None)
    def c(j,k):
        if j+k==0:return [R.one]+[R.zero]*(n-1)
        if j: l=c(j-1,k); q=X2
        else: l=c(j,k-1);q=X3
        return [sum(l[a]*q[b-a] for a in range(b+1)) for b in range(n)]
    cols=[]
    mono=[]
    for i in range(d+1):
        for j in range(d+1-i):
            for k in range(d+1-i-j):
                q={(a,idx[0]+i):val for a,p in enumerate(c(j,k)) for idx,val in p.items()}
                cols.append(q)
                mono.append((i,j,k))
    rows=sorted(set().union(*(set(c) for c in cols)))
    M=DomainMatrix.from_list([[q.get(idx,QQ(0)) for q in cols] for idx in rows],QQ)
    N=M.nullspace()
    print('chart dims',d,n,'=',len(cols)-M.rank())
    if print_forms:
        Z,Y,W=s.symbols('Z Y W')
        for row in N.to_Matrix().tolist():
            print(s.factor(sum(q*Z**i*Y**j*W**k for q,(i,j,k) in zip(row,mono))))
    return N
