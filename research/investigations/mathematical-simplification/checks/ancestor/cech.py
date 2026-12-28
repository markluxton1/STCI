"""Verify all primitive linear directions for STCI-R-0071 by Cech duality.

Requires SymPy and M2 on PATH. No repository data used. Run from any directory
and allow this script to write cech.m2 beside itself. Characteristic zero.
"""
from pathlib import Path
import sympy as sp
import subprocess
folder=Path(__file__).resolve().parent
x,y,z,w,t,b,c,A,B=sp.symbols("x y z w t b c A B")
mon=[(i,n-i) for n in range(4) for i in range(n+1)]
def trunc(expr):
 return sum(v*A**i*B**j for (i,j),v in sp.Poly(expr,A,B).terms() if i+j<=3)
def mult(*xs):
 y=1
 for v in xs:y=trunc(v*y)
 return y
# A=U/t^4 and B=V/t^3. The opposite chart has w=t^4 C,
# tau=t^-1 D, Uprime=t^-4 H and Vprime=t^-3 E.
C=1+A+3*B/2
Ci=trunc(sum((1-C)**i for i in range(4)))
D=mult(1+B,Ci)
E=Ci-mult(D,D,D)
H=Ci-mult(D,D,D,D)-3*mult(D,E)/2
assert mult(H**3)==B**3/8 and mult(E**3)==8*A**3
# The moment columns test t^(-n-1) U^i V^j in H^1(W4(3)).
# All powers on the opposite chart pair to zero.
rows=[]
for a,d in mon:
 F=mult(C,C,C,*([H]*a+[E]*d))
 for l in range(21-7*(a+d)):
  pol=sp.Poly(F,A,B)
  rows.append([pol.nth(i,j) if n==l+4*a+3*d+4*i+3*j-13 else 0 for i,j in mon for n in range(8)])
  F=mult(F,D)
M=sp.Matrix(rows)
assert M.shape==(70,80) and M.rank()==50
W=sp.Matrix.hstack(*M.nullspace())
assert M*W==sp.zeros(70,30)
assert W.shape==(80,30)
topmap=W[-32:,:]
assert topmap.rank()==29
res=[{(i,j):sp.Poly(sum(W[8*mon.index((i,j))+n,k]*t**n for n in range(8)),t)
      for i,j in mon} for k in range(30)]
obstruction=sp.zeros(3,32)
for k,pairs in enumerate((((0,5),(9,-6),(18,-4),(27,-8)),((2,1),(29,-8)),((4,1),(13,2),(22,12),(31,-40)))):
 for i,h in pairs:obstruction[k,i]=h
assert obstruction.rank()==3 and obstruction*topmap==sp.zeros(3,30)
print('Cech moment space has dimension 30 and top image rank 29')
# Parameterize permitted tops. Any right inverse of the image suffices.
def section(M):
 C=list(M.rref()[1])
 R=list(M[:,C].T.rref()[1])
 return sp.eye(M.cols)[:,C]*M[R,C].inv()*sp.eye(M.rows)[R,:]


