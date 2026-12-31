import sympy as s
c=s.symbols('c')
cols=[(i,j) for w,i,j in sorted((3*i+4*j,i,j) for i in range(5) for j in range(4) if 3*i+4*j<=11)]
M=s.Matrix(8,len(cols),lambda n,k:sum(s.binomial(2*cols[k][0]+3*cols[k][1],e)*c**e*s.binomial(-3*cols[k][0]-4*cols[k][1],n-e) for e in range(n+1)))
print(cols,flush=True)
D=0
for j in reversed(range(9)):
 p=M.extract(range(8),[i for i in range(9) if i!=j]).det(method="domain-ge")
 D=s.gcd(D,p)
 print(j,s.factor(p),s.factor(D),flush=True)
