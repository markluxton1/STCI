# The fifth graph coefficient in degrees three and four

Assume the fixed quartic in characteristic zero and a proper singleton sextic pair as in [the two-chart calculation](density.md). The conclusions here are provisional. In particular the universal degree-four passage from gluing equations to the finite checks still needs independent review.

The fifth graph coefficient gives an additional gluing condition. It rules out \(\deg A=3,4\) in the \(\ell=7\) row, including repeated roots. The calculations are in [verify_gluing.py](verify_gluing.py), a self-contained script using SymPy and Macaulay2.

Put \(a=\deg A\), \(V=B-A\), \(E=T-2A\), \(R=(V-E)_+\), \(r=\deg R\). Denote by \(\delta\) the binary form defining \(A\), by \(H\) the form defining \(E+R\), and by \(N=\delta\beta\) the quadratic numerator. Use mixed coordinates \(m=w-t^4-(3t/2-1)v\), \(v=y-t^3\) as in [the transition calculation](density.md). In degree three [the earlier quartic test](low.md) gives \(B=A+V,\ E=V,\ E\) disjoint from \(A\), with \(\delta=t(t+2)\) a binary cubic, \(N=3/8\) and \(\deg H=5\). In degree four
\[
 \delta=16+t(t+2)P,\qquad P=t^2+u t+w_0,\qquad N=3P/8,\quad\deg H=3+r.
\]
Here \(w_0\) is a parameter, distinct from the fourth ambient coordinate. The case \((u,w_0)=(2,8)\) was excluded by the cubic and duality calculation in [the transition calculation](density.md).

### A fifth-order regular expression

Write the actual generic graph as \(m=\beta v^2+\gamma v^3+\xi v^4+\chi v^5\bmod v^6\). At a point put \(d=A_p,\ j=V_p,\ e=E_p,\ \rho=R_p\). The divisors \(D_3,D_4,D_5\) have coefficients \(d+j,2d+e,3d+2e-j\). The inequality \(A+2B\le2T\) gives \(2\rho\le d\). From the triple contraction and the local fourth-order calculation in [the transition calculation](density.md), before assuming $V\le E$ in its final estimate, the pole orders satisfy
\[
 \gamma:\ \le 2d+j,\quad
 \xi-\gamma^2/\beta:\ \le 3d+e+j\ (d>0),\qquad
 \xi:\ \le 3d+e+j+\rho.
\]
For \(d=0\), use \(\pi^j(m-\beta v^2-\gamma v^3)\in P_4\). If \(d>0\), the following regular element lies in \(P_5\):
\[
 \pi^{d+j+e}\left(m-\beta v^2-\frac{\gamma}{\beta}mv
       -\frac{\xi-\gamma^2/\beta}{\beta^2}m^2\right).
\]
Its leading coefficient proves that
\(\chi-3\gamma\xi/\beta+2\gamma^3/\beta^2\) has pole at most \(4d+3e\). For \(d=0\) one can use \(\pi^{j+e}(m-\beta v^2-\gamma v^3-\xi v^4)\) directly. Consequently
\[
 X=\delta^2 H\gamma,\qquad
 Y=\delta^3 H^2\xi,\qquad
 Z=\delta^4 H^3\chi
\]
are regular in both charts. At \(R\) the preceding two corrected bounds imply
\[
 NY-X^2=0\bmod R,\qquad
 N^2 Z-3NXY+2X^3=0\bmod R^3.                         \tag{1}
\]
Here \(N\) is a unit at every root of \(R\).

For \(r=0\), there is an additional regular expression. The element
\[
 \pi^{4d+e+j}\big(\gamma m-\beta\gamma v^2-\xi mv+
                        (\beta\xi-\gamma^2)v^3\big)\in P_5
\]
is regular by the same bounds. Its fifth coefficient gives a pole order of at most \(7d+3e\) for \(\gamma\chi-\xi^2\). Thus
\[
 \boxed{\ \delta(XZ-Y^2)/H\ \text{is regular in both charts.}\ }       \tag{2}
\]
In particular this condition works at overlap points of \(A\) and \(E\). Regularity follows from the actual graph. It is unnecessary to assume generic coprimality of the auxiliary divisors.

### Chart rule and the first case \(r=0\)