def chart_equations(p,r):
 tops=sp.Matrix([[sp.Poly(t**k*p**i*r**(3-i),t).nth(j) for k in range(5)]
                 for i in range(4) for j in range(8)])
 alpha=(section(topmap)*tops).row_join(topmap.nullspace()[0])
 N0=(obstruction*tops).row_join(sp.zeros(3,1))
 mid=[sp.Poly(r**2*col[2,0].as_expr()-2*p*r*col[1,1].as_expr()+p**2*col[0,2].as_expr(),t)
      for col in res]
 assert (sp.Matrix([[pol.nth(j) for pol in mid] for j in range(6,8)])*alpha).applyfunc(sp.expand).is_zero_matrix
 N=N0.col_join(sp.Matrix([[pol.nth(j) for pol in mid] for j in range(6)])*alpha).applyfunc(sp.expand)
 # Actual quartic with symbol f(rU-pV), using explicit inverse of R=Q-tP/2.
 q=x*w-y*z
 g1,g2,g3=x**2*z-y**3,x*z**2-y**2*w,y*w**2-z**3
 def quartic(j):
  if p==b*t:
   # Here (b+1/2)t f has three gaps. At b=-1/2 we instead rule out all ancestors below.
   f=t**j
  elif j%3==1:
   f=t**j-(p.coeff(t,1)+r.coeff(t,0)/2)*t**(j+1)
  else:
   f=t**j-r.coeff(t,1)*t**(j+2)/2
  R=sp.Poly(-(p+t*r/2)*f,t)
  assert not any(R.nth(i) for i in (2,5,8))
  J=sum(R.nth(i)*G for i,G in zip([0,1,3,4,6,7,9,10],
     [x*g1,y*g1,z*g1,w*g1,z*g2,w*g2,-z*g3,-w*g3]))
  pt=sp.Poly(r*f-J.diff(w).subs({x:1,y:t,z:t**3,w:t**4}),t)
  assert pt.degree()<=8
  Q=sum(pt.nth(i)*T for i,T in enumerate((x*x,x*y,y*y,x*z,x*w,y*w,z*z,z*w,w*w)))
  F=J+q*Q
  chart={x:1,y:t,z:t**3,w:t**4}
  assert sp.expand(F.diff(w).subs(chart)-r*f)==0
  assert sp.expand((F.diff(z)+3*t*F.diff(w)/2).subs(chart)+p*f)==0
  return F
 u,v=sp.symbols("U V")
 free=(0,2,3,5,6,8) if p==b*t else (0,1,3,4,6,7)
 actual=[quartic(j) for j in free]+[q**2]
 forms=[sp.Poly(F.subs({x:1,y:t,z:t**3+v,w:t**4+u+3*t*v/2}),u,v,t) for F in actual]
 assert all(F.as_expr().subs({u:0,v:0})==0 for F in forms)

 # Pair F alpha and U F alpha against t^(-k-1). The first ten equations
 # annihilate the target plane, and the last two retain both target values.
 def tensor(i,n):
  rows=[]
  for k in range(n):
   tmp=[]
   for col in res:
    for F in forms:
     tmp.append(sum(cf*col[a+i,j].nth(k-l) for (a,j,l),cf in F.terms() if a+i+j<=3 and l<=k))
   rows.append(tmp)
  return (sp.Matrix(rows)*sp.kronecker_product(alpha,sp.eye(7))).applyfunc(sp.expand)
 R0=tensor(0,3)
 S0=tensor(1,9)
 def emit(M):
  return "matrix "+str(M.tolist()).replace('[','{').replace(']','}').replace('**','^').replace(' ','')
 return "N=sub("+emit(N)+",R); T=sub("+emit(R0[[0,2],:])+",R); P=sub("+emit(R0[[1],:].col_join(S0))+",R);\n"

# Endpoint charts. In the exceptional rank jump check N itself.
script='R=QQ[b];\n'
for p,r in [(1+t,b*t),(1+t,b),(b*t,sp.Integer(1)),(sp.Integer(1),t)]:
 script+=chart_equations(p,r)
 script+=r"""
E0=map(R^42,R^63,transpose N**id_(R^7));
X=map(R^42,R^(numRows P),transpose P); Y=map(R^42,R^2,transpose T);
G=gb (E0|X);
assert((b*Y)%G==0);
"""
 if p==b*t: script+='assert(rank sub(N,{b=>-1/2})==6);\n'
 if p==1: script+='assert(Y%G==0);\n'
 script+=f'print "Verified endpoint {p}, {r}";\n'

# Interior chart. Use QQ[b,c] and no generic-point specialization.
script+='R=QQ[b,c];\n'+chart_equations(1+t,b+c*t)
script+=r"""
-- The last three variables are solved by a pivot of determinant -384b.
ids=toList(0..2); cols=toList(3..5); rr={0,1,3};
A=submatrix(N,rr,ids); B=submatrix(N,rr,cols);
assert(det B==-384*b);
Q=(id_(R^3)*(det B))||(-(matrix table(3,3,(i,j)->(-1)^(i+j)*det submatrix(B,delete(j,ids),delete(i,ids))))*A);
assert(submatrix(N,rr,0..5)*Q==0);
U=P*(Q**id_(R^7)); V=T*(Q**id_(R^7));
-- Entire line at b=2, without inverting c or c-8.
R1=QQ[s]; atLine=map(R1,R,{2_R1,s});
assert(atLine(N*Q)==0);
Y=atLine(U||V);
assert(matrix{{1,s-5,5-s,s-5,5-s,-1,-1,0,0,0,-2,0}}*Y==0);
assert(matrix{{0,-4*s+8,4*s-8,-4*s+8,4*s-8,-2*s+8,-8,0,0,0,-s,2}}*Y==0);
print "Line relations verified";
use R;
-- Away from b=2 test exact module membership over QQ[b,c].
K=matrix apply(entries(N*Q),r->apply(r,z->z//(b-2)));
assert(entries(N*Q)==entries((b-2)*K));
m=map(R^3,R^9,transpose K);
genE=gens gb saturate(image m,ideal(b*(b-c)));
assert(numColumns genE==3);
E=map(R^21,R^21,genE**id_(R^7));
U0=map(R^21,R^10,transpose U)%gb E;
V0=map(R^21,R^2,transpose V)%gb E;
time G=gb(E|U0);
assert(((b*c*(b-c)*(b-2))^2*V0)%G==0);
print "Open membership verified";
"""
out=folder/'cech.m2'
out.write_text(script)
subprocess.run(['M2','--script',str(out)],check=True)
