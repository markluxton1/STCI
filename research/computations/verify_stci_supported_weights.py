"""Exact endpoint calculations for pure fixed singleton structures. Requires SymPy."""
import sympy as S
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

def partitions(n,k):
    if not n: yield ()
    for i in range(1,min(n,k)+1):
        for a in partitions(n-i,i): yield (i,)+a

def pairs(a,b):
    """All compatible weight sums and staircase pairs, before coordinate transport."""
    assert a*b%4==0
    m=a*b//4
    table={}
    for p in partitions(m,m):
        cost=sum(3*i+4*j for j,d in enumerate(p) for i in range(d))
        table.setdefault(cost,[]).append(p)
    for s,L in table.items():
        t=m*(2*a+2*b-7)-s
        if s>=t and t in table:yield s,t,L,table[t]

def verify_classification():
    cases=list(pairs(6,6))
    print('Staircases',cases)
    assert sorted((i,j) for i,j,_,_ in cases)==[(78,75),(88,65),(93,60),(94,59)]
    a,b,c=S.symbols('a b c')
    mons=sorted((3*i+4*j,i,j) for i in range(5) for j in range(4) if 3*i+4*j<=12)
    # Restriction of 1,alpha,...,alpha beta^2 to V=1+c u mod u^8.
    def entry(n,k):
        _,i,j=mons[k]
        return sum(S.binomial(2*i+3*j,e)*c**e*S.binomial(-3*i-4*j,n-e) for e in range(n+1))
    M=S.Matrix(8,9,entry)
    D=[M[:,list(range(7))+[j]].det(method='domain-ge') for j in (7,8)]
    assert S.Poly(S.gcd(*D),c).monic()==S.Poly((c-1)**14,c,domain=S.QQ)
    I=S.eye(9)
    for cost in [93,94]:
        u,v=sextic()
        v[7,6]=a;v[8,6]=b
        if cost==93:
            u[8,1]=v[8,7]=c;u[8,7]=1;v[7,6]=0
        assert u*v==v*u
        A=(I+v)**2*(I+u)**-3
        B=(I+v)**3*(I+u)**-4
        Z=S.Matrix.hstack(*[(A**i*B**j)[:,0] for w,i,j in mons])
        # Columns here are uncentered. Centering preserves each tested determinant
        # as all the required lower monomials already occur.
        assert abs(Z[:8,:8].det(method='domain-ge'))==7
        minors=[S.expand(Z[:,list(range(8))+[i]].det(method='domain-ge')) for i in (8,9,10)]
        print('Opposite minors',cost,minors)
        if cost==93:
            assert minors==[8*b+270*c-357,63*(b+27*c-36),8*(b+32*c-42)]
            assert S.linsolve(minors,b,c)==S.EmptySet
        else:
            assert minors[0]==-41*a+8*b+270 and minors[2]==minors[0]-14
            coeff=S.Matrix([-1,28,-112,210,-224,185-8*a,8*a-45,-48,7])
            assert S.expand((Z[:,:9]*coeff).subs(b,(41*a-270)/8)).is_zero_matrix

def expected(l,special):
    if -25<=l<=-22:return 1
    if -21<=l<=-9:return 2
    if -8<=l<=-5:return 3
    if -4<=l<=4:
        values=[5,6,6,6,5,6,4,2,1] if special else [4,4,4,4,3,3,1,0,0]
        return values[l+4]
    return 0

def verify_open_family():
    """Smith forms in the parameter a for all a != 0. May take several minutes."""
    from sympy.matrices.normalforms import smith_normal_form
    a=S.Symbol('a')
    u,v=sextic(a)
    I=S.eye(9); U=I+u;V=I+v
    q=S.expand(U*V.inv())
    P=I[:,1:]
    def run(other):
        frame=[];wtlist=[];relations=[]
        for wt,i,j in sorted((3*i+4*j,i,j) for i in range(9) for j in range(9-i)):
            if other:i,j=-3*i-4*j,2*i+3*j
            c=S.expand((I+i*u)*V**j)
            h=S.expand(i*(I+(i-1)*u)*V**j*P)
            if (not other and (wt,i,j) in [(4*l,0,l) for l in range(7)]+[(3,1,0),(7,1,1)]) or (other and (wt<11 or (wt==12 and i==-12 and j==8))):
                frame.append((c[:,0],h));wtlist.append(wt)
        E=S.Matrix.hstack(*(b for b,h in frame))
        print(wtlist,S.factor(E.det()),flush=True)
        Z=S.expand(E.inv())
        for wt,i,j in sorted((3*i+4*j,i,j) for i in range(9) for j in range(9-i)):
            if other:i,j=-3*i-4*j,2*i+3*j
            c=S.expand((I+i*u)*V**j)
            h=S.expand(i*(I+(i-1)*u)*V**j*P)
            coeff=S.expand(Z*c[:,0])
            assert all(x==0 or w<=wt for x,w in zip(coeff,wtlist))
            h=S.expand(h-sum((r*d for r,(b,d) in zip(coeff,frame)),S.zeros(9,8)))
            if not h.is_zero_matrix:relations.append((wt,h))
        return Z,wtlist,relations
    A=run(False);B=run(True)
    for l in range(-28,17):
        rows=[]
        for (Z,wtlist,relations),z,Q in [(A,l,I),(B,-l,S.expand((I+l*u)*V**(-l)))]:
            T=S.expand(Z*Q)
            for w,H in relations:
                if w+z>=wtlist[-1]:break
                D=S.expand(T[sum(x<=w+z for x in wtlist):,:]*H)
                for i in range(D.rows):
                    if not D[i,:].is_zero_matrix:rows.append(D[i,:])
        assert rows
        M=S.Matrix.vstack(*rows)
        E=smith_normal_form(M,domain=S.QQ[a])
        diag=[x for x in E.diagonal() if x!=0]
        assert 8-len(diag)==expected(l,False)
        assert all(len(S.Poly(x,a).terms())==1 for x in diag)
        print('Verified over the punctured parameter line',l,8-len(diag),flush=True)

if __name__=='__main__':
    import sys
    verify_classification()
    for fixed in [True,False]:
        out=weights(*sextic(),9,[8],fixed)
        assert all(out.get(l,0)==expected(l,True) for l in range(-28,17))
    out=weights(*quintic(),10,[9])
    assert all(out.get(l,0)==sum(abs(l)<=z for z in (3,6,17,20)) for l in range(-25,26))
    if '--family' in sys.argv:verify_open_family()
