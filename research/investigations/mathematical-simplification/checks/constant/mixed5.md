# The mixed constant direction with five second-order defects

**Provisional computer-assisted proof, for independent review.** Assume a proper \((6,6)\) complete intersection \(Z\) with sole reduced support \(C=[s^4:s^3t:st^3:t^4]\) over an algebraically closed field of characteristic zero. In the notation of [the transition calculation](density.md) and [the axis calculation](axis.md) we exclude the case \(E_1=\mathcal O(-7)\), mixed constant first direction and \(\deg A=5\). We assume no singularity type and no member of order two.

The proof goes only as far as the coefficient of order five on the generic curvilinear graph. Global compatibility makes these coefficients so special that a nonzero quartic or quintic vanishes to impossibly high generic order. We use the [low-degree section test](low.md). In this row \(E_i(4)\) has negative degree for \(i\ge4\), and \(E_i(5)\) for \(i\ge6\), by the [paired layers](../../../../arguments/carriers/sextic_pair_reduction.md#the-complete-necessary-divisor-profile). Thus a quartic of generic order at least four or a quintic of generic order at least six on \(Z\) suffices for a contradiction.

## Rational coefficients and the only extra congruences needed

Use \(A=D_2,B=D_3,T=D_4,V=B-A,E=T-2A,R=(V-E)_+\), and \(r=\deg R\). Then \(\deg T=11,\ \deg E=1,\ 2R\le A\), so \(0\le r\le2\). In addition \(3R\le A\) off \(E\), by the pointwise lemma in [the axis calculation](axis.md).

Take the mixed chart of [the transition calculation](density.md) with \(\theta=1\), on \(z=1\). Thus \(x=t,\ y=t^3+v,\ w=t^4+(3t/2-1)v+m\). Write
\[
 m=\beta v^2+\gamma v^3+\xi v^4+\chi v^5\pmod{v^6}.
\]
The actual pole divisor of \(\beta\) is \(A\). By swapping the two endpoints with \([z:x:y:w]\mapsto[w:4y:64x:256z]\) if needed, assume \(A\) does not contain infinity. Indeed the quadratic gluing rule below gives \(\delta=t(t+2)G+16(kt+d),\ \deg G\le3,\ [t^3]G=k\) and \(\delta\beta=3G/8\), before normalization. If both endpoints occurred we would have \(k=d=0\) and pole degree only three. To check the formulas, the chart rule gives
\[
 \beta'(1/t)=t^7\beta +(-3t^5+6t^4-12t^3+24t^2)/8 .
\]
For the binary quintic \(\delta\) of \(A\), the coefficient of \(t\) in \(t^{-5}\delta(\beta'(1/t)-t^7\beta)\) must vanish, which is precisely the divisibility of \(\delta-16(kt+d)\) by \(t(t+2)\) when \(k=[t^5]\delta,\ d=\delta(0)/16\). The higher positive powers fix \(G\). Hence we use
\[
 \delta=t(t+2)G+16(t+d),\quad G=t^3+a t^2+b t+c,\qquad
 f=\delta\beta=3G/8,\quad G(-d)\ne0.
\]
The last condition is the absence of cancellation. Conversely \(\delta(0)-\delta(-2)=32\) characterizes these monic quintics before imposing noncancellation.

Let \(H\) be the polynomial for \(E+R\), with homogeneous degree \(1+r\). Define
\[
 X=\delta^2H\gamma,\qquad Y=\delta^3H^2\xi,\qquad Z_5=\delta^4H^3\chi .
\]
All three are regular polynomials on the finite chart, and the same is true on the opposite chart. Moreover at every root of \(R\),
\[
 X\ne0,\qquad fY\equiv X^2\pmod R,\qquad
 f^2 Z_5\equiv 3fXY-2X^3\pmod {R^3}.
 \tag{1}
\]
Here and below the letters for binary divisors also denote their affine polynomials. For the proof write \(u=A_p,\ j=V_p,\ e_0=E_p\). The first pole and correction estimates in [the transition calculation](density.md) give
\[
 \operatorname{ord}\gamma\ge-2u-j,\qquad
 \operatorname{ord}(\xi-\gamma^2/\beta)\ge-3u-j-e_0\quad(u>0).
\]
When \(j>0\) the cubic bound is exact by the generators of the triple in [the axis calculation](axis.md). Next, for \(u>0\), the regular element
\[
 \pi^{u+j+e_0}\left(m-\beta v^2-\frac{\gamma}{\beta}mv
 -\frac{\xi-\gamma^2/\beta}{\beta^2}m^2\right)
\]
belongs to the saturated fifth ideal. As \(D_{5,p}=3u+2e_0-j\), it gives
\[
 \operatorname{ord}\left(\chi-3\gamma\xi/\beta+2\gamma^3/\beta^2\right)\ge-4u-3e_0 .
\]
For \(u=0\) use \(\operatorname{ord}\xi\ge-j-e_0\) and multiply \(m-\beta v^2-\gamma v^3-\xi v^4\) by \(\pi^{j+e_0}\) to give \(\operatorname{ord}\chi\ge-3e_0\). The claims follow since \(j\le e_0+R_p\), with equality whenever \(R_p>0\).

## Reproducible computation of the equations

The rule below specifies all inputs from scratch. It can be replayed by five/chart.py and five/core.py. Primes indicate chart changes. Use
\[
 T_0=y/w,\qquad v'=2/w+T_0^4-3T_0t/w,\qquad m'=(t/w-T_0^3)/2+v'.
\]
For \(i=2,3,4,5\) in order, with \(b_i=(\beta,\gamma,\xi,\chi)_i\) indexed starting at two, compute
\[
 b_i'(1/t)=t^{7i}[v^i]\left(m'-\sum_{j=2}^{i-1} b'_j(T_0)(v')^j\right)
           =t^{7(i-1)}b_i(t)+P_i(t).
\]
This is coefficient comparison, keeping the moving argument \(T_0\) in the lower terms. Put
\[
 L_i=\delta^{i-1}H^{i-2},\quad n_i=5(i-1)+(1+r)(i-2),\quad
 s_i=7(i-1)-n_i=i-(i-2)r,\qquad J_i=t^{-n_i}L_i P_i
\]
for \(i=3,4,5\). The numerators \(N_i=L_i b_i\) are \(X,Y,Z_5\). The overlap is \(N_i'(1/t)=t^{s_i} N_i(t)+J_i\). In particular \(J_i\) is Laurent, as can be checked during the calculation by counting denominator factors in every term. Impose
\[
 [t^j]J_i=0\quad(1\le j<s_i),\qquad
 N_i=-\sum_{j\ge\max(1,s_i)}[t^j]J_i\,t^{j-s_i}+\text{a polynomial of degree at most }-s_i .
 \tag{2}
\]
For negative degree the final polynomial is zero. Formula (2) fixes all coefficients for \(r=0,1\); for \(r=2\) the freedoms are a constant in \(Y\) and an affine term in \(Z_5\). Only necessary equations are used.

## No excess, \(r=0\)

Here \(H\) is linear and (2) gives nine polynomials. The following five parameterizations cover their solutions. The table lists in each row the parameters determined by those left free.

| \(H\) | Relations |
|---|---|
| \(t\) | \(d=0,\ c=a^2/2+2a-6,\ b=c/2+8\) |
| \(1+et\) | \(a=-2,\ b=4,\ c=-8,\ d=0\) |
| \(1-t/2\) | \(a=c/4-d+2,\ b=c/2-2d+8\) |
| \(1+t/2\) | \(a=c/4,\ b=c^2/64+8,\ d=2\) |
| \(1+et\) | \(d=-(u+6)(u+12)/(3(u-12)),\ c=u-4d,\ e=(u-12)/(4(u+6)),\ a=(c+5d-10)/4,\ b=-c-7d/2-1\) |

Here is an arithmetic certificate of coverage, replayed over \(\mathbb Q\) by five/zero.py. Adjoin \(hG(-d)-1\) to the nine equations and call the ideal \(I\). For \(H=t\) the ideal equals \((d,2b-c-16,ch-1,a^2+4a-2c-12)\). For \(H=1+et,\ e=\pm1/2\), products of the second row's linear equations with the appropriate third or fourth row equations have squares in the specialized ideal. Write \(Q=4e^2-1,\ U=12de+c+4d+12\). The remaining checks are
\[
 Q^3d^2U^2\in I,\qquad (Qd)^3J\subset I+(U)
\]
where
\[
 J=(2b+2c+7d+2,\ 4a-c-5d+10,\ U,\ 12ce-7c-28d+72e-12,\ c^2+11cd+28d^2+18c+36d+72).
\]
If \(Qd\ne0\) the last row follows with \(u=c+4d\); the conic and \(U=0\) exclude \(u=12,-6\). Finally for \(d=0,\ Q\ne0\), adjoin \(gQ-1\). The ideal contains
\[
 4b+c-576h-80,\quad 8a+5c+1152h+200,\quad ch-1,\quad
 ce+8e+96h+12,\quad (c+8)(c+12)^2 .
\]
These give the second row or the last one with \(u=-12\).

In every row the actual quartics through the generic quadruple form a nonzero vector space. The calculation takes all 35 homogeneous quartic monomials, imposes vanishing of the constant and pure linear \(v\) term on the finite chart, and retains the eight-dimensional kernel. Write the remaining terms of weights two and three as \(\lambda m+\mu v^2+\eta mv+\tau v^3\), where \(m\) has weight two. Impose the polynomial identities
\[
 \delta\mu+f\lambda=0,\qquad
 X\lambda+\delta H f\eta+\delta^2 H\tau=0 .
\]
In each table row the coefficient matrix has rank seven over the rational function field of the free parameters, by the same exact script. All eight-column minors therefore vanish identically, including upon specialization wherever the parameterization is defined. Hence a nonzero quartic has order at least four on \(Z\), a contradiction.

## One excess root, \(r=1\)

Let \(R=[p]\), now necessarily finite. Either \(E=[p]\) and \(\delta=(t-p)^2(t^3+kt^2+lt+n)\), or \(3[p]\le A\) and \(\delta=(t-p)^3(t^2+kt+l)\). Use respectively \(H=(t-p)^2\) or \(H=(t-p)(1+et)\), with the extra chart \(H=t(t-p)\) in the second case. In either description take \(G\) to be the polynomial quotient of \(\delta\) by \(t(t+2)\). Impose the relation \(\delta(0)-\delta(-2)=32\). The other seven equations, in order, are
\[
 [t]J_3,\ [t]J_4,\ [t]J_5,\quad (fY-X^2)(p),\quad
 \left.\frac{d^i}{dt^i}(f^2 Z_5-3fXY+2X^3)\right|_{p},\quad i=0,1,2 .
\]

The direct rational ideal with \(hX(p)-1\) can be computed. Here is a separate determinant certificate using only arithmetic in one variable before small terminal ideal calculations. The exact replay is five/one.py and five/det.c. In the chart \(H=t(t-p)\) the ideal is the unit ideal. In the first two charts, set aside \(p=-2\), and solve the relation on \(\delta\) for \(l\) in the first case and \(k\) in the second, clearing denominators in each equation. Form the coefficient matrices of all monomial multiples of the seven equations fitting the following limits.

| Case | Remaining variables | Limit | Matrix | Degrees of two selected maximal minors | Their gcd, up to scalar |
|---|---|---|---|---|---|
| \(H=(t-p)^2\) | \(k,n\) | total degree six | \(40\times28\) | \(343,387\) | \(p^{25}(p-2)^{16}(p^2+2p+4)^{26}(p+2)^{108}\) |
| \(H=(t-p)(1+et)\) | \(l,e\) | bidegree \((6,3)\) | \(35\times28\) | \(415,491\) | \(p^{55}(p+1)^3(p+4)^3(p-2)^{11}(p^2+2p+4)^{22}(p+2)^{121}\) |

The two explicit row lists for each matrix are in determinants() of one.py. Evaluation at a solution annihilates every row by a nonzero vector of monomials, since the constant monomial is included. Thus only \(p=0,-1,-2,-4,2\) and \(p^2+2p+4=0\) require testing. In each case impose that additional equation before elimination, along with \(hX(p)-1\). All resulting ideals are the unit ideal except the second case at \(p=0\), where the ideal equals
\[
 (6h-1,p,l+2,k+1,2e+1).
\]
This gives \(\delta=t^3(t-2)(t+1)\), \(G=t^3-3t^2+4t-8\), \(H=t(1-t/2)\). Substitute the coefficients from (2) into the following affine quintic:
\[
\begin{aligned}
 &w^4(x+4)+w^3(8x^2-10xy+16x-16y-16)\\
 &\quad+w^2(16x^3-40x^2y+25xy^2+16xy-y^3+4y^2-16y)\\
 &\quad+w(-12xy^3+6y^4+24y^3)-9y^5 .
\end{aligned}
\]
The coefficients of \(1,v,\ldots,v^5\) vanish. This last substitution is replayed by five/quintic.py, clearing denominators by \(v=\delta H j\) at the generic point. Its degree-five homogenization contradicts the section test.

## Two excess units, \(r=2\)

By the pointwise inequality and \(\deg A=5\), either \(R=2[p],\ E=[p],\ \delta=(t-p)^4(t-q)\) or \(R=[p]+[q],\ E=[q],\ \delta=(t-p)^3(t-q)^2\). Thus respectively \(H=(t-p)^3,(t-p)(t-q)^2\). Use (2) with both free polynomials initially zero, denoting the resulting numerators by \(X,Y_0,Z_0\). Set
\[
 F=f(p),\quad U=X(p)^2-FY_0(p),\qquad
 D_1=f(FY_0+U)-FX^2,\qquad
 D_2=3fX(FY_0+U)-2FX^3-F f^2Z_0 .
\]
Since \(F\ne0\), the first congruence of (1) fixes \(Y=Y_0+U/F\), so \(D_1'(p)=0\) in the double case or \(D_1(q)=0\) in the split case, where here derivatives are in \(t\). The second congruence makes \(D_2/f^2\) equal to an affine polynomial modulo \((t-p)^3\). Its second derivative at \(p\) must vanish.

Call these two conditions \(C_1,C_2\), clearing the denominator \(F^4\) from the second derivative. Put \(C=\delta(0)-\delta(-2)-32\). The two resultants \(\operatorname{Res}_q(C,C_i)\) have degrees \(33,58\) with monic gcd \(p^7\) in the double case, and degrees \(60,96\) with monic gcd \(p^7(p^2+2p+4)^5\) in the split case. For \(p=0\) the equations force \(q=0\); in the other remaining possibility they force \(q=-p-2\). In all cases \(X(p)=0\), contradicting (1). The exact bivariate computation is five/two.py.

## Reproduction and scope

From the five directory, run zero.py, one.py, two.py and quintic.py under Python with SymPy and with Macaulay2 available as M2. Before one.py compile det.c against FLINT and GMP. The checked commands used the project's Python, \(-B\), and the local Homebrew include and library paths. The scripts build only local scratch files. They recompute the chart transitions; no external command supplies conjectural equations. The rank and ideal checks use rational arithmetic. The univariate determinant gcds use integer polynomial arithmetic. All script outputs are specialization or membership checks, never an inference from random samples. This is an exclusion of one entire first-direction and defect family. It does not exclude the other values of the first line or settle unrestricted STCI.
