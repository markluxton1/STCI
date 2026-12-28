from equations import *
import math, json
def prep():
    reductions={}
    counts={}
    for r in range(5,36):
        mon=[(d,j) for d in range(8,-1,-1) for j in range(d+1)]
        polys=[s.Poly(p,U,V) for p in basis(r,8,0)]
        for poly in polys:
            for (j,v),value in poly.terms():
                if j+v>=5:
                    assert 0<=35-v-r<=30-j-v
        mat=s.Matrix([[p.coeff_monomial((j,d-j)) for d,j in mon] for p in polys])
        echelon,piv=mat.rref()
        for p in piv:
            d,j=mon[p]
            h=35-(d-j)-r
            counts[d]=counts.get(d,0)+1
            assert d>=6 and 4*(8-d)<=h<=35-d-4*(8-d)
        for col,(d,j) in enumerate(mon):
            if d<5:break
            if col in piv: continue
            h=35-(d-j)-r
            row=[]
            for i,p in enumerate(piv):
                if not echelon[i,col]:continue
                e,l=mon[p]
                row.append((e,l,35-e+l-r,int(s.numer(echelon[i,col])),int(s.denom(echelon[i,col]))))
            if 0<=h<=35-d:reductions[d,j,h]=row
    print(counts)
    # Include zero slots r outside the window.
    ans=[]
    for d in range(7,4,-1):
        for h in range(36-d):
            for j in range(d+1):
                if (d,j,h) in reductions:
                    ans.append((d,j,h,reductions[d,j,h]))
                elif not 5<=35-d+j-h<=35:
                    ans.append((d,j,h,[]))
    print(len(ans))
    with open("rules.json","w") as file: json.dump(ans,file)
if __name__=='__main__':prep()
