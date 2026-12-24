"""Recover the forced row at splitting primes. Certify it exactly over Z[x]/h.

The discovery primes only propose a witness. Integer identities, not the
reconstruction bound, establish its validity.
"""
from fractions import Fraction
from math import factorial, isqrt, lcm
from sympy import nextprime, ZZ
from sympy.polys.galoistools import gf_factor
import obstruction_check as ob

h=(171,54,30,-18,36,-30,18,-6,1)
def splitting():
    p=10**9
    while True:
        p=int(nextprime(p))
        if p%3!=1:continue
        _,fs=gf_factor([v%p for v in h[::-1]],p,ZZ)
        if len(fs)==8:
            yield p,[int(-f[-1]%p) for f,m in fs]

def data(p,roots):
    ob.p=p
    rows=[]
    for x in roots:
        P,C=ob.verify(x,False)
        rows.append([pow(x,i,p) for i in range(8)]+
                    [v for n in range(18) for v in
                     ([P[n].get((i,0),0) for i in range(9)]+C[n][1:])])
    t,j=ob.eliminate(rows,8)
    assert len(j)==8
    return [v for row in zip(*(r[8:] for r in t)) for v in row]

def rational(a,m):
    # Balanced rational reconstruction by the Euclidean algorithm.
    lim=isqrt(m//2)
    u,v,c,d=m,a,0,1
    while v>lim:
        q=u//v
        u,v,c,d=v,u-q*v,d,c-q*d
    if not 0<abs(d)<=lim:return None
    return Fraction(v,d)

def reconstruct():
    a,m=None,1
    last=None
    for p,roots in splitting():
        b=data(p,roots)
        if a is None:
            a=b
        else:
            k=pow(m,-1,p)
            a=[v+m*((w-v)*k%p) for v,w in zip(a,b)]
        m*=p
        proposed=[rational(u,m) for u in a]
        print('prime',p,'bits',m.bit_length(),'unreconstructed',proposed.count(None),flush=True)
        if proposed==last and None not in proposed:
            return proposed
        last=proposed
        assert m.bit_length()<1800

zero=(0,)*8
one=(1,)+(0,)*7
def scale(a,n):
    return tuple(n*x for x in a)
def mul(a,b):
    if a==zero or b==zero:return zero
    v=[0]*15
    for j,u in enumerate(a):
        for i,w in enumerate(b):v[i+j]+=u*w
    for j in range(6,-1,-1):
        for i,c in enumerate(h[:-1]):v[j+i]-=c*v[j+8]
    return tuple(v[:8])
def total(values):
    a=[0]*8
    for v in values:
        for i,x in enumerate(v):a[i]+=x
    return tuple(a)

def certify(raw):
    # D^(n+1)*P_n(L,0) and D^(n+1)*c_{n,d} have integral coefficients.
    D=lcm(*(u.denominator for u in raw))
    print('common denominator bits',D.bit_length(),flush=True)
    A=[]
    C=[]
    for n in range(18):
        a=[tuple(int(u*D**(n+1)) for u in raw[j:j+8])
           for j in range(136*n,136*(n+1),8)]
        A.append(a[:9])
        C.append([zero]+a[9:])
    assert A[0][8]==scale(one,D) and C[0][1]==zero and C[1][1]==scale(one,D**2)
    # B[n][j][i] is D^(n+j+1) [L^i] d_M^j P_n(L,0).
    B=[]
    for n in range(18):
        B.append([A[n]])
        for j in range(8):
            B[n].append([total(scale(mul(C[r][d],B[n-r][j][i+d]),ob.fall[i+d,d])
                                for r in range(n+1) for d in range(1,9-j-i))
                         for i in range(8-j)])
    for j,a in enumerate(B[0]):
        assert all(v==zero or i+2*j<=8 for i,v in enumerate(a))

    # Return 8! D^(n+9) P_n(x*u-v,u).
    def evaluate(n,u,v):
        L=(-v,u)+(0,)*6
        vals=[total(scale(a[i],D**(8-j)*u**j*(factorial(8)//factorial(j)))
                    for j,a in enumerate(B[n]) if len(a)>i) for i in range(9)]
        x=zero
        for a in reversed(vals):x=total([mul(x,L),a])
        return x
    for n in range(18):
        assert all(evaluate(n,u,v)==zero for u,v in ob.points(27-n))
    print('all exact triangular equations through n = 17 passed',flush=True)
    # The scaling of each central moment is geometric in its index.
    m=[evaluate(17-2*j,10+2*j,30-2*j) for j in range(9)]+[zero,zero]
    from itertools import combinations
    def det(I,J):
        if not I:return one
        return total(scale(mul(m[I[0]+j],det(I[1:],J[:k]+J[k+1:])),(-1)**k)
                     for k,j in enumerate(J))
    sizes=list(combinations(range(6),5))
    assert all(det(i,j)==zero for i in sizes for j in sizes)
    print('all 36 central 5 by 5 minors vanish exactly over Z[x]/h')

if __name__=='__main__':
    certify(reconstruct())
