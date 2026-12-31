from math import comb
from fractions import Fraction
# A_n^* decomposes by transverse degree j. At endpoint zero
# the jth vector is (1,r,...,r^j), at infinity reversed.
# Column exponent k, coordinate h in 0..j, variable a_{h,l}, 0<=l<=k.
# Jet precision greater than k+j means the equalities are polynomial identities.
# Compute rational ranks by identifying equal variables and killing those
# forced zero. Calculate both endpoint evaluation ranks.
def degree_rank(j,k,N):
    dead=(-1,-1)
    par={(h,l):(h,l) for h in range(j+1) for l in range(k+1)}
    par[dead]=dead
    def rt(a):
        while par[a]!=a:
            par[a]=par[par[a]]; a=par[a]
        return a
    def eq(a,b):
        par[rt(a)]=rt(b)
    for l in range(N):
        for h in range(1,j+1):
            eq((h,l) if l<=k else dead, (0,l-h) if 0<=l-h<=k else dead)
            eq((j-h,k-l) if l<=k else dead, (j,k-l+h) if 0<=l-h<=k else dead)
    return (int(rt((0,0))!=rt(dead)),int(rt((j,k))!=rt(dead)))
for n,N in [(8,53),(15,300)]:
    ranks=[tuple(map(sum,zip(*(degree_rank(j,k,N) for j in range(n))))) for k in range(n)]
    beta=[next(k for k,r in enumerate(ranks) if min(r)>=j) for j in range(1,n+1)]
    assert beta==list(range(n))
    print(n,N,ranks,beta,sum(beta))
for a in range(5,80):
    for b in range(a,85):
        if (a*b)%4: continue
        m=a*b//4; n=m-1; chi=a*b*(4-a-b)//2+4*(a+b)-15
        h=[sum(1 for i in range(a) if 0<=k-i<b) for k in range(a+b-1)]
        for i,delta in enumerate([1,2,1],1): h[-i]-=delta
        assert sum(h)==4*n and sum((1-i)*v for i,v in enumerate(h))==chi-1
        assert n-chi==(m-2)*(2*(a+b)-7)
        assert 4*n*(n-1)-(n-chi)==(m-2)*(a*b-2*(a+b)+3)
        if a==b==6: print('sextic',h,chi)
