# Part I — eigenvalues, finite projection, trace and degeneration

[Conversation index](README.md) · [Part II](02-symplectic-directions.md)

Reconstructed chronological dialogue, 2026-11-30. Mathematical content preserved; not a verbatim export.

## Turn 1

**User:** one thing we haven't done is connect back to the idea that q_i are eigenvalues for something. the chow form gives a polynomial, and we can think of a polynomial as being the characteristic equation for an endomorphism. so, we'd have to figure out the endomorphism first, but it could be worthwhile.

**Assistant:** Regard the translates as the joint spectrum of a commutative algebra of endomorphisms rather than artificially constructing a companion matrix. Vaccarino, [Symmetric product as moduli space of linear representations](https://arxiv.org/abs/math/0608655), identifies \(\operatorname{Sym}^m(\operatorname{Spec}R)\) with the affine conjugacy quotient of \(m\)-dimensional representations of \(R\) in characteristic zero.

The homogeneous projected spectral polynomial is
\[
 \mathcal H_Z(A,B)=\prod_{i=1}^m(v_i A-u_i B).
\]
With commuting operators \(\mathsf U,\mathsf V\) of joint eigenvalues \((u_i,v_i)\),
\[
 \mathcal H_Z=\det(A\mathsf V-B\mathsf U),\qquad
 \mathsf Q=\mathsf V^{-1}\mathsf U,\qquad
 \mathcal H_Z=\det(\mathsf V)\det(AI-B\mathsf Q).
\]
Hence \(M_1=0\) iff \(\operatorname{tr}\mathsf Q=0\). The discussion initially referred to special Plücker coordinates; the correct owner distinguishes the full Chow form on the Grassmannian from the paired-coefficient and binary projections.

Let \(\mathcal B=T/T_C\) be the two-dimensional parameter space. For a reduced configuration \(D=\{\beta_1,\ldots,\beta_m\}\), take \(E=H^0(D,\mathcal O_D)\) and \(\mathsf Q=m_q\), multiplication by the spectral function. This works also for nonreduced finite parameter schemes. If \(\mathcal R_\beta(\mathbf p)\) denotes the full quartic Chow form of one translate, then
\[
 \operatorname{Ch}_Z(\mathbf p)=\det(m_{\mathcal R(\mathbf p)})
 =\prod_i\mathcal R_{\beta_i}(\mathbf p),
\]
after choosing homogeneous representatives. Intrinsically this is the norm of a section (a determinant between line-bundle twists). A cycle does not specify its nonreduced parameter algebra; lengths alone suffice for the norm.

Dictionary: full Chow form = norm of universal quartic; spectral polynomial = characteristic polynomial; first moment = trace; multiplicities = algebraic multiplicities; collisions = collisions of joint eigenvalues; nonreduced structure = potential nilpotent operator parts.

Construct the operator directly from an actual CI \(Y=V(F,G)\) whose cycle consists of translates. The projection \([x_0:x_1]\) on the dense torus has degree one on each translate. Its generic fiber over \(K=k(\mathbf P^1)\) has length \(m\). On \(E_Y=H^0(Y_\eta,\mathcal O)\) multiplication by the pullback of \(q\) is the desired operator. For sole support \(m[C_0]\) all eigenvalues are one: \(\mathsf Q_Y=I+N\) with \(N\) nilpotent, and trace \(m\). The unresolved target is that actual proper CIs imply trace zero in characteristic zero. The next question is how the Koszul presentation of \(F,G\) constrains the operator.

## Turn 2

**User:** let's see

**Assistant:** For a finite torus CI algebra \(E=K[z_1^{\pm1},z_2^{\pm1}]/(f,g)\), the standard global residue trace formula is
\[
 \operatorname{tr}(m_h)=\operatorname{Res}_{f,g}(hJ_{f,g}),
\quad
 J_{f,g}=\det
 \begin{pmatrix}z_1 f_{z_1}&z_2 f_{z_2}\\z_1 g_{z_1}&z_2 g_{z_2}\end{pmatrix}.
\]
The residue uses the logarithmic volume form; trace includes multiplicities. References: Cattani–Dickenstein–Sturmfels, *Residues and Resultants* and *Computing Multidimensional Residues*; D'Andrea–Jeronimo, *Rational Formulas for Traces in Zero-dimensional Algebras*. Applied to \(q\) it computes the moment and relates to \(dF\wedge dG\).

Globally take \(R_Y=k[x_0,x_1,x_2,x_3]/(F,G)\), with degrees \(a,b\), and a projection to \(\mathbf P^1\) from a disjoint line. The CM ring is graded free of rank \(ab=4m\) over the base polynomial ring. Multiplication by \(x_0x_3,x_1x_2\) gives two homogeneous degree-two maps \(R_Y\to R_Y(2)\). Their pencil has normalized generic determinant \(\prod_i(A-q_i B)^4\) when ordered with the correct spectral orientation. The factor four is the degree of the global projection.

The Koszul resolution is
\[
 0\to S(-a-b)\to S(-a)\oplus S(-b)\to S\to R_Y\to0,
\quad
 \operatorname{Hilb}_{R_Y}(t)=
 \frac{(1+\cdots+t^{a-1})(1+\cdots+t^{b-1})}{(1-t)^2}.
\]
It determines the graded free module, not its multiplication. Trace vanishing is the target \(4\sum q_i=0\). Toric Euler–Jacobi vanishing holds when the residue numerator has Newton support in the appropriate interior Minkowski sum and the required boundary hypotheses hold; no such hypothesis has been proved for \(qJ_{f,g}\). Koszul alone does not imply tracelessness. Investigate the fact that the two maps are products of four coordinate multiplication maps on the same algebra.

**Correction recorded in the next turn:** the previous response inadvertently called \(x_0x_3/(x_1x_2)\) the spectral coordinate. The correct convention is \(q=x_1x_2/(x_0x_3)\). First and reciprocal moments differ.

## Turn 3

**User:** Let's look and see

**Assistant:** The projection \([x_0:x_3]\) is finite on every translate; its center is disjoint from the support. Set \(A=k[x_0,x_3]\), \(R=A[x_1,x_2]/(F,G)\), and write \(\mathsf X=m_{x_1},\mathsf Y=m_{x_2}\). Then the corrected operator is
\[
 \mathsf Q=\frac{\mathsf X\mathsf Y}{x_0x_3},\qquad
 \operatorname{tr}(\mathsf X\mathsf Y)=4x_0x_3\sum_i n_iq_i.
\]
No inverse of a coordinate multiplication operator is needed.

If the actual ideal is \(T_C\)-invariant, choose bihomogeneous generators. The ordinary degrees of the four coordinates are one, the intrinsic weights are \(0,1,3,4\). The projection-center restrictions are coprime monomials, so after exchanging and normalizing, \(F=x_1^a+\cdots\) of weight \(a\), \(G=x_2^b+\cdots\) of weight \(3b\). Weight and degree imply
\[
 F\equiv x_1^a,\quad G\equiv x_2^b
 \pmod{(x_0^2,x_3^2)}.
\]
Over \(\bar A=A/(x_0^2,x_3^2)\) multiplication by \(x_1x_2\) is strictly triangular in the monomial basis \(x_1^i x_2^j\), \(i<a,j<b\). Trace commutes with base change, and \(x_0x_3\) survives. Hence \(M_1=0\) in characteristic zero. This recovers reduced and extends to invariant nonreduced CIs. It is already in the repository's moment theorem.

Arbitrary CI schemes supported on translates need not be invariant, although their cycle is. Taking the torus limit preserves the spectrum but may lose CI. We only need enough of the multiplication algebra over the mixed second-order infinitesimal base to force trace zero; not the entire two-generator structure.

## Turn 4

**User:** Yes. We don't care if the limit is a CI. We just want M_1 to vanish for a CI but we expect M_1 = 0 on a much larger locus 

**Assistant:** Distinguish CI locus from trace-zero locus. The map
\[
 \operatorname{Sym}^m(\mathcal B)\to\operatorname{Sym}^m(\mathbf G_m)
 \xrightarrow{\sum}\mathbf A^1
\]
defines \(\mathcal Z_m=M_1^{-1}(0)\). Two translates with \(q,-q\) give a zero-moment union that is not a CI: degree eight, no plane or common quadric.

Use the graded Hilbert scheme with ordinary CI Hilbert function
\[
 h:\quad \operatorname{Hilb}_{S/I}(t)=
 \frac{(1-t^a)(1-t^b)}{(1-t)^4}.
\]
Haiman–Sturmfels, *Multigraded Hilbert Schemes* (2004), gives projectivity in positive grading; refined-torus fixed points correspond to bihomogeneous ideals. Intrinsic-torus limits preserve the ordinary graded Hilbert function, fundamental cycle, Chow form, spectral polynomial and trace as a cycle invariant, not necessarily CI, CM, or Gorenstein. Thus \(M_1(I)=M_1(\operatorname{in}_{T_C}I)\). Proposed stronger question: does any bihomogeneous ideal of the CI Hilbert function with projective support a union of translates have zero moment? If yes we need not characterize which invariant ideals are actual limits. If no, determine what more is retained.

## Turn 5

**User:** Let's do it

**Assistant:** The Hilbert-function-only statement is false; invariant ACM schemes do satisfy moment zero.

Counterexample: \(D=4C\subset Q\simeq\mathbf P^1\times\mathbf P^1\), a Cartier divisor of class \((4,12)\). Degree 16, arithmetic genus 33, the \((4,4)\) Hilbert polynomial, but \(M_1=4\). The ordinary Hilbert functions are:

| degree | CI | D | difference |
|---:|---:|---:|---:|
|2|10|9|1|
|3|20|16|4|
|4|33|25|8|
|5|48|36|12|
|6|64|49|15|
|7|80|64|16|
|8|96|81|15|
|9|112|100|12|
|10|128|121|7|
|11|144|144|0|

The shifted difference \((1,4,8,12,15,16,15,12,7)\) is an Artinian monomial quotient Hilbert function by Macaulay. For a corresponding monomial ideal \(K\), put \(Q_0=x_0x_3-x_1x_2\), \(J=Q_0K+(I_D)_{\ge12}\). This is bihomogeneous, has the entire \((4,4)\) Hilbert function, and projectivizes to \(D\). It is nonsaturated, permitted in the graded Hilbert scheme, not a proved actual CI limit.

For invariant ACM \(R\), finite freeness over \(A=k[x_0,x_3]\) gives a map
\[
 \Phi:\mathbf A^2\to\operatorname{Hilb}^{4m}(\mathbf A^2)
 \xrightarrow{\mathrm{HC}}\operatorname{Sym}^{4m}(\mathbf A^2)
 \xrightarrow{p_{1,1}}\mathbf A^1 .
\]
The polarized power sum \(p_{1,1}=\sum X_\alpha Y_\alpha\) is the trace of multiplication by \(x_1x_2\), and \(\Phi^*p_{1,1}=4M_1x_0x_3\). The central fiber is a monomial ideal \(L\) by bihomogeneity. The standard Hilbert-scheme tangent formula is \(\operatorname{Hom}(L,k[x_1,x_2]/L)\), and the arm/leg weight description (Ellingsrud–Strømme–Haiman) implies its \((-1,-1)\) weight is absent: no tangent directions lower both exponents. Modulo \((x_0^2,x_3^2)\), parity forbids linear terms, and the possible mixed term \(\epsilon=x_0x_3\) would be a tangent direction
\[
 x_1^ix_2^j\mapsto\epsilon c_{ij}x_1^{i-1}x_2^{j-1}.
\]
It is absent. The family is trivial on this infinitesimal base, so trace is zero there and \(M_1=0\).

Thus invariant CI and invariant ACM are covered; invariant ideals of the CI Hilbert function are not enough; arbitrary CI remains unknown. Next try the geometry of Hilbert–Chow and whether base flatness can be retained under degeneration. The stronger sign-invariant ACM result was already established; this discussion supplies an alternative viewpoint.
