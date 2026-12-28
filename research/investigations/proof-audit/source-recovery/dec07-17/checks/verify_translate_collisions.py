"""Exact auxiliary checks for Collisions of translated quartics (Python 3, SymPy).
The geometry, monodromy, scheme structure and saturation arguments are in the note.
"""
from itertools import combinations, permutations
from math import gcd
import sympy as s

I = range(4)
u, v, w, t, z, h, x, y = s.symbols('u v w t z h x y')


def coefficients(xs):
    return s.Poly(s.prod(z-j for j in xs), z).all_coeffs()


def discriminant(q):
    _, c1, c2, c3, c4 = coefficients(q)
    assert c1 == 0
    return s.expand(c3**2-4*c2*c4)


def cover():
    q = (u+v+w, u-v-w, -u+v-w, -u-v+w)
    assert s.expand(discriminant(q) - 8*s.prod(2*j*j-u*u-v*v-w*w for j in (u,v,w))) == 0
    assert discriminant([1,1,t-1,-t-1]) == 4*(2-t*t)
    assert discriminant([1,1,1,-3]) == -8
    assert discriminant([1,1,-1,-1]) == 8
    # q_k=1 and a second coordinate determined by centering
    q = (1,u,v,-1-u-v)
    _,_,a,b,c = coefficients(q)
    p = [h+(1-h)*j for j in q]
    eq = h*h*a - h*(1-h)*b+(1-h)**2*c
    assert s.expand(s.prod(p)-h**4-(1-h)**2*eq) == 0
    assert s.Poly(eq,h).LC() == -1
    print("Double plane, pair restriction and normalized product verified.")


def fan():
    E = [s.eye(3)[:,i] for i in range(3)] + [-s.ones(3,1)]
    def vec(x,y): return x.col_join(y)
    rays, cones = {}, []
    for i in I:
        rays['A',i] = vec(E[i],s.zeros(3,1))
        rays['B',i] = vec(E[i],4*E[i])
    for i,j in permutations(I,2):
        rays['C',i,j] = vec(E[i]+E[j],E[i]+3*E[j])
        assert rays['C',i,j]-rays['A',i]-rays['B',j]==vec(s.zeros(3,1),E[i]-E[j])
        cones.extend([(('A',i),('C',i,j)), (('B',j),('C',i,j))])
    def index(a,b):
        M = rays[a].row_join(rays[b])
        return gcd(*[int(M.extract(pair,(0,1)).det()) for pair in combinations(range(6),2)])
    assert len(rays)==20 and len(cones)==24
    assert all(index(*e)==1 for e in cones)
    coarse = cones[:]
    for i,j in combinations(I,2):
        a,b,m = ('C',i,j),('C',j,i),('M',i,j)
        assert index(a,b)==2
        rays[m] = (rays[a]+rays[b])/2
        coarse.append((a,b))
        cones.extend([(a,m),(m,b)])
    assert len(rays)==26 and len(cones)==36 and all(index(*e)==1 for e in cones)
    for edges in (coarse,cones):
        S = list(dict.fromkeys(i for e in edges for i in e))
        for i in S:
            adj = [j for e in edges if i in e for j in e if i!=j]
            assert len(adj)==(2 if i[0]=='M' else 3)
            # Weighted with the saturated primitive transverse vectors.
            bal=sum((rays[j]/index(i,j) for j in adj),s.zeros(6,1))
            assert bal.row_join(rays[i]).rank()==1
        for e,f in combinations(edges,2):
            # A common interior intersection would give a strictly positive
            # dependence after negating the generators of the second cone.
            if set(e)&set(f):
                if s.Matrix.hstack(*[rays[i] for i in set(e+f)]).rank()==2:
                    m=next(iter(set(e)&set(f)))
                    a,b=[next(i for i in z if i!=m) for z in (e,f)]
                    n=s.Matrix.hstack(rays[a],rays[b],rays[m]).nullspace()[0]
                    assert n[0]*n[1]>0
            else:
                W=s.Matrix.hstack(rays[e[0]],rays[e[1]],-rays[f[0]],-rays[f[1]])
                ns=W.nullspace()
                assert len(ns)<=1
                if ns: assert min(ns[0])<0<max(ns[0])
    V=list(rays)
    R=-2*s.eye(len(V))
    for i,j in cones:
        R[V.index(i),V.index(j)]=R[V.index(j),V.index(i)]=1
    assert R.rank()==20 and sum(R)==20
    assert R*s.Matrix.hstack(*rays.values()).T==s.zeros(26,6)
    print("Fan verified. 20 rays/30 cones, 26 rays/36 cones after resolution. Boundary rank 20, square 20.")


def six(c):
    _,c1,c2,c3,c4,c5,c6 = c
    assert c1==0
    lam = -c5/(2*c6)
    return c2+c3*lam+c4*lam**2-c6*lam**4


