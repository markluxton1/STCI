"""Exact rational check for the collision-smoothing sextic--octic example."""
import sympy as sp

u, z = sp.symbols("u z")
lam = sp.Rational(1, 10000)
v = -(u-1)*(u-2)/lam
alpha, beta = v**2/u**3, v**3/u**4
g = (1-13*alpha+12*beta)*(1-14*alpha+12*beta)+lam*beta**2
p = sp.Poly(sp.cancel(u**8*g), u)
assert p.degree() == 12 and p.is_sqf and p.count_roots() == 12
assert sp.gcd(p.as_expr(), u*v) == 1
for num, den in [(u,v), (1,v), (u**4,v**3), (v**2,u**3)]:
    result = sp.Poly(sp.resultant(p.as_expr(), num-z*den, u), z)
    assert result.degree() == 12 and result.is_sqf
