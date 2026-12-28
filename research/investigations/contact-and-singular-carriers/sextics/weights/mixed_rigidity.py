"""Characteristic zero continuation after mixed-endpoint reduction.
Run python3 -B mixed_rigidity.py, without -O. Requires mixed_endpoint.py.
The number algebra Q[lambda]/g is used without assuming irreducibility.
"""
from math import gcd, lcm, factorial as fac
from itertools import product
from fractions import Fraction
from mixed_endpoint import mono, forbidden, choose, zdet


def determinant_check():
    # The polynomial (lambda-1)^19 h(lambda) up to a nonzero integer
    # and the initial monomial is verified by direct interpolation values.
    pts=choose(list(forbidden(10,27)),7)
    vals=[zdet([[(u*x-v)**i*u**j for i,j in mono] for u,v in pts]) for x in range(41)]
    def h(x):
        return (x*x+3)*(x**6-6*x**5+15*x**4-12*x**3-9*x**2+18*x+57)
    matches=[]
    for a in range(14):
        rhs=[x**a*(x-1)**19*h(x) for x in range(41)]
        if vals[2] and all(u*rhs[2]==v*vals[2] for u,v in zip(vals,rhs)):
            matches.append(a)
    assert matches==[0]
    # Full rank at 1 modulo 65521 implies full rank over Q.
    assert len(choose(list(forbidden(10,27)),1))==25


