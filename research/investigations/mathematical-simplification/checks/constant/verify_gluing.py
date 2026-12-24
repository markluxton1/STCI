"""Order-three and order-four defect tests for a singleton sextic pair.
Run with Python 3, SymPy, and Macaulay2 (M2 on PATH). All computations
are rational except the stated full-rank mod 101 test and one quadratic
extension. Inputs are generated from the two coordinate charts.
"""
import os, subprocess, tempfile
from functools import reduce
from itertools import combinations_with_replacement
from sympy.polys.matrices import DomainMatrix
import sympy as s
from pathlib import Path
from math import factorial
t,v,B,C,D,F,B1,B2,B3,C1,C2,D1=s.symbols("t v B C D F B1 B2 B3 C1 C2 D1")
def coeff(g,n):
 return g.expand().coeff(v,n)
def chop(g,n=5):
 p=s.Poly(g.expand(),v)
 return sum(p.nth(i)*v**i for i in range(n+1))
def inv(g):
 c=coeff(g,0)
 h=(g-c)/c
 out=s.Integer(1)
 for i in range(5):
  out=1-chop(out*h)
 return out/c
def dot(g):
 return s.expand(g.diff(t)+g.diff(B)*B1+g.diff(B1)*B2+g.diff(B2)*B3+g.diff(C)*C1+g.diff(C1)*C2+g.diff(D)*D1)
def compute(theta):
 y=t**3+v
 w=t**4+(3*t/2-theta)*v+B*v**2+C*v**3+D*v**4+F*v**5
 wi=inv(w); R=chop(y*wi); T=chop(w*inv(y)-t)
 R2=chop(R**2)
 V=chop(2*wi+R2**2-3*R*t*wi)
 M=chop((t*wi-R*R2)/2+theta*V)
 assert coeff(V,1)==t**-7
 out=[]
 Vn=V
 for n,u in [(2,B),(3,C),(4,D),(5,F)]:
  Vn=chop(Vn*V)
  f=s.expand(coeff(M,n)*t**(7*n))
  out.append((f-t**(7*(n-1))*u).expand())
  q=Vn
  for i in range(6-n):
   M=chop(M-q*f/factorial(i))
   q=chop(q*T)
   f=dot(f)
  assert coeff(M,n)==0
 return out
# The opposite chart Taylor expansions use 1/R - t, so the ordinary
# derivative on the original rational parameter is used before composition.
P2,*P=compute(1)
assert P2==(-3*t**5+6*t**4-12*t**3+24*t**2)/8
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
def part(q,i,mode=False):
 z=q.ring.zero
 for ex,cf in q.items():
  if ex[0]==i or (mode and ex[0]>=i):
   z[(ex[0]-i,)+ex[1:]]=cf
 return z
def obs(R,d,nn,H,a=4,r=0,stop=5,adjust=None):
 T=R.gens[0]
 M={B:(nn,1,0)}
 for j,l in [(B,B1),(B1,B2),(B2,B3)]:
  p,k,h=M[j]
  M[l]=(p.diff(T)*d-p*d.diff(T)*k,k+1,0)
 eq=[];nums=[]; js=[]
 for i,poly in enumerate(P[:stop-2],3):
  q=R.zero
  vv=list(M.keys())
  for exp,c in s.Poly(poly,*vv).terms():
   k=i-1; h=i-2
   num=R.from_expr(c)
   for var,j in zip(vv,exp):
    if not j: continue
    p,n,b=M[var]
    num*=p**j;k-=j*n;h-=j*b
   assert min(k,h)>=0
   q+=num*d**k*H**h
  js.append(q)
  ds=a*(i-1)+(11-2*a+r)*(i-2)
  bound=7*(i-1)
  eq.extend([part(q,j) for j in range(ds+1,bound)])
  p=-part(q,max(ds+1,bound),True)*T**max(ds+1-bound,0)
  if adjust and i==4:p=adjust(nums[0],p)
  nums.append(p)
  if i==3 or i==4:
   j=C if i==3 else D
   M[j]=(p,i-1,i-2)
   j1=C1 if i==3 else D1
   pp=(p.diff(T)*d*H-p*((i-1)*d.diff(T)*H+(i-2)*d*H.diff(T)))
   M[j1]=(pp,i,i-1)
   if i==3:M[C2]=(pp.diff(T)*d*H-pp*(i*d.diff(T)*H+(i-1)*d*H.diff(T)),i+1,i)
 return eq,nums,js

def gluing(R,d,nn,H,a):
 # For r=0, add the Cech obstruction of delta*(XZ-Y^2)/H.
 T=R.gens[0]
 eq,(X,Y,Z),(J,K,M)=obs(R,d,nn,H,a)
 W=X*M*T**14+Z*J*T**28-2*Y*K*T**21+J*M-K*K
 L=W.exquo(H)*d
 return eq+[part(L,i) for i in range(34+a,42)]

