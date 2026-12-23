"""Exact finite tests for supported tangent and orbit weights. Python 3 + SymPy.
The tangent computation uses the kernel of the quotient map on the entire
truncated ring and imposes module linearity directly. No border basis jets.
"""
import sympy as S
from collections import Counter
from functools import lru_cache

def sextic(a):
    b=(41*S.sympify(a)-270)/8
    u,v=S.zeros(9),S.zeros(9)
    for i in range(6):
        v[i+1,i]=1
    u[7,0]=u[8,1]=v[8,7]=1
    v[7,6],v[8,6]=a,b
    return u,v

def quintic():
    u=S.zeros(10)
    for i in range(9):
        u[i+1,i]=1
    return u,u+u**8

def direct(u,v,N,twist,keep_C=True):
    m=u.rows
    e=S.eye(m)[:,0]
    basis=sorted((3*i+4*j,i,j) for i in range(N) for j in range(N-i))
    n=len(basis)
    E=S.eye(n)
    index={(i,j):k for k,(_,i,j) in enumerate(basis)}
    def shift(a,b):
        return S.Matrix.hstack(*[E[:,index[i+a,j+b]] if i+j+1<N else S.zeros(n,1)
                                  for _,i,j in basis])
    H=S.Matrix.hstack(*(u**i*v**j*e for _,i,j in basis))
    J=S.Matrix.hstack(*H.nullspace())
    t=J.cols
    assert t==n-m and u*v==v*u
    rows=J.T.rref()[1]
    L=J[list(rows),:].inv()*E[list(rows),:]
    assert L*J==S.eye(t)
    conditions=[]
    for R,B in ((shift(1,0),u),(shift(0,1),v)):
        assert H*R==B*H
        D=L*R*J
        assert R*J==J*D
        # phi stored as t successive m-vectors
        conditions.append(S.kronecker_product(D.T,S.eye(m))-S.kronecker_product(S.eye(t),B))
    if keep_C:
        conditions.append(S.kronecker_product(S.eye(t),e.T))
    K=S.Matrix.hstack(*S.Matrix.vstack(*conditions).nullspace())
    size=K.cols
    U,V=S.eye(m)+u,S.eye(m)+v
    q=U*V.inv()
    def flag(reverse):
        # Bases in R of the two flags. Allow uncentered unit monomials.
        cols=[]
        for w,i,j in basis:
            if reverse:
                i,j=-3*i-4*j,2*i+3*j
            cols.append(S.Matrix([S.binomial(i,x)*S.binomial(j,y) for _,x,y in basis]))
        C=S.Matrix.hstack(*cols)
        assert C.det(method='domain-ge')!=0
        G=H*C
        piv=list(G.rref()[1])
        F=G[:,piv]
        costs=[basis[i][0] for i in piv]
        rel=[]
        for j,(w,_,_) in enumerate(basis):
            if j in piv:
                continue
            coeff=F.inv()*G[:,j]
            assert all(not a or d<=w for a,d in zip(coeff,costs))
            f=C[:,j]-C[:,piv]*coeff
            assert J*L*f==f
            Y=S.kronecker_product((L*f).T,S.eye(m))*K
            rel.append((w,Y))
        return costs,F,rel
    plus,minus=flag(False),flag(True)
    def tests(A,l,Q):
        costs,F,rel=A
        P=F.inv()*Q
        for w,Y in rel:
            j=sum(d<=w+l for d in costs)
            if j<m:
                yield P[j:,:]*Y
    dims={}
    for l in range(-plus[0][-1]-4,minus[0][-1]+5):
        C=list(tests(plus,l,S.eye(m)))+list(tests(minus,-l,q**l))
        dims[l]=size-(S.Matrix.vstack(*C).rank() if C else 0)
        if l==-1 and m==9:
            W=S.Matrix.hstack(*S.Matrix.vstack(*C).nullspace())
            f=E[:,index[2,0]]
            images=S.kronecker_product((L*f).T,S.eye(m))*K*W
            assert images[0,:].is_zero_matrix and images[2:7,:].is_zero_matrix and images[8,:].is_zero_matrix
            print("rank on u^2 and rank of its pure coefficient", images.rank(), (images[0,:]-images[1,:]-images[7,:]).rank(),flush=True)
    def piece(A,d):
        return A[1][:,:sum(x<=d for x in A[0])]
    h1=0
    for i in range(4*twist-minus[0][-1]+1,plus[0][-1]):
        j=4*twist-i
        h1+=m-piece(plus,i).row_join(V**twist*q**j*piece(minus,j)).rank()
    print('jumps',plus[0],minus[0], 'Hom',size,'negative,zero,positive',
          (sum(dims[l] for l in dims if l<0),dims[0],sum(dims[l] for l in dims if l>0)),
          'h1',h1,flush=True)
    assert h1==0
    return dims

def sextic_expected(l,special):
    if -25<=l<=-22:return 1
    if -21<=l<=-9:return 2
    if -8<=l<=-5:return 3
    if -4<=l<=4:
        return ([5,6,6,6,5,6,4,2,1] if special else [4,4,4,4,3,3,1,0,0])[l+4]
    return 0

def symbolic_checks():
    a,b=S.symbols('a b')
    u,v=sextic(a)
    v[8,6]=b
    I=S.eye(9)
    alpha=(I+v)**2*(I-3*u)
    beta=(I+v)**3*(I-4*u)
    E=S.Matrix.hstack(*[(alpha**i*beta**j)[:,0] for i,j in
            [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(3,0),(2,1)]])
    det=lambda Z:S.expand(E.row_join(Z[:,0]).det(method='domain-ge'))
    gap=-41*a+8*b+270
    assert det(alpha*beta**2)==gap and det(alpha**4)==gap-14
    assert [S.binomial(j,6) for j in (-3,-2,-1)]==[28,7,1]
    # Delta = V-U. Check the opposite fixed point and the forbidden
    # first variation of bar_u^2 bar_Delta modulo bar_u^8.
    t,c=S.symbols('t c')
    U=1+t
    D=t**8+b*t**9
    bar_u=(U+D)**2/U**3-1
    bar_D=(U+D)**2*D/U**4
    assert S.series(bar_D-bar_u**8-(-6-b)*bar_u**9,t,0,10).removeO().expand()==0
    z=S.symbols('z')
    val=S.cancel((c*t/U**2).subs(t,-z/(1+z))*z**2)
    assert S.expand(val+c*(z**3+z**4))==0
    for bounds,total in [([25,21],46),([20,17],37)]:
        chars=Counter(h for bound in bounds for h in range(1,bound+1))
        assert sum(chars.values())==total
    print('Symbolic endpoint checks passed.',flush=True)

if __name__=='__main__':
    symbolic_checks()
    for a in [0,1]:
        D=direct(*sextic(a),9,8)
        assert all(n==sextic_expected(l,a==0) for l,n in D.items())
        if a==0:
            assert direct(*sextic(a),9,8,False)==D
    D=direct(*quintic(),10,9)
    assert all(n==sum(abs(l)<=x for x in (3,6,17,20)) for l,n in D.items())
    print('All checks passed.')
