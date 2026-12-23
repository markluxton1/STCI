"""Exact small fan checks for the marked rational quartic. Python 3.9+, no packages."""
from itertools import combinations, product
from math import gcd
from fractions import Fraction as F

def add(u, v):
    return tuple(x+y for x, y in zip(u, v))

def neg(u):
    return tuple(-x for x in u)

def cross(u, v):
    return tuple(u[i-2]*v[i-1]-u[i-1]*v[i-2] for i in range(3))

def dot(u, v):
    return sum(x*y for x, y in zip(u, v))

def prim(u):
    d = gcd(*u) or 1
    return tuple(x//d for x in u)

def signed(S):
    return set(S) | {neg(x) for x in S}

def project(v):
    # z_i = x_i/x_0, q=U/V, eta=U^2/V
    a, b, c = v
    return a+b-c, -2*a+2*b-c

def reverse(v):
    a, b, c = v
    return b-c, a-c, -c

# Repository equations (6), (7) in the z_i lattice.
N = [(-1,-1,-1), (1,0,0), (0,1,0), (0,0,1),
     (0,2,3), (-1,-3,-3), (1,3,4), (-1,-3,-4)]
W = [(2,4,6),(3,4,6),(3,1,6),(2,1,6),
     (2,4,0),(3,4,0),(3,0,5),(3,1,5),
     (2,0,7),(0,5,7),(1,5,7),(2,1,7)]
P = list(combinations(range(4), 3))

def overlay(fan):
    # All possible two-generator sectors in projected product cones.
    # Same-factor sectors use adjacent rays. Mixed sectors use any pair.
    rays = {N[i] for s in fan for i in s}
    pairs = {(N[i], N[j]) for s in fan for i, j in combinations(s, 2)}
    pairs |= {(neg(u), neg(v)) for u, v in pairs}
    pairs |= {(u, neg(v)) for u in rays for v in rays}
    sectors = [(u,v,cross(u,v)) for u,v in pairs if any(cross(u,v))]
    hits = signed(rays)
    for (a,b,n), (c,d,m) in combinations(sectors, 2):
        z = prim(cross(n,m))
        if not any(z):
            continue
        # Signs of the coefficients in both sectors, via Gram determinants.
        test = (dot(cross(a,z),n), dot(cross(z,b),n),
                dot(cross(c,z),m), dot(cross(z,d),m))
        if min(test) >= 0:
            hits.add(z)
        if max(test) <= 0:
            hits.add(neg(z))
    return hits

def det(u,v):
    return u[0]*v[1]-u[1]*v[0]

def verify():
    single = {project(v) for v in N[:4]}
    pencil = signed([(1,0),(0,1),(1,1),(1,-1)])
    target = signed(single) | pencil
    assert (len(single),len(signed(single)),len(pencil),len(target)) == (4,8,8,12)
    assert len(single | pencil) == 10
    half = [(1,0),(1,1),(1,2),(0,1),(-1,2),(-1,1)]
    cyclic = half + [neg(v) for v in half]
    assert set(cyclic) == target
    assert all(det(u,v)==1 for u,v in zip(cyclic,cyclic[1:]+cyclic[:1]))
    braid = {tuple(sum(t) for t in zip(*s))
             for k in range(1,4) for s in combinations(N[:4],k)}
    for label,fan,size in [('P3',P,14),('W',W,44)]:
        rays = overlay(fan)
        assert len(rays)==size and braid <= rays
        assert {reverse(v) for v in rays} == rays
        assert {prim(project(v)) for v in rays if any(project(v))} == target
        for v in rays:
            x,y = project(v)
            assert project(reverse(v)) == (x,-y)
            assert reverse(v)[0] == x-v[0]
        print(label, len(rays), 'marked pair rays, 12 transverse rays')
    # Crossing times as integral linear functionals scaled by 12.
    D = [(0,0),(4,-4),(6,-3),(6,-6),(8,-4),(12,0)]
    def normal(a,b):
        v = prim(add(a,neg(b)))
        return max(v,neg(v))
    assert signed([(y,-x) for a,b in combinations(D,2)
                   for x,y in [normal(a,b)]]) == target
    lattice = [(x,y) for x,y in product(range(12),repeat=2)
               if all(F(dot(d,(x,y)),12).denominator==1 for d in D)]
    assert lattice == [(0,0),(6,0)]
    print('Generic crossing lattice index',144//len(lattice))
    # No slope triangle generates the mixed q, eta, u concurrence.
    wanted = {(1,0),(0,1),(1,-1)}
    triangles = [{normal(a,b) for a,b in combinations(s,2)}
                 for s in combinations(D,3)]
    assert wanted not in triangles
    assert {(1,-1)} in triangles
    print('Three-label distinction verified.')

if __name__ == '__main__':
    verify()
