"""Generate all exact nonexcess checks. Input constant_0.txt, constant_1.txt."""
from qtmat import *
import detlarge
def setup(theta,aa,chart=0):
    bb=11-2*aa
    name=prefix(theta,aa,bb,chart=chart)
    initial(theta,aa,bb,chart)
    results(theta,aa,bb,chart)
    first=open(name+'.m2').read().split('print(dim I)')[0]+open(name+'_qm.txt').read()
    path=name+'-rank.m2'
    if aa==4:
        detlarge.calc(theta,aa)
        first+=open(name+'_det.txt').read()
        first+='I=saturate(I+ideal((gens D)%I),ideal(w,t,m,n))\n'
        path=name+'-det.m2'
    first+='scan(minimalPrimes(I),P->(print(dim P, degree P, rank(sub(N,R/P)))))\n'
    with open(path,'w') as out:out.write(first)
if __name__=='__main__':
    setup(0,5)
    setup(1,5)
    setup(1,4)
