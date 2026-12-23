# Conductors of the two endpoint blowups

**Source:** December 22, 2026 research note `STCI-endpoint-conductors.md`, reconciled with the paired-projection and full-transverse-modification proofs.

The marked degree filtration on the exceptional fiber determines the reduction number of the original maximal ideal. This gives the conductor bound for this intermediate, possibly nonreduced algebra and its reduction number. In rank six the proposed exceptional fiber is impossible. The two ends interact through a single restriction map in each degree, which has two independent compatibility conditions on cubics in the quartic–quintic example.

## 1. Scope and prior work

Work over an algebraically closed field \(k\) of characteristic zero. Use the [paired projection](endpoint_projection_product_recovery.md#the-change-in-the-local-ring). Write \(X\) for the recovered pure curve, supported on translated quartics with total multiplicity \(m\), and \(\nu:P\to X\) for its paired modification. At each endpoint, using the appropriate local coordinates,
\[
 R=k[[r]],\qquad A=R[rY,rW]\subset B=R[Y,W]\subset A[1/r].
\]
Both rings are free of rank \(m\) over \(R\), with common residue field \(k\). Let \(M=(r,rY,rW)\), \(\delta=\ell(B/A)\), and \(\mathfrak c=A:B\). All lengths here are over \(R\), equivalently dimensions over \(k\).

The [repository’s tropical modification, (8)–(9)](tropical_thickenings_and_endpoint_duality.md#actual-endpoint-lattices-and-the-full-conductor-boundary) already proves the lattice duality used below. Its upstairs ring adjoins the full transverse coordinates. Here we stop after the first point blowup. The two lengths generally differ. The [spectral module and cores](chow_endpoint_spectral_module_and_cores.md) also uses finite duality for a different pair of endpoint ideals.

[Ooishi, Theorem 3](https://doi.org/10.1016/0022-4049(91)90100-G) treats an \(\mathfrak m\)-primary ideal in a one-dimensional Gorenstein local ring. In the notation of [Oneto–Zatini, introduction, pp. 471–472](https://ftp.gwdg.de/pub/misc/EMIS/journals/BAG/vol.46/no.2/b46h2one.pdf), \(2\rho\le e\nu\), with equality precisely when the conductor is \(I^\nu\). Oneto–Zatini assume a residually rational analytically irreducible domain; this does not justify applying their theorem to nilpotent endpoint algebras. The original Ooishi full text was not checked. The direct DVR argument below proves the needed version with nilpotents.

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
Equality in \(2\delta\le md\) holds exactly for \(\mathfrak c=M^d=r^dB\). Then the canonical module of \(B\) is free of rank one, so \(B\) and \(B/rB\) are Gorenstein. This uses [finite duality](https://stacks.math.columbia.edu/tag/0DWM) and the [finite flat Gorenstein criterion](https://stacks.math.columbia.edu/tag/0C16). The trace of a nonreduced algebra can be degenerate and is unnecessary.

**A finer test.** Write the elementary exponents of \(A\subset B\) as \(0=\alpha_1\le\cdots\le\alpha_m=t\), including zero exponents. Then \(t\le d\) is the least integer with \(r^tB\subseteq A\). For \(q=t\) or \(d\), the quotient \(A/r^qB\) has increasing exponents \(q-\alpha_{m+1-i}\). It surjects onto \(A/\mathfrak c\), whose exponents are \(\alpha_i\). Comparing the dimensions of successive \(r\)-power layers gives
\[
 \alpha_i+\alpha_{m+1-i}\le t\le d.
\]
Thus \(2\delta\le mt\), with equality exactly for \(\mathfrak c=r^tB\). For equality at \(d\) the exponents must pair to \(d\). They need not coincide individually with the marked monomial degrees.

## 3. Rank six

The vector \((1,2,3)\) gives \(d=2\). The six monomials through degree two form an \(R\)-basis after lifting. Modulo \(r^2B\), the image of \(A\) has basis \(1,r,rY,rW\). Hence \(\delta=12-4=8\), contradicting (2). Equivalently the exponents are \((0,1,1,2,2,2)\). If the vector denotes the maximal-ideal Hilbert function of \(B/rB\), the same six monomials are a basis, so the exclusion still holds. The marked vector by itself does not identify the socle.

The excluded vector concerns the marked monomial filtration of the
first point blowup, not the Hilbert function of the generic transverse
algebra or of the full intrinsic torus limit.

Equality in the bound using the reduction number does not follow from
Gorensteinness of the upstairs ring. For example in the local CI
\(A=k[[r,u,v]]/(v^2,rv-u^3)\), put \(U=u/r\).
Then \(B=R[U]/(U^6)\), \(v/r=rU^3\), and the basis
\(1,u,u^2,v,uv,u^2v\) gives elementary exponents
\((0,1,2,2,3,4)\) in the upstairs power basis. The marked degree
filtration modulo \(r\) has \(d=5\), while \(t=4\) and \(\delta=12\).
Here \(B\) is Gorenstein and \(\mathfrak c=r^4B\), but
\(2\delta<md\). This is an exact local control, not a projective
realization.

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
In particular \(p_a(P)\ge1+2ms-\sum_i\lfloor md_i/2\rfloor\), with the stronger endpoint bound using \(t_i\). Taking degrees of the duality sequence repeats (3).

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
This subtracts the first-point-blowup defect \(\Delta\) from the full defect formula. In the common generic algebra,
\(A_i:B_i^+=\mathfrak c_i:B_i^+\), because \(B_i B_i^+\subseteq B_i^+\). If equality holds at \(d_i\), this becomes \(r_i^{d_i}(B_i:B_i^+)\). These relations distinguish the part of the genus change visible on the paired image from the additional cost of separating the full transverse algebra.

## 5. Quartic–quintic control

For [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md#statement), \(m=5,s=5\). At zero \(B=R[W]/((W-r^3)^3(W+r^3)^2)\) and \(A=R[rW]\), and the same presentation holds in the reversed chart. The exponents \(0,1,2,3,4\) give \(d=t=4,\ \delta=10,\ \mathfrak c=r^4B=M^4\) at each end. Thus each conductor quotient upstairs has length 20, \(\Delta=20\), and \(p_a(P)=51-20=31\).

The two ten-dimensional downstairs quotients are copies of \(k[R,T]/(R,T)^4\), with \(R,T\) now jet variables. The quartic equation gives the substitutions
\[
 [z:x:y:w]=[1:R:T^2+R^3:T],\qquad
 [z:x:y:w]=[T:T^2+R^3:R:1]
\]
modulo order four. The [exact verification](../../computations/verify_paired_endpoint_conductor.py) computes the following ranks over \(\mathbf Q\).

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


## Interface with the joining line

The [joint restriction and joining-line argument](paired_endpoint_conductor_line.md)
identifies the classes of sections that cannot be supplied by either single
modification and filters them by the ideal of the endpoint line. This
uses the same complementary restriction, not an additional genus identity.

## Evidence and limitations

Run `python3 research/computations/verify_paired_endpoint_conductor.py`
with Python 3 and SymPy. The script checks, over the rationals, the actual
quartic–quintic jet substitutions, separate and joint evaluation ranks in
degrees zero through five, and the explicit cubic compatibility equations.
The computations were replayed with Python 3.12 and SymPy 1.14; the reported ranks and cubic relations agreed. The rank-six exclusion above follows from the local argument, not the script. These tests do not select an arbitrary-degree singleton or
determine which prescribed local algebras admit a projective CI.

**Independent proof review.** Reconstructed the reduction-number and complementary Smith-exponent calculations, the Frobenius-duality and global complementary restriction identities, and their scope for the first point blowup. Replayed the exact quartic–quintic checks. The rank-six exclusion is a local necessary condition; the broader local classification and any simultaneous projective realization are not claimed. Literature review checked finite duality, the flat Gorenstein criterion and the scope of the surveyed reduction-number result.
