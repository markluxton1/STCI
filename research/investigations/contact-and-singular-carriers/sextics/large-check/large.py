"""Constant graph, D2 of degree 4 or 5. Denominator charts with no multiple-residue excess."""
from mixed import *
from determinant import r
from collections import defaultdict
def scaled(p,vals,A,B,C,aa,bb,cc):
    elems=[(r,vals[r]) for r in vals if r is not None and p.has(r)]
    if not elems: return cf(p)*A**aa*B**bb*C**cc
    S=s.Poly(p,*(r for r,_ in elems))
    out=R.zero
    for powers,co in S.terms():
        term=cf(co)
        ag,bg,cg=aa,bb,cc
        for exp,(_, (value,ar,br,cr)) in zip(powers,elems):
            if exp: term*=value**exp
            ag-=ar*exp; bg-=br*exp; cg-=cr*exp
        assert ag>=0 and bg>=0 and cg>=0,(p,powers,ag,bg,cg)
        out+=term*A**ag*B**bg*C**cg
    return out
def graph(theta,A,B,C,aa,bb,cc,free=None):
    p=s.sympify(open('constant_'+str(theta)+'.txt').read())
    out=[]
    vals={}
    for i,(expr,base,up,index) in enumerate(zip(expressions(p),[f,g,h,None],[[fu,s1,s2,s3],[gu,t1,t2],[hu,u1],[]],[7,14,21,28])):
        denomC=[0,0,1,3][i]
        shift=scaled(expr,vals,A,B,C,i+1,i,denomC)
        exp=index-aa*(i+1)-bb*i-cc*denomC
        down=-lo(shift)
        if exp<=0:
            assert free is not None and len(free[i])==1-exp,(i,exp)
            down+=sum(q*z**k for k,q in enumerate(free[i]))
        upper=shift+down
        vals[base]=(down,i+1,i,denomC)
        missing=[coeff(shift,-j) for j in range(1,exp)]
        out.append((down,upper,missing))
        for step,num in enumerate(up):
            ar=i+1+step
            br=i+step if i else 0
            cr=denomC+step if i>=2 else 0
            vals[num]=(upper,ar,br,cr)
            if i>=2:
                upper=A*B*C*L(index,upper)+z**2*(ar*B*C*ds(A)+br*A*C*ds(B)+cr*A*B*ds(C))*upper
            elif i:
                upper=A*B*L(index,upper)+z**2*(ar*B*ds(A)+br*A*ds(B))*upper
            else:
                upper=A*L(index,upper)+z**2*ar*ds(A)*upper
    return out
def bform(data):
    return sum(q*z**k for k,q in enumerate(data))
def choices(theta,aa,chart=0):
    delta=z*(z+2)
    beta=z**4+8*z+16
    if aa==4:
        assert theta
        return beta+(x+y*z)*delta,[x,y],R.one
    if theta:
        if chart==0: return beta*(1+v*z)+delta*(x+y*z+u*z**2),[x,y,u,v],v**2*x-v*y+u
        return beta*z+delta*(x+y*z+u*z**2),[x,y,u],x
    return 1+x*z**2+y*z**3+u*z**4+v*z**5,[x,y,u,v],R.one
def prefix(theta,aa,bb,extra=0,chart=0):
    return ('m' if theta else 'a')+str(aa)+str(bb)+(f'e{extra}' if extra else '')+(f'c{chart}' if chart else '')
def initial(theta,aa,bb,chart=0):
    A,used,res=choices(theta,aa,chart)
    cc=11-2*aa-bb
    remaining=[w,t,m,n,o,r]
    V1=remaining[:bb+1] if bb else [R.one]
    V2=remaining[bb+1:bb+cc+2] if cc else [R.one]
    B=bform(V1)
    C=bform(V2)
    info=graph(theta,A,B,C,aa,bb,cc)
    F,G,H,J=[v[0] for v in info]
    eqs=[v[2] for v in info]
    print(theta,aa,bb,'gaps',[[len(e) for e in l] for l in eqs])
    name=prefix(theta,aa,bb,chart=chart)
    groups=[[q for q in l if q!=R.one] for l in [V1,V2]]
    names=used+groups[0]+groups[1]
    lines=['R=QQ['+','.join(str(v) for v in names)+']']
    lines+=['I'+str(i+2)+'=ideal('+','.join(m2(q) for q in e)+')' for i,e in enumerate(eqs) if i]
    lines+=['I=I3+I4+I5']
    for gr in groups:
        if gr: lines+=['I=saturate(I,ideal('+','.join(str(q) for q in gr)+'))']
    if res!=R.one: lines+=['I=saturate(I,'+m2(res)+')']
    lines+=['print(dim I)','print(numcols mingens I)','if numcols mingens I<10 then print(trim I)']
    with open(name+'.m2','w') as out: out.write('\n'.join(lines)+'\n')
    return info
