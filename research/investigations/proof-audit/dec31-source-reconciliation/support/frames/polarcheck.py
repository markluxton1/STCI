from polarwitness import *
M=[[1,2,-3,-4],[2,-3,1,-1],[-3,1,2,5],[-4,-1,5,-2]]
assert witness(M)
A=Matrix(M)
x=symbols('x:4'); v=Matrix(x)
q=(v.T*A*v)[0]/2
p=symbols("p01 p02 p03 p12 p13 p23")
Y=Matrix(4,6,lambda i,j:int(E[j][0]==i)-int(E[j][1]==i))
R=expand(q.subs(dict(zip(x,Y*Matrix(p)))))
P=Poly(expand(R.subs(p[2]*p[3],p[1]*p[4]-p[0]*p[5])),*p)
a=symbols("a0:4");b=symbols("b0:4")
st=Poly(expand(R.subs({p[k]:a[i]*b[j]-a[j]*b[i] for k,(i,j) in enumerate(E)})),*a,*b)
print('Chow',len(P.coeffs()),P.coeffs(),'Stiefel',len(st.coeffs()))
assert len(P.coeffs())==20 and len(st.coeffs())==72
print('polar differences', [[A[r,i]-A[r,j] for i,j in E] for r in range(4)])
print('principal minors', [(k,A.extract(k,k).det()) for k in (E+Tr)])
print('conic Hessian',hessian(q.subs(x[3],-sum(x[:3])),x[:3]).det())
u,z=symbols('u z'); B=Matrix(M);B[2,2]+=u;B[2,3]+=z;B[3,2]+=z
r=B.extract([0,1],[0,1]).det()
d=B.extract([0,1,2],[0,1,2]).det()
e=B.extract([0,1,3],[0,1,3]).det()
p=B.extract([0,1,2],[0,1,3]).det()
D=B.det()
print('r,d,e,p,D',r,d,e,p,D)
assert expand(r*D+p*p-d*e)==0 and D.expand()==77*u+7*z*z
print('adjugate',B.adjugate())
