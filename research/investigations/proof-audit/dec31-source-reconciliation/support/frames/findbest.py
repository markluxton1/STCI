from jointInspect import *
def get(M,mode=0):
 r=inspect(M,mode);K=r[-1]
 L=S.Matrix.vstack(K,S.eye(10)[0,:])
 p,q,h,z=S.symbols('p q h z')
 cols=L.nullspace()
 if not len(cols) in (3,4):return
 E=S.Matrix.hstack(*cols)
 pr=E[[1,2,4,7],:]
 us=[p,q,h,z]
 if pr.rank()==2:
  J=pr.T.rref()[1]
  Bm=pr[list(J),:];R=Bm.rref()[1]
  H=pr[:,list(R)]*(Bm[:,list(R)]).inv()*S.Matrix([us[l] for l in J])
  b1,b2,b11,b22=H
  out=[S.factor((M[0]*(b11+M[4])-(b1+M[1])**2)),S.factor(M[0]*(b22+M[7])-(b2+M[2])**2)]
 else:out=[pr.rank()]
 B=A.subs(dict(zip(variables,M)))
 C=B.col_join(S.ones(1,4)).col_join(S.Matrix([list(B.row(i)-B.row(j)) for i,j in edges]))
 extras=[(i,j,a,b) for (i,j) in combinations(range(11),2) for (a,b) in edges if not C.extract([i,j],[a,b]).det() and (i,j,a,b) not in [(0,1,0,1),(0,2,0,2),(0,5,0,1),(0,6,0,2),(1,5,0,1),(2,6,0,2)]]
 return r[:-1],out,extras,pr.rank(),E
if __name__=='__main__':
 for e,l in enumerate(open('jbetter')):
  M=list(map(int,l.split(':')[0].split()[6:]))
  r=get(M)
  if r[0][0]==5 or len(r[2])<=1 and r[3]==2:
   print(e,M,r[:3]);print(r[-1]) if r[0][0]==5 else None
