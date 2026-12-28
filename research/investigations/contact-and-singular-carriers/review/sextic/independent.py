"""Independent audit by polynomial substitution, quotient-rule differentiation, and exact sparse division.
Input jet_*.txt and system_*.m2 are replayed outputs under test. No imports from producer code.
"""
import sympy as sp
from sympy.polys import ring, QQ
from pathlib import Path
R,r,z,Y,f,g,h,x,y,u,v,w,t,m,n,o = ring("r,z,Y,f,g,h,x,y,u,v,w,t,m,n,o",QQ)
rr=12*r**2+4*r+3
def shift(A,j):
    return R.from_dict({(key[0],key[1]+j)+key[2:]:a for key,a in A.items()})
def red(A):
    if all(exps[0]<2 for exps in A): return A
    k=min(0,min(exps[1] for exps in A))
    return shift(shift(A,-k).rem(rr),k)
def truncate(A,l=6):
    return red(R.from_dict({I:a for I,a in A.items() if I[2]<l}))
def mul(A,B):
    return truncate(A*B)
def power(A,n):
    C=R.one
    for j in range(n): C=mul(A,C)
    return C
def project(A):
    return R.from_dict({I:a for I,a in A.items() if I[1]>=0})
def coef(A,k):
    return R.from_dict({I[:1]+(0,)+I[2:]:a for I,a in A.items() if I[1]==k})
def parse(A):
    return shift(R.from_expr(sp.expand(A*sp.Symbol('z')**60)),-60)
def jet(typ):
    data=sp.sympify(Path('jet_'+typ+'.txt').read_text())
    a,b,c,d,i,j,k=[parse(data[key]) for key in 'abcdijk']
    assert all((I[3:6]==(0,0,0)) for pol in (a,b,c,i) for I in pol)
    assert all((I[3:6] in [(0,0,0),(1,0,0)]) for pol in (d,j) for I in pol)
    assert all((I[3:6] in [(0,0,0),(1,0,0),(0,1,0)]) for I in k)
    if typ=='p':
        a0,a1,b0,b1=1,1,-2,-8
        gamma=96+192*z
        invD=QQ(-1,6)
    else:
        a0,a1,b0,b1=0,r,1,0
        gamma=0
        invD=4*r+QQ(4,3)
    assert red((a0*b1-a1*b0)*invD*R.one)==R.one
    q=f*Y**3+g*Y**4+h*Y**5
    # Direct homogeneous coordinate formulas clearing all powers of X_3 rather than series reversion.
    P=red((a0+a1*z)*Y-a1*invD*(q-gamma*Y**2))
    Q=red((b0+b1*z)*Y-b1*invD*(q-gamma*Y**2))
    x2=z**3+Q
    x3=z**4+P+QQ(3,2)*z*Q
    assert truncate(x2-x3*(shift(R.one,-1)+a*Y+b*Y**2),3)==0
    u3=QQ(1,2)*(z*power(x3,2)-power(x2,3))
    v4=-6*mul(x2,u3)+2*(power(x3,3)-power(x2,4))
    yp4=red(invD*(-b0*mul(x3,u3)+a0*v4))
    assert truncate(z**6*yp4-power(x3,4)*Y*(1+c*Y+d*Y**2),4)==0
    gam1=6*x3+3*x2 if typ=='p' else R.zero
    qp9=mul(power(x3,5),mul(b1*x3+b0*x2,u3))-mul(power(x3,4),mul(a1*x3+a0*x2,v4))+mul(gam1,power(yp4,2))
    assert truncate(z**8*qp9-power(x3,9)*(q+i*Y**3+j*Y**4+k*Y**5))==0
    print(typ,'all chart identities through y^5 check')
    Bs=[16*z**4+24*z**3-28*z**2-6*z-1,32*z**5-16*z**3+72*z**2+16*z+3] if typ=='p' else [R.one,z**5]
    assert sp.gcd(Bs[0].as_expr(),Bs[1].as_expr())==1 and any(a.degree(z)==5 for a in Bs)
    det=red(R.from_expr(sp.det(sp.Matrix(5,5,lambda j,k:coef(i,-1-j-k).as_expr()))))
    assert det
    print(typ,'middle Hankel determinant',det)
    assert all(not coef(B*i,-idx) for idx in range(1,5) for B in Bs)
    return (a,b,c,d,i,j,k),Bs
def D(A,n):
    return -z**2*A.diff(z)-n*z*A
