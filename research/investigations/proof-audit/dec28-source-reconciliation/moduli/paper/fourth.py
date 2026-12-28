"""Exact coefficients for extending the three primitive triples one step."""
import sympy as sp
from sympy.polys.matrices import DomainMatrix
s,r = sp.symbols("s r")
P = sp.Poly(12*s*s+4*s+3,s,domain=sp.QQ)
EX = [(i,j,k) for j in range(7) for k in range(7-j) for i in range(7-j-k)]
# z=1 and x=r. On the proposed triple y=r^3+V, w=r^4+U+3rV/2,
# U=A*t-T*gamma*t^2, V=B*t+S*gamma*t^2.
def forms(principal):
    if principal:
        A,B,S,T,gam = 1+r,-2-8*r,sp.Rational(4,3),sp.Rational(1,6),96+192*r
    else:
        A,B,S,T,gam = s*r,sp.Integer(1),0,1,0
    assert sp.expand(A*S+B*T-1)==0
    Y = [r**3, B, S*gam, 0]
    W = [r**4, A+3*r*B/2, gam*(-T+3*r*S/2), 0]
    def mul(a,b):
        return [sp.expand(sum(a[i]*b[n-i] for i in range(n+1))) for n in range(4)]
    def powers(p):
        L=[[1,0,0,0]]
        for _ in range(6):
            L.append(mul(L[-1],p))
        return L
    YP,WP = powers(Y),powers(W)
    def col(i,j,k):
        N=i+3*j+4*k
        c=mul(YP[j],WP[k])
        # normal direction delta U=T, delta V=−S, so B*delta U−A*delta V=1
        h=(k*T*r**(N-4) if k else 0) - ((j+sp.Rational(3,2)*k)*S*r**(N-3) if j+k else 0)
        return [sp.expand(q*r**i) for q in c[:3]]+[sp.expand(h),sp.expand(c[3]*r**i)]
    C=[col(*ijk) for ijk in EX]
    L=[]
    for F in zip(*C):
        A = sp.zeros(26,len(EX))
        for j,f in enumerate(F):
            for (i,),c in sp.Poly(f,r).terms(): A[i,j]=c
        L.append(A)
    return L

def split(M):
    return M.subs(s,0),M.diff(s)
def expand_field(M):
    M=M.applyfunc(lambda x:sp.Poly(x,s,domain=sp.QQ).rem(P).as_expr() if x.has(s) else x)
    a,b=split(M)
    assert a+s*b==M
    return a.row_join(-b/4).col_join(b.row_join(a-b/3))
def solve(principal):
    M0,M1,M2,H,C=forms(principal)
    V=sp.Matrix.vstack(M0,M1,M2)
    M=V.col_join(H)
    rhs=sp.zeros(M.rows,2)
    rhs[V.rows,0]=1
    rhs[V.rows+16,1]=1
    if not principal:
        V=expand_field(V)
        M=expand_field(M)
        C=expand_field(C)
        rhs=rhs.col_join(sp.zeros(rhs.rows,2))
    rank=DomainMatrix.from_Matrix(V).rank()
    assert V.cols-rank==27*(1 if principal else 2)
    Z, pivots = DomainMatrix.from_Matrix(M.row_join(rhs)).rref()
    assert max(pivots)<M.cols
    ans=sp.zeros(M.cols,2)
    Z=Z.to_Matrix()
    for i,p in enumerate(pivots):
        ans[p,:]=Z[i,-2:]
    assert M*ans==rhs
    vals=C*ans
    if not principal:
        vals=vals[:26,:]+s*vals[26:,:]
    cl=[-vals[16-i,1] for i in range(1,10)]
    expected=([512,-384,64,0,0,0,4,-6,2] if principal else
              [0,0,0,0,(16*s+12)/27,0,0,0,0])
    assert all(sp.expand(a-b)==0 for a,b in zip(cl,expected))
    print('principal'  if principal else 'algebraic','class',cl)
    for b in range(0,8):
        Z=sp.Matrix(9-b,b+1,lambda i,j: cl[i+j])
        R=Z if principal else expand_field(Z)
        rank=R.rank()//(1 if principal else 2)
        assert rank == min(9-b,b+1)
        print('degree',b,'rank',rank, 'kernel', b+1-rank)
        if b+1>rank:
            if principal: print('basis',Z.nullspace())
            else: print('basis',[X[:b+1,:]+s*X[b+1:,:] for X in R.nullspace()])
            break
    return cl
if __name__=='__main__':
    solve(True)
    solve(False)
