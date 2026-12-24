from large import *
from qt import DomainMatrix
from itertools import combinations
from functools import lru_cache
@lru_cache(None)
def basis(theta):
    Z,Y,W,b,c=s.symbols('z Y W b c')
    mono=[(i,j,k) for i in range(5) for j in range(5-i) for k in range(5-i-j)]
    columns=[s.Poly(Z**i*(Z**3+b)**j*(Z**4+(s.Rational(3,2)*Z-theta)*b+c)**k,Z,b,c) for i,j,k in mono]
    M=DomainMatrix.from_list([[QQ.convert(col.coeff_monomial((k,i,0))) for col in columns] for k in range(17) for i in range(2)],QQ)
    N=M.nullspace().to_Matrix()
    out=[]
    for row in N.tolist():
        f=sum(a*c for a,c in zip(row,columns) if a)
        def co(i,j):
            return sum(R.one*QQ.convert(n)*z**p for (p,q,r),n in f.terms() if (q,r)==(i,j))
        out.append((co(0,1),co(2,0),co(1,1),co(3,0)))
    return out
def mat(theta,A,B,F,G,norm=True):
    v2=[a*F+b*A for a,b,c,d in basis(theta)]
    v3=[a*G+c*F*A*B+d*A*A*B for a,b,c,d in basis(theta)]
    def rows(v):
        m=max(k[0] for q in v for k in q)
        return [[coeff(q,d) for q in v] for d in range(m+1)]
    r2,r3=rows(v2),rows(v3)
    def reduce(l):
        count=0
        while True:
            j0=None
            for i,row in enumerate(l):
                for j,q in enumerate(row):
                    if q and q.is_ground:
                        j0=j
                        break
                if j0 is not None: break
            if j0 is None: break
            pivot=l.pop(i)
            j=j0
            if len(pivot)==1: return [[]],count+1
            p=pivot.pop(j)
            for row in l:
                q=row.pop(j)
                if q:
                    for i,r0 in enumerate(pivot):
                        row[i]-=q*r0/p.LC
            count+=1
        return [row for row in l if any(row)],count
    if norm:
        red,k=reduce(r2)
        length=len(red[0]) if red else 8-k
        print('q2',len(red),'x',length)
        if length==len(red) and length:
            U=s.Matrix([[c.as_expr() for c in row] for row in red])
            pass
        r2=rows(v2)
        red,k=reduce(r2+r3)
        length=len(red[0]) if red else 8-k
        print('q3',len(red),'x',length)
        return red
    return r2,r3
def m2matrix(M):
    return 'matrix{'+','.join('{'+','.join(m2(b) for b in a)+'}' for a in M)+'}'
def results(theta,aa,bb,chart=0):
    A,used,res=choices(theta,aa,chart)
    B=bform([w,t,m,n][:bb+1])
    info=graph(theta,A,B,R.one,aa,bb,0)
    F,G,H,J=[v[0] for v in info]
    M=mat(theta,A,B,F,G)
    name=prefix(theta,aa,bb,chart=chart)
    with open(name+'_qm.txt','w') as out: out.write('N='+m2matrix(M)+'\n')
