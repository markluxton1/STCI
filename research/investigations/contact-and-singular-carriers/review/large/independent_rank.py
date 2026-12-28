"""Build an unpivoted eight-column quartic test for the producer's exact ideals.

The eight quartic columns are constructed directly from binomial coefficients.
Neither the producer's basis, qtmat, nor its constant-pivot reduction is reused.
"""
from pathlib import Path
from math import comb
import sympy as sy
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
from functools import lru_cache
R,z,x,y,u,v,w,t,m,n=ring('z,x,y,u,v,w,t,m,n',QQ)
h=R.from_dict({(-1,)+(0,)*8:QQ.one})
monos=[(i,j,k) for k in range(5) for j in range(5-k) for i in range(5-k-j)]
assert len(monos)==35
def coeff(p,i):
    return R.from_dict({(0,)+k[1:]:v for k,v in p.items() if k[0]==i})
def lo(p):return R.from_dict({k:v for k,v in p.items() if k[0]>=0})
def chart(theta,degree):
    if not theta:
        A=1+x*z**2+y*z**3+u*z**4+v*z**5
    else:
        A=(z**4+8*z+16)*(1+(degree-4)*v*z)+z*(z+2)*(x+y*z+(degree-4)*u*z**2)
    D=w+t*z+((5-degree)*(m*z**2+n*z**3))
    jump=-QQ(3,8)*h**2+theta*(QQ(3,4)*h**3-QQ(3,2)*h**4+3*h**5)
    F=-lo(A*jump)
    Fu=F+A*jump
    c=-QQ(9,4)*h**3+theta*(h**4+3*h**5)
    a=-QQ(1,2)*h**4+theta*h**5
    i30=QQ(19,16)*h**5+theta*(-QQ(31,8)*h**6+QQ(39,4)*h**7-QQ(37,2)*h**8+10*h**9)
    i31=-3*h**3+theta*(4*h**4-6*h**5)
    der=-z**2*(A*Fu.diff(z)-Fu*A.diff(z))-7*z*A*Fu
    G=-lo(D*(i30*A*A+i31*A*F-2*c*A*Fu-a*der))
    return A,D,F,G
def test(theta,degree):
    @lru_cache(None)
    def jet(normal,relation):
        return [sum((comb(j,l)*comb(k,relation)*comb(k-relation,normal-l)*
                 z**(i+3*(j-l)+4*(k-relation-normal+l))*
                 (QQ(3,2)*z-theta)**(normal-l)
                 for l in range(min(j,normal)+1) if k>=relation+normal-l),R.zero)
                 for i,j,k in monos]
    first=sy.Matrix([[coeff(p,e).as_expr() for p in jet(k,0)]
                     for k in (1,0) for e in range(17)])
    basis=first.nullspace()
    assert len(basis)==8
    def combcol(C,i,j):
        return sum((q*QQ.convert(c) for c,q in zip(C,jet(i,j))),R.zero)
    A,D,F,G=chart(theta,degree)
    cols=[]
    for C in basis:
        first=combcol(C,0,1)
        second=combcol(C,2,0)
        third=combcol(C,1,1)
        fourth=combcol(C,3,0)
        cols.append((A*second+F*first,A**2*D*fourth+A*D*F*third+G*first))
    out=[]
    for j in (0,1):
        top=max(e[0] for col in cols for e in col[j])
        for d in range(top+1):
            row=[coeff(col[j],d) for col in cols]
            if any(row):out.append(row)
    def format(q):return str(q).replace('**','^').replace(' ','')
    print('direction, degree, raw rows, raw cols',theta,degree,len(out),8)
    return 'N=matrix{'+','.join('{'+','.join(map(format,row))+'}' for row in out)+'}'
for label,theta,degree in [('a51-rank',0,5),('fit43',1,4),('m51-rank',1,5)]:
    source=Path('replay/'+label+'.m2').read_text().splitlines()
    rows=test(theta,degree)
    for i,s in enumerate(source):
        if s.startswith('N=matrix'):source[i]=rows
        if 'minimalPrimes' in s:
            source[i]=s.replace('print(dim P, degree P, rank(sub(N,R/P)))',
                'B0:=sub(N,R/P); rr:=rank B0; assert(rr<8); print(dim P,degree P,rr)')
    Path('raw-'+label+'.m2').write_text('\n'.join(source)+'\n')
