"""Fifth coefficient on the exceptional deg(D2,D3)=(3,8) mixed locus."""
from determinant import R,z,x,y,u,v,w,t,m,n,o,cf,L,lo,coeff,ds,m2,QQ
from transitions import s,f,g,h
p=s.sympify(open('constant_1.txt').read())
a,b,b3,c,d,e,ii,j,k,l=[p[i] for i in ('a','b','b3','c','d','e','i','j','k','l')]
fu,s1,s2,s3,gu,t1,t2,hu,u1=s.symbols('fu s1 s2 s3 gu t1 t2 hu u1')
def expressions(p):
    a,b,b3,c,d,e,ii,j,k,l=[p[i] for i in ('a','b','b3','c','d','e','i','j','k','l')]
    j3=j-2*c*fu-a*s1
    j4=k-(c*c+2*d)*fu-(2*c*a+b)*s1-a*a/2*s2-3*c*gu-a*t1
    j5=l-(2*e+2*c*d)*fu-((2*d+c*c)*a+2*c*b+b3)*s1-(b+c*a)*a*s2-a**3/6*s3-3*(c*c+d)*gu-(3*c*a+b)*t1-a*a/2*t2-4*c*hu-a*u1
    return [ii,j3,j4,j5]
def evaluate(p,vals,A,B,a,b):
    elems=[(r,vals[r]) for r in vals if p.has(r)]
    if not elems: return cf(p)*A**a*B**b
    S=s.Poly(p,*(r for r,_ in elems))
    out=R.zero
    for powers,co in S.terms():
        term=cf(co)
        ag,bg=a,b
        for exp,(_, (value,ar,br)) in zip(powers,elems):
            term*=value**exp
            ag-=ar*exp;bg-=br*exp
        assert ag>=0 and bg>=0,(p,powers,ag,bg)
        out+=term*A**ag*B**bg
    return out
def calc(p,A,B,a,b):
    # Denominators A, A^2*B, A^3*B^2, A^4*B^3.
    eqs=[]
    vals={}
    info=[]
    for i,(expr,base,up,index) in enumerate(zip(expressions(p),[f,g,h,None],[[fu,s1,s2,s3],[gu,t1,t2],[hu,u1],[]],[7,14,21,28])):
        shift=evaluate(expr,vals,A,B,i+1,i)
        down=-lo(shift);upper=shift+down
        vals[base]=(down,i+1,i)
        missing=[coeff(shift,-j) for j in range(1,index-a*(i+1)-b*i)]
        eqs.extend(missing)
        info.append((down,upper,missing))
        for step,r in enumerate(up):
            # fu needs no B factors
            ar=i+1+step
            br=i+step if i else 0
            vals[r]=(upper,ar,br)
            if i:
                upper=A*B*L(index,upper)+z**2*(ar*B*ds(A)+br*A*ds(B))*upper
            else:
                upper=A*L(index,upper)+z**2*ar*ds(A)*upper
    return eqs,info
def mod(P,Q,n,c):
    # Q has leading coefficient c, a nonzero scalar
    while P and max(k[0] for k in P)>=n:
        i=max(k[0] for k in P)
        P-=Q*z**(i-n)*coeff(P,i)*(1/c)
    return P
def test():
    A=z*(z+2)
    B=4+(2*x-4*y+8*u)*z+x*z**2+y*z**3+u*z**4-QQ(1,8)*z**5
    equations,info=calc(p,A,B,3,5)
    for i,(down,upper,missing) in enumerate(info):
        print('i',i+2,'gap',missing,'lengths',len(down),len(upper))
    F,G,H,J=[down for down,upper,_ in info]
    assert not 16*(z+2)*z*G+(z+4)*B-16
    det=mod(H**2-G*J,B,5,-QQ(1,8))
    eqs=[x for x in equations if x]+[coeff(det,j) for j in range(5)]
    assert eqs[0]==3*y-6*u
    X,Y,U=s.symbols('x y u')
    Q=[s.factor(e.as_expr().subs(Y,2*U)) for e in eqs[1:]]
    for eq in Q: print(eq)
    res1=s.resultant(Q[0],Q[4],U)
    res2=s.resultant(Q[1],Q[4],U)
    print('resultant degrees and gcd',s.degree(res1,X),s.degree(res2,X),s.gcd(res1,res2))
    assert s.gcd(res1,res2)==1
    print('B at -2',B.evaluate(z,-2))
    ls=['R=QQ[x,y,u]','I=ideal('+','.join(m2(eq) for eq in eqs)+')','print(dim I)','print(trim I)']
    with open('mixed.m2','w') as out:
        out.write('\n'.join(ls)+'\n')
if __name__=='__main__': test()
