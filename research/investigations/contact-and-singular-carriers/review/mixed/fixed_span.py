"""Direct graded spanning test with FLINT 3.6.0 on a 64-bit Unix host.

Run python3 -B fixed_span.py. Set FLINT_LIBRARY to an alternate dylib path.
No Macaulay2 Hilbert function or Groebner basis is used.
"""
from ctypes import (Structure,c_long,c_ulong,c_int,c_char,POINTER,CDLL,
                    byref,sizeof,string_at,addressof)
from itertools import combinations_with_replacement as choose
from math import comb
from os import environ
import constant_check as cc

flint=CDLL(environ.get('FLINT_LIBRARY','/opt/homebrew/lib/libflint.dylib'))
version=string_at(addressof(c_char.in_dll(flint,'flint_version')))
assert version==b'3.6.0' and sizeof(c_long)==8
class Matrix(Structure):
    _fields_=[('entries',POINTER(c_ulong)),('r',c_long),('c',c_long),
              ('stride',c_long),('n',c_ulong),('ninv',c_ulong),('norm',c_ulong)]
for name,params,out in [
    ('init',[POINTER(Matrix),c_long,c_long,c_ulong],None),
    ('clear',[POINTER(Matrix)],None),
    ('lu',[POINTER(c_long),POINTER(Matrix),c_int],c_long)]:
    fn=getattr(flint,'nmod_mat_'+name)
    fn.argtypes=params
    fn.restype=out

def dimension(rows,m,n):
    M=Matrix()
    flint.nmod_mat_init(byref(M),m,n,cc.p)
    try:
        assert M.r==m and M.c==n and M.stride==n and M.n==cc.p
        for i,row in enumerate(rows):
            assert i<m
            offset=i*n
            for j,v in row.items():
                assert 0<=j<n and 0<v<cc.p
                M.entries[offset+j]=v
        assert i+1==m
        # LU overwrites the matrix. The zero flag permits arbitrary rank.
        perm=(c_long*m)()
        return flint.nmod_mat_lu(perm,byref(M),0)
    finally:
        flint.nmod_mat_clear(byref(M))

def shifted(row,mult):
    return {(tuple(sorted(e+mult)),j):a for (e,j),a in row.items()}

def span(piv,d,E):
    n,R,rows=cc.arrange(piv,d)
    rr={4:[],6:[]}
    for row in rows:
        w,={len(e) for e,j in row}
        rr[w].append(row)
    assert len(rr[4])==5
    # Omit degree-six rows dependent modulo multiples of degree-four rows.
    # Any retained relations suffice for a proof of full column rank.
    lifted=[shifted(row,t) for row in rr[4] for t in choose(range(n),2)]
    basis=cc.rref(lifted)
    extras=[]
    for row in rr[6]:
        w=dict(row)
        while w:
            k=min(w)
            if k not in basis:
                inv=pow(w[k],-1,cc.p)
                w={z:a*inv%cc.p for z,a in w.items()}
                basis[k]=w
                extras.append(w)
                break
            c=-w[k]
            for z,a in basis[k].items():cc.add(w,z,c*a)
    rr[6]=extras
    cols={(e,j):i*R+j for i,e in enumerate(choose(range(n),E)) for j in range(R)}
    width=len(cols)
    height=sum(len(a)*comb(E-k+n-1,n-1) for k,a in rr.items())
    print('d',d,'degree',E,'matrix',height,'x',width,flush=True)
    assert width=={4:1197,5:5460}[d]
    def products():
        for w,group in rr.items():
            for t in choose(range(n),E-w):
                for row in group:
                    yield {cols[z]:a for z,a in shifted(row,t).items()}
    rank=dimension(products(),height,width)
    print('direct rank',rank,flush=True)
    assert rank==width

if __name__=='__main__':
    assert dimension([{1:1},{1:2},{2:1},{}],4,4)==2
    assert dimension([{0:1},{1:1},{2:1},{2:1}],4,3)==3
    W=cc.ansatz()
    span(W,4,17)
    span(W,5,12)
