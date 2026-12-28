from bires import *
def make():
    xx=s.Symbol("y")
    c0,c1=[s.sympify(open('curve%d.txt'%j).read()) for j in (0,1)]
    terms=s.factor_list(c0*c1*read())[1]
    lines=open('m43.m2').read().splitlines()[:4]
    lines+=['E='+open('rank43clean_12.m2').read().splitlines()[3][2:]]
    lines+=[open('m43_det.txt').read().strip(), open('m43_qm.txt').read().strip()]
    for q,e in terms:
        lines+=['print "'+m2(q)+'"','K=ideal('+m2(q)+')','L=K+ideal((gens E)%K)','print(dim L)',
                'J=L+ideal((gens I3)%L)+ideal((gens I4)%L)+ideal((gens I5)%L)+ideal((gens D)%L)',
                'J=saturate(J,ideal(w,t,m,n))','print(dim J)',
                'if dim J>=0 then scan(minimalPrimes(J),P->(print(dim P, degree P, rank(sub(N,R/P)))))']
    with open('fit43.m2','w') as out:out.write('\n'.join(lines)+'\n')
if __name__=='__main__':make()
