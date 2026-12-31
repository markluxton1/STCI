p=1009
def mul(a,b):
 return [sum(x*y for x,y in zip(a[:i+1],b[:i+1][::-1]))%p for i in range(len(a))]
def inv(a):
 b=[1]
 for i in range(1,len(a)):b.append(-sum(x*y for x,y in zip(a[1:],b[::-1]))%p)
 return b
def minus(a,b):return [(x-y)%p for x,y in zip(a,b)]
def fl(u,v,dual=False):
 m=len(u)
 e=[1]+[0]*(m-1)
 if dual:
  f=mul(inv(u),v)
  u=mul(mul(f,f),inv(u));v=mul(u,f)
 u=minus(u,e);v=minus(v,e)
 basis={};w=[];queue=[(0,0,e)]
 while queue:
  queue.sort(reverse=True)
  n,j,b=queue.pop()
  for i in range(m):
   if b[i]==0:continue
   if i in basis:b=minus(b,[x*b[i] for x in basis[i]])
   else:
    a=pow(b[i],-1,p);basis[i]=[x*a%p for x in b];w.append(n)
    if len(w)==m:return w
    queue.extend([(n+3,j,mul(u,b)),(n+4,j+1,mul(v,b))])
    break
def search(m,k):
 import itertools
 u=[1,1]+[0]*(m-2)
 seen=set()
 for c in itertools.product([0,1,-1],repeat=m-1):
  v=[1]+list(c)
  a=fl(u,v);b=fl(u,v,True);d=sum(a+b)
  if d==k and (tuple(a),tuple(b)) not in seen:
   print(v,a,b,flush=True);seen.add((tuple(a),tuple(b)))
if __name__=='__main__': search(9,153)
