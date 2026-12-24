from sympy import symbols, Rational as Q, expand, factor, cancel, Poly, QQ
z,t,y,w,j,m,v=symbols('z t y w j m v')
def P(z,x,y,w):
    q=z*w-x*y
    H=z*z*y-x**3
    K=z*y**2-x**2*w
    return -(y+w)*(16*H+(16*z+8*x)*q)+(4*y+w)*K-y**2*q
assert expand(P(w,4*y,64*t,256*z)-2**16*P(z,t,y,w))==0
D=t*(t+2)
a=t+4
l=3*t/2-1
PP=P(1,t,t**3+v,t**4+l*v+m)
assert expand(PP-(-2*D**3*m+Q(3,4)*D**2*v**2-3*D*a*m*v+a*v**3-a**2*m**2))==0
print('Quartic and reversal correct')
# independent truncated substitution. j represented by j*x^3.
R=QQ.frac_field(t,j)
class S:
    def __init__(self,x):
        self.p= (list(x) + [R.zero]*5)[:5] if isinstance(x,list) else [R.convert(x)]+[R.zero]*4
    def __add__(self,b):
        if not isinstance(b,S): b=S(b)
        return S([a+q for a,q in zip(self.p,b.p)])
    __radd__=__add__
    def __neg__(self): return S([-a for a in self.p])
    def __sub__(self,b): return self + (-b)
    def __rsub__(self,b): return b+(-self)
    def __mul__(self,b):
        if not isinstance(b,S): b=S(b)
        return S([sum([self.p[i]*b.p[k-i] for i in range(k+1)],R.zero) for k in range(5)])
    __rmul__=__mul__
    def __pow__(self,n):
        if n<0:
            q=[R.one/self.p[0]]
            for k in range(1,5):
                q.append(-sum([self.p[i]*q[k-i] for i in range(1,k+1)],R.zero)/self.p[0])
            return S(q)**(-n)
        return S(1) if not n else self*(self**(n-1))
    def __truediv__(self,b): return self*(b**(-1) if isinstance(b,S) else S(b)**(-1))
    def __rtruediv__(self,b): return (self**(-1))*b
    def check(self,k):
        assert all(p==0 for p in self.p[:k]),self.p
e=S([R.zero,R.one])
jn=S([R.zero,R.zero,R.zero,R.convert(j)])
Y=t**3+D*e
W=t**4+D*(l*e+Q(3,8)*e**2+jn)
T=4*Y/W
V=64*t/W-T**3
M=256/W-T**4+(1-Q(3,2)*T)*V
Dp=T*(T+2)
ep=V/Dp
b=W**2*Dp/D
U=D*jn+a*e**3/16
Up=M-3*Dp*ep**2/8+(T+4)*ep**3/16
A=9/(4*t)+11/(2*t**2)+5/t**3
B=-Q(3,64)-9/(32*t)-3/(16*t**2)+3/(8*t**3)-3/(4*t**4)+3/(2*t**5)-3/t**6+6/t**7+36/t**8+24/t**9
alpha=-(7*t**2+10*t-4)/(4*t**3)
kappa=(5*t+6)/(2*t**2)
(ep+16*t**(-4)*e*(1+alpha*e)).check(3)
(b-8*t**5*(1+kappa*e)).check(2)
(Up-128*t**(-7)*(U+(A-alpha-4*kappa)*e*U/2+B*e**4/2)).check(5)
print('Original transitions e, b, U correct through stated orders')
c=-(3*t**2+2*t+28)/(4*t**3)
h=9*a/(4*D)
(V/(Dp**3)+t**2/(4*D**2)*(e+c*e**2)).check(3)
(V**2/(Dp**4)-4*t**(-2)/D**2*e**2).check(3)
assert factor(c+h+16*t**(-4)*h.subs(t,4/t)-(3/(2*t)+4/t**2+2/t**3))==0
assert factor(D*((t*l**2+3*t**5/(4*D)-3*t**3)/(-2*t**5)+3*(l/t**4-1/t**3-(2+l)/(t**3*(t+2))))-c)==0
print('Simplified direct transition and residue identity verified')
