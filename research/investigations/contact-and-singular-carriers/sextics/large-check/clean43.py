from large import *
import itertools
def minor(M):
    n=len(M)
    if n==1:return M[0][0]
    out=R.zero
    for i,c in enumerate(M[0]):
        if c: out+=(-1)**i*c*minor([r[:i]+r[i+1:] for r in M[1:]])
    return out
def subst(p,spec):
    gens=R.gens
    out=R.zero
    for powers,co in p.items():
        v=R.one*co
        for a,b in zip(powers,gens):
            if a: v*=spec.get(b,b)**a
        out+=v
    return out
def main(choices0):
    A=choices(1,4)[0]
    variables=[w,t,m,n]
    B=bform(variables)
    info=graph(1,A,B,R.one,4,3,0)
    M=[[q.diff(var) for var in variables] for q in info[1][2]]
    for i,j in choices0:
        print('pivot',i,j,flush=True)
        det=M[0][i]*M[1][j]-M[1][i]*M[0][j]
        k0=[k for k in range(4) if k not in (i,j)]
        lhs=[sum(M[a][k]*b for k,b in zip(k0,[w,t])) for a in range(2)]
        spec={variables[k]:b*det for k,b in zip(k0,[w,t])}
        spec[variables[i]]=M[0][j]*lhs[1]-M[1][j]*lhs[0]
        spec[variables[j]]=M[1][i]*lhs[0]-M[0][i]*lhs[1]
        assert not any(subst(q,spec) for q in info[1][2])
        quadr=[subst(q,spec) for q in info[2][2]]
        cub=[subst(q,spec) for q in info[3][2]]
        rows=[q*v for q in quadr for v in (w,t)]+cub
        def cubic(q):
            out=[R.zero]*4
            for powers,co in q.items():
                wc=powers[6]
                tc=powers[7]
                assert wc+tc==3
                out[tc]+=co*x**powers[2]*y**powers[3]
            return out
        coeffs=[cubic(q) for q in rows]
        clean=[]
        for idx in itertools.combinations(range(len(coeffs)),4):
            val=minor([coeffs[k] for k in idx])
            count=0
            while val:
                q,rem=val.div(det)
                if rem: break
                val=q
                count+=1
            print(idx,count,len(val),max([sum(k) for k in val] or [0]),flush=True)
            clean.append(val)
        with open('rank43clean_%d%d.m2' %(i,j),'w') as out:
            out.write('R=QQ[x,y]\n')
            out.write('d='+m2(det)+'\n')
            out.write('M=matrix{'+','.join('{'+','.join(m2(b) for b in a)+'}' for a in coeffs)+'}\n')
            out.write('I=ideal('+','.join(m2(q) for q in clean)+')\nI=saturate(I,d)\nprint(dim I)\nprint(trim I)\n')
if __name__=='__main__':
    main([(1,2)])