def degree3():
 R,T,*xx=ring('t,a,b,c,d,e,f',QQ)
 H=sum(x*T**i for i,x in enumerate(xx))
 eq=gluing(R,T*(T+2),R.one*QQ(3,8),H,3)
 g=s.groebner([v.as_expr() for v in eq],*[x.as_expr() for x in xx],order='grevlex')
 assert g.reduce(xx[-1].as_expr()**4)[1]==0
 print('Degree three: f^4 in the gluing ideal',flush=True)

def macaulay(eqs,vs,N,base,expected,ideal=None):
 # Multiples up to homogeneous degree N in H. Each column is one
 # multiple. A solution H gives a nonzero left kernel vector.
 def mon(d):return list(combinations_with_replacement(range(len(vs)),d))
 cols=mon(N)
 pos={q:k for k,q in enumerate(cols)}
 rows=[]
 for q in eqs:
  f=s.Poly(s.Poly(q).clear_denoms()[1].as_expr(),*vs)
  deg=f.total_degree()
  assert all(sum(m)==deg for m,c in f.terms())
  for h in mon(N-deg):
   row=['0']*len(cols)
   for ex,cf in f.terms():
    key=tuple(sorted(h+sum(((i,)*v for i,v in enumerate(ex)),())))
    row[pos[key]]=str(cf).replace('**','^')
   rows.append(row)
 mat='transpose matrix {'+',\n'.join('{'+','.join(rr)+'}' for rr in rows)+'};\n'
 assert (len(cols),len(rows))==expected
 cmd='R='+base+';\nD='+mat+'G=gb image D;\n'
 if ideal is None:
  cmd+='assert(coker D==0);\n'
 else:
  J,n=ideal
  cmd+='J='+J+';\n'
  cmd+='scan(flatten entries gens J, r -> (Q:=id_(target D); for i from 1 to '+str(n)+' do Q=(r*Q)%G; assert(Q==0)));\n'
 cmd+='print "verified";\n'
 with tempfile.TemporaryDirectory() as tmp:
  p=Path(tmp)/'verify.m2'
  p.write_text(cmd)
  out=subprocess.run(['M2','--script',str(p)],env=dict(os.environ,HOME=tmp),
                     check=True,capture_output=True,text=True)
  assert 'verified' in out.stdout
 print('Macaulay module',base,expected,'verified',flush=True)

def projection():
 R,T,u,w,x,y,z,h=ring('t,u,w,x,y,z,h',QQ)
 rr=T**2+u*T+w
 d=16+T*(T+2)*rr
 H=x+y*T+z*T**2+h*T**3
 eq=gluing(R,d,rr*QQ(3,8),H,4)
 J='intersect(ideal(u-2,w-8),ideal(u+6,w-8),ideal(u-10,w-24),ideal(u-2,w+8),ideal(2*u+5,w+1),ideal(2*u+w+6,w^2+2*w+28))'
 macaulay([q.as_expr() for q in eq],s.symbols('x y z h'),3,'QQ[u,w]',(20,34),(J,8))

def repeated(trip):
 R,T,p,a,b,c,d0=ring('t,p,a,b,c,d0',QQ)
 k=p**2*(p+2)**2
 u=-2*p*k+32*(p+1)
 w=k*p**2-16*p*(3*p+4)
 rr=k*T**2+u*T+w
 d=16*k+T*(T+2)*rr
 nn=rr*QQ(3,8)
 H=(T-p)**(2-trip)*(a+b*(T-p)+c*(T-p)**2)
 if trip:H+=d0*(T-p)**4
 eq,(X,Y,Z),_=obs(R,d,nn,H,r=1)
 assert d.compose(T,p)==d.diff(T).compose(T,p)==0
 # Z is defined up to a constant. Differentiation removes it.
 W=nn*Y-X**2
 U=nn**2*Z-3*nn*X*Y+2*X**3
 V=nn*U.diff(T)-2*nn.diff(T)*U
 eq.extend(v.compose(T,p) for v in [W,V,V.diff(T)])
 if trip:
  f=p**6+6*p**5+12*p**4+8*p**3+48*p**2+96*p+64
  assert d.diff(T).diff(T).compose(T,p)==2*f
  # Monicity makes the degree-six multiplication matrix a finite,
  # free-base rank test. Full row rank mod 101 implies full row
  # rank over Q. We include f times every degree-six monomial.
  eq=[q.rem(f) for q in eq]+[f]
  macaulay([q.as_expr() for q in eq],s.symbols('a b c d0'),6,
           'ZZ/101[p]',(84,215))
 else:
  macaulay([q.as_expr() for q in eq],s.symbols('a b c'),4,
           'QQ[p]',(15,22),('ideal((p-2)*(p+2)*p*(p^2+2*p+4))',6))
  # The exceptional p=2. Use the linear equation to eliminate a.
  a,b,c=s.symbols('a b c')
  e=[q.as_expr().subs(p.as_expr(),2) for q in eq]
  assert s.expand(e[0]+55296*(a+6*b-24*c))==0
  g=reduce(s.Poly.gcd,[s.Poly(q.subs(a,24*c-6*b),b,c,domain=QQ) for q in e[1:]])
  assert g.monic().as_expr()==b-3*c
  print('Single repeated pole leaves p=2 and a:b:c=6:3:1',flush=True)

