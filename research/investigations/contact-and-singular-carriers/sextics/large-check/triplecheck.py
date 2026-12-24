from triple5 import *
from qt import chart_dims
def check():
    F,G,*ps=[parse(l.strip()) for l in open('triple5.txt')]
    gc=read('triple5.gcd','r')
    print(s.factor(gc))
    with open('triplecheck.m2','w') as out:
        out.write('R=QQ[x,w,t,r]\n')
        out.write('I=ideal('+','.join(m2(q) for q in ps)+')\n')
        out.write('F='+m2(F)+'\nG='+m2(G)+'\n')
        for p,d in s.factor_list(gc)[1]:
            out.write('print "'+m2(p)+'"\n')
            out.write('L=ideal('+m2(p)+')\nJ=L+ideal((gens I)%L)\n')
            out.write('J=saturate(J,(F*G)%L)\nprint(dim J)\n')
            out.write('if dim J>=0 then scan(minimalPrimes(J),P->print(P))\n')
    A=16-4*z-2*z*z
    S=z-2
    data=graph(1,A,S,R.one,5,2,0)
    assert not any(any(j[2]) for j in data)
    print('F,G,H,J', [q[0] for q in data])
    chart_dims(1,A,S,data,5,6,True)
if __name__=='__main__':check()
