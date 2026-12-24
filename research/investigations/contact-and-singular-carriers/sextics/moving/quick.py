def matrix(c,f,p=65521,filename='form.dat'):
 M=open(filename);rows=[]
 for line in M:
    row=[0]*50
    for j in range(int(line)):
       n,a,b,v=map(int,M.readline().split())
       row[n]+=v*pow(c,a,p)*pow(f,b,p)
    rows.append([x%p for x in row])
 return rows
def pivots(rows,start=0,p=65521):
 piv={}
 for row in rows:
    r=[x%p for x in row]
    for n in range(start,len(r)):
        if not r[n]:continue
        if n in piv:r=[(x-y*r[n])%p for x,y in zip(r,piv[n])]
        else:
            inv=pow(r[n],-1,p)
            piv[n]=[x*inv%p for x in r];break
 return piv
if __name__=='__main__':
 p=65521
 for c,f in [(1,1),(32761,32761),(32761,-32761),(-32761,-32761),(32761,32762),(0,0)]:
    m=matrix(c,f); m2=m+matrix(c,f,filename='extra.dat')
    print(c,f,len(pivots(m)),len(pivots(m2)),len(pivots(m2,15)))
