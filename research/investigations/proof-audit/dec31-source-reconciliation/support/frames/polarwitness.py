from itertools import combinations,product
from sympy import Matrix, symbols, hessian, expand, Poly
I=range(4)
E=list(combinations(I,2))
Tr=list(combinations(I,3))
def witness(A):
 if any(len(set(L))<4 or 0 in L for L in A):return
 if any(A[i][j]*A[k][l]==A[i][l]*A[k][j] for i,k in E for j,l in E):return
 c={(i,j):A[i][i]+A[j][j]-2*A[i][j] for i,j in E}
 if 0 in c.values():return
 S=[c[0,1]+c[2,3],c[0,2]+c[1,3],c[0,3]+c[1,2]]
 if len(set(S))<3 or any(3*x==sum(S) for x in S):return
 if any(c[i,j]+c[i,k]+c[j,k]==2*v for i,j,k in Tr for v in (c[i,j],c[i,k],c[j,k])):return
 B=Matrix(A)
 if B.rank()!=3 or sum(B.nullspace()[0])==0:return
 C=Matrix([*A,[1]*4])
 if any(C.extract(i,j).det()==0 for i in combinations(range(5),3) if 4 in i for j in Tr): return
 mixed=[]
 for m in [2,3,4]:
  for J in combinations(I,m):
   T=Matrix([[int(i==j)-int(i==J[0]) for j in J[1:]] for i in I])
   mixed.append((T.T*B*T).det())
 if 0 in mixed:return
 return (A,c,S,mixed)
def get():
 for N in range(3,9):
  R=[a for i in range(1,N+1) for a in [i,-i]]
  for a,b,e,d,f,g in product(range(1,N+1),R,R,R,R,R):
   P=-a-b;Q=-e-b;T=-P-Q;F=-d-f
   if max(abs(P),abs(Q),abs(T),abs(F))>N:continue
   A=[[a,b,P,d],[b,e,Q,f],[P,Q,T,F],[d,f,F,g]]
   r=witness(A)
   if r:return r
if __name__=='__main__':
 r=get()
 print(r)
 B=Matrix(r[0])
 print('kernel',B.nullspace(),'all 2x2 minors',Matrix([[B.extract(i,j).det() for j in E] for i in E]))
 print('principal',[B.extract(i,i).det() for i in E+Tr+[tuple(I)]])
 print('adj',B.adjugate())
