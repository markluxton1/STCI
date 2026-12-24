"""One excess point. The inverse chart t=1/z contains the point at t=-r."""
from large import *
from qtmat import mat,m2matrix
import math
def reverse(p,d=0):
    return R.from_dict({(d-k[0],)+k[1:]:q for k,q in p.items()})
def evaljet(p,q,n=3):
    cs=[coeff(p,i) for i in range(1+max([k[0] for k in p] or [0]))]
    def term(co,i):
        if i: return co*q**i
        return co
    return [sum([term(c*math.comb(i,d),i-d) for i,c in enumerate(cs) if i>=d],R.zero) for d in range(n)]
def ideal(eq):
    return 'ideal('+','.join(m2(q) for q in eq if q)+')' if any(eq) else 'ideal(0_R)'
def m2write(name,variables,setup,opencond,groups,data):
    for mod in (False,):
        fn=name+('ff' if mod else '')+'.m2'
        with open(fn,'w') as out:
            out.write('R='+('(ZZ/32003)' if mod else 'QQ')+'['+','.join(map(str,variables))+']\n')
            out.write('\n'.join(setup)+'\n')
            out.write('print "gaps"\n')
            out.write('I=trim I\n')
            for i,L in enumerate('FGHJ'):
                for j,co in enumerate(data[i]):
                    out.write(f'{L}{j}=('+m2(co)+')%I\n')
            out.write('I=I+ideal(F0*H0-G0^2)\n')
            out.write('print "H"\n')
            for j in range(3):
                jets=[]
                for a0 in range(j+1):
                    for b0 in range(j+1-a0):
                        c0=j-a0-b0
                        jets.append(f'F{a0}*F{b0}*J{c0}-3*F{a0}*G{b0}*H{c0}+2*G{a0}*G{b0}*G{c0}')
                out.write('I=I+ideal(('+'+'.join(jets)+')%I)\n')
            out.write('print "J"\n')
            out.write('I=saturate(I,G0)\n')
            out.write('print "saturated G"\n')
            for q in opencond:
                out.write('I=saturate(I,'+q+')\n')
            out.write('print(dim I)\n')
            out.write('if dim I>=0 then scan(minimalPrimes(I),P->(print(dim P,degree P); if degree P<7 then print(P)))\n')
def p1(theta,aa,c=r):
    A,used,res=choices(theta,aa)
    bb=11-2*aa
    P=1+c*z
    V=[w,t,m,n][:bb+1]
    S=bform(V)
    data=graph(theta,A,S*P,R.one,aa,bb+1,0,free={3:[o]})
    name=('m' if theta else 'a')+str(aa)+'-p1'+('' if c==r else '-'+str(c))
    print(name,flush=True)
    gaps=[p for item in data for p in item[2]]
    setup=['I='+ideal(evaljet(reverse(A,aa),-c,2))+'+'+ideal(gaps)]
    jets=[evaljet(reverse(U,aa*(i+1)+(bb+1)*i-7*(i+1)),-c,3) for i,(F,U,missing) in enumerate(data)]
    variables=used+([c] if c==r else [])+V+([o] if aa==4 else [])
    nonzero=['F0']+([m2(res)] if res!=R.one else [])
    m2write(name,variables,setup,nonzero,V,jets)

if __name__=='__main__':
    p1(0,5,R.zero)
    p1(0,5,R.one)
