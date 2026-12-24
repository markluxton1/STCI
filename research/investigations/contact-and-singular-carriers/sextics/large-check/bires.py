from polyx import *
def integer(q):
    den=math.lcm(*(a.denominator for a in q.values()))
    num=math.gcd(*(int(a*den) for a in q.values()))
    return q*QQ(den,num)
def prepare():
    e=open('rank43clean_12.m2').read().splitlines()[3][8:-1].split(',')
    C=(x+2*y+6)*(x**2-2*x*y+4*y**2-24*y+48)
    with open('bires.dat','w') as out:
        for k in (0,1,2,3,4,5,7,9,12):
            p=parse(e[k])
            q=integer(p.exquo(C))
            out.write(m2(q)+'\n')
def read(name='bires.out',var="y"):
    X=s.Symbol(var)
    return sum(int(n)*X**i for i,n in enumerate(open(name).read().split()[1:]))
if __name__=='__main__':prepare()
