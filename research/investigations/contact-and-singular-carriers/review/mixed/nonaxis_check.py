"""Independent comparison for endpoint f(0) ≠0. Characteristic zero only."""
from independent_mixed import points
from math import factorial
from sympy import expand, Matrix, symbols, QQ, Rational, groebner

# Sort by degree, descending. Earlier rows are the first free coefficients.
idx=sorted([(i,j) for j in range(5) for i in range(9-2*j)],key=lambda a:(-sum(a),-a[0]))
def A(r):
    return Matrix([[u**i*v**j for i,j in idx] for u,v in points(r)])

def kernels(r):
    B=A(r).nullspace()
    K,c=Matrix.hstack(*B).T.rref()
    return [dict(zip(idx,K.row(i))) for i in range(K.rows)], [idx[j] for j in c]

def affine(P,coeff):
    return {ij:sum(a*row[ij] for a,row in zip(coeff,P)) for ij in idx}
def schur(C,d):
    # Repeated pure U derivatives at the top normalized coefficient a[d,0]=1.
    assert C[d,0]==1
    S={(i,j):v*factorial(i)*factorial(j) for (i,j),v in C.items() if v}
    assert all(i+j<=d for i,j in S)
    q=[S.get((d-k,0),0) for k in range(d+1)]
    denom=factorial(d)
    inv=[Rational(1,denom)]
    for k in range(1,d+1):
        inv.append(expand(-inv[0]*sum(q[j]*inv[k-j] for j in range(1,k+1))))
    excess=[(i,j) for i,j in idx[::-1] if j>0 and i+j<=d]
    def correction(u,v):
        i,j=u
        k,l=v
        a=[r for r in range(d+1) if (i+r,j) in S]
        b=[s for s in range(d+1) if (k+s,l) in S]
        return expand(S.get((i+k,j+l),0)-sum(S[i+r,j]*S[k+s,l]*inv[r+s-d]
                       for r in a for s in b if r+s>=d))
    return [[correction(u,v) for u in excess] for v in excess]

def check(r):
    B,lead=kernels(r)
    dims=[sum(m) for m in lead]
    assert min(dims)>=6 and max(dims)==8
    assert all(j==0 or (i,j)==(6,1) for i,j in lead)
    # The only degree-six candidates are individual lines with non-pure tops.
    if 6 in dims:
        assert dims.count(6)==1
        q=B[dims.index(6)]
        assert any(q[i,j] for i,j in idx if i+j==6 and j)
    for d in (7,8):
        if (d,0) not in lead:continue
        first=lead.index((d,0))
        if any(v for (i,j),v in B[first].items() if i+j==d and j):
            assert d==7 and (6,1) not in lead
            continue
        chart=B[first:first+1]+[b for b,c in zip(B,lead) if sum(c)<d]
        x=symbols('x:'+str(len(chart)-1))
        C=affine(chart,[1]+list(x))
        E=schur(C,d)
        mixed=[c for (i,j),c in C.items() if j and c]
        if not x:
            if mixed: assert Matrix(E).to_DM().rank()>8-d
            continue
        if d==7:
            eq=[]
            for j,row in enumerate(E):
                for i,F in enumerate(E[:j]):
                    for b,y in enumerate(row):
                        for a in range(b):
                            q=expand(F[a]*y-F[b]*row[a])
                            if q:eq.append(q)
        else:
            eq=[a for row in E for a in row if a!=0]
        if not eq:
            assert not mixed
            continue
        G=groebner(eq,*x,domain=QQ,order='grevlex')
        for c in mixed:
            assert G.reduce(expand(c**4))[1]==0
    projected=sorted(set(a for a,b in points(r)))
    assert len(projected)==[12,11,10,9,9,8,7,7,7,7,7,7,8,8,8,8][r-20]
    print('weight',r,'degree at least',len(projected),'from distinct U points')

if __name__=='__main__':
    for r in range(20,36):check(r)
    print('all rank-at-most-nine solutions depend only on U')