class R:
    """Algebraic coefficients with a single reduced integer denominator."""
    def __init__(self,values=0,den=1):
        if isinstance(values,int):
            values=[values]+[0]*(dim-1)
        assert len(values)==dim and den
        g=gcd(den,*values)*(1 if den>0 else -1)
        self.v=tuple(a//g for a in values)
        self.d=den//g

    def __bool__(self):return any(self.v)
    def __repr__(self):return str(self.v)+'/'+str(self.d)
    def __add__(self,y):
        if isinstance(y,int):y=R(y)
        if not y:return self
        if not self:return y
        return R([a*y.d+b*self.d for a,b in zip(self.v,y.v)],self.d*y.d)
    __radd__=__add__
    def __neg__(self):return R([-a for a in self.v],self.d)
    def __sub__(self,y):return self+(-y)
    def __rsub__(self,y):return y+(-self)
    def __mul__(self,y):
        if isinstance(y,int):
            return R([x*y for x in self.v],self.d)
        if not self or not y:return R()
        v=[0]*(2*dim-1)
        for i,a in enumerate(self.v):
            if a:
                for j,b in enumerate(y.v):
                    v[i+j]+=a*b
        for i in range(dim-2,-1,-1):
            top=v.pop()
            if top:
                for j,a in enumerate(rel):v[i+j]-=top*a
        return R(v,self.d*y.d)
    __rmul__=__mul__
    def __truediv__(self,y):
        if isinstance(y,int):return R(self.v,self.d*y)
        return self*y.inv()
    def __pow__(self,n):
        assert n>=0
        v=R(1)
        for _ in range(n):v=v*self
        return v
    def inv(self):
        # Solve the multiplication matrix over Q and check its answer.
        cols=[self*(root**i) for i in range(dim)]
        a=[[Fraction(col.v[i],col.d) for col in cols]+[Fraction(1 if i==0 else 0)]
           for i in range(dim)]
        for j in range(dim):
            k=next((i for i in range(j,dim) if a[i][j]),None)
            assert k is not None,(self,rel)
            a[j],a[k]=a[k],a[j]
            a[j]=[v/a[j][j] for v in a[j]]
            for i in range(dim):
                if i!=j and a[i][j]:
                    a[i]=[u-a[i][j]*v for u,v in zip(a[i],a[j])]
        vals=[row[-1] for row in a]
        den=lcm(*(x.denominator for x in vals))
        ans=R([int(x*den) for x in vals],den)
        assert not self*ans-1
        return ans


def echelon(rows,n,keep=False):
    """Solve all rows in n unknowns, with the right hand side last."""
    piv={}
    other=[]
    for row in rows:
        z=row[:]
        for j in range(n):
            b=z[j]
            if not b:continue
            if j in piv:
                for k in range(j,len(z)):z[k]=z[k]-b*piv[j][k]
            else:
                inv=b.inv()
                piv[j]=[v*inv for v in z]
                break
        else:
            if keep:
                if any(z[n:]):other.append(z[n:])
            else:
                assert not any(z[n:]),z[n:]
    return (piv,other) if keep else piv


def solve(rows,n):
    piv=echelon(rows,n)
    assert len(piv)==n
    v=[R() for _ in range(n)]
    for j in range(n-1,-1,-1):
        v[j]=piv[j][-1]-sum((piv[j][k]*v[k] for k in range(j+1,n)),R())
    return v


def start():
    rows=[]
    assert mono[-1]==(8,0)
    for u,v in forbidden(10,27):
        L=root*u-v
        rows.append([(L**i)*u**j for i,j in mono[:-1]]+[-(L**8)])
    coeff=dict(zip(mono,solve(rows,24)+[R(1)]))
    A=[coeff[j,0]*fac(j) for j in range(9)]
    c=[R(),R()]
    for d in range(2,9):
        s=coeff[8-d,1]*fac(8-d)
        c.append((s-sum((c[k]*A[8-d+k] for k in range(2,d)),R()))/fac(8))
    return A,c


def evaluate(b,u,v):
    L=root*u-v
    w=[L**i/fac(i) for i in range(9)]
    return sum(((u**j)*sum((x*y for x,y in zip(w,row)),R())/fac(j)
                for j,row in enumerate(b)),R())


def columns(u,v,A0,c0):
    W=[R(1)]
    for i in range(1,9):
        y=(root*u-v)*W[i-1]+u*sum((j*c0[j]*W[i-j] for j in range(2,i+1)),R())
        W.append(y/i)
    return W+[u*sum((a*w for a,w in zip(A0[d:],W)),R()) for d in range(8,0,-1)]


zero=(0,0,0)

def monomials(n):
    """Exponents of monomials of weighted degree n, variables of weights 1,2,3."""
    return [(n-3*k-2*j,j,k) for k in range(n//3+1)
            for j in range((n-3*k)//2+1)]

def subtract(a,b):
    return tuple(x-y for x,y in zip(a,b))

def powers(alpha,A,C,B):
    """b[j][d] = coefficient of alpha in (d/dL)^d c(d/dL)^j A(L) at L=0."""
    b=[A[alpha]]
    for j in range(1,9):
        v=[R() for _ in range(9-j)]
        for beta in product(*(range(i+1) for i in alpha)):
            prev=(b if beta==zero else B[subtract(alpha,beta)])[j-1]
            for k in range(1,len(prev)):
                t=C[beta][k]
                if t:
                    for d in range(len(prev)-k):
                        if prev[d+k]:v[d]=v[d]+t*prev[d+k]
        b.append(v)
    return b

def start_arrays():
    a,c=start()
    A={zero:a};C={zero:c}
    B={zero:powers(zero,A,C,{})}
    assert all(not evaluate(B[zero],u,v) for u,v in forbidden(10,27))
    return A,C,B

def continue_order(n,A,C,B,forced=None):
    """Simultaneous Taylor elimination at all monomials of one weight.
    If forced is supplied, use its univariate coefficients of c_1.
    """
    mons=monomials(n) if forced is None else [(n,0,0)]
    r=16 if n<=3 else 17
    residual={}
    parameter={}
    for alpha in mons:
        A[alpha]=[R()]*9
        C[alpha]=[R()]*9
        residual[alpha]=powers(alpha,A,C,B)
        if r==16:
            parameter[alpha]=R(int(sum(alpha)==1)) if forced is None else forced[n]
    rows=[]
    for u,v in forbidden(10,27-n):
        cols=columns(u,v,A[zero],C[zero])
        y=[]
        for alpha in mons:
            val=-evaluate(residual[alpha],u,v)
            if r==16:val=val-cols[16]*parameter[alpha]
            y.append(val)
        rows.append(cols[:r]+y)
    piv,other=echelon(rows,r,True)
    assert len(piv)==r
    for j,alpha in enumerate(mons):
        sol=[R() for _ in range(17)]
        if r==16:sol[16]=parameter[alpha]
        for i in range(r-1,-1,-1):
            sol[i]=piv[i][r+j]-sum((piv[i][k]*sol[k] for k in range(i+1,r)),R())
        A[alpha]=sol[:9]
        C[alpha]=[R()]+sol[9:][::-1]
        B[alpha]=powers(alpha,A,C,B)
        if forced is not None:
            assert all(not evaluate(B[alpha],u,v) for u,v in forbidden(10,27-n))
    return [dict(zip(mons,row)) for row in other]

def projective_point():
    """Every true Taylor expansion must satisfy all the residual equations."""
    A,C,B=start_arrays()
    tests=[]
    sizes=[]
    for n in range(1,9):
        t=continue_order(n,A,C,B)
        sizes.append(len(t))
        tests.extend((n,row) for row in t)
    assert sizes==[0,0,0,0,0,6,7,8]
    basis=monomials(12)
    assert len(basis)==19 and basis[0]==(12,0,0)
    rows=[]
    for n,test in tests:
        for beta in monomials(12-n):
            rows.append([test.get(subtract(alpha,beta),R()) for alpha in basis])
    # Set the first monomial x^12 to 1. Invertible remaining columns
    # imply that x=0 would annihilate all nineteen monomials.
    sol=solve([row[1:]+[-row[0]] for row in rows],18)
    vector=[R(1)]+sol
    y=vector[basis.index((10,1,0))]
    z=vector[basis.index((9,0,1))]
    assert all(not val-(y**a[1])*(z**a[2]) for val,a in zip(vector,basis))
    print('weighted rank 18 of 19, normalized coordinates',y,z,flush=True)
    return [R(),R(1),y,z]

def run(f,nmax=17):
    global rel,dim,root
    rel=f
    dim=len(f)
    root=R([0,1]+[0]*(dim-2))
    forced=projective_point()
    A,C,B=start_arrays()
    moment=[R() for _ in range(11)]
    for n in range(1,nmax+1):
        other=continue_order(n,A,C,B,forced)
        assert not other
        if n%2 and n<=17:
            j=(17-n)//2
            moment[j]=evaluate(B[n,0,0],27-n,13+n)
    assert nmax>=17
    rk=len(echelon([moment[i:i+6]+[R()] for i in range(6)],6))
    print('central rank',rk,flush=True)
    assert rk==4
    return A,C,B,moment

cases=([3,0],[57,18,-9,-12,15,-6])

if __name__=='__main__':
    determinant_check()
    for f in cases:
        print('factor of degree',len(f),flush=True)
        run(f)