def singular():
    for i in (1,2,3):
        j=6-i
        assert (six(coefficients([j]*i+[-i]*j))==0) == (i==2)
    K,J,L,R=s.symbols('K J L R')
    poly=((z-1)**4+K*(z-1)**2-J*(z-1)+L)*((z+2)**2-R)
    F=six(s.Poly(poly,z).all_coeffs())
    assert [s.diff(F,d).subs({K:0,J:0,L:0,R:0}) for d in (K,J,L,R)]==[0,6,28,-s.Rational(9,16)]
    assert s.cancel(F.subs({J:0,R:0,L:K**2/4}))==0
    # Split the first double root, with the other two fixed.
    a,b=u,v
    c=-a-b
    B=-a*b*c
    poly=((z-a)**2-R)*(z-b)**2*(z-c)**2
    F=six(s.Poly(poly,z).all_coeffs())
    assert s.cancel(F.subs(R,0))==0
    assert s.cancel(s.diff(F,R).subs(R,0)-B*(2*a**3-B)/a**6)==0
    assert s.expand(2*a**3-B-a*(a-b)*(a-c))==0
    print("Two-support test, double-root transverse form and (4,2) local coefficients verified.")


def incidence():
    def match(L):
        if not L:
            yield frozenset()
            return
        for k in L[1:]:
            for rest in match(tuple(x for x in L if x not in (L[0],k))):
                yield rest | {(L[0],k)}
    lines = list(match(tuple(range(6))))
    points = list(combinations(range(6),2))
    assert len(lines)==len(points)==15
    assert all(sum(p in l for l in lines)==3 for p in points)
    assert all(len(m&n)<=1 for m,n in combinations(lines,2))
    print("Verified 15 matchings and 15 triple points.")


def six_boundary():
    # Determinant over the integers using fraction-free Gaussian elimination.
    def det(A):
        B = [row[:] for row in A]
        last, sign = 1, 1
        for k in range(len(B)-1):
            if not B[k][k]:
                nxt = next((j for j in range(k+1,len(B)) if B[j][k]), None)
                if nxt is None:
                    return 0
                B[nxt], B[k] = B[k], B[nxt]
                sign *= -1
            pivot = B[k][k]
            for i in range(k+1,len(B)):
                for j in range(k+1,len(B)):
                    val = B[i][j]*pivot-B[k][j]*B[i][k]
                    assert val % last == 0
                    B[i][j] = val//last
            last = pivot
        return sign*B[-1][-1]

    def matching(L):
        if not L:
            yield frozenset()
            return
        for k in L[1:]:
            for tail in matching(tuple(a for a in L if a not in (L[0],k))):
                yield tail | {(L[0],k)}

    labels = tuple(range(6))
    pairs = list(combinations(labels,2))
    M = list(matching(labels))
    D = [set((0,)+a) for a in combinations(range(1,6),2)]
    v = [[int((i in d)==(j in d)) for (i,j) in pairs] for d in D]
    w = [[int(p not in m) for p in pairs] for m in M]
    rays = v+w
    assert len({tuple(r) for r in rays}) == 25
    def allowed(i,k):
        return all(len(set(e)&D[k])==1 for e in M[i-10])
    for i in range(10,25):
        can = [k for k in range(10) if allowed(i,k)]
        assert len(can)==4
        assert [sum(v[k][a] for k in can) for a in range(15)] == [2*z for z in rays[i]]
    cones = []
    for p in pairs:
        triple = [i+10 for i,m in enumerate(M) if p in m]
        assert len(triple)==3
        cones.append(tuple(triple))
        for f,g in combinations(triple,2):
            compatible = [k for k in range(10) if allowed(f,k) and allowed(g,k)]
            assert len(compatible)==2
            cones.extend((k,f,g) for k in compatible)
    assert len(cones)==len(set(cones))==105
    assert len({edge for c in cones for edge in combinations(c,2)})==105
    for c in cones:
        assert any(abs(det([[rays[i][j] for j in cols] for i in c]))==1
                   for cols in combinations(range(15),3))
    G = [[sum(a*b for a,b in zip(r,s)) for s in rays] for r in rays]
    mins = {}
    for c,d in combinations(cones,2):
        subset = sorted(set(c+d))
        g = det([[G[i][j] for j in subset] for i in subset])
        n = len(subset)
        mins[n] = min(mins.get(n,g),g)
    assert mins == {4:256,5:512,6:1536}
    print("Sextic fan over finite marks verified. 25 rays, 105 edges, 105 maximal cones.")
    print("Minimum Gram determinants for pairs of cones:",dict(sorted(mins.items())))

    T,U,lam,a,b,c = s.symbols('T U lam a b c')
    X = lambda T: T**2*(T-lam)
    P = lambda T: 1+a*X(T)+b*T*X(T)+c*X(T)**2
    W = T**2+T*U+U**2-lam*(T+U)
    assert s.expand(P(T)-P(U)-(T-U)*(W*(a+c*(X(T)+X(U))+b*T)+b*X(U)))==0
    assert s.expand(P(T).subs({lam:0,a:0,b:-3,c:2})-(1-T**2)**2*(1+2*T**2))==0
    for delta in (1,-1):
        R = s.Symbol("R")
        h1,h2,h3,h4 = x+y+z,x-y-z,-x+y-z,-x-y+z
        diff = (-h1-h2+h3+h4+h1**2+h2**2-h3**2-h4**2-delta*R/2)
        assert s.expand(diff.subs(x,-delta*R/2)-3*delta*R/2-8*y*z)==0
    print("Divided differences, retained collisions and both triple-point charts verified.")


if __name__=='__main__':
    cover()
    fan()
    singular()
    incidence()
    six_boundary()
