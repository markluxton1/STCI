import sympy as S
from functools import lru_cache
def calc(m,h,details=False):
 t=S.zeros(m)
 for i in range(m-1):t[i+1,i]=1
 one=S.eye(m)
 U=one+t;V=U+sum((c*t**i for i,c in h.items()),S.zeros(m))
 q=U*V.inv()
 alpha=V**2*U**-3;beta=V**3*U**-4
 def flag(P,R,dp,dr):
  im=S.zeros(m,0);w=[];ders=[];rels=[]
  for n,i,j in sorted((3*i+4*j,i,j) for i in range(m) for j in range(m-i)):
   if n>3*(m-1)+4:break
   M=P**i*R**j;d=S.zeros(m)
   if i:d+=i*P**(i-1)*R**j*dp
   if j:d+=j*P**i*R**(j-1)*dr
   b=M[:,0]
   if im.row_join(b).rank()>len(w):
    im=im.row_join(b);w.append(n);ders.append(d)
   else:
    c=im.gauss_jordan_solve(b)[0]
    L=d-sum((a*z for a,z in zip(c,ders)),S.zeros(m))
    if L!=S.zeros(m):rels.append((n,L))
  return w,[(n,im.inv()*L) for n,L in rels],im
 A=flag(t,V-one,S.zeros(m),one)
 B=flag(alpha-one,beta-one,2*V*U**-3,3*V**2*U**-4)
 print(m,h,A[0],B[0],sum(A[0]+B[0]),'target',end=' ')
 def test(l):
  rows=[]
  for (w,rels,_),ell,K in [(A,l,one),(B,-l,q**l)]:
   for n,L in rels:
    if n+ell>=w[-1]:break
    z=sum(k<=n+ell for k in w)
    rows.append(L[z:,1:]*one[1:,1:] if K==one else L[z:,:]*K[:,1:])
  R=S.Matrix.vstack(*rows) if rows else S.zeros(0,m-1)
  return R.nullspace()
 out={}
 for l in range(-A[0][-1]-4,B[0][-1]+5):
  ker=test(l)
  if ker:
   out[l]=len(ker)
   if details:print(l,[list(v) for v in ker])
 print(out,flush=True)
 for a,b in [(5,8),(6,6),(4,4),(3,8)]:
  if a*b!=4*m:continue
  # O_X(d), global weights n require F+_n and V^-d q^n F+ intersection F-_(4d-n)
  for d in range(a+b-3):
   tot=0
   for n in range(4*d+1):
    M=A[2][:,:sum(x<=n for x in A[0])]
    R=B[2][:,:sum(x<=4*d-n for x in B[0])]
    tot+=M.cols+R.cols-(V**-d*q**(n-4*d)*M).row_join(R).rank()
   expect=sum(c*S.binomial(d-i+3,3) for i,c in [(0,1),(a,-1),(b,-1),(a+b,1)] if i<=d)
   print(d,tot,expect,tot-expect)
if __name__=='__main__':
 calc(10,{8:1},False)
 calc(4,{},False)
 calc(6,{},False)