Let \(J,K,M\) denote the polynomial corrections obtained by multiplying the third, fourth and fifth moving-chart correction terms by \(\delta^2H,\delta^3H^2,\delta^4H^3\), respectively. These formulas are computed from the coordinate substitutions in [the transition calculation](density.md), retaining every derivative, using only earlier coefficients at each step. Set \(d_i=(i-1)a+(i-2)(11-2a+r)\), \(b_i=7(i-1)\). The transition has the form
\[
 X'_i(1/t)=t^{b_i-d_i}X_i+t^{-d_i}J_i,\quad
 (X_3,X_4,X_5)=(X,Y,Z),\quad(J_3,J_4,J_5)=(J,K,M).
\]
All coefficients of \(J_i\) at exponents \(d_i+1,\ldots,b_i-1\) vanish. The coefficients at exponents \(k\ge\max(d_i+1,b_i)\) contribute \(-[t^k]J_i\cdot t^{k-b_i}\) to \(X_i\). The polynomial of degree at most \(d_i-b_i\) remains free when this difference is nonnegative.

For \(r=0\) put
\[
 L=\frac{\delta}{H}
 \big(t^{14}XM+t^{28}ZJ-2t^{21}YK+JM-K^2\big).
\]
The quotient is polynomial identically, checked by exact polynomial division in the indeterminates. Equivalently, reducing modulo \(H\), one has \(J=0,\ K=-t^{18}(1-t/2)\delta H_t X\) and
\(M=t^{22}(1-t/2)^2\delta^2H_t^2 X-2t^{25}(1-t/2)\delta H_t Y\).
Substitution into (2) gives transition multiplier \(t^{9-a}\) and correction \(t^{-33-a}L\). Thus
\[
 [t^k] L=0\quad(34+a\le k\le41).                         \tag{3}
\]
These are homogeneous cubics in \(H\). For \(a=3\) write \(H=a_0+\cdots+a_5t^5\). Two linear equations, one quadric and (3) give an ideal containing \(a_5^4\) by rational reduction. This contradicts disjointness at infinity.

For \(a=4\), take the two linear, two quadratic and six cubic equations on \(H\). Multiply by all monomials in the four coefficients of \(H\) to reach degree three. The resulting matrix has 20 rows indexed by monomials and 34 columns. At an actual projective solution its left kernel contains the nonzero vector of the monomial evaluations. In \(\mathbb Q[u,w_0]\) the eighth power of each computed generator of the intersection of the following ideals annihilates the cokernel. The script checks this by exact module reduction.
\[
\begin{gathered}
 (u-2,w_0-8),\ (u+6,w_0-8),\ (u-10,w_0-24),\
 (u-2,w_0+8),\\
 (2u+5,w_0+1),\quad(2u+w_0+6,w_0^2+2w_0+28).
\end{gathered}
\]
The first ideal is the exceptional cubic. At the others the two linear equations have rank two. On their binary kernel take the gcd of the remaining homogeneous forms. It is a power of one linear form in the following listed cases and one in the omitted case \((-5/2,-1)\). With \(\epsilon^2=-3\) the only possibilities are

| \(u\) | \(w_0\) | \(H\) up to scalar |
| --- | --- | --- |
| \(-6\) | \(8\) | \(t^3\) |
| \(10\) | \(24\) | \((t+2)^3\) |
| \(2\) | \(-8\) | \(1\) as a binary cubic |
| \((-5-3\epsilon)/2\) | \(-1+3\epsilon\) | \((t-2)(t^2+(2+2\epsilon)t-2+2\epsilon)\) |

For each candidate the 35 homogeneous quartics map to the generic graph modulo \(v^4\) with exact rank 34. The script clears denominators by setting \(v=\delta H l\), uses all monomials, and verifies a nonzero nullspace. The same holds in the repeated case below. The nonzero quartic gives a section of \(P_4(4)\), impossible since all layers \(E_i(4)\), \(i\ge4\), have negative degrees (\(\deg B\ge4\)). The restriction to the entire CI is injective.

### Excess poles in degree four

Since \(2R\le A\), only \(r=1,2\) remain. Every excess pole \(p\) is finite with \(p\ne0,-2\). In degree four all four roots cannot coincide, since \(p^4=(p+2)^4=16\) has no solution.

