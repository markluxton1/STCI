"""The remaining O(-7) direction of a sextic singleton in characteristic zero.
Run python3 -B fixed_direction.py, with assertions enabled. Uses Macaulay2 on PATH
in read-only mode. Pass --emit 4 or --emit 5 to print just the Macaulay2 input.
"""
from collections import defaultdict
from itertools import product, combinations_with_replacement
from math import comb, factorial
import subprocess
import sys

P = 65521
assert all(P % i for i in range(2,257))


def forbidden(rho):
    # Deliberately direct enumeration of the finite union.
    for i in range(36):
        for j in range(36):
            if (i-j-rho) % 4 == 0 and (i+3*j < rho or 3*i+j < 40-rho):
                yield i+3*j, 3*i+j


def echelon(rows):
    """Sparse echelon basis in F_P, with integer or tuple labels."""
    piv = {}
    for row in rows:
        y = {k:v % P for k,v in row.items() if v % P}
        while y:
            j = min(y)
            c = y[j]
            if j not in piv:
                inv = pow(c,-1,P)
                piv[j] = {k:b*inv % P for k,b in y.items()}
                break
            for k,b in piv[j].items():
                a = (y.get(k,0)-c*b) % P
                if a:
                    y[k] = a
                else:
                    y.pop(k,None)
    return piv


def nullspace(rows,n):
    piv = echelon(dict(enumerate(row)) for row in rows)
    for j in range(n):
        if j not in piv:
            v = [0]*n
            v[j] = 1
            for i in sorted(piv,reverse=True):
                v[i] = -sum(x*v[k] for k,x in piv[i].items()) % P
            yield v


def weighted_system():
    """Return the linear forms F_{j,k,s} on the constrained space W."""
    mon = [(i,j) for i in range(9) for j in range(9-i)]
    initial = []
    for rho in range(5,36):
        rows = [[pow(u,i,P)*pow(v,j,P) % P for i,j in mon]
                for u,v in forbidden(rho)]
        for vec in nullspace(rows,len(mon)):
            initial.append((rho,vec))
    assert len(initial)==360
    # U=L-tM, V=M. Before substituting into W, rows of negative k
    # are exactly the monomials of weighted degree greater than eight.
    raw = defaultdict(lambda:[0]*len(initial))
    for col,(rho,vec) in enumerate(initial):
        for (i,j),value in zip(mon,vec):
            if value:
                for a in range(i+1):
                    key = j+a, 8-i-2*j-a, 35-rho-j
                    coeff = value*comb(i,a)*(-1)**a*factorial(i-a)*factorial(j+a)
                    raw[key][col] = (raw[key][col]+coeff) % P
    W = list(nullspace((row for (j,k,s),row in raw.items() if k<0),len(initial)))
    assert len(W)==40
    out = {}
    for (j,k,s),row in raw.items():
        if k not in (0,1):
            continue
        val = [dot(row,v) for v in W]
        if any(val):
            assert 0<=s<=22+j+k
            out[j,k,s] = val
    return out


def dot(v,w):
    return sum(a*b for a,b in zip(v,w)) % P


def top_system(F):
    """Find a left inverse and all compatibility rows for the top matrix."""
    W = [F.get((j,0,s),[0]*40) for j in range(5) for s in range(23+j)]
    assert len(W)==125
    # Row reduce [W | identity] in its first forty columns.
    piv,other = {},[]
    for i,row in enumerate(W):
        v = row+[int(i==j) for j in range(125)]
        for j in range(40):
            if v[j]:
                if j not in piv:
                    inv = pow(v[j],-1,P)
                    piv[j] = [x*inv % P for x in v]
                    break
                v = [(u-v[j]*x) % P for u,x in zip(v,piv[j])]
        else:
            other.append(v[40:])
    assert len(piv)==40 and len(other)==85
    inv = [None]*40
    for i in range(39,-1,-1):
        inv[i] = [(piv[i][40+j]-sum(piv[i][k]*inv[k][j] for k in range(i+1,40))) % P
                  for j in range(125)]
    assert all(dot(a,v)==int(i==j) for i,a in enumerate(inv) for j,v in enumerate(zip(*W)))
    return inv,other


def mul(a,b):
    c = defaultdict(int)
    for i,x in a.items():
        for j,y in b.items():
            c[i+j] += x*y
    return {i:x % P for i,x in c.items() if x % P}


def directions(d):
    """Each pair gives a basis direction (q,p) in increasing affine powers of t."""
    rows = [[int(2<=i+k<=5) for i in range(d+1)] for k in range(1,7-d)]
    basis = []
    for v in nullspace(rows,d+1):
        q = {i:x for i,x in enumerate(v) if x}
        p = defaultdict(int,mul(q,{0:-1,1:-5,2:-6}))
        for i,x in q.items():
            for j in range(2,6):
                if i>=j:
                    p[i-j+4] += 6*x
        p = {i:x % P for i,x in p.items() if x % P}
        assert max(p,default=0)<=d+1
        basis.append((q,p))
    assert len(basis)==2*d-5
    return basis


