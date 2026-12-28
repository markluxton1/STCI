# Conductors of the two endpoint blowups

**December 22, 2026 · Rational quartic STCI**

The marked degree filtration on the exceptional fiber determines the reduction number of the original maximal ideal. This identifies the proposed bound with Ooishi’s theorem. In rank six the proposed exceptional fiber is impossible. The two ends interact through a single restriction map in each degree, which has two independent compatibility conditions on cubics in the quartic–quintic example.

## 1. Scope and prior work

Use the [paired projection at commit 0026455](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/endpoint_projection_product_recovery.md). Write \(X\) for the recovered pure curve, supported on translated quartics with total multiplicity \(m\), and \(\nu:P\to X\) for its paired modification. At each endpoint, using the appropriate local coordinates,
\[
 R=k[[r]],\qquad A=R[rY,rW]\subset B=R[Y,W]\subset A[1/r].
\]
Both rings are free of rank \(m\) over \(R\), with common residue field \(k\). Let \(M=(r,rY,rW)\), \(\delta=\ell(B/A)\), and \(\mathfrak c=A:B\). All lengths here are over \(R\), equivalently dimensions over \(k\).

The [repository’s tropical modification, (8)–(9)](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/tropical_thickenings_and_endpoint_duality.md#actual-endpoint-lattices-and-the-full-conductor-boundary) already proves the lattice duality used below. Its upstairs ring adjoins the full transverse coordinates. Here we stop after the first point blowup. The two lengths generally differ. The [spectral module and cores](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/chow_endpoint_spectral_module_and_cores.md) also uses finite duality for a different pair of endpoint ideals.

[Ooishi, Theorem 3](https://doi.org/10.1016/0022-4049(91)90100-G) treats an \(\mathfrak m\)-primary ideal in a one-dimensional Gorenstein local ring. In the notation of [Oneto–Zatini, introduction](https://ftp.gwdg.de/pub/misc/EMIS/journals/BAG/vol.46/no.2/14.html), \(2\rho\le e\nu\), with equality precisely when the conductor is \(I^\nu\). We only need the case \(I=M\) with a principal reduction. The proof below works directly with nilpotents. No claim of priority is intended.

## 2. The exact local calculation

Filter \(B/rB\) by spans \(F_j\) of marked monomials of total degree at most \(j\). Write \(d=\min\{j:F_j=B/rB\}\). The numbers in a marked Hilbert vector are the increments of \(\dim F_j\).

The increasing submodules \(L_j=r^{-j}M^j\subset B\) are the \(A\)-spans of the same monomials. Their images modulo \(rB\) are \(F_j\), since \(A\) maps to the constants. Nakayama gives \(L_j=B\) exactly when \(F_j\) is full. Once \(L_j=L_{j+1}\), it is closed under both generators and equals \(B\). Thus
\[
 d=\min\{j:M^{j+1}=rM^j\},\qquad M^d=r^dB\subseteq\mathfrak c.
\]
Every \(M^j\) is free of rank \(m\) over \(R\). With \(H_A(j)=\ell(M^j/M^{j+1})\),
\[
 m-H_A(j)=\ell(M^{j+1}/rM^j)=\ell(L_{j+1}/L_j).
\]
Consequently
\[
 \boxed{\delta=\sum_{j=0}^{d-1}(m-H_A(j))=md-\ell(A/M^d).}       \tag{1}
\]
In particular \(d\) is the first index where \(H_A(j)=m\). These identities precede any Gorenstein assumption. For example \(H_A(j)\le {j+2\choose2}\) gives \(\delta\ge\sum_{j\ge0}\max(0,m-{j+2\choose2})\).

Now suppose \(A\) is Gorenstein, as for an actual CI. Choose an \(A\)-generator of \(\operatorname{Hom}_R(A,R)\) and extend it to the common generic algebra. Under the resulting multiplication pairing \(A^\#=A\) and \(B^\#=\mathfrak c\). Indeed integrality against \(B\) implies integrality against every \(bA\), so multiplication sends \(B\) into \(A\). Dualizing free lattices preserves the index and gives
\[
 A/\mathfrak c\simeq\operatorname{Hom}_R(B/A,k((r))/R),\qquad
 \mathfrak c\simeq\operatorname{Hom}_R(B,R)\quad\text{as a }B\text{-module}.
\]
In particular
\[
 \boxed{\ell(B/\mathfrak c)=2\delta,\qquad md-2\delta=\ell(\mathfrak c/r^dB).} \tag{2}
\]
Equality holds exactly for \(\mathfrak c=M^d=r^dB\). Then the canonical module of \(B\) is free of rank one, so \(B\) and \(B/rB\) are Gorenstein. This uses [finite duality](https://stacks.math.columbia.edu/tag/0DWM) and the [finite flat Gorenstein criterion](https://stacks.math.columbia.edu/tag/0C16). The trace of a nonreduced algebra can be degenerate and is unnecessary.

**A finer test.** Write the elementary exponents of \(A\subset B\) as \(0=\alpha_1\le\cdots\le\alpha_m=t\), including zero exponents. Then \(t\le d\) is the least integer with \(r^tB\subseteq A\). For \(q=t\) or \(d\), the quotient \(A/r^qB\) has increasing exponents \(q-\alpha_{m+1-i}\). It surjects onto \(A/\mathfrak c\), whose exponents are \(\alpha_i\). Comparing the dimensions of successive \(r\)-power layers gives
\[
 \alpha_i+\alpha_{m+1-i}\le t\le d.
\]
Thus \(2\delta\le mt\), with equality exactly for \(\mathfrak c=r^tB\). For equality at \(d\) the exponents must pair to \(d\). They need not coincide individually with the marked monomial degrees.

## 3. Rank six

The vector \((1,2,3)\) gives \(d=2\). The six monomials through degree two form an \(R\)-basis after lifting. Modulo \(r^2B\), the image of \(A\) has basis \(1,r,rY,rW\). Hence \(\delta=12-4=8\), contradicting (2). Equivalently the exponents are \((0,1,1,2,2,2)\). If the vector denotes the maximal-ideal Hilbert function of \(B/rB\), the same six monomials are a basis, so the exclusion still holds. The marked vector by itself does not identify the socle.

**All local CI possibilities in characteristic zero.** Over an algebraically closed field, the multiplicity-six possibilities follow from (1) and [Elias–Rossi–Valla, Proposition 2.2 and Theorem 3.6](https://arxiv.org/pdf/1205.5357). The table lists \(H_A\) only before its constant tail of six. Local models use \(u=y/z-r^3,\ v=w/z-r^4\) at zero. These translations preserve the rings after adjoining \(u/r,v/r\). All models have singleton reduced support locally.

| Local equations in \(k[[r,u,v]]\) | \(H_A\) before six | \(d\) | \(\delta\) | \(6d-2\delta\) |
|---|---|---:|---:|---:|
| \(u^2,v^3\) | 1,3,5 | 3 | 9 | 0 |
| \(uv,u^2+v^4\) | 1,3,4,5 | 4 | 11 | 2 |
| \(v^2,rv-u^3\) | 1,3,4,5,5 | 5 | 12 | 6 |
| \(v,u^6\) | 1,2,3,4,5 | 5 | 15 | 0 |

To see completeness, a linear equation leaves a plane hypersurface of order six. Otherwise two independent quadratic initial forms give exactly the setting of Elias–Rossi–Valla. Their only possible flat at multiplicity six is at position three. If the quadratic span has dimension at most one, pass to \(A/rA\) of length six. Two equations of order at least three would leave all six monomials through degree two and at least two more in degree three. Thus after generator adjustment there is one quadric and a second equation of order at least three. In the plane the degree counts start \(1,2,2\), leaving at most one cubic. This forces a cubic generator, and a common linear factor of the quadratic and cubic initial forms would leave at least one more class in degree four. Indeed in that case the first cancellation between their multiples occurs in degree four and can only add a relation of order at least five. The coprime plane initial forms imply coprime initial forms upstairs, so the tangent cone is a \((2,3)\) CI, giving the first row.

For the second row the basis upstairs is \(1,U,V,V^2,V^3,V^4\) with \(U=u/r,V=v/r\), \(UV=0,\ U^2=-r^2V^4,\ V^5=0\). The index is \(1+1+2+3+4=11\). The third row disproves the converse to equality. Here
\[
 B=R[U]/(U^6),\qquad v/r=rU^3,\qquad
 (\alpha_i)=(0,1,2,2,3,4).
\]
Indeed \(1,u,u^2,v,uv,u^2v\) give these exponents in the power basis. Thus \(B\) is Gorenstein and \(\mathfrak c=r^4B\), yet \(d=5\) and \(24<30\). The table makes no assertion of simultaneous projective realization.

## 4. Compatibility across the two endpoints

Let \(X=V(F_a,G_b)\) be an actual CI with \(ab=4m\), \(s=a+b-4\), \(H=\nu^*\mathcal O_X(1)\), and \(\Delta=\delta_0+\delta_\infty\). Put \(\epsilon_i=\ell(\mathfrak c_i/r_i^{d_i}B_i)\). With \(D_i\) the Cartier divisor on \(P\) defined locally by \(r_i\) and of length \(m\), set \(D=d_0D_0+d_\infty D_\infty\). The conductor sheaf \(\mathcal C\) on \(P\) satisfies
\[
 \omega_P=\mathcal C\otimes H^s,\qquad
 0\to H^s(-D)\to\omega_P\to T\to0,\qquad
 \ell(T_i)=\epsilon_i.
\]
These follow by [duality for finite morphisms](https://stacks.math.columbia.edu/tag/0BUZ), since \(\mathcal Hom_X(\nu_*\mathcal O_P,\mathcal O_X)=\nu_*\mathcal C\). Both ends attain equality precisely when the displayed inclusion is an isomorphism. In that event \(P\) is Gorenstein with the specified canonical bundle. The genus formulas are
\[
 \boxed{p_a(P)=1+2ms-\Delta,\qquad
 2\Delta=m(d_0+d_\infty)-\epsilon_0-\epsilon_\infty.}            \tag{3}
\]
In particular \(p_a(P)\ge1+2ms-\sum_i\lfloor md_i/2\rfloor\), with the stronger endpoint bound using \(t_i\). Taking degrees of the duality sequence repeats (3). For \(m=6\) the local table restricts \(\Delta\) to \(18,20,21,22,23,24,26,27,30\) before testing simultaneous realization.

**A constraint on maps.** Write \(E_i=A_i/\mathfrak c_i\) and \(Q_i=B_i/A_i\). Trivialize twists at the two ends by \(z,w\), respectively. Put
\[
 J_j=\operatorname{im}\big[H^0(X,\mathcal O_X(j))\to E_0\oplus E_\infty\big],\qquad
 K_n=\operatorname{im}\big[H^0(P,H^n)\to Q_0\oplus Q_\infty\big].
\]
The second map records the two obstructions to descending a section. Use the local perfect pairings \(Q_i\times E_i\to k\) induced by a single CI adjunction isomorphism \(\omega_X\simeq\mathcal O_X(s)\), with complementary twists. Then
\[
 \boxed{K_n=J_{s-n}^{\perp},\qquad
 h^0(P,H^n)=h^0(X,\mathcal O_X(n))+\Delta-\dim J_{s-n}.}         \tag{4}
\]
Indeed the connecting map \(Q_0\oplus Q_\infty\to H^1(X,\mathcal O_X(n))\) in the twisted finite modification sequence has kernel \(K_n\). By Serre duality its transpose is restriction of adjoints to the two conductor quotients. Locally this is the quotient map onto \(\operatorname{Ext}^1_{A_i}(Q_i,A_i)=E_i\) obtained by dualizing the same sequence. The local pairings must use compatible frames to identify the annihilator as an actual subspace. The dimension statement needs no frame choices.

For an actual CI the Koszul resolution identifies \(J_j\) with evaluation of one space of ambient degree-\(j\) forms. Thus a proposed \(P\) and the two contractions can be tested by computing the two sides separately. This does not assume that arbitrary candidates are ACM. If \(j\ge d_0+d_\infty-1\) and \(j\ge0\), arbitrary jets of the indicated orders can be separated by multiplying by \(w^{d_0}\) or \(z^{d_\infty}\) to kill the other endpoint and interpolating the remaining jet. Thus \(J_j\) is full. For \(s\ge d_0+d_\infty-1\) and \(s\ge0\), this forces \(h^0(P,\mathcal O_P)=1\).

**Relation to the full transverse modification.** In the singleton notation of the tropical note, the separated model \(W\) maps through \(P\). At zero the two extra functions on \(P\) are \(r^2u,r^3v\) in the full chart, and the opposite description is identical in its own frame. Write \(B_i^+\) for the full upstairs algebra, \(\lambda_i=\ell(B_i^+/B_i)\), and \(e=\deg\pi_*\mathcal O_W\) for the embedded movement over \(\mathbf P^1\). Then
\[
 \lambda_0+\lambda_\infty=e+m(2s+1)-\Delta
 \ \ge\ e+m(2s+1)-\sum_i\lfloor mt_i/2\rfloor .
\]
This subtracts (3) from the full defect formula. In the common generic algebra,
\(A_i:B_i^+=\mathfrak c_i:B_i^+\), because \(B_i B_i^+\subseteq B_i^+\). If equality holds at \(d_i\), this becomes \(r_i^{d_i}(B_i:B_i^+)\). These relations distinguish the part of the genus change visible on the paired image from the additional cost of separating the full transverse algebra.

## 5. Quartic–quintic control

For [STCI-R-0089](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/quartic_quintic_nonzero_first_moment.md#statement), \(m=5,s=5\). At zero \(B=R[W]/((W-r^3)^3(W+r^3)^2)\) and \(A=R[rW]\), and the same presentation holds in the reversed chart. The exponents \(0,1,2,3,4\) give \(d=t=4,\ \delta=10,\ \mathfrak c=r^4B=M^4\) at each end. Thus each conductor quotient upstairs has length 20, \(\Delta=20\), and \(p_a(P)=51-20=31\).

The two ten-dimensional downstairs quotients are copies of \(k[R,T]/(R,T)^4\), with \(R,T\) now jet variables. The quartic equation gives the substitutions
\[
 [z:x:y:w]=[1:R:T^2+R^3:T],\qquad
 [z:x:y:w]=[T:T^2+R^3:R:1]
\]
modulo order four. The companion script computes the following ranks over \(\mathbf Q\).

| Degree \(j\) | Each endpoint separately | Joint rank | \(\dim K_{5-j}\) |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 19 |
| 1 | 4 | 4 | 16 |
| 2 | 9 | 10 | 10 |
| 3 | 10 | 18 | 2 |
| 4 | 10 | 20 | 0 |
| 5 | 10 | 20 | 0 |

For cubics the two conditions on the jets \(f_0,f_\infty\) are exactly
\[
 [T^3]f_0=[1]f_\infty+[RT]f_\infty,\qquad
 [T^3]f_\infty=[1]f_0+[RT]f_0 .
\]
For example the first compares the coefficients of \(w^3\) and \(zyw\). The joint kernel is spanned by \(x^2y,xy^2\). By (4), \(h^0(P,\mathcal O_P)=1,\ h^0(P,H)=4,\ h^0(P,H^2)=12\). Exactly two quadratic sections upstairs fail to descend. These identities exhibit what separate endpoint ranks forget. They do not establish that a pair passing the tests comes from two homogeneous equations.
