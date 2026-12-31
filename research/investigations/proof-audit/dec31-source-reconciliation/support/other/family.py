import sympy as S
from sympy.matrices.normalforms import smith_normal_form
from weights import sextic
a=S.Symbol('a')
u,v=sextic(a)
I=S.eye(9); U=I+u;V=I+v
q=S.expand(U*V.inv())
P=I[:,1:]
def run(other):
    frame=[];wtlist=[];relations=[]
    for wt,i,j in sorted((3*i+4*j,i,j) for i in range(9) for j in range(9-i)):
        if other:i,j=-3*i-4*j,2*i+3*j
        c=S.expand((I+i*u)*V**j)
        h=S.expand(i*(I+(i-1)*u)*V**j*P)
        if (not other and (wt,i,j) in [(4*l,0,l) for l in range(7)]+[(3,1,0),(7,1,1)]) or (other and (wt<11 or (wt==12 and i==-12 and j==8))):
            frame.append((c[:,0],h));wtlist.append(wt)
    E=S.Matrix.hstack(*(b for b,h in frame))
    print(wtlist,S.factor(E.det()),flush=True)
    Z=S.expand(E.inv())
    for wt,i,j in sorted((3*i+4*j,i,j) for i in range(9) for j in range(9-i)):
        if other:i,j=-3*i-4*j,2*i+3*j
        c=S.expand((I+i*u)*V**j)
        h=S.expand(i*(I+(i-1)*u)*V**j*P)
        coeff=S.expand(Z*c[:,0])
        assert all(x==0 or w<=wt for x,w in zip(coeff,wtlist))
        h=S.expand(h-sum((r*d for r,(b,d) in zip(coeff,frame)),S.zeros(9,8)))
        if not h.is_zero_matrix:relations.append((wt,h))
    return Z,wtlist,relations
A=run(False);B=run(True)
for l in range(-28,17):
    rows=[]
    for (Z,wtlist,relations),z,Q in [(A,l,I),(B,-l,S.expand((I+l*u)*V**(-l)))]:
        T=S.expand(Z*Q)
        for w,H in relations:
            if w+z>=wtlist[-1]:break
            D=S.expand(T[sum(x<=w+z for x in wtlist):,:]*H)
            for i in range(D.rows):
                if not D[i,:].is_zero_matrix:rows.append(D[i,:])
    if not rows:print(l,8);continue
    M=S.Matrix.vstack(*rows)
    E=smith_normal_form(M,domain=S.QQ[a])
    diag=[x for x in E.diagonal() if x!=0]
    print(l,8-len(diag),[S.factor(x) for x in diag if not x.is_number],flush=True)
