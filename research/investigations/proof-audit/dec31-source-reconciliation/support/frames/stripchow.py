from allcheck import *
A=family(3,3,3,3)
print('full test',fulltest(A))
print('chow',chowtest(A))
print('determinant',A.det())
print('adjugate',A.adjugate())
print('cross',mixtest(A))
X=s.symbols('x:4')
P=s.symbols('p01 p02 p03 p12 p13 p23')
V=s.Matrix(4,6,lambda i,k:int(i==E[k][0])-int(i==E[k][1]))*s.Matrix(P)
U=s.Matrix(s.symbols('a:4')); W=s.Matrix(s.symbols('b:4')); sub={P[k]:U[i]*W[j]-W[i]*U[j] for k,(i,j) in enumerate(E)}
a,b,c,d,e,f=s.symbols('a b c d e f')
AM=s.Matrix([[3,a,c,d],[a,3,e,f],[c,e,3,b],[d,f,b,3]])
F=s.expand((V.T*AM*V)[0]/2)
F1=s.Poly(F.subs(P[2]*P[3],P[1]*P[4]-P[0]*P[5]),*P)
F2=s.Poly(F.subs(sub),*U,*W)
for form in [F1,F2]:
 data=form.as_dict(); zeros={p:q for p,q in data.items() if q.subs(dict(zip([a,b,c,d,e,f],[0,0,1,-1,-1,1])))==0}
 print(len(data),zeros)
