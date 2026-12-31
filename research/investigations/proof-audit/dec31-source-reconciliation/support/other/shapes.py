def partitions(n,k):
 if not n:yield ()
 for i in range(1,min(n,k)+1):
  for a in partitions(n-i,i):yield (i,)+a
def ss(n):
 for p in partitions(n,n):
  w=sorted(3*i+4*j for j,b in enumerate(p) for i in range(b))
  yield sum(w),max(w),p
def pairs(a,b):
 n=a*b//4;k=n*(2*a+2*b-7)
 A=list(ss(n))
 for i,(s,w,p) in enumerate(A):
  for v,y,q in A[i:]:
   if s+v==k:print(s,w,p,v,y,q,w+y, 'H1' if w+y>=4*(a+b)-14 else '-')
if __name__=='__main__':
 pairs(6,6);print('5,8');pairs(5,8)