def equation(typ,l,jetinfo):
    (a,b,c,d,i,j,k),(b1,b2)=jetinfo
    N=l-4
    avars=[x,y,u,v,w,t][:2*N]
    evars=[m,n,o][:8-l]
    vec=lambda arr:sum(cj*z**jj for jj,cj in enumerate(arr))
    A1=vec(avars[:N])
    A2=vec(avars[N:])
    B=A1*b1+A2*b2
    E=vec(evars)
    F=-project(B*i)
    U=F+B*i
    assert all(key[1]<=l-10 for key in U)
    # A is B^2 D10(U/B). C is B^3 D10^2(U/B). D16G is B^3 E^2 D16(V/(B^2 E)).
    A=B*D(U,10)+z**2*U*B.diff(z)
    C=B*D(A,10)+2*z**2*A*B.diff(z)
    B_j=B*j.subs(f,0)+F*j.diff(f)
    Xi=red(E*(B*B_j-3*B*c*U-a*A))
    G=-project(Xi)
    V=G+Xi
    D16G=B*E*D(V,16)+z**2*V*(2*E*B.diff(z)+B*E.diff(z))
    B2E_k=B**2*E*k.subs(f,0).subs(g,0)+F*B*E*k.diff(f)+G*k.diff(g)
    B_d=B*d.subs(f,0)+F*d.diff(f)
    Phi=red(B*E**2*B2E_k-3*E**3*B*(B*c**2+B_d)*U-(3*c*a+b)*B*E**3*A-QQ(1,2)*a**2*E**3*C-4*c*B*E**2*V-a*E*D16G)
    H=-project(Phi)
    W=H+Phi
    diff=red(U*W-E*V**2-F*H+E*G**2)
    shift_power=max(0,-min(key[1] for key in diff))
    div,rem=shift(diff,shift_power).div(B)
    assert not rem
    div=shift(div,-shift_power)
    cases=Path('system_'+typ+str(l)+'.m2').read_text().splitlines()
    equations=[]
    for degree,A1B1,T,rows in [(4,2,V,8-l),(5,3,div,10)]:
        line=next(s for s in cases if s.startswith('conditions'+str(degree)+'=ideal('))
        vals=line[line.index('(')+1:-1].replace('^','**').split(',')
        assert len(vals)==rows
        for idx,val in enumerate(vals,1):
            p=R.from_expr(sp.sympify(val))
            assert all(sum(e[6:12])==A1B1 and sum(e[12:])==(1 if degree==4 else 3) for e in p)
            assert p==coef(T,-idx)
            equations.append(p)
    print(typ,l,'coefficient identities all checked, exact div shift',shift_power)
    for label,coords in ([('p0',[3,-2,1,0]),('p1',[25,58,13,28])] if typ=='p' and l==6 else [('q0',[1,0]),('q1',[0,1])] if typ=='q' and l==5 else []):
        def sub(T):
            for var,value in zip(avars,coords): T=T.subs(var,value)
            return T
        for e4 in equations[:8-l]:assert not sub(e4)
        factor=sub(Xi).subs(m,1).subs(n,0).subs(o,0)
        assert sub(Xi)==factor*E
        assert all(not coef(factor,-j) for j in range(1,16-2*l))
        assert sub(G)==-E*project(factor)
        assert sub(V)==E*(factor-project(factor))
        print(label,'B',sub(B),'F',sub(F),'U',sub(U),'(e4) vanishes for every E')
    # Check the geometric loci on an affine covering, using Rabinowitsch's trick for nonvanishing.
    if typ=='q' and l==5:
        assert all(red(eqn-(-QQ(22,81)*r-QQ(1,27))*x*y*var)==0 for eqn,var in zip(equations[:3],[o,n,m]))
        return
    transform=lambda P:str(P).replace('**','^').replace(' ','')
    K='K=QQ' if typ=='p' else 'K=toField(QQ[r]/(12*r^2+4*r+3))'
    lines=[K,'R=K['+','.join(str(var) for var in avars+evars)+',a0,MonomialOrder=>GRevLex]', 'I=ideal('+','.join(transform(T) for T in equations)+')']
    if N>1:
        syl=sp.zeros(2*N-2)
        for row in range(N-1):
            for col in range(N):
                syl[row,row+col]=avars[col].as_expr()
                syl[row+N-1,row+col]=avars[N+col].as_expr()
        det=R.from_expr(syl.det())
        lines+=['I=I+ideal(a0*('+transform(det)+')-1)']
    if typ=='p' and l==6:
        lines+=['expected=ideal(2*x-6*u+v,y+2*u-3*v,v*(28*u-13*v))','assert isSubset(I,expected+ideal(a0*('+transform(det)+')-1))']
    else:
        lines+=['expected=ideal(1_R)']
    for i0 in range(len(evars)):
        for ci in (range(2) if l==5 else [None]):
            knobs=[str(vv) for vv in evars[:i0]]+[str(evars[i0])+'-1']
            if ci is not None:knobs+=[str(vv) for vv in avars[:ci]]+[str(avars[ci])+'-1']
            lines+=['J=I+ideal('+','.join(knobs)+')','assert isSubset(expected,J)','print "verified '+typ+str(l)+' '+','.join(knobs)+'"']
    Path('ind_'+typ+str(l)+'.m2').write_text('\n'.join(lines)+'\n')
for typ in 'qp':
    myjet=jet(typ)
    for l in range(5,8):
        equation(typ,l,myjet)
