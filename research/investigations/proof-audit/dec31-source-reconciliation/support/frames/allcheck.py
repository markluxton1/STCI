import sympy as s
from itertools import combinations as comb,product
I=range(4); E=list(comb(I,2))
def fulltest(A):
 B=A.col_join(s.ones(1,4))
 r=[]
 for j in range(1,5):
  z=[]
  for R in comb(range(5),j):
   for C in comb(I,j):
    if B.extract(R,C).det()==0:z.append((''.join('h' if x==4 else str(x) for x in R),''.join(map(str,C))))
  r.append(z)
 return r
def chowtest(A):
 c={(i,j):A[i,i]+A[j,j]-2*A[i,j] for i,j in E}
 cv=lambda a,b:c[tuple(sorted([a,b]))]
 tri=[cv(i,j)+cv(i,k)-cv(j,k) for i in I for j,k in E if i not in [j,k]]
 S=[c[0,1]+c[2,3],c[0,2]+c[1,3],c[0,3]+c[1,2]]
 return list(c.values()),tri,[3*b-sum(S) for b in S]
def family(a,b,c,d):
 return s.Matrix([[a,0,1,-1],[0,b,-1,1],[1,-1,c,0],[-1,1,0,d]])
def mixtest(A):
 T=s.Matrix.vstack(A,s.ones(1,4)).row_join(s.Matrix([1,1,1,1,0]))
 res=[]
 for i in range(1,5):
  for C in comb(I,i):
   S=list(C)+[4];res.append(T.extract(S,S).det())
 return res
if __name__=='__main__':
 for v in [(-4,3,-4,-3),(2,3,4,5),(3,4,5,6),(3,3,3,3),(3,4,6,8),(5,6,7,8)]:
  A=family(*v);print(v,fulltest(A),chowtest(A),mixtest(A))
