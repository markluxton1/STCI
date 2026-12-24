"""Independent check, by substitution after clearing the pole factors from the parameter.
Series variable t is y / (A B). P is q / (A B^2). Put w = x3/x2 = 1/W.
This checks both reference graphs and derives the necessity polynomials on the remaining locus.
"""
import sympy as S
from sympy.polys import ring, QQ
from math import comb
algebra,z,x,v,u=ring("z,x,v,u",QQ)
def const(c): return algebra(c)
zero=const(0)
one=const(1)
zm=algebra.from_dict({(-1,0,0,0):QQ(1)})
assert not zm*z-one
def sub(poly,pred):
    return algebra.from_dict({m:c for m,c in poly.items() if pred(m[0])})
def coefficient(poly,n): return sub(poly,lambda i:i==n)*(zm**n if n>=0 else z**(-n))
def scalar(c): return [const(c)]+[zero]*5
t=[zero,one]+[zero]*4
def summ(*args): return [sum(terms,zero) for terms in zip(*args)]
def prod(*args):
    result=scalar(1)
    for arr in args:
        if not isinstance(arr,list): arr=scalar(arr)
        result=[sum((result[j]*arr[i-j] for j in range(i+1)),zero) for i in range(6)]
    return result
def power(arr,n):
    if n<0: return power(recip(arr),-n)
    return prod(*[arr]*n)
def recip(arr):
    # all inversions here have initial coefficient z^r
    assert len(arr[0])==1 and list(arr[0].values())==[1]
    e=next(iter(arr[0]))[0]
    res=scalar(zm**e if e>0 else z**(-e))
    assert not arr[0]*res[0]-one
    for n in range(1,6):
        res[n]=-res[0]*sum(arr[j]*res[n-j] for j in range(1,n+1))
    return res
def eval_poly(p,w,inv_w):
    return summ(scalar(0),*(prod(coefficient(p,n),power(w if n>=0 else inv_w,abs(n))) for n in set(m[0] for m in p)))
def variables(A,B,P,theta):
    # x2=Y, x3=X, w=X/Y=z+ABT. Wstar=1/w.
    Y=summ(scalar(z**3),prod(A*B,t))
    X=summ(scalar(z**4),prod((3*z*QQ(1,2)-theta)*A*B,t),prod(A*B**2,P))
    Yin=recip(Y)
    T=prod(summ(prod(z*QQ(1,2)-theta,t),prod(B,P)),Yin)
    w=summ(scalar(z),prod(A*B,T))
    assert w==prod(X,Yin)
    inv_w=recip(w)
    # w^7 y_* / (AB) and w^7 q_* / (AB^2)
    basic=prod(power(w,3),Yin)
    vbar=prod(basic,summ(t,prod(3*z*A*B,T,T),prod(2*A**2*B**2,T,T,T)))
    qbar=prod(basic,summ(P,prod(-QQ(3,2)*A,t,T),prod(A,summ(scalar(z**2+3*theta*z),prod(z*QQ(1,2),w)),T,T),prod(2*theta*A**2*B,T,T,T)))
    # compare independently with literal chart formulas
    u_check=prod(QQ(1,2),summ(prod(z,recip(X)),prod(-1,power(inv_w,3))))
    v_check=summ(prod(-6,inv_w,u_check),prod(2,recip(X)),prod(-2,power(inv_w,4)))
    assert prod(A*B,vbar)==prod(power(w,7),v_check)
    assert prod(A*B**2,qbar)==prod(power(w,7),summ(u_check,prod(theta,v_check)))
    # ratio P(w)/P(z) from P's polynomial divided difference and w-z=ABT
    def ratio(P,other):
        ans=scalar(1)
        for n in set(m[0] for m in P):
            for j in range(n):
                ans=summ(ans,prod(coefficient(P,n)*other*z**j,T,power(w,n-1-j)))
        assert prod(P,ans)==eval_poly(P,w,inv_w)
        return ans
    aa=ratio(A,B)
    bb=ratio(B,A)
    C=prod(vbar,recip(aa),recip(bb))
    D=prod(qbar,recip(aa),recip(bb),recip(bb))
    assert C[1]==one and C[0]==D[0]==D[1]==zero
    return w,inv_w,C,D
def solve(A,B,theta,reference=None):
    # D=Sum U_n(w)*C^n, U_n = A^(n-1)*B^(n-2) times the barred nth graph coefficient.
    # For each n set P_n=0 first. The unknown lower numerator enters D_n additively.
    U=[zero,zero]
    P=scalar(0)
    for n in range(2,5 if reference else 6):
        w,iw,C,D=variables(A,B,P,theta)
        err=summ(D,*(prod(-1,eval_poly(U[k],w,iw),power(C,k)) for k in range(2,n)))
        assert err[:n]==[zero]*n
        if reference: P[n]=const(reference[n])
        else: P[n]=-sub(err[n],lambda e:e>=0)
        U.append(P[n]+err[n])
        print("  order",n,"terms",len(P[n]),len(U[n]),"largest upper exponent",max([m[0] for m in U[n]] or [-100]))
        if not reference:
            bound=[None,None,-4,-3,-2,-1][n]
            gap=sub(U[n],lambda e:e>bound)
            assert gap==(3*v-6*u)*zm if n==4 else not gap
    w,iw,C,D=variables(A,B,P,theta)
    err=summ(D,*(prod(-1,eval_poly(U[k],w,iw),power(C,k)) for k in range(2,len(U))))
    assert err[:len(U)]==[zero]*len(U)
    return P,U
print("axis")
P,U=solve(z**2,z,0,[0,0,QQ(3,8),-QQ(1,16),QQ(3,128)])
assert not any(U)
print("mixed reference")
A=z*(z+2)
P,U=solve(A,A,1,[0,0,QQ(3,8),-QQ(1,16)*(z+4),QQ(3,128)*(z+4)**2])
assert U[2]==6*zm**4
assert U[3]==8*(z**2-8*z-18)*zm**7
assert U[4]==24*(z**4-8*z**3+16*z**2+160*z+180)*zm**10
print("exceptional locus")
B=4+(2*x-4*v+8*u)*z+x*z**2+v*z**3+u*z**4-z**5*QQ(1,8)
P,U=solve(A,B,1)
F,G,H,J=P[2:]
assert F==const(QQ(3,8)) and 16*A*G==16-(z+4)*B
Z,X,V,R=S.symbols("z x v u")
det=(H**2-G*J).as_expr().subs(V,2*R)
divisor=B.as_expr().subs(V,2*R)
p=S.Poly(S.rem(det,divisor,Z),Z)
a,b,c=(p.nth(i) for i in (0,1,4))
print(-1024*a,-2048*b,16384*c,sep='\n')
res1,res2=[S.resultant(t,c,R) for t in (a,b)]
print("resultants",S.degree(res1,X),S.degree(res2,X),S.gcd(res1,res2))
assert S.gcd(res1,res2)==1
