# Excluding a smooth integral exceptional cut for any smaller multiplier

The equal-degree case is covered by [the strict rank argument](strict_rank.md). In the argument with a positive degree difference below use [the signature comparison](collar-signature.md) under the full scheme hypothesis. See the [review](../review/meromorphic/verification.md).

Provisional deduction subject to the [rank comparison](meromorphic-splitting.md),
[signature refinement](collar-signature.md) and
[strict polar argument](strict_polars.md).
We use their hypotheses and notation. In this note \(D\) is smooth
and integral of type \((d,e)\), \(e\ge2\). The smaller multiplier \(P\)
can have any root multiplicities. Put \(k=b-a>0,\ K=K(a,e)\),
\(J=aK-ec-R(a,e)\), and
\[
 A=(a-1)(a-2)-4e(e-1)-2g,\qquad
 \rho=\sum_Z\beta_Z\deg Z.
\]
Here the transverse coefficient \(\beta_Z\) is multiplicity minus
number of branches. The strict polar bound (2) for smooth \(D\) gives
\(2g\ge A_0+\rho-2ec/b\), where
\(A_0=2-4e+a/2+ad/2-ad/(2e)\). Thus
\[
 \begin{split}
 A+\rho&\le K+2e^2 c/b=K(1+2e/n),\\
 kK+J&\le\min\{kM,(5k/6+1)A\},\qquad M\le A.               \tag{1}
 \end{split}
\]
The first identity uses \(enc=bK\) and \(d=7e-16e^2/a-4e^2 c/(ab)\).
We will show the two lines are inconsistent, including the small cases.

## A continuous inequality

Let
\[
 x=a/e,\quad y=b/e,\quad h=x^2/4-1,\quad t=xy/4-1=n/e>h,\quad
 D_0=x^2-7x/2+4.
\]
Set
\[
 j=(x^3/3-7x^2/2+12x-28/3)/D_0,\quad
 q=(2x^2-4x-1)/D_0,\quad w=(19x-31)/(3D_0).
\]
Direct substitution gives
\[
 J/K=e j+q-y/t-w/e+2/(e^2D_0).
\]
Combining (1), a necessary inequality is
\[
 e j+q-1-w/e+2/(e^2D_0)
 \le \frac{2e}{3x}\left(10+h-t-\frac{T}{t}\right)+4/x,\qquad
 T=10h-\frac{3(x+2)}e.                                      \tag{2}
\]
Indeed \(k=4e(t-h)/x\) and \(y=4(t+1)/x\).

When \(x\ge7\), the expression \(10+h-t-10h/t=(t-h)(10/t-1)\)
is nonpositive and \(h\ge45/4\). In the original comparison
\(J/K\le k(-1/6+5/(3t))+1+2/t\), the right side is then at most
\(1+8/45\). On the other hand \(j\ge1/2,\ q\ge2,\ w\le6/5\)
for \(x\ge7\). These follow by expanding the cleared inequalities
in \(x-7\), with nonnegative coefficients. Also \(y/t\le x/h\le28/45\).
Consequently \(J/K\ge1+2-28/45-3/5>1+8/45\), a contradiction.

For \(3\le x\le7\) and \(e\ge4\),
\[
 \sqrt{T}\ge 9x/5-5/2.
\]
Indeed \(10h-3(x+2)/4-(9x/5-5/2)^2\) is concave and positive
at 3 and 7. Let
\[
 m=\frac23\left(h+10-2(9x/5-5/2)\right),\quad
 P_0=xD_0 j-D_0m,\quad
 Q_0=4P_0+xD_0(q-1-w/4)-4D_0.
\]
Since \(t+T/t\ge2\sqrt T\), the right side of (2) is at most
\(em/x+4/x\). The left side minus this upper bound, multiplied
by \(xD_0\), is at least \((e-4)P_0+Q_0\). With \(u=x-4\ge-1\)
one obtains
\[
 \begin{aligned}
 P_0&=8/5-2u/5+17u^2/5+43u^3/20+u^4/6,\\
 Q_0&=17/5+559u/60+1171u^2/60+48u^3/5+2u^4/3 .
 \end{aligned}
\]
Replacing \(u^3\) by \(-u^2\) and omitting the quartic terms gives
positive quadratics in both cases, by negative discriminant.
This contradicts (2).

## The residual integers

For \(e=2,3,\ 3e\le a<7e\), use
\[
 1\le d<7e-16e^2/a,\qquad
 b=\frac{4e^2(4a-7e-d)}{a(7e-d)-16e^2}.
\]
The lower bound on \(d\) follows from integrality and \(e\ge2\).
Retain the integers \(b>a\) for which \(n\) is integral.
There are 24 rows. In (1) bound \(A\) by the largest even integer
at most both \(K(1+2e/n)\) and \((a-1)(a-2)-4e(e-1)\).
The [exact arithmetic script](smooth-cut-check.py), using only integer
and rational operations, leaves the single row
\[
             (e,a,b,d,c,n)=(2,8,14,4,14,12).
\]

Here \(K=24,\ J=36,\ k=6\), so \(M\ge30\) and \(A+\rho\le32\)
with \(A=34-2g\) even. First suppose \(A=32\), hence \(2g=2\).
In strict polars (2) the correction from the fibers must attain its
maximum of 4, since \(A_0=6,\ a/(4e)=1\). Thus at every root of \(P\)
of order \(h_x\) the ramification \(R_x\) of the smooth degree-two
cover is at least \(2h_x/7\). Since \(R_x\le1\), all \(h_x\le3\).
At least five distinct roots are required. But
[strict adjunction (13)](strict_adjunction.md)
then gives \(2g\ge2+2(5-5)+4-2=4\), impossible.

This leaves \(A=M=30\), with \(\rho\le2\). Every off-\(C\)
transverse singularity is unibranch by equality of its Milnor number
with \(2\delta\). There can be no positive index at any plane
intersection in the annular comparison (3) of the signature note,
since \(kM=kK+J\). For \(k=6\), (6) of that note implies that all
nontrivial plane monodromy eigenvalues have distance at most \(1/6\)
from an integral angle. By the orbit average bound, equality holds
for every one, so each is a primitive sixth root. There is no
1-eigenvalue in the unibranch case. The Lefschetz number of plane
monodromy is zero by A'Campo's theorem, hence its trace on \(H_1\)
is 1. For the theorem see
[Thom condition and monodromy, introduction](https://link.springer.com/article/10.1007/s13398-022-01353-y).
Each pair of primitive sixth roots has sum 1. Thus the Milnor number
is exactly 2 at each plane intersection. Since \(M=30\), there are
15 such intersections, and a singular unibranch plane curve has
\(\beta_Z\ge1\). This forces \(\rho\ge15\), a contradiction.

This argument allows repeated multiplier roots even when the entire
strict fiber is singular. It uses smoothness of the full \(D\) in
the first inequality of (1). The singular-branch terms in the
strict polar formula must be retained for a singular \(D\).
