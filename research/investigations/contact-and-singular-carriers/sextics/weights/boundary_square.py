from hull_boundary import *
from mixed_endpoint import gcd,polyadd,scale,times,norm,inverse,rem

def solve(rows,idx=0):
    M=[r[:]+[int(j==idx)] for j,r in enumerate(rows)]
    n=len(M)
    v=1
    for i in range(n):
        k=next((j for j in range(i,n) if M[j][i]),None)
        if k is None:return 0,[0]*n
        if k!=i:
            M[k],M[i]=M[i],M[k]
            v=-v
        v=v*M[i][i]%P
        inv=pow(M[i][i],-1,P)
        for j in range(i+1,n):
            if M[j][i]:
                x=M[j][i]*inv%P
                M[j]=[(a-x*b)%P for a,b in zip(M[j],M[i])]
    z=[0]*n
    for j in range(n-1,-1,-1):
        z[j]=(v*M[j][-1]-dot(M[j][:n],z))*pow(M[j][j],-1,P)%P
    return v,z

def check(idx=0):
    rows=high_rows()
    values=[]
    for x in range(1,782):
        J=jetrows(rows,x)
        det,vec=solve(J,idx)
        assert det
        values.append([det]+[dot(rows[8,0].get(j,[0]*40),vec) for j in range(13)])
    # Interpolating values at x=1,…,781 means the indeterminate is s-1.
    interp_all=list(map(interp,zip(*values)))
    D=interp_all[0]
    D=norm(D)
    print('total degree',len(D)-1,flush=True)
    from mixed_endpoint import div
    for _ in range(240):
        D,r=div(D,[1,1]);assert not r
    assert len(D)==301
    print('D squarefree',len(gcd(D,[(i+1)*a%P for i,a in enumerate(D[1:])]))-1,flush=True)
    top=[rem(list(v),D) for v in interp_all[1:]]
    H=gcd(top[0],D)
    print('zero A0',len(H)-1,flush=True)
    v,h=inverse(top[0],D)
    if not v:return
    f=[times(a,v,D) for a in top]
    b=[[1]]
    for i in range(1,13):
        z=f[i]
        for j in range(1,i):
            z=polyadd(z,scale(times(b[j],b[i-j],D),-1))
        b.append(scale(z,pow(2,-1,P)))
    print('possible square',len(gcd(D,b[12]))-1)
if __name__=='__main__':check()
