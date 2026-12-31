from functools import lru_cache
@lru_cache(None)
def s(k):
 return sum((k-3*i)//4+1 for i in range(k//3+1))
@lru_cache(None)
def P(n,k):
 return sum(max(0,(k-3*i)//4-max(0,(k-n-2*i+2)//3)+1) for i in range(k//3+1))
def H(h,n,k):
 return max(0,min(h,s(k))+min(h,s(4*n-k))-h-P(n,k))
def Rao(h):
 return {n:t for n in range(1,int((24*h)**.5)+4) if (t:=sum(H(h,n,k) for k in range(4*n+1)))}
if __name__=='__main__':
 for h in list(range(1,25))+[30,40,50,60,100,200]:
  d=Rao(h)
  print(h, d, 'dual sum',min(d)+max(d),'expected ell at least',round((32*h)**.5 -4,2))