def split():
 R,T,h=ring('t,h',QQ)
 def mod(f,G):
  for i in range(f.degree(T),G.degree(T)-1,-1):
   f-=part(f,i)*T**(i-G.degree(T))*G
  return f
 for u,w,b,c in [(10,24,6,4),(-6,8,-2,-4),(2,-8,2,-4)]:
  fac=T**2+b*T+c
  d=fac**2
  rr=T**2+u*T+w
  assert d==16+T*(T+2)*rr
  nn=rr*QQ(3,8)
  invN=R.from_expr(s.invert(nn.as_expr(),(fac**3).as_expr(),t))
  def fix(X,Y):return Y+mod(invN*X**2-Y,fac)
  for L in (T+h,R.one):
   eq,(X,Y,Z),_=obs(R,d,nn,d*L,r=2,adjust=fix)
   assert not eq and mod(nn*Y-X**2,fac)==0
   Q=mod(Z-3*X*Y*invN+2*X**3*invN**2,fac**3)
   assert part(Q,4).gcd(part(Q,5)).monic()==1
 print('Two excess points: coprime remainders in all three pencils',flush=True)

def parameters():
 # Quadratic extension covers both conjugate directions.
 K=QQ.algebraic_field(s.sqrt(-3))
 j=K.from_sympy(s.sqrt(-3))
 return K,[(K(10),K(24)),(K(-6),K(8)),(K(2),K(-8)),
           (K(QQ(-5,2)),K(-1)),(K(QQ(-5,2))-j*K(QQ(3,2)),-K.one+3*j)]

def directions(u,w,K,i):
 # Solve the two linear equations, then the binary forms on the kernel.
 R,T,*xx=ring('t,x,y,z,h',K)
 rr=T**2+T*u+R.ground_new(w)
 d=16+T*(T+2)*rr
 H=sum(x*T**i for i,x in enumerate(xx))
 eq=gluing(R,d,rr*QQ(3,8),H,4)
 rows=[[q.get(v.leading_expv(),K.zero) for v in xx] for q in eq[:2]]
 null=DomainMatrix(rows,(2,4),K).nullspace(divide_last=True)
 assert null.shape==(2,4)
 U,V=null.to_list()
 S,A,B0=ring('a,b',K)
 def proj(q):
  f=S.zero
  for ex,c in q.items():
   assert ex[0]==0
   g=S.ground_new(c)
   for a,b,k in zip(U,V,ex[1:]):
    if k:g*=(A*a+B0*b)**k
   f+=g
  return f
 common=reduce(lambda x,y:x.gcd(y),[proj(q) for q in eq[2:]])
 if i==3:
  assert common.monic()==S.one
  return None
 # In each case the binary gcd is a power of one linear form.
 if common.degree(A)==0:
  assert common.monic()==B0
  return U
 poly=common.monic()
 k=poly.degree(A)
 c=-poly.get((k-1,1),K.zero)/K(k)
 assert k>=1 and poly==(A-B0*c)**k
 return [a*c+b for a,b in zip(U,V)]

def quartic(K,u,w,coeff,r=0):
 R,T=ring('t',K)
 H=sum(T**j*c for j,c in enumerate(coeff))
 rr=T**2+T*u+R.ground_new(w)
 d=16+T*(T+2)*rr
 nn=rr*QQ(3,8)
 eq,(X,),_=obs(R,d,nn,H,r=r,stop=3)
 assert not any(eq)
 # v = d*H*l clears all denominators. Work modulo l^4.
 one=R.one
 zero=R.zero
 z=[one,zero,zero,zero]
 x=[T,zero,zero,zero]
 y=[T**3,d*H,zero,zero]
 w0=[T**4,(3*T*QQ(1,2)-1)*d*H,nn*d*H**2,X*d*H**2]
 def mul(a,b):
  return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(4)]
 cols=[reduce(mul,g) for g in combinations_with_replacement([z,x,y,w0],4)]
 assert len(cols)==35
 rows=[]
 for j in range(4):
  n=max(q[j].degree(T) for q in cols)
  for d0 in range(n+1):
   rows.append([q[j].get((d0,),K.zero) for q in cols])
 A=DomainMatrix(rows,(len(rows),len(cols)),K)
 W=A.nullspace(divide_last=True)
 assert W.shape==(1,35) and (A*W.transpose()).is_zero_matrix
 print('Quartic rank 34, H =',H.as_expr(),flush=True)

def checkforms():
 K,points=parameters()
 for i,(u,w) in enumerate(points):
  coeff=directions(u,w,K,i)
  if coeff is not None:quartic(K,u,w,coeff)
  else:
   # r=1, p=2, H=(t-2)^2*(t^2-t+4).
   quartic(K,u,w,[K(j) for j in [16,-20,12,-5,1]],1)

if __name__=='__main__':
 degree3()
 projection()
 checkforms()
 repeated(False)
 repeated(True)
 split()
