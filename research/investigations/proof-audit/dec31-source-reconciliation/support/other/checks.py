from math import isqrt, comb
from collections import defaultdict,Counter
def degrees(m):return isqrt(12*m+3)-1,isqrt(24*m+15)-3
def blocks(d):
    B=defaultdict(list)
    for w in range(d+1):
        for y in range(0,d-w+1):
            for x in range(0,d-w-y+1):
                B[x+3*y+4*w].append((d-x-y-w,x,y,w))
    return B
def parts(m,mx=99):
    if m==0:yield ()
    for i in range(1,min(m,mx)+1):
        for p in parts(m-i,i): yield (i,)+p
def null(A,cols,p):
    piv=[]
    for j in range(cols):
        i=len(piv)
        h=next((k for k in range(i,len(A)) if A[k][j]%p),None)
        if h==None:continue
        A[i],A[h]=A[h],A[i]
        inv=pow(A[i][j],-1,p)
        A[i]=[(e*inv)%p for e in A[i]]
        for k,R in enumerate(A):
            if k==i or not R[j]:continue
            A[k]=[(a-b*R[j])%p for a,b in zip(R,A[i])]
        piv.append(j)
    out=[]
    for j in range(cols):
        if j in piv: continue
        X=[0]*cols;X[j]=1
        for i,k in enumerate(piv):X[k]=-A[i][j]%p
        out.append(X)
    return out
p=1000000007
count=0
for m in range(1,10):
    a,D=degrees(m)
    dist=set()
    for part in parts(m):
        count+=1
        L=D+1
        last={}
        minimal=Counter()
        for d in range(1,D+2):
            now={}
            for l,M in blocks(d).items():
                mat=[[(pow(t+2,y+L*w,p)*comb(y+L*w,h))%p for z,x,y,w in M] for t,n in enumerate(part) for h in range(n)]
                ker=null(mat,len(M),p)
                assert len(ker)==max(len(M)-m,0),(part,d,l)
                if not ker:continue
                now[l]=M,ker
                prev=[]
                for c,s in enumerate([0,1,3,4]):
                    if l-s not in last:continue
                    old,rows=last[l-s]
                    indices=[M.index(tuple(v+(i==c) for i,v in enumerate(mo))) for mo in old]
                    for R in rows:
                        V=[0]*len(M)
                        for i,num in zip(indices,R):V[i]=num
                        prev.append(V)
                dim=len(ker)-len(M)+len(null(prev,len(M),p))
                if dim:minimal[d]+=dim
            last=now
        assert min(minimal)==a and max(minimal)==D,(part,minimal)
        dist.add(tuple(sorted(minimal.items())))
    print(m,dist)
print('partitions verified',count)
