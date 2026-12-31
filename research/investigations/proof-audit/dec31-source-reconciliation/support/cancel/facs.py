from ff import *
rows=['xxx xxy xxz xxw xyy xzz xzw xww','xxx xxy xxz xxw xyy xzw yyy yzw','xxx xxy xxz xxw xyy xzw yyy zzw','xxx xxy xxz xxw xyy xzw yyy zww','xxx xxy xxz xxw xzz yzw yww zzz','xxx xxy xxz xxw xyy yyy yzw zzw','xxx xxy xxz xxw xyy yyy zzw zww']
for r in rows:
 k=sum(1<<m.D.index(i) for i in r.split())
 p=fterms(k)
 f=s.symbols(' '.join('f'+a for a in A));g=s.symbols(' '.join('g'+a for a in A))
 print(k, s.factor(sum(z*math.prod(f[i] for i in x)*math.prod(g[i] for i in y) for (x,y),z in p.items())))
