"""Exclude specialization to the two-nonzero mixed toric chart at p=65521.
Run python3 -B infinity_lift.py with assertions. Requires mixed_endpoint.py.
"""
from itertools import combinations
from math import factorial as fac
from mixed_endpoint import (p, mono, forbidden, polyadd, scale, mul, times, rem,
                            gcd, div, norm, elim, survivors, tanrow, diffop)


def plus(items):
    out = []
    for item in items:
        out = polyadd(out,item)
    return out


def powers(n,A,C,B,g):
    """[t^n] coefficients of Q^j D^d against the local functional."""
    b = [A[n]]
    for j in range(1,9):
        y = []
        for d in range(9-j):
            z = []
            for i in range(n+1):
                prev = (B[n-i] if i else b)[j-1]
                for k in range(1,len(prev)-d):
                    z.append(times(C[i][k],prev[d+k],g))
            y.append(plus(z))
        b.append(y)
    return b


def evaluate(b,u,w,g):
    L = [-w % p,u % p]
    x = [[1]]
    for i in range(1,9):
        x.append(scale(times(x[-1],L,g),pow(i,-1,p)))
    return plus(scale(plus(times(a,c,g) for a,c in zip(x,row)),
                      pow(u,j,p)*pow(fac(j),-1,p)) for j,row in enumerate(b))


def check_orders(g,v):
    pc = diffop(v,g)
    A = [[scale(v[mono.index((j,0))],fac(j)) for j in range(9)]]
    C = [[[],[]]+[pc[i] for i in range(2,9)]]
    B = [powers(0,A,C,[],g)]
    assert all(not evaluate(B[0],u,w,g) for u,w in forbidden(10,27))
    ranks = []
    for n in range(1,5):
        A.append([[]]*9)
        C.append([[],[0,1]]+[[]]*7)  # c_1(t) = lambda*t/(1-t)
        b = powers(n,A,C,B,g)
        rows = []
        for u,w in forbidden(10,27-n):
            W = tanrow(u,w,pc,g)[:9]
            cols = W+[scale(plus(times(a,x,g) for a,x in zip(A[0][d:],W)),u)
                      for d in range(8,1,-1)]
            rows.append(cols+[scale(evaluate(b,u,w,g),-1)])
        cuts = list(elim(rows,g))
        assert len(cuts)==1
        h,sol = cuts[0]
        assert set(range(16)).issubset(sol)
        ranks.append(len(sol))
        if n==4:
            assert len(sol)==17
            break
        assert len(sol)==16
        x = [[] for _ in range(16)]
        for j in range(15,-1,-1):
            x[j] = polyadd(sol[j][16], scale(plus(times(sol[j][k],x[k],g)
                                                   for k in range(j+1,16)),-1))
        A[n] = x[:9]
        C[n] = [[],[0,1]]+x[9:][::-1]
        B.append(powers(n,A,C,B,g))
        assert all(not evaluate(B[n],u,w,g) for u,w in forbidden(10,27-n))
    print('factor degree',len(g)-1,'augmented ranks',ranks)


def check():
    roots = {}
    after = {}
    for rho in range(20,36):
        data = list(survivors(rho))
        g = [1]
        e = [1]
        for h,v,r in data:
            g = mul(g,h)
            e = mul(e,r)
        roots[rho] = g
        after[rho] = e
        if rho>20:
            roots[40-rho] = g[::-1]
            after[40-rho] = e[::-1]
    assert all(len(gcd(roots[i],roots[j]))==1 for i,j in combinations(range(5,36),2))
    print('no pair of distinct mixed weights')
    assert sorted(k for k,a in after.items() if len(a)>1)==[13,14,26,27]
    print('remaining necessary rank-nine weights 13,14,26,27')
    data = list(survivors(27))
    assert len(data)==1
    h,v,e = data[0]
    assert len(h)==len(e)==9
    h2 = [3,0,1]
    h6,r = div(e,h2)
    assert not r
    for g in (h2,h6):
        check_orders(g,[rem(x,g) for x in v])


if __name__=='__main__':
    check()
