import sympy as s
x,a,t,y,p=s.symbols('x a t y p')
b=(1+t)/4;c=(1-t)/2;U=a/2+b*x;N=c+x;W=(x*x+x+a)/2
X=(3*W+x*c)*W**2-(3*U+a/2+x*c/2)*W*N*x
L1=(a+t*t-3*t+5)/8; pol=3*(x-t+2)/8
def cf(f,i):
 return s.expand(f).coeff(x,i)
def Dlin(f): return N*cf(f,3)+(W+x*N)*cf(f,4)
def Dquad(f):
 return N*(cf(f,3)+2*x**3*cf(f,6)+x**4*cf(f,7))+(W+x*N)*(cf(f,4)+x*cf(f,5)+x**3*cf(f,7)+2*x**4*cf(f,8))
def image(f):
 R=s.expand(W*f)
 l=sum(cf(R,i)*x**i for i in (0,1,3,4))
 m=sum(cf(R,i+6)*x**i for i in (0,1,3,4))
 q=s.expand(f*N-2*x**5*m)
 assert s.expand(l+x**6*m-R)==0 and cf(q,9)==0
 G=s.expand(N*Dlin(l)-2*x**5*U*Dlin(m)+m*(2*x**3*N**2-2*x**2*N*W-x*W**2)-W*Dquad(q)-f*pol-L1*s.div(f-f.subs(x,p),x-p,x)[0])
 return [f.subs(x,p)]+[cf(G,i) for i in range(6)]
fs=[x**j*(a-x*x) for j in (0,3,6)]+[x**j*(a*x-x*x) for j in (0,3,6)]
if __name__=='__main__':
 out=s.Matrix([image(f) for f in fs]+[[0]+[cf(W**2,i) for i in range(6)]]).T
 print(out)
 print("zero",s.simplify(out.subs({t:0,a:1,p:1})).rank())
 print("one",s.simplify(out.subs({t:0,a:4,p:2})).rank())
 open('triplemat.txt','w').write(str(out))
