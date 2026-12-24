"""Degree four D2, no excess. Two curve specializations of the 10 by 4 test."""
from bires import *
from rank43 import subst
def lincombine(q,LR):
    return subst(q,{w:LR[0],t:LR[1],m:LR[2],n:LR[3]})
def collect3(q):
    out=[R.zero]*4
    for k,c in q.items():
        i,j=k[6],k[7]
        assert i+j==3
        out[j]+=c*x**k[2]*y**k[3]
    return out
def readI(line):
    return [parse(q) for q in line.partition('=ideal(')[2].rstrip(')').split(',')]
def rawmatrix():
    lines=open("m43.m2").read().splitlines()
    L,Q,C=[readI(lines[j]) for j in (1,2,3)]
    D=readI(open("m43_det.txt").read().strip())
    vars0=[w,t,m,n]
    M=[[q.diff(c) for c in vars0] for q in L]
    i,j=1,2
    delta=M[0][i]*M[1][j]-M[1][i]*M[0][j]
    lhs=[a[0]*w+a[3]*t for a in M]
    LR=[w*delta,M[0][j]*lhs[1]-M[1][j]*lhs[0],M[1][i]*lhs[0]-M[0][i]*lhs[1],t*delta]
    assert not any(lincombine(q,LR) for q in L)
    rows=[lincombine(q,LR)*v for q in Q for v in (w,t)]+[lincombine(q,LR) for q in C+D]
    return [collect3(q) for q in rows]
def specialize(M,branch):
    print('branch',branch,flush=True)
    if not branch:
        N=[[subst(q,{x:-2*y-6}) for q in row] for row in M]
        C=x+2*y+6
    else:
        C=x**2-2*x*y+4*y**2-24*y+48
        N=[[q.div(C)[1] for q in row] for row in M]
    gc=R.zero
    for idx in [(0,1,2,6),(0,2,4,7),(0,1,5,8),(0,2,6,7),(0,3,8,9),(2,3,5,9),(3,5,7,9),(4,5,6,8),(6,7,8,9)]:
        q=minor([N[i] for i in idx])
        if branch:
            u=q.div(C)[1]
            q=(u*subst(u,{x:2*y-x})).div(C)[1]
        if not q:continue
        gc=gc.gcd(integer(q))
        print(idx,max(k[3] for k in q),max(k[3] for k in gc),flush=True)
    print(s.factor(gc.as_expr()),flush=True)
    assert gc
    with open('curve%d.txt'%branch,'w') as f:f.write(m2(gc)+'\n')
if __name__=='__main__':
    M=rawmatrix()
    for i in (0,1):specialize(M,i)
