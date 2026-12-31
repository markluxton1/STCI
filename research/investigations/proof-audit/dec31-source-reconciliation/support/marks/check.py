import numpy as np,math
from functools import lru_cache
@lru_cache(None)
def mon(i,j,r):
    return [math.comb(i,d-k)*math.comb(j,k) for d in range(r+1) for k in range(d+1)]
def calc(e,rho,r,p=1000003):
    pts=[(i,j) for i in range(max(0,rho,4*e-rho)) for j in range((i-rho)%4,max(0,rho,4*e-rho),4) if i+3*j<rho or 3*i+j<4*e-rho]
    ctest=(rho-e)%2==0 and e<=rho<=3*e
    if ctest: pts+=[((3*e-rho)//2,(rho-e)//2)]
    A=np.array([mon(i,j,r) for i,j in pts],dtype=np.int64)%p
    i=0;central=999;rank=[0]*(r+1)
    for k in range(A.shape[1]):
        J=np.nonzero(A[i:,k])[0]
        d=math.floor((math.sqrt(8*k+1)-1)/2)
        if len(J):
            j=i+J[0]
            if j==len(pts)-1 and ctest and central==999:
                central=d
            A[[i,j]]=A[[j,i]]
            a=pow(int(A[i,k]),-1,p)
            A[i,k:]=A[i,k:]*a%p
            A[i+1:,k:]=(A[i+1:,k:] - A[i+1:,k:k+1]*A[i,k:])%p
            i+=1
        rank[d]=i
    return central,[((j+2)*(j+1))//2-rk+(j>=central) for j,rk in enumerate(rank)]
if __name__=='__main__':
    for e in range(6,20):
        o=[calc(e,i,e) for i in range(e,2*e+1,2)]
        print(e, 'min central', [j[0] for j in o], 'min any', [next((i for i,x in enumerate(j[1]) if x),None) for j in o])
