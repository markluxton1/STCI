from jointInspect import *
for e,l in enumerate(open('jhits')):
 M=list(map(int,l.split(':')[0].split()[6:]))
 if e not in [5,37,72,78]:continue
 r=inspect(M,int(e<40)); K=r[-1]
 print(e,M)
 B=A.subs(dict(zip(variables,M)))
 H=S.ones(1,4)
 C=B.col_join(H).col_join(S.Matrix([list(B.row(i)-B.row(j)) for i,j in edges]))
 print('all vanish',[(i,j,a,b) for (i,j) in combinations(range(11),2) for (a,b) in edges if not C.extract([i,j],[a,b]).det()])
 print('choose flat',(r[4]),K.T.rref()[1])
 print('dets',[B.extract(x,x).det() for n in range(2,5) for x in combinations(range(4),n)])
