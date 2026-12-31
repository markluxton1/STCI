"""Check the finite jet identities in punctual-proof.md with exact rational arithmetic."""
import sympy as S
x,s,t,a,b,c=S.symbols("x s t a b c")
Q=S.Rational
u,v=1+x,1+a*x
low=S.expand((2*a-3)*(v**3-u**4)-(3*a-4)*(u*v**2-u**4))
l2,l3=low.coeff(x,2),low.coeff(x,3)
assert S.factor(l2)==(a-1)*(3*a*a-8*a+6)
assert S.expand(l3-2*(a-1)*(a**3-2*a*a+2))==0
assert S.gcd(l2,l3)==a-1
ad=(3*b-1)/(2*b-1)
assert S.series((6*b**2-3*b)-ad*(3*b**2-2*b),b,0,2).removeO()==-b
print("low-end jet checks passed")

# Compute the quadratic obstruction directly.
p0,B0,C0=S.symbols("p B C")
def truncate(xpoly):
    return S.rem(S.expand(xpoly),x**4,x).expand()
def reverse(u,v):
    u0=u-1
    return tuple(truncate(v**i * sum((-1)**k*S.binomial(j+k-1,k)*u0**k for k in range(4))-1) for i,j in [(2,3),(3,4)])
U,V=reverse(1+p0*x+B0*x*x+C0*x**3,1+x)
L,M,N3=[U.coeff(x,i) for i in (1,2,3)]
H,K,J3=[V.coeff(x,i) for i in (1,2,3)]
assert S.expand(M*H-L*K+B0-(p0-1)*(6*p0**2-8*p0+3))==0
assert S.expand(N3*H-L*J3).coeff(C0)==-1
print('reverse coefficient identities passed')

def quadratic(n,d):
    p=n/d
    return S.cancel(((p-1)*(6*p**2-8*p+3)-s*(1-p)*p.diff(s))*d**3)
quadratic2=quadratic(Q(2,3)+a*s,1+b*s+c*s*s)
assert S.expand(quadratic2.coeff(s,2)+(9*a*a-15*a*b+9*b*b+c)/9)==0
assert S.expand(quadratic2.coeff(s,3)-(a-b)*(18*a*a-24*a*b+9*b*b+4*c)/3)==0
assert S.expand(quadratic2.coeff(s,4)+c*(45*a*a-69*a*b+27*b*b+c)/3)==0
assert S.expand(quadratic2.coeff(s,1)+b/3)==0
assert S.expand(S.cancel(quadratic2.coeff(s,4)/c).subs(c,-9*a*a+15*a*b-9*b*b)+6*(a-b)*(2*a-b))==0
assert S.factor(quadratic2.coeff(s,3).subs({c:-15*a*a,b:2*a}))==18*a**3
quadratic1=quadratic(Q(2,3),1+s)
assert S.expand(9*quadratic1+1+3*s+9*s*s+27*s**3)==0
print('quadratic interpolation passed')

def cubic(n,d,h,q):
    # Here we recompute the reversed slope using symbolic derivatives and invert V'
    # up to the exact order used in the proof.
    p=n/d
    q=q/(d**3*h)
    B=q+s*(1-p)*p.diff(s)
    C=s*(p*p-p-B)*p.diff(s)+s*s*(1-p)**2*p.diff(s,2)/2 + s*(1-p)*q.diff(s)
    return S.cancel(((N3*H-L*J3).expand()).subs({p0:p,B0:B,C0:C}) * d**5*h**2)
assert cubic(Q(2,3),1+s,1-3*s,-Q(1,9)).coeff(s,1)==-Q(2,81)
assert cubic(Q(2,3),1+s,1-3*s,-Q(1,9)).coeff(s,0)==Q(4,81)
r2=cubic(Q(2,3)+s,1+s-3*s*s,1,-(1+3*s)/9)
assert [r2.coeff(s,k) for k in range(3)]==[Q(4,81),Q(19,81),Q(2,27)]
print("cubic interpolation passed")
