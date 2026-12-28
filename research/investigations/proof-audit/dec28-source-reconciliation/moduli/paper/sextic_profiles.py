"""Numerical upper bounds from pages 18–22 of STCI-moduli.pdf.

These use the project inputs [P6–P9] cited there. A numerical row need not
come from an actual divisor profile, embedded curve or complete intersection.
Only Python's standard library is required.
"""
from collections import Counter

def profiles():
    for l in (5,6,7):
        t = 4*l-17
        for a in range(t//2+1):
            if l == 7 and a <= 2:  # P6 and the osculating cubic on p. 19
                continue
            for b in range(a, t-(a+1)//2+1):
                if l==6 and not a and b<5:  # p. 20
                    continue
                assert 0 <= a <= b <= t and 2*a<=t and a+2*b<=2*t
                ds = [0,0,a,b,t,2*t-b,2*t-a,2*t,2*t]
                es = [d-l*i for i,d in enumerate(ds)]
                fixed, moving, counts, bounds = [], [], [], []
                for j in range(2,7):
                    torsion = sum(ds[i]-max(ds[p]+ds[i-p] for p in range(1,i))
                                  for i in range(2,j))
                    bound = min(torsion,10+l)
                    assert 0<=bound<=ds[j-1]
                    bounds.append(bound)
                    fixed.append(max(0,15-l+es[j]+bound))
                    moving.append(max(0,15-(j+1)*l+2*ds[j]))
                    counts.append(25+es[j])
                direction = 1 if l==6 and not a else 15-2*l
                if l<7:
                    assert moving[2]==0 and sum(fixed[3:])==0
                    total=direction+sum(moving[:3])+sum(fixed[3:])
                else:
                    assert sum(fixed[1:4])==0 and fixed[4]<=1
                    total=direction+moving[0]+(t-2*a)+sum(fixed[1:])
                assert total<=7
                assert counts == [25-2*l+a,25-3*l+b,8,3*l-9-b,2*l-9-a]
                assert sum(counts)==40 and min(counts)>=0 and max(counts)<=16
                yield (l,a,b,direction,*bounds,*fixed,*moving,*counts,total)

if __name__=='__main__':
    rows=list(profiles())
    print("Numerical rows only. No existence assertion.")
    for l,howmany in sorted(Counter(row[0] for row in rows).items()):
        sub=[row for row in rows if row[0]==l]
        print(f"l={l}: {howmany} rows, upper bound {max(row[-1] for row in sub)}, "
              f"samples {sorted(set(sum(row[-6:-1]) for row in sub))}")
    print("Total rows:",len(rows))
    print('l alpha beta dir b2 b3 b4 b5 b6 fix2 fix3 fix4 fix5 fix6 move2 move3 move4 move5 move6 N2 N3 N4 N5 N6 upper')
    for row in rows:
        print(*row)
