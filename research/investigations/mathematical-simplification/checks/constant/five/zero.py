from core import *
t0=t.as_expr()
v,m,z,x,y,w=s.symbols('v m z x y w')
forms=[z**(4-i-j-k)*x**i*y**j*w**k for i in range(5) for j in range(5-i) for k in range(5-i-j)]
Q=[]
for p0 in forms:
 pp=s.Poly(p0.xreplace({x:t0,y:t0**3+v,z:1,w:t0**4+(3*t0/2-1)*v+m}),v,m)
 Q.append([R.from_expr(pp.coeff_monomial(u)) for u in [1,v,m,v**2,m*v,v**3]])
M=s.Matrix([[p[j].coeff_wrt(t,i).as_expr() for p in Q] for j in [0,1] for i in range(17)])
ker=M.nullspace()
B=s.Matrix.hstack(*ker)
QQ0=[[sum(pp*R.from_expr(g0) for pp,g0 in zip(monos,el)) for el in ker] for monos in list(zip(*Q))[2:]]
def incidence(G,delta,H,X):
 fn=G*3/8
 h,l,mv,v3=QQ0
 return [[delta*J+fn*K for J,K in zip(l,h)],[J*X+K*delta*H*fn+L*delta**2*H for J,K,L in zip(h,mv,v3)]]

def source(U,delta,H,X):
    rows=[]
    for block in incidence(U,delta,H,X):
        for i in range(max(y.degree(t) for y in block)+1):
            coeffs=[y.coeff_wrt(t,i) for y in block]
            if any(coeffs):
                rows.append('{'+','.join(str(y*65536).replace('**','^') for y in coeffs)+'}')
    return 'matrix{'+',\n'.join(rows)+'}'

def run():
    G=t**3+a*t**2+b*t+c
    delta=t*(t+2)*G+16*(t+d)
    extra=G.compose(t,-d)*h-1
    def system(H):
        levels=obs(delta,3*G/8,H)
        eqs=[x for ys,*_ in levels for x in ys]+[extra]
        return eqs,source(G,delta,H,levels[0][1])
    eqs,M=system(1+e*t)
    end,N=system(t)
    m2('terminal',[a,b,c,d,h],end,'''
assert(I == ideal(d,2*b-c-16,c*h-1,a^2+4*a-2*c-12));
''')
    for tag,val,ideal in [
        ('minus',-QQ(1,2),'ideal(2*b-c+4*d-16,4*a-c+4*d-8)'),
        ('plus',QQ(1,2),'ideal(d-2,4*a-c,c^2-64*b+512)')
    ]:
        eq=[x.subs(e,val) for x in eqs]
        m2(tag,[a,b,c,d,h],eq,'''
J=ideal(a+2,b-4,c+8,d)*'''+ideal+''';
G=gb I;
assert(all(flatten entries gens J,z->(z^2 % G)==0));
''')
    m2('dZero',[a,b,c,d,e,h,g],eqs+[d,(4*e**2-1)*g-1],'''
J=ideal(4*b+c-576*h-80,8*a+5*c+1152*h+200,c*h-1,c*e+8*e+96*h+12,(c+8)*(c+12)^2);
assert(isSubset(J,I));
''')
    m2('ordinary',[a,b,c,d,e,h],eqs,'''
Q=4*e^2-1;
U=12*d*e+c+4*d+12;
G=gb I;
z=(d*U)^2 % G;
for i from 1 to 3 do z=(z*Q) % G;
assert(z==0);
K=I+ideal(U);
G=gb K;
J=ideal(2*b+2*c+7*d+2,4*a-c-5*d+10,U,12*c*e-7*c-28*d+72*e-12,c^2+11*c*d+28*d^2+18*c+36*d+72);
zz=flatten entries gens J;
for i from 1 to 3 do zz=apply(zz,x->(d*Q*x) % G);
assert(all(zz,x->x==0));
''')
    ranks='S=QQ[a,b,c,d,e];\nM='+M+';\nN='+N+''';
assert(numColumns M==8);
assert(numColumns N==8);
assert(rank substitute(M,{e=>-1/2,b=>c/2-2*d+8,a=>c/4-d+2})==7);
assert(rank substitute(M,{a=>-2,b=>4,c=>-8,d=>0})==7);
assert(rank substitute(M,{e=>1/2,d=>2,a=>c/4,b=>c^2/64+8})==7);
assert(rank substitute(N,{d=>0,c=>a^2/2+2*a-6,b=>a^2/4+a+5})==7);
A=QQ[uu]; T=frac A; u=promote(uu,T);
D=-(u+6)*(u+12)/(3*(u-12)); C=u-4*D;
phi=map(T,S,{(C+5*D-10)/4,-C-7*D/2-1,C,D,(u-12)/(4*(u+6))});
assert(rank phi M==7);
'''
    Path("ranks.m2").write_text(ranks)
    subprocess.run(["M2","--script","ranks.m2"],check=True)
    print("r = 0 passed")
if __name__=='__main__':run()
