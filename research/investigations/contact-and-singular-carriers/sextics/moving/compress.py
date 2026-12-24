"""Boundary-layer elimination for the sextic weighted test, Q-domain with parameters c,f."""
import json, math, os
from fractions import Fraction as Rat
from functools import lru_cache
from collections import Counter,defaultdict
from itertools import product
# Sparse linear forms in h=(h0..h49) and c,f. Keys (N,x,y)=h_N c^x f^y.
# L=(1+ct)U+(f+t)V. Q=t^35 P(U,V/t), homogeneous d coefficient U^j t^h.
def addmul(p,q,m=1,x=0,y=0):
    if not q or not m:return
    for (n,a,b),c in q.items():
        term=n,a+x,b+y
        v=p.get(term,0)+c*m
        if v:p[term]=v
        elif term in p:del p[term]
@lru_cache(None)
def powers(k,j,r):
    # [U^j V^(k-j) t^r] L^k
    return [(math.comb(k,j)*math.comb(j,i)*math.comb(k-j,r-i),i,k-j-(r-i))
            for i in range(max(0,r-k+j),min(j,r)+1)]
def lp(d,j,h,layer):
    k=2*d-8
    res={}
    for v in range(max(0,j-k),min(8-d,j)+1):
        for s in range(max(0,h-k),min(30-d-k,h)+1):
            for n,a,b in powers(k,j-v,h-s):
                addmul(res,layer.get((v,s)),n,a,b)
    return res
def make():
    rules={(d,j,h):row for d,j,h,row in json.load(open('rules.json'))}
    records={}
    leftover={}
    coeff={}
    mat=[]
    cnt=0
    for d in range(8,4,-1):
        layer=records[d]={}
        k,bnd,l=2*d-8,4*(8-d),30-d
        # At both boundaries determine the coefficients of the quotient
        # by the unit endpoint coefficient of the appropriate variable.
        for rev in range(2):
            for r in range(bnd):
                for u in range(9-d):
                    h,j,s,v=(l-r,u,l-k-r,u) if rev else (r,d-u,r,8-d-u)
                    row=rules[d,j,h]
                    z={}
                    for ee,a,b,x,y in row:
                        assert ee>d
                        addmul(z,coeff[ee,a,b],Rat(x,y))
                    addmul(z,lp(d,j,h,layer),-1)
                    layer[v,s]=z
        for r in range(bnd,l-k-bnd+1):
            for u in range(9-d):
                layer[u,r]={(cnt,0,0):1}
                cnt+=1
        # Compute all requested coefficients and project back to the allowed lattice
        for j in range(d+1):
            for h in range(l+1):
                coeff[d,j,h]=lp(d,j,h,layer)
        extra=[]
        for j in range(d+1):
            for h in range(l+1):
                if not (d,j,h) in rules:continue
                v=coeff[d,j,h].copy()
                for e,a,b,x,y in rules[d,j,h]:
                    addmul(v,coeff[e,a,b],-Rat(x,y))
                if v:
                    (mat if bnd<=h<=l-bnd else extra).append(v)
        leftover[d]=extra
        print(d,"free",cnt,"rows",len(mat),"extra",len(extra),"terms",sum(map(len,mat)),"deg",max((x+y for row in mat for n,x,y in row),default=-1))
    return mat,records,leftover
def storefile(mat,file):
    print(file, len(mat))
    with open(file,'w') as out:
        for p in mat:
            den=math.lcm(*(w.denominator for w in p.values()))
            row=[(n,x,y,int(w*den)) for (n,x,y),w in p.items()]
            g=math.gcd(*(w for n,x,y,w in row))
            print(len(row),file=out)
            for n,x,y,w in row:print(n,x,y,w//g,file=out)
if __name__=='__main__':
    mat,records,leftover=make()
    storefile(mat,'form.dat')
    storefile([r for d in leftover for r in leftover[d]],'extra.dat')