def top_monomials(d,basis):
    """Columns for q^(4-j) p^j r. Label = (multiset of q-variables, index of r)."""
    out = defaultdict(lambda:defaultdict(int))
    for j in range(5):
        for a in product(range(len(basis)),repeat=4):
            e = tuple(sorted(a))
            f = {0:1}
            for i,k in enumerate(a):
                f = mul(f,basis[k][int(i<j)])
            for k,x in f.items():
                out[e][j,k] = (out[e][j,k]+x) % P
    for e,v in sorted(out.items()):
        for h in range(23-4*d):
            yield (e,h), [v.get((j,k-h),0) for j in range(5) for k in range(23+j)]


def necessary_rows(F,d):
    """Substitute the proposed top, then form the two first-order recurrences."""
    inv,other = top_system(F)
    basis = directions(d)
    labels,top = zip(*top_monomials(d,basis))
    compatibility = [{label:dot(row,col) for label,col in zip(labels,top)}
                     for row in other]
    vals = [[dot(row,col) for row in inv] for col in top]
    rec = defaultdict(lambda:defaultdict(int))
    for (j,k,s),row in F.items():
        if k!=1:
            continue
        v = [dot(row,vec) for vec in vals]
        for a in (0,1):
            num_p = 2+a-j
            if num_p not in (0,1,2):
                continue
            mult = -2 if num_p==1 else 1
            for b in product(range(len(basis)),repeat=2):
                f = mul(basis[b[0]][int(num_p>0)],basis[b[1]][int(num_p>1)])
                for u,c in f.items():
                    r = rec[a,s+u]
                    for (e,h),x in zip(labels,v):
                        r[tuple(sorted(e+b)),h] += mult*c*x
    r4 = echelon(compatibility)
    r6 = echelon(rec.values())
    assert len(r4)==5 and len(r6)=={3:9,4:33,5:38}[d]
    return list(r4.values())+list(r6.values())


def check_three(rows):
    # Only one q-variable. Normalize it to one.
    mat = [[sum(x for (e,h),x in row.items() if h==i) % P for i in range(11)]
           for row in rows]
    v = list(nullspace(mat,11))
    assert len(v)==2
    expected = [[0,0,0,-1,2,0,-2,1,0,0,0],[0,-1,0,0,0,0,0,0,0,1,0]]
    assert all(dot(row,col)==0 for row in mat for col in expected)
    print('d=3, kernel spanned by -t^3+2t^4-2t^6+t^7 and -t+t^9',flush=True)


def m2_input(d,rows):
    """Test the degree-E span of homogeneous vector polynomials over F_P."""
    n = 2*d-5
    R = 23-4*d
    E = {4:17,5:12}[d]
    lines = ['kk=ZZ/'+str(P)+';','S=kk[q_0..q_'+str(n-1)+'];']
    entries = []
    for row in rows:
        v = []
        for j in range(R):
            terms = [str(x)+'*'+'*'.join('q_'+str(i) for i in e)
                     for (e,h),x in row.items() if h==j]
            v.append('+'.join(terms) if terms else '0')
        entries.append('{'+','.join(v)+'}')
    lines.append('M=matrix entries transpose matrix {'+',\n'.join(entries)+'};')
    lines.append('assert isHomogeneous M;')
    lines.append('assert(degrees target M==toList('+str(R)+':{0}));')
    lines.append('assert(degrees source M==join(toList(5:{4}),toList('+str(len(rows)-5)+':{6})));')
    lines.append('N=coker M;')
    lines.append('assert(hilbertFunction('+str(E)+',N)==0);')
    lines.append('print "FULL_SPAN";')
    lines.append('exit 0;')
    return '\n'.join(lines)+'\n'


def check_large(d,rows):
    script = m2_input(d,rows)
    result = subprocess.run(['M2','-q','--silent','--read-only-files','--stop',
                             '--no-prompts','--no-tty','--no-readline'],
                            input=script,text=True,stdout=subprocess.PIPE,check=True)
    assert 'FULL_SPAN' in result.stdout.splitlines()
    E = {4:17,5:12}[d]
    dim = (23-4*d)*comb(E+2*d-6,E)
    print('d=%d, full span in degree %d, dimension %d'%(d,E,dim),flush=True)


if __name__=='__main__':
    F = weighted_system()
    if len(sys.argv)==3 and sys.argv[1]=='--emit':
        d = int(sys.argv[2])
        assert d in (4,5)
        print(m2_input(d,necessary_rows(F,d)),end='')
    else:
        assert len(sys.argv)==1
        print('dim W=40, top rank=40',flush=True)
        check_three(necessary_rows(F,3))
        for d in (4,5):
            check_large(d,necessary_rows(F,d))
