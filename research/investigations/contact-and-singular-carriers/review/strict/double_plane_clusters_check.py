"""Exact controls for the double-plane contacts, descent and optional integer estimate."""
from fractions import Fraction
from math import comb, gcd
import sympy as sy

def eq(x,y):
    assert sy.cancel(x-y)==0

m,h,j,l,b=sy.symbols("m h j l b")
F=m*(3*m-1)
target=2*((2*j+1)*m-h)/(j*(j+1))
eq(F-2*m*m,m*(m-1))
eq((F-h*target).subs(m,1),2*(h-j)*(h-j-1)/(j*(j+1)))
eq(F-h*target,m*(m-2)/2+
   (j*(j+1)-1)*m*m/(2*j*(j+1))+(2*h-(2*j+1)*m)**2/(2*j*(j+1)))
eq(((2*j+1)*b-l)/(j*(j+1))-b**2/l,
   (l-b*j)*(b*(j+1)-l)/(j*(j+1)*l))
print('Even cluster comparisons, integer piecewise estimate and improvement verified.')

def check_characters(Q,total):
    assert sum(Q)<=total
    assert all(q>=qnext for q,qnext in zip(Q,Q[1:]))
    assert len(Q)*Q[-1]<=sum(Q)

# Split y^(2b)-z^a: M=2b/g, graph exponent c=a/g. Every chart has d=2b
# up to depth c. The sufficient ideal contains exactly y^i t^w with
# w+c*i >= c*(b-1). The last character also equals the direct L² count.
# Directly, on the weighted chart y=t^c*x, z=t^M a monomial y^i z^j
# is nonintegrable exactly when c*(i+1)+M*(j+1) <= b*c.
brieskorn=0
for B in range(1,14):
    for a in range(2,36):
        g=gcd(2*B,a)
        M,c=2*B//g,a//g
        Q=[0]*M
        for i in range(B-1):
            for w in range(c*(B-1-i)):
                Q[w%M]+=1
        count=sum(2*B*(w+1)+a*(i+1)<=B*a
                  for i in range(B) for w in range(a))
        assert Q[-1]==count and sum(Q)==c*B*(B-1)//2
        check_characters(Q,c*B*(B-1)//2)
        nu=(2*B-1)*(a-1)-2*count
        assert nu>=a*B-2*B+1
        brieskorn+=1
        if (B,a) in [(3,5),(4,10),(6,11)]:
            print('y^%d-z^%d'%(2*B,a),'Q =',Q,'pg =',count,'nu =',nu)
print(brieskorn,'one-level contacts, including nontrivial characters, checked.')

# Two-stage examples: (y^2-z)^r-z^n, M=2r. The graph roots have first
# coefficient +1 or -1 at t^r. They split at order r+2(n-r). Conditions
# up to r have h=r-1, after that each of two clusters has h=ceil(r/2)-1.
# At each weight w=i*r+j, y^i t^j is pulled back to t^w(±1+x)^i.
# Compute linear constraint ranks per weight and original t-character.
for r,n in [(3,4),(3,7),(4,7),(5,8),(7,11)]:
    M=2*r
    h0,h1=r-1,(r-1)//2
    gap=2*(n-r)
    threshold=r*h0
    Q=[0]*M
    for w in range(threshold+gap*h1):
        for char in range(M):
            indices=[i for i in range(w//r+1) if (w-i*r)%M==char]
            if w<threshold:
                Q[char]+=len(indices)
                continue
            if not indices:
                continue
            matrix=[[comb(i,d)*sign**(i-d) if i>=d else 0 for i in indices]
                    for sign in [-1,1] for d in range(h1)
                    if w-threshold+gap*d<gap*h1]
            Q[char]+=sy.Matrix(matrix).rank()
    total=r*h0*(h0+1)//2+gap*h1*(h1+1)
    check_characters(Q,total)
    print('(y²-z)^%d-z^%d'%(r,n),'Q =',Q,'last =',Q[-1],'average =',Fraction(sum(Q),M))

# Norm examples including l/b > 2. The Chebyshev identity gives
# B^2-A^2*(y^(2b)-z^(2s))=z^(2js), ord B(y,0)=j*b.
y,z=sy.symbols('y z')
for B,s,J in [(1,3,2),(2,5,3),(3,4,4),(3,5,7)]:
    delta=y**(2*B)-z**(2*s)
    T=sy.expand(z**(J*s)*sy.chebyshevt(J,y**B/z**s))
    U=sy.expand(z**((J-1)*s)*sy.chebyshevu(J-1,y**B/z**s))
    eq(T*T-U*U*delta,z**(2*J*s))
    assert sy.degree(T.subs(z,0),y)==J*B
    geom=sum(B*(w+1)+s*(i+1)<=B*s for i in range(B) for w in range(2*s))
    nu=(2*B-1)*(2*s-1)-2*geom
    bound=2*s*B-2*B+1
    assert nu>=bound
    print('Chebyshev norm a,b,l =',2*J*s,B,J*B,'nu =',nu,'bound =',bound)
