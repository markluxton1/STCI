from bires import *
from rank43 import subst
def triple():
    A,F,G,U,L,Q,C,B,E,R0,R1,R2=[parse(l.strip()) for l in open('mixedp1.txt')]
    p=r*(2*r-1)
    q=16*r**3-4*r+1
    xx=6-24*r
    yy=(q*xx+16*r**3+24*r**2+8*r-6).exquo(p)
    M={x:xx+p*x,y:yy+q*x}
    assert not subst(U,M)
    print('map',M,flush=True)
    inp=[F,G,L,Q,B,C,R0,R1,R2]
    out=[]
    for j,d in enumerate(inp):
        p=integer(subst(d,M))
        print(j,len(p),max(k[1] for k in p),flush=True)
        out.append(p)
    with open('triple5.txt','w') as f:
        for p in out: f.write(m2(p)+'\n')
def matrix(a,b):
    F,G,*ps=[parse(l.strip()) for l in open('triple5.txt')]
    bideg=[(2,1),(3,2),(4,2),(4,3),(6,3),(6,3),(6,3)]
    cols=[(i,j) for i in range(a+1) for j in range(b+1)]
    indexes={q:i for i,q in enumerate(cols)}
    rows=[]
    for q,(d,e) in zip(ps,bideg):
        co={}
        for k,v in q.items():
            key=k[2],k[7]
            co[key]=co.get(key,R.zero)+v*r**k[1]
        for i in range(a-d+1):
            for j in range(b-e+1):
                rows.append({indexes[(ii+i,jj+j)]:q for (ii,jj),q in co.items()})
    return rows,cols
def emit(a,b):
    rows,cols=matrix(a,b)
    n=len(cols)
    with open('triple5.dat','w') as out:
        out.write(str(len(rows))+' '+str(n)+'\n')
        for row in rows:
            for i in range(n):
                p=row.get(i,R.zero)
                coeffs=[0]*(max([k[1] for k in p] or [0])+1)
                for k,c in p.items():
                    assert c.denominator==1
                    coeffs[k[1]]=int(c)
                out.write(str(len(coeffs))+'  '+' '.join(map(str,coeffs))+'\n')
        perms=[[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 23, 24, 25, 26, 27, 29, 30], [22, 8, 31, 0, 10, 13, 21, 11, 3, 16, 18, 5, 30, 32, 17, 15, 4, 24, 27, 29, 7, 2, 28, 6, 20, 26, 14, 9], [10, 34, 8, 24, 1, 3, 32, 0, 13, 4, 2, 21, 5, 15, 7, 14, 9, 22, 25, 26, 19, 33, 20, 11, 18, 17, 27, 31], [25, 20, 22, 29, 16, 12, 4, 15, 6, 13, 7, 5, 33, 14, 26, 11, 34, 1, 21, 24, 31, 23, 3, 19, 9, 18, 2, 28], [30, 9, 14, 22, 27, 28, 19, 1, 11, 6, 8, 32, 4, 20, 5, 15, 0, 23, 18, 29, 24, 33, 3, 2, 34, 12, 17, 26], [9, 29, 26, 24, 5, 18, 28, 27, 32, 1, 4, 8, 19, 16, 13, 12, 2, 22, 21, 33, 11, 10, 0, 15, 31, 25, 3, 20], [19, 13, 14, 32, 0, 17, 7, 27, 15, 34, 26, 8, 11, 10, 16, 1, 6, 30, 9, 22, 29, 18, 20, 31, 12, 28, 3, 21], [4, 3, 30, 25, 6, 32, 20, 28, 21, 22, 24, 26, 8, 34, 14, 16, 33, 9, 13, 23, 0, 1, 12, 10, 27, 11, 17, 5]]
        out.write(str(len(perms))+'\n')
        for p in perms:out.write(' '.join(map(str,p))+'\n')
if __name__=='__main__':
    triple()
    emit(6,3)
