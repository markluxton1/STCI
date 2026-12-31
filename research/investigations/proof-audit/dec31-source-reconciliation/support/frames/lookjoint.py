from jointInspect import *
for e,l in enumerate(open('jhits')):
 M=list(map(int,l.split(':')[0].split()[6:]))
 if e not in [5,37,72,78]:continue
 r=inspect(M,int(e<40))
 K=r[-1]
 print(e,M,r[:-1])
 cols=S.Matrix.vstack(K,S.eye(10)[0,:]).nullspace()
 print('basis',list(zip(*[list(c) for c in cols])))
 p,q=S.symbols('p q')
 B=A.subs(dict(zip(variables,S.Matrix(M)+p*cols[0]+q*cols[1])))
 print(B)
 print([S.factor(B.extract([0,i],[0,i]).det()) for i in [1,2]])
 B=A.subs(dict(zip(variables,M)))
 K=B.row_join(S.ones(4,1)).col_join(S.Matrix([[1,1,1,1,0]]))
 print('det full',B.det(),K.det())
 for k in range(1,6):
  inds=list(combinations(range(5),k))
  print(k,[(s,t) for s,t in combinations_with_replacement(inds,2) if not K.extract(s,t).det()])
