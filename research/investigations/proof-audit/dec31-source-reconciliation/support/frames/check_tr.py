import sympy as s
q,u,v,A,B,C,D,l,r,w,z,x,y=s.symbols("q u v A B C D l r w z x y")
P=q**4+(D*q+C)*(A-B*q)
assert s.expand(P-q**4+B*D*q*q-(A*D-B*C)*q-A*C)==0
def red(f):
    a,b=s.fraction(s.cancel(f))
    return s.rem(s.cancel(a*s.invert(b,P,q)),P,q)
def trace(f,n=4):return sum(s.Poly(red(f*q**i),q).nth(i) for i in range(n))
V=red(1/(A-B*q))
U=red(q*V)
assert s.expand(red(1+B*U-A*V))==0
assert s.expand(red(U**4+D*U*V**2+C*V**3))==0
assert s.cancel(trace(q))==0
assert s.cancel(trace(A-B*q)/4-A)==0
assert s.cancel(trace(q**4*V)/4+C)==0
assert s.cancel((A*trace(1/q)-trace((A-B*q)/q))/4-B)==0
assert s.cancel(-(C*trace(1/q)+trace(q**3*V))/4-D)==0
print('Verified trace inverse independently of discriminants, using the rank-four algebra.')
F=x**4+B*z**2*x*y-l**2*z**3*w
G=y**4+D*x*y*w**2+l**2*z*w**3
tr={l:l*r,B:B*r,D:D*r,y:y/r,w:w/r**2}
assert s.cancel(F.subs(tr,simultaneous=True)-F)==0
assert s.cancel(G.subs(tr,simultaneous=True)*r**4-G)==0
for b,d in [(2,3),(0,1),(1,0)]:
    pp=[s.expand(a.subs({l:0,B:b,D:d,z:1,w:1})) for a in (F,G)]
    # The generic transverse fiber with z=w=1 splits into local length on L and the torus.
    R=s.groebner(pp+[x**16],x,y,order='grevlex')
    leading=[tuple(g.LM(order=R.order).exponents) for g in R.polys]
    degree=sum(not any(i>=a and j>=b1 for a,b1 in leading) for i in range(17) for j in range(17))
    assert degree==(8 if b*d else 16),degree
    print('line length at infinity',b,d,degree)
