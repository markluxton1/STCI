from itertools import combinations_with_replacement
import sympy as s
u=s.symbols('u')
def plus(*xs):
    return sum(xs)
def prod(*xs):
    return s.prod(xs)
def e2(*xs):
    return sum(x*y for i,x in enumerate(xs) for y in xs[:i])
def num(x):
    return s.Poly(s.cancel(x).as_numer_denom()[0],u,domain=s.QQ)
def comp(p):
    return s.factor(p.as_expr())
for a,b,c in combinations_with_replacement(range(1,7),3):
    n=a+b+c
    if n>8 or n<=3: continue
    v=-(a+b*u)/c
    S=a+b*u**2+c*v**2
    for mode in [0,1,2]:
        if mode==1:
            t=s.cancel(S/(n*u*v))
            xs=[s.cancel(1+t*i) for i in [1,u,v]]
            den=s.Poly(s.prod(z.as_numer_denom()[1] for z in xs),u)
            delta=s.prod(z.as_numer_denom()[0]**w for z,w in zip(xs,[a,b,c]))-s.prod(z.as_numer_denom()[1]**w for z,w in zip(xs,[a,b,c]))
            f=s.Poly(delta,u,domain=s.QQ)
            assert f.gcd(den).degree()==0
            s0=num(S)
            fs=f
            while (d:=fs.gcd(s0)).degree()>0: fs=fs.exquo(d)
            assert fs.degree()==2*(n-3) and fs.is_sqf
            for mask in range(1,16):
                if mask.bit_count()<2:continue
                q=num(sum(p for i,p in enumerate([1]+xs) if mask>>i&1))
                if fs.gcd(q).degree():print("HIT",mode,a,b,c,mask,comp(fs.gcd(q)))
        else:
            tt=s.symbols('tt')
            ext=s.QQ.alg_field_from_poly(num(S),'aa')
            x=ext.convert(ext.ext)
            d=[ext.one,x,-(a+b*x)/c]
            R=ext.poly_ring(tt)
            t=R.gens[0]
            ys=[1+t*R.ring.ground_new(di) for di in d]
            Delta=ys[0]**a*ys[1]**b*ys[2]**c-1
            fs=R.exquo(Delta,t**3)
            assert fs.degree()==(n-3) and fs.gcd(fs.diff(t)).degree()==0
            for mask in range(1,16):
                if mask.bit_count()<2:continue
                take=[p for i,p in enumerate([R.one]+ys) if mask>>i&1]
                q=sum(take) if mode==2 else sum(s.prod(take[:k]+take[k+1:]) for k in range(len(take)))
                if fs.gcd(q).degree()>0:print("HIT",mode,a,b,c,mask,fs.gcd(q))
    print(a,b,c,'ok',flush=True)