For \(r=1\), write \(R=[p]\). Solving \(\delta(p)=\delta'(p)=0\) gives
\[
 k=p^2(p+2)^2,\qquad u=-2p+32(p+1)/k,\qquad
 w_0=p^2-16p(3p+4)/k.
\]
Scale both \(\delta,N\) by \(k\). If \(p\) is a double root, \(E_p\ge1\) by the local \(3V_p\le A_p\) lemma off \(E\). Hence \(H=(t-p)^2(a+b(t-p)+c(t-p)^2)\), allowing all degree losses at infinity. At a triple root use \(H=(t-p)(a+b(t-p)+c(t-p)^2+d_0(t-p)^3)\) and
\[
 p^6+6p^5+12p^4+8p^3+48p^2+96p+64=0,
\]
which is exactly the scaled second-derivative test divided by two.

The three gluing exponents are \(2,1,0\). There is one linear equation from \(J\), and \(Z=Z_0+\mathrm{constant}\). The first congruence in (1) gives a quadratic equation. To impose the second, put
\[
 U=N^2 Z_0-3NXY+2X^3,\qquad W=N U_t-2N_t U.
\]
Since \(N(p)\ne0\), a choice of the constant achieves the second congruence precisely when \(W(p)=W_t(p)=0\), giving two cubics. These follow by differentiating \(U/N^2\). Using the free constant before computing the derivative of \(Z\) is immaterial.

For a double root use all degree-four multiples of these equations in \(a,b,c\). In the \(15\times22\) matrix over \(\mathbb Q[p]\), multiplication by
\([p(p-2)(p+2)(p^2+2p+4)]^6\) kills the cokernel by exact reduction. The last quadratic gives precisely \((u,w_0)=(2,8)\), already excluded. Thus \(p=2\). The linear equation eliminates \(a\) and the residual binary gcd gives \(a:b:c=6:3:1\), so \((u,w_0)=(-5/2,-1)\) and \(H=(t-2)^2(t^2-t+4)\). Again the quartic rank is 34.

For a triple root use degree-six multiples in all four variables, adding the monic sextic in \(p\) times every monomial. The \(84\times215\) matrix has zero cokernel over \(\mathbb F_{101}[p]\). The same holds over \(\mathbb Q[p]\). Indeed after quotienting by the monic sextic the target has a free integral form of rank \(84\cdot6\), and all source columns together with their first five multiples by \(p\) give a finite integer matrix after clearing scalar denominators. Full row rank after reduction forces full rational rank. The script implements this short test. I also separately obtained zero cokernel by direct rational module reduction.

For \(r=2\) we must have \(\delta=P_0^2\) with \(P_0=t^2+bt+c\) and two distinct roots. At both roots \(E_p\ge1\), so \(H=\delta L\) with \(L\) a binary linear form. The equations \(c^2=(4-2b+c)^2=16\) leave only \((b,c)=(6,4),(-2,-4),(2,-4)\) beyond the exceptional cubic. The exponents are \(1,-1,-3\), giving \(X\) uniquely, \(Y\) up to a linear polynomial, \(Z\) up to a cubic. The first congruence in (1) uniquely fixes the free part of \(Y\) modulo \(P_0\). Compute \(Z_0\) using this \(Y\). Modulo \(P_0^3\), the terms in degrees four and five of
\[
 Z_0-3XY/N+2X^3/N^2
\]
must vanish. They are coprime polynomials for \(L=t+h\) in all three cases. At \(L=1\) their values are not both zero. This proves the degree-four exclusion contingent on fresh verification of these new deductions.

### Reproduction and limits

Use the constant group of [the replay](../README.md).

The single script derives the rational transition, clears all denominators, generates the module calculations in disposable local directories, tests the surviving binary kernels and verifies the nonzero quartic kernels over \(\mathbb Q(\sqrt{-3})\). The source axis and density tests were also replayed separately. These are conditional constraints on actual singleton CIs with \(\ell=7\). Higher-order graph congruences are necessary conditions. The contradiction at the surviving points uses the **actual** space of homogeneous quartics. The mixed degree-five family is separate, as is the remaining \(\ell=6\) question.
