from checkminors import *
if __name__=='__main__':
 mm=s.eye(7)
 for j in range(3):
  mm[j,j]=1/a
  mm[j+3,j]=-1/a
  mm[j+3,j+3]=-1
 mm=s.simplify(out*mm)
 print(mm.applyfunc(s.factor))
 for j in [0,6,5,1,4,2,3]:
  mat=s.Matrix(mm)
  mat.col_del(j)
  h0=DomainMatrix.from_Matrix(mat).det().as_expr()
  print(j,len(str(h0)),flush=True)
  res=reduce(h0)
  open('ncm'+str(j)+'.txt','w').write(str(res))
