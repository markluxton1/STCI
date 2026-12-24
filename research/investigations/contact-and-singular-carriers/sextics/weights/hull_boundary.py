"""Explore boundary jet determinant of the degree-one weighted envelope."""
from fixed_direction import *
from math import comb

def high_rows():
    mon=[(i,j) for i in range(9) for j in range(9-i)]
    initial=[]
    for rho in range(5,36):
        mat=[[pow(u,i,P)*pow(v,j,P)%P for i,j in mon]for u,v in forbidden(rho)]
        initial.extend((rho,v) for v in nullspace(mat,45))
    raw=defaultdict(lambda:[0]*len(initial))
    for col,(rho,vec) in enumerate(initial):
        for (i,j),value in zip(mon,vec):
            if value:
                for a in range(i+1):
                    key=i+j,j+a,35-rho-j
                    raw[key][col]=(raw[key][col]+value*comb(i,a)*(-1)**a)%P
    W=list(nullspace((v for (i,j,h),v in raw.items() if i+j>8),len(initial)))
    assert len(W)==40
    out=defaultdict(dict)
    for (i,j,h),row in raw.items():
        if 5<=i<=8 and i+j<=8:
            val=[dot(row,v) for v in W]
            if any(val):
                assert 0<=h<=30-i
                out[i,j][h]=val
    return out

def det(rows):
    M=[r[:] for r in rows]
    n=len(M)
    v=1
    for i in range(n):
        k=next((j for j in range(i,n) if M[j][i]),None)
        if k is None:return 0
        if k!=i:
            M[k],M[i]=M[i],M[k]
            v=-v
        v=v*M[i][i]%P
        inv=pow(M[i][i],-1,P)
        for j in range(i+1,n):
            if M[j][i]:
                x=M[j][i]*inv%P
                M[j]=[(a-x*b)%P for a,b in zip(M[j],M[i])]
    return v

def jetrows(rows,x):
    result=[]
    for (i,j),series in sorted(rows.items()):
        for k in range(2*i-8):
            row=[0]*40
            for h,vec in series.items():
                if h>=k:
                    c=comb(h,k)*pow(x,h-k,P)%P
                    row=[v+c*w for v,w in zip(row,vec)]
            result.append([v%P for v in row])
    assert len(result)==40
    return result

def interp(vals):
    F=[1]
    a=[0]*len(vals)
    for n in range(len(a)):
        for i,b in enumerate(F):
            a[i]=(a[i]+b*vals[0])%P
        F=[(b-n*c)*pow(n+1,-1,P)%P for b,c in zip([0]+F,F+[0])]
        vals=[(b-a)%P for a,b in zip(vals,vals[1:])]
    return a

if __name__=='__main__':
    rows=high_rows()
    print('ranks at one and minus one',*[40-len(list(nullspace(jetrows(rows,x),40)))for x in [1,-1]],flush=True)
    vals=[det(jetrows(rows,x)) for x in range(781)]
    a=interp(vals)
    first=next(i for i,x in enumerate(a) if x)
    last=max(i for i,x in enumerate(a) if x)
    print('orders',first,780-last,'roots',[i for i,v in enumerate(vals[1:],1) if not v])
    poly='+'.join('%d*s^%d'%(x,i)for i,x in enumerate(a[first:last+1]) if x)
    script='S=ZZ/65521[s];\na='+poly+';\nprint (degree a,degree gcd(a,diff(s,a)));print apply(toList factor a,t->{degree first t,last t});\nexit 0;\n'
    r=subprocess.run(['M2','-q','--silent','--read-only-files','--stop','--no-prompts','--no-tty','--no-readline'],input=script,text=True,stdout=subprocess.PIPE)
    print('\n'.join(r.stdout.splitlines()[-5:]))
