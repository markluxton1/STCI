"""Exact endpoint calculations for pure fixed singleton structures. Requires SymPy."""
import sympy as S
from itertools import combinations
from functools import lru_cache

def ker(R,n):
    V=S.Matrix.vstack(*R) if R else S.zeros(0,n)
    return S.Matrix.hstack(*V.nullspace()) if V.rank()<n else S.zeros(n,0)

def weights(u,v,N,check_section=(),fixed=True):
    """u,v are multiplication by U-1,V-1 in a monomial basis with 1 first.
    N is the power bound. fixed enforces inclusion of the reduced curve.
    """
    m=u.rows
    I=S.eye(m);e=I[:,0]; U=I+u;V=I+v
    assert u*v==v*u and u[0,:].is_zero_matrix and v[0,:].is_zero_matrix
    q=U*V.inv()
    mons=sorted((3*i+4*j,i,j) for i in range(N) for j in range(N-i))
    # Choose a monomial frame and normalize the deformation to keep it fixed.
    basis=[];M=S.zeros(m,0)
    for _,i,j in mons:
        b=u**i*v**j*e
        if M.row_join(b).rank()>M.cols:
            basis.append((i,j)); M=M.row_join(b)
        if M.cols==m:break
    assert M.cols==m
    border=sorted({(i+di,j+dj) for i,j in basis for di,dj in [(1,0),(0,1)]}-set(basis))
    n=m*len(border)
    def deriv(i,j):
        if (i,j) in basis:return S.zeros(m,n)
        a=m*border.index((i,j))
        return S.eye(n)[a:a+m,:]
    def delta(b,di,dj):
        return sum((a*deriv(i+di,j+dj) for a,(i,j) in zip(M.inv()*b,basis) if a), S.zeros(m,n))
    du=lambda b:delta(b,1,0)
    dv=lambda b:delta(b,0,1)
    conditions=[]
    for b in M.columnspace():
        conditions.append(du(v*b)+u*dv(b)-dv(u*b)-v*du(b))
    @lru_cache(None)
    def jet(i,j):
        if i+j==0:return e,S.zeros(m,n)
        if i:
            b,h=jet(i-1,j);return u*b,u*h+du(b)
        b,h=jet(i,j-1);return v*b,v*h+dv(b)
    for i in range(N+1):
        b,h=jet(i,N-i);assert b.is_zero_matrix
        conditions.append(h)
    if fixed:conditions.extend(deriv(i,j)[0,:] for i,j in border)
    K=ker(conditions,n);n=K.cols
    print('Interior dimension',n)
    # Images and variations for both coordinate systems, in R_N.
    values=[jet(i,j) for _,i,j in mons]
    H=S.Matrix.hstack(*(b for b,h in values))
    D=S.Matrix.hstack(*(h*K for b,h in values))
    def flag(other):
        B=S.zeros(m,0);Y=S.zeros(m,0);w=[];rel=[]
        # use powers of U,V or alpha,beta, span identical to centered powers
        for wt,i,j in mons:
            if other:i,j=-3*i-4*j,2*i+3*j
            c=S.Matrix([S.binomial(i,x)*S.binomial(j,y) for _,x,y in mons])
            b=H*c
            h=D*S.kronecker_product(c,S.eye(n))
            if B.row_join(b).rank()>B.cols:
                B=B.row_join(b);Y=Y.row_join(h);w.append(wt)
            else:
                coeff=B.gauss_jordan_solve(b)[0]
                Z=h-Y*S.kronecker_product(coeff,S.eye(n))
                if not Z.is_zero_matrix:rel.append((wt,Z))
        assert len(w)==m
        print('Weights',w,'sum',sum(w))
        return w,B,rel
    A=flag(False);B=flag(True)
    def constraints(flag,l,Q):
        w,E,rel=flag
        T=E.inv()*Q
        for wt,Z in rel:
            if wt+l>=w[-1]:break
            start=sum(x<=wt+l for x in w)
            yield T[start:,:]*Z
    out={}
    for l in range(-A[0][-1]-4,B[0][-1]+5):
        R=list(constraints(A,l,I))+list(constraints(B,-l,q**l))
        W=ker(R,n)
        if W.cols:out[l]=W.cols
    print('Tangent weights',out,'total',sum(out.values()))
    for d in check_section:
        h1=0
        for i in range(4*d+1):
            P=A[1][:,:sum(x<=i for x in A[0])]
            R=B[1][:,:sum(x<=4*d-i for x in B[0])]
            h1+=m-P.row_join(V**d*q**(4*d-i)*R).rank()
        h1+=sum(max(0,x-4*d-1) for x in A[0]+B[0])
        print('d',d,'h1',h1)
    return out

def sextic(a=0):
    b=(41*S.sympify(a)-270)/8
    u,v=S.zeros(9),S.zeros(9)
    for i in range(6):v[i+1,i]=1
    u[7,0]=u[8,1]=v[8,7]=1
    v[7,6]=a;v[8,6]=b
    return u,v
def quintic():
    u=S.zeros(10)
    for i in range(9):u[i+1,i]=1
    return u,u+u**8
if __name__=='__main__':
    for fixed in [True,False]:
        weights(*sextic(),9,[8],fixed)
    weights(*quintic(),10,[9])
