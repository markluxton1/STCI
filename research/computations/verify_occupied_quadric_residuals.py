"""Exact arithmetic and local controls, not a singleton realization."""
import sympy as S

T, t, s = S.symbols("T t s")
P = (T-1)**3*(T+1)**2
gamma = S.cancel(T-5*P/S.diff(P, T))
assert S.cancel(gamma-(T+5)/(5*T+1)) == 0
assert [S.diff(gamma,T).subs(T,c) for c in (1,-1)] == [S.Rational(-2,3),S.Rational(-3,2)]

def budget(a, b, blocks, k, off=0):
    return 8*off+8*sum(blocks[:k])+6*k*k-4*(a+b)*k

assert budget(4,5,[3],1,2) == budget(4,5,[2],1,3) == 10
for blocks, val, req in [([15,12,11,11,11],-8,0),([15,13,11,11,10],0,1)]:
    assert sum(blocks)==60
    assert budget(15,16,blocks,2)==val < req+1
    assert blocks[1]-blocks[2]-1 == req
    assert val < req
    assert budget(15,16,blocks,5)==10

# Local finite residual CI passing the length screen but failing its
# scheme-level strengthening. Exact standard monomials for the GB.
H = S.groebner([t*s,t*t+s**4],t,s,domain=S.QQ)
basis=[1,t,s,s**2,s**3,s**4]
assert H.is_zero_dimensional
assert [H.reduce(S.sympify(b))[1] for b in basis]==basis
assert H.reduce(s**5)[1]==0 and H.reduce(t**3)[1]==0
assert H.reduce(s**3)[1]==s**3
assert S.groebner([t*s,t*t+s**4,s],t,s,domain=S.QQ).reduce(t*t)[1]==0
assert 2 <= 6 <= (9//2-1)*2
assert 6 < 9-1

# The abstract residual flag satisfies ordinary linkage and lengths.
def vec(f):
    r = S.Poly(H.reduce(S.expand(f))[1],t,s)
    return S.Matrix([r.coeff_monomial(b) for b in basis])

def ideal(gens):
    columns = [vec(g*b) for g in gens for b in basis]
    return S.Matrix.hstack(*columns).columnspace() if columns else []

flag = [[],[],[s**4],[s**3],[t+s*s,s**3],[t,s*s],[t,s],[1],[1]]
spaces = [ideal(g) for g in flag]
assert [len(I) for I in spaces] == [0,0,1,2,3,4,5,6,6]
for i in range(9):
    assert len(spaces[i])+len(spaces[8-i]) == 6
    assert all(H.reduce(S.expand(f*g))[1]==0 for f in flag[i] for g in flag[8-i])
assert S.Matrix.hstack(*spaces[5],vec(s)).rank() == 5

# Actual quartic–quintic contact types, in the displayed coordinates.
z,x,y,w = S.symbols("z x y w")
U=z*z*y-x**3
V=y**3-x*w*w
F=z*U-w*V+(x*y-z*w)*(x*y+z*w)
G=(x*x+y*w)*U+(y*y+z*x)*V
for c in [1,-1]:
    Q=x*y-c*z*w
    chart={z:1,x:t,y:t**3,w:c*t**4}
    dyw=lambda A,B:S.expand((S.diff(A,y)*S.diff(B,w)-S.diff(A,w)*S.diff(B,y)).subs(chart))
    assert S.expand(dyw(F,Q)-(t**10-c))==0
    if c==1:
        assert S.rem(dyw(G,Q)+4*t*t,t**5-1,t)==0
        assert all(S.rem(S.expand(S.diff(F,var).subs(chart)),t**5-1,t)==0 for var in (z,x,y,w))
    else:
        assert S.gcd(S.Poly(S.diff(F,y).subs(chart),t), S.Poly(S.diff(F,w).subs(chart),t)).degree()==0
for n in range(1,10):
    assert sum(10 for i in range(1,2*n)) == 20*n-10
    assert sum(5+5*(i%3==0) for i in range(1,3*n)) == 20*n-10
print("Occupied-quadric residual arithmetic, local scheme, and normal-gradient controls passed")
