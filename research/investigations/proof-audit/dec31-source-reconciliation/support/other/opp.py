import sympy as S
def opp(u,v):
 I=S.eye(9)
 U=I+u; V=I+v; A=V**2*U**-3-I; B=V**3*U**-4-I
 M=S.zeros(9,0)
 for n,i,j in sorted((3*i+4*j,i,j) for i in range(9) for j in range(9-i) if 3*i+4*j<=13):
  M=M.row_join((A**i*B**j)[:,0])
  if M.cols in [8,9,10]:
   print(n,M.cols,S.factor(M.det()) if M.cols==9 else '')
   if M.cols==8:print([S.factor(M.copy().minor_submatrix(i,0).det()) for i in []], [S.factor(M.extract([j for j in range(9) if j!=i],range(8)).det()) for i in range(9)])
a,b,c=S.symbols('a b c')
v=S.zeros(9)
for i in range(6):v[i+1,i]=1
u=S.zeros(9);u[7,0]=1;u[8,1]=1;v[8,7]=1;v[7,6]=a;v[8,6]=b
opp(u,v)
u[8,1]=c;u[8,7]=1;v[8,7]=c;v[7,6]=0
opp(u,v)
