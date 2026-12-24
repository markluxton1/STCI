"""Independent integer cofactors and characteristic-zero checks for mixed directions.

Run with Python 3 and SymPy. All generated data are kept in memory.
"""
from math import comb, factorial
from random import Random
from sympy import Poly, symbols, ZZ, QQ

x = symbols('x')
cols = [(i, j) for j in range(5) for i in range(9-2*j)]
deg_bound = sum(i for i, j in cols)
assert (len(cols), deg_bound) == (25, 70)

def points(r):
    return [(a+3*b, 3*a+b) for a in range(36) for b in range(36)
            if (a-b-r)%4 == 0 and (a+3*b < r or 3*a+b < 40-r)]

def cofactors(rows, t):
    # Signed minors of a 24 by 25 matrix, with column pivoting.
    pts,mixes = rows
    matrix = [[(t*u-v)**i*u**j for i,j in cols] for u,v in pts]
    mat = [[sum(column[i] for i in mix) for column in zip(*matrix)] for mix in mixes]
    perm = list(range(25))
    sign = prev = 1
    for k in range(24):
        j = next((l for l in range(k,25) if mat[k][l]), None)
        if j is None:
            return [0]*25
        if j!=k:
            for a in mat:
                a[k],a[j] = a[j],a[k]
            perm[k],perm[j] = perm[j],perm[k]
            sign = -sign
        a = mat[k]
        for b in mat[k+1:]:
            for l in range(k+1,25):
                b[l],err = divmod(a[k]*b[l]-b[k]*a[l],prev)
                assert not err
        prev = a[k]
    z = [0]*24 + [sign*prev]
    for k in reversed(range(24)):
        a = mat[k]
        z[k],err = divmod(-sum(a[j]*z[j] for j in range(k+1,25)),a[k])
        assert not err
    out = [0]*25
    for j,i in enumerate(perm):
        out[i] = z[j]
    return out

def interpolate(a):
    # Integer Newton interpolation on consecutive points, centered at zero.
    c = [0]*len(a)
    b = [1]
    for j in range(len(c)):
        k,err = divmod(a[0],factorial(j))
        assert not err
        for i,v in enumerate(b):
            c[i] += k*v
        b = [v+(deg_bound//2-j)*w for v,w in zip([0]+b,b+[0])]
        a = [v-u for u,v in zip(a,a[1:])]
    return Poly.from_list(c[::-1],x,domain=ZZ)

def polynomial_kernel(rows):
    samples = [cofactors(rows, t) for t in range(-deg_bound//2,deg_bound//2+1)]
    v = [interpolate(a) for a in zip(*samples)]
    assert any(v)
    assert [int(f.eval(86)) for f in v] == cofactors(rows,86)
    return v

def evaluate(v, point):
    a,b = point
    L = Poly(a*x-b,x,domain=ZZ)
    return sum((a**j)*(L**i)*f for f,(i,j) in zip(v,cols))

def primitive_nonzero(g):
    assert g
    while g.eval(0)==0:
        g = g.exquo(Poly(x,x,domain=ZZ))
    return g.primitive()[1]

def candidate(r, seed=1):
    pts = points(r)
    best = Poly(0,x,domain=ZZ)
    for trial in range(8):
        rng=Random(seed+trial)
        rows = (pts,[rng.sample(range(len(pts)), len(pts)//2) for _ in range(24)])
        if not any(cofactors(rows,86)):
            continue
        v = polynomial_kernel(rows)
        g = Poly(0,x,domain=ZZ)
        evals=[evaluate(v,P) for P in pts]
        assert all(not sum(evals[i] for i in mix) for mix in rows[1])
        for b in evals:
            g = g.gcd(b)
        g = primitive_nonzero(g)
        best = best.gcd(g)
        d = best
        for f in v:
            d = d.gcd(f)
        if d.degree()==0:
            return best,v
    raise ValueError(r)

def rank(rows):
    basis={}
    for row in rows:
        row=list(row)
        for i in range(len(row)):
            if not row[i]:
                continue
            if i in basis:
                a=row[i]
                for j,b in basis[i]:
                    row[j]-=a*b
            else:
                basis[i]=[(j,b/row[i]) for j,b in enumerate(row) if b]
                break
    return len(basis)

def over_field(K,f):
    r=K.zero
    for c in f.all_coeffs():
        r=r*K.unit+K.convert(int(c))
    return r

def tangent_test(r,q,v):
    # Work over each exact irreducible factor of the parameter polynomial.
    K=QQ.alg_field_from_poly(q)
    assert not over_field(K,q)
    P={ij:over_field(K,f) for ij,f in zip(cols,v)}
    top=P[8,0]
    P={ij:a/top for ij,a in P.items()}
    mons=[(i,j) for i in range(9) for j in range(9-i)]
    H=[[comb(i+a,i)*comb(j+b,j)*P.get((i+a,j+b),K.zero)
        for a,b in mons] for i,j in mons]
    assert rank(H)==9
    if r==26:
        return
    # Tangent columns are all L-derivatives and M times the positive ones.
    def tangent_row(u,v):
        L=K.unit*u-K.convert(v)
        powers=[L**i for i in range(9)]
        row=[sum(comb(i,b)*c*powers[i-b]*u**j
                 for (i,j),c in P.items() if i>=b) for b in range(9)]
        return row + [u*y for y in row[1:]]
    rows={pt:tangent_row(*pt) for pt in {pt for a in range(5,27) for pt in points(a)}}
    ranks=[rank(rows[pt] for pt in points(a)) for a in range(26,4,-1)]
    print('factor degree',q.degree(),'exact tangent ranks',ranks,flush=True)
    assert ranks==[16]*3+[17]*19

def verify():
    counts=[]
    survivors=[]
    for r in range(20,36):
        g,v = candidate(r)
        g=g.sqf_part()
        a=dict(zip(cols,v))
        assert g.gcd(a[8,0]).degree()==0
        h=g.gcd(112*a[4,2]*a[8,0]-30*a[6,1]**2)
        counts.append(g.degree())
        survivors.append(h.degree())
        print(r,g.degree(),h.degree(),flush=True)
        if h.degree():
            print('surviving polynomial',h.as_expr(),flush=True)
            for q,m in h.factor_list()[1]:
                assert m==1
                tangent_test(r,q,v)
        if r==27:
            assert h.gcd(Poly.from_list(h.all_coeffs()[::-1],x,domain=ZZ)).degree()==0
    assert counts==[32,32,28,24,20,14,8,8]+[0]*8
    assert survivors==[0]*6+[8,8]+[0]*8

if __name__=='__main__':
    verify()
