"""Gluing through rows 3--5. Laurent coefficients computed over QQ or QQ[r]/(12*r**2+4*r+3)."""
import sympy as s
from sympy.polys import ring, QQ
from transitions import z as Z, f,g,r as RHO
import os
R,z,r,x,y,u,v,w,t,m,n,o=ring("z,r,x,y,u,v,w,t,m,n,o",QQ)
vs=[x,y,u,v,w,t]
es=[m,n,o]
def reduce_r(U):
    out={}
    high=max([a[1] for a in U] or [0])
    pairs=[(QQ(1),QQ(0))]
    for j in range(high):
        a,b=pairs[-1]
        pairs.append((-b/4,a-b/3))
    for k,c in U.items():
        p,q=pairs[k[1]]
        for i,a in enumerate((p,q)):
            if a:
                key=(k[0],i)+k[2:]
                out[key]=out.get(key,0)+a*c
    return R.from_dict(out)
def cf(p):
    a=s.expand(p)
    out={}
    for term in s.Add.make_args(a):
        b,d,e=term.as_powers_dict()[Z],term.as_powers_dict()[RHO],None
        co=term/(Z**b*RHO**d)
        out[(int(b),int(d))+(0,)*9]=QQ.convert(co)
    return R.from_dict(out)
def lo(p):
    return R.from_dict({k:c for k,c in p.items() if k[0]>=0})
def coeff(p,d):
    return R.from_dict({(0,)+k[1:]:c for k,c in p.items() if k[0]==d})
def ds(p): return p.diff(z)
def L(m,p): return -z**2*ds(p)-m*z*p
def make(tipe,l):
    I=s.sympify(open('jet_'+tipe+'.txt').read())
    a,b,c,i=[cf(I[i]) for i in ('a','b','c','i')]
    j0,j1=[cf(I['j'].coeff(f,j)) for j in (0,1)]
    k0,k1,k2=[cf(I['k'].subs({f:0,g:0})),cf(I['k'].coeff(f,1)),cf(I['k'].coeff(g,1))]
    d0,d1=[cf(I['d'].coeff(f,j)) for j in (0,1)]
    if tipe=='p':
        b1=16*z**4+24*z**3-28*z**2-6*z-1
        b2=32*z**5-16*z**3+72*z**2+16*z+3
    else:
        b1=R.one
        b2=z**5
    q=l-5
    A1=sum(vs[i]*z**i for i in range(q+1))
    A2=sum(vs[i+q+1]*z**i for i in range(q+1))
    B=A1*b1+A2*b2
    E=sum(es[i]*z**i for i in range(8-l))
    F=-lo(B*i)
    U=F+B*i
    assert max(k[0] for k in U)<=l-10
    D=a*E*z**2*ds(B)
    X=reduce_r(E*(B*j0+j1*F-3*c*U-a*L(10,U)))
    Xi=reduce_r(B*X-U*D)
    G=-lo(Xi)
    V=G+Xi
    e4=[coeff(V,-j) for j in range(1,9-l)]
    P=B*L(10,U)+z**2*U*ds(B)
    Y=reduce_r(E**3*(B**2*k0+B*k1*F-3*(B*(c**2+d0)+d1*F)*U-(3*c*a+b)*P-
            a**2*QQ(1,2)*(L(10,P)+2*z**2*ds(B)*L(10,U)))+E**2*(k2*G-4*c*V-a*L(16,V))-a*z**2*E*ds(E)*V)
    Phi=reduce_r(B*Y-U*E*D**2-2*E*V*D)
    H=-lo(Phi)
    det=reduce_r(i*H+U*Y-2*E*G*X-E*B*X**2)
    assert not reduce_r(B*det-(U*(H+Phi)-E*V**2-F*H+E*G**2))
    e5=[coeff(det,-j) for j in range(1,11)]
    return dict(B=B,E=E,F=F,G=G,H=H,U=U,V=V,D=det,e4=e4,e5=e5)
def m2(p):
    return str(p).replace("**","^").replace(" ","")
def prepare(tipe,l):
    data=make(tipe,l)
    print(tipe,l,"rank3 parameters",data['B'],'rank4 equations',data['e4'])
    print('rank5 equations', [len(x) for x in data['e5']])
    print('rank5 first',data['e5'][0] if tipe=='q' else '... skipped')
    q=l-5
    A=vs[:q+1]
    B=vs[q+1:2*q+2]
    if q==0: res=R.one
    if q==1: res=A[0]*B[1]-A[1]*B[0]
    if q==2: res=(A[0]*B[2]-A[2]*B[0])**2-(A[0]*B[1]-A[1]*B[0])*(A[1]*B[2]-A[2]*B[1])
    K= ["K=QQ",""] if tipe=='p' else ["K=toField(QQ[r]/(12*r^2+4*r+3))",""]
    ls=K+["R=K["+','.join(str(x) for x in A+B+es[:8-l])+"]",
        "br=ideal("+','.join(str(x) for x in A+B)+")",
        "er=ideal("+','.join(str(x) for x in es[:8-l])+")",
        "determinantCondition="+m2(res),
        "conditions4=ideal("+','.join(m2(x) for x in data['e4'])+")",
        "conditions5=ideal("+','.join(m2(x) for x in data['e5'])+")",
        "I=conditions4+conditions5"]
    if q: ls+=["I=saturate(I,determinantCondition)"]
    ls+=['I=saturate(I,br)','I=saturate(I,er)','print(dim I)','print(trim I)']
    with open('system_%s%d.m2'%(tipe,l),'w') as out:
        out.write('\n'.join(ls)+'\n')
    return data
if __name__=='__main__':
    for name in ('q','p'):
        for n_ in range(5,8): prepare(name,n_)
