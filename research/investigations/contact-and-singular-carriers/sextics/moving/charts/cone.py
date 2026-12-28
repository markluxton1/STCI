from pathlib import Path
import sympy as s
x,y,u,w,v,z,t,h,e,i,j,k,m=s.symbols('x y u w v z t h e i j k m')
def decode(num,kind):
    S=[w,v,e,i,j,k]
    mult=1
    if kind=='cone3':
        for d in [w,v]:
            mult*=d**(num%8)
            num//=8
        for d in [x,y,u]:
            mult*=d**(num%16)
            num//=16
    else:
        for d in S:
            mult*=d**(num%8)
            num//=8
    assert not num
    return mult
def load(kind,N=None):
    lines=iter(Path(kind+'.dat').read_text().splitlines())
    polys=[]
    for idx,n in enumerate(lines):
        if N and idx>=N:break
        vals=[]
        for _ in range(int(n)):
            z0,num,coeff=next(lines).split(maxsplit=2)
            if kind in ('endpoint',):
                a,b=coeff.split()
                c=s.Rational(a)+h*s.Rational(b)
            else:
                assert coeff.endswith(' 0')
                c=s.sympify(coeff[:-2])
            vals.append(z**int(z0)*decode(int(num),kind)*c)
        polys.append(s.Add(*vals))
    return polys
def m2(p):
    return str(p).replace('**','^').replace(' ','')
def cone3():
    L=load('cone3',12)
    H=53+36*m-12*m**2
    vals=[]
    for p in L:
        q=s.expand(p.subs({w:11,v:28-6*m,u:m-x-y}))
        q=s.factor(s.rem(q,H,m))
        vals.append(q)
        print(m2(q)[:300],flush=True)
    J=s.groebner([H]+vals[2:6],x,y,m)
    print(J,flush=True)
def cone3ex():
    L=load('cone3ex',6)
    a,b=L[0].coeff(w),L[0].coeff(v)
    print('lin',s.factor(a),s.factor(b),s.factor(s.gcd(a,b)))
    d=s.gcd(a,b)
    gcd=0
    for q in L[1:]:
        p=s.factor(q.subs({w:b/d,v:-a/d}))
        gcd=s.gcd(gcd,p)
        print(s.factor(p))
    print('all',s.factor(gcd))
def axis(name):
    L=load(name,15)
    with open(name+'.m2','w') as out:
        out.write('R=QQ[h,w,v,e,i,j,k]\n')
        out.write('I=ideal('+','.join(m2(q) for q in L if q)+',h^2+2)\n')
        out.write('I=saturate(I,ideal(w,v,e,i,j,k))\nprint(dim I)\nscan(minimalPrimes(I),P->print(P))\n')
def cone1():
    L=load('cone1')
    S=w+v*z+e*z**2+i*z**3+j*z**4+k*z**5
    for d in range(3):
        for a in (0,1):print('jet',d+2,a,s.cancel(L[15+2*d+a]/S**d))
if __name__=='__main__':
    cone3()
    cone3ex()
    for n in ['vzero','endpoint']:axis(n)
    cone1()
