from triplecheck import *
from sympy.polys.matrices import DomainMatrix
import time
vv=s.sympify(open("triplemat.txt").read())
oo=vv[1:,:]*8
out=oo[:6,:]*(-p)
out[1:,:]+=oo[:5,:]
out[0,:]-=8*L1*vv[0,:]
out=s.Matrix(out.rows,out.cols,lambda i,j:s.expand(out[i,j]))
print(out.applyfunc(s.factor))
def reduce(e):
 z=s.symbols('z')
 D=z*z-z+1
 E=z*z+2
 y=(z+1)**2
 t2=3*z*z*(z-1)
 w=s.Poly(e,a,p,t)
 degA=w.degree(a)
 degP=w.degree(p)
 f=0
 for (i,j,k),c0 in w.terms():
  f+=c0*y**i*D**(degA-i)*(z+1)**j*(z+2+t)**j*E**(degP-j)*t**k
 h=s.Poly(f,t)
 rr=[sum(v*t2**(i//2)*D**(h.degree()//2-i//2) for (i,),v in h.terms() if i%2==j) for j in [0,1]]
 n0=s.factor(rr[0]/(D**(degA+h.degree()//2)*E**degP))
 n1=s.factor(rr[1]/(D**(degA+h.degree()//2)*E**degP))
 print(n0,n1)
 print('NORM:',s.factor(s.cancel(n0**2-t2/D*n1**2)))
 return n0,n1
if __name__=='__main__':
 for j in [0,2,5,1,3,4,6]:
  mat=out.copy()
  mat.col_del(j)
  h0=DomainMatrix.from_Matrix(mat).det().as_expr()
  print(j,len(str(h0)),flush=True)
  res=reduce(h0)
  open('om'+str(j)+'.txt','w').write(str(res))
