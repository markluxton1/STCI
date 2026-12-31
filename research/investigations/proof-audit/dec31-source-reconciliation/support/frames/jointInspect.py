from verify_resultant_frame import *
def mat(M,k):
 X=[a,f,t,g,b,i,j,k1,s,d] if False else variables
 l0=list(variables)+[x-y for x,y in combinations(variables,2)]
 ro={str(r):r1/(2 if k and r[0]!=r[1] else 1) for r,r1 in rr.items()}
 rows=l0+list(ro.values())+[x-y for x,y in combinations(ro.values(),2)]
 return [z for z in rows if z.subs(dict(zip(X,M)))==0]
rows={b:[(lp.split()[0],S.Matrix(list(map(int,lp.split()[1:]))).T) for lp in open('js1'+str(b)).readlines()[1:]] for b in [0,1]}
a,x,y,g,z,i,j,u,s,d=variables
def inspect(M,mode=0):
 X=S.Matrix(M)
 lines=[(t,k) for t,k in rows[mode] if k.dot(X)==0]
 K=S.Matrix.vstack(*[k for t,k in lines])
 N1=S.Matrix([[x*x,-2*a*x,0,0,a*a,0,0,0,0,0]]).subs(dict(zip(variables,M)))
 N2=S.Matrix([[y*y,0,-2*a*y,0,0,0,0,a*a,0,0]]).subs(dict(zip(variables,M)))
 T=S.Matrix.vstack(N1,N2)
 F=S.Matrix.hstack(*K.nullspace())
 R=T*F
 if R.rank()!=1 or R[0,:].is_zero_matrix or R[1,:].is_zero_matrix:return
 if S.Matrix.vstack(K,S.eye(10)[0,:]).rank()==10:return
 alpha,beta=list(R.T.nullspace()[0])
 W=S.Matrix.hstack(*S.Matrix.vstack(K,T,S.eye(10)[0,:]).nullspace())
 S0=S.diag(0,alpha,beta,0,0,0,0,0,0,0)
 d2=(W.T*S0*W).rank()
 if d2==0:return
 return K.rank(),len(lines),d2,(alpha,beta), [t for t,k in lines],K
if __name__=='__main__':
 for e,l in enumerate(open('jhits')):
  M=list(map(int,l.split(':')[0].split()[6:]))
  r=inspect(M,int(e<40))
  if r:print(e,r[:4],M,r[4])
