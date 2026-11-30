# Crossed endpoint plane filtrations and recovery of the global source

**Scope.** Characteristic zero; actual proper homogeneous CI \(Z=V(F_a,G_b)\), \(a\le b\), with entire translated-quartic cycle \(\sum n_i[C_i]\) and \(ab=4m\). This is a continuation of the [homogeneous Chow and plane-pencil geometry](chow_section_spectral_geometry.md#the-two-longitudinal-pencils-and-their-endpoint-multiplication-pencils). The homogeneous factors are \([w_i:u_i:v_i]\), the spectral marks \([u_i:v_i]\), and both simultaneous ambient symmetry actions are retained. The statements below use classical liaison and finite flatness; the crossed-family recovery criterion is a direct application, pending independent review. No assumption that the embedded ideals are invariant is made.

## 1. Two distinct filtrations on the endpoint algebra

In the opposite pencil \(\Pi_0([S:T])=V(Sx_2-Tx_3)\) let \(E_0([S:T])\) be the length-\(3m\) endpoint part at \(p_0\), for \(S\ne0\). Its algebra is the cokernel of the preceding multiplication pencil. The order filtration supplied by its Smith factors is the filtration by powers of the local parameter \(r=x_1/x_0\). It is not the filtration needed for plane liaison.

For a finite subscheme \(X\) of an actual plane \(\Pi\) put
\[
 H_X(d)=\operatorname{rank}\big[H^0(\Pi,\mathcal O(d))\longrightarrow H^0(X,\mathcal O_X(d))\big],
\]
with \(H_X(d)=0\) for negative \(d\). The image is its homogeneous plane evaluation space. Locally at \(p_0\), trivialize the line bundle by \(x_0^d\) and put \(z=x_3/x_0\). The plane relation eliminates \(x_2/x_0\); hence the evaluation space for \(E_0([S:T])\) is represented by
\[
 \operatorname{span}_k\{r^i z^j:i+j\le d\}
 \ \subset\ \mathcal A_0/(Sx_2/x_0-Tx_3/x_0).
\]
At the other end exchange the coordinates in the same manner. These are genuinely local expressions for the image of homogeneous sections, not alternative global coordinates. The \(r\)-adic length profile alone cannot compute this span; it needs the action of the remaining coordinate and the marked unit of the algebra. In particular the determinant's unit factor cannot be recovered from the length profile. Compare the general degree-filtration/canonical-module treatment in [Kreuzer--Long--Robbiano, On the Cayley--Bacharach Property](https://arxiv.org/abs/1804.09469).

## 2. The two length-\(m\) algebras occur in the opposite pencils

In the original pencil \(\Pi_\infty([s:t])=V(sx_1-tx_0)\), restrict to \(s\ne0\). The finite plane intersection \(\Gamma_\infty\) has two parts: \(E_\infty\) supported at \(p_\infty\), of length \(3m\), and \(R_0\) of length \(m\). For \(st\ne0\) the latter is the residual Chow scheme; at \([s:t]=[1:0]\) it becomes
\[
 R_0([1:0])=\operatorname{Spec}\big(\mathcal A_0/(r_0)\big),
 \qquad r_0=x_1/x_0 .
\]
Likewise in the opposite pencil \(\Pi_0\), restricted to \(S\ne0\), the length-\(m\) residual scheme at \([S:T]=[1:0]\) is
\[
 R_\infty([1:0])=\operatorname{Spec}\big(\mathcal A_\infty/(r_\infty)\big),
 \qquad r_\infty=x_2/x_3.
\]
The embeddings of these punctual schemes are the ones in \(V(x_1)\) and \(V(x_2)\), respectively. They are not abstract local algebras considered without their plane coordinates.

Indeed the two plane sections \(x_1=0\) and \(x_2=0\) have divisors \(p_0+3p_\infty\) and \(3p_0+p_\infty\) on every reduced normalized branch. The plane CI is proper for every pencil mark since no support curve is planar. Relative Koszul resolution (or fiberwise regularity and the flatness criterion) makes the full plane intersection a finite flat family of rank \(4m\). Over \(s\ne0\) the endpoint support \(p_\infty\) stays disjoint from the closed union of moving residual supports, including at \(t=0\); hence the finite algebra splits into the two open-and-closed parts, both finite flat. The same argument applies to \(S\ne0\) in the opposite pencil. Use the actual projective plane family here: the identification by \(\Phi_{[s:t]}\) degenerates at \(t=0\), and cannot be extended there as a linear plane isomorphism. The local rank-\(m\) free parameter-ring description proves the displayed lengths and gives both central algebras. Their general plane deformations are precisely the two residual families, not arbitrary embedded schemes of length \(m\).

## 3. The crossed complementary-degree identity

Let \(c=a+b-3\) and let \(H_{a,b}(d)\) be the Hilbert function of a plane CI of degrees \(a,b\). The Davis--Geramita--Orecchia residual Hilbert-function theorem for mutually residual zero-dimensional schemes in a projective CI gives
\[
 H_E(d)=H_{a,b}(d)-m+H_R(c-d)
\]
on both finite-flat split families above. See [Gold--Little--Schenck, Cayley--Bacharach and evaluation codes on complete intersections](https://arxiv.org/abs/math/0311129), Theorem 1.2, and Eisenbud--Green--Harris, [Higher Castelnuovo Theory](https://eisenbud.github.io/papers/pdfs/1993-002.pdf), modern Cayley--Bacharach theorem. The field is infinite and the theorem allows nonreduced residual schemes. In particular at the two special plane marks,
\[
\begin{aligned}
 H_{E_\infty([1:0])}(d)
 &=H_{a,b}(d)-m+H_{\mathcal A_0/(r_0)}(c-d),\\
 H_{E_0([1:0])}(d)
 &=H_{a,b}(d)-m+H_{\mathcal A_\infty/(r_\infty)}(c-d).
\end{aligned}
\]
Thus each length-\(m\) parameter-section algebra determines the entire embedded plane Hilbert function of the opposite length-\(3m\) special endpoint section. This is an exact cross-end identity, stronger than equality of total lengths but weaker than recovery of the embedded ideals. The evaluation ranks in either finite-flat residual family are lower semicontinuous: the generic rank is at least that at its central parameter section. The same holds for the endpoint ranks by the displayed identity.

## 4. When one moving endpoint family recovers the lowest-degree global equations

Suppose \(H_{\mathcal A_0/(r_0)}(b-3)=m\). By rank semicontinuity this holds generically for \(R_0\) in the original plane pencil. The classical residual theorem in degree \(a\) gives
\[
 (I_{E_\infty([s:t])})_a=(I_{\Gamma_\infty([s:t])})_a
\]
on a nonempty open of that pencil. If \(a<b\), the common space is the line of \(F|_\Pi\); if \(a=b\), it is the plane spanned by \(F|_\Pi,G|_\Pi\).

This recovers the actual *global* degree-\(a\) ideal space from the moving endpoint sections. Let \(\mathscr P\to\mathbf P^1\) be the projective plane bundle of the whole original pencil. The map from the constant global space \(K=(I_Z)_a\) into \(p_*\mathcal O_{\mathscr P}(a)\) is a subbundle: on every pencil plane the restrictions of the one or two actual generators remain linearly independent, by properness of the plane CI. If another degree-\(a\) homogeneous form vanishes on the generic moving endpoint sections, its restriction section belongs generically to this subbundle. The quotient is locally free on the integral base, so it belongs to the subbundle everywhere. Global sections of \(K\otimes\mathcal O_{\mathbf P^1}\) are constant. Subtracting the resulting constant linear combination of the actual generators leaves a homogeneous form vanishing on every pencil plane, hence zero. Consequently the endpoint-family containing space in degree \(a\) is exactly \(K\). The opposite statement holds with \(0,\infty\) exchanged. Neither proof assumes the central rank condition is universal: it can fail, and even when it fails the full moving family may still determine the global equation. The rank condition is sufficient, not necessary.

This identifies a concrete source-reconstruction question: determine the complementary-degree evaluation rank of the embedded length-\(m\) parameter sections, and, when their rank is deficient, determine whether the *varying* extra degree-\(a\) forms can be restrictions of one global homogeneous form. It is not enough to calculate Smith invariants or total endpoint lengths. The common global equation is precisely what rules out independently chosen plane-wise extra forms.

The prior reduced endpoint rank formulas describe weighted branch interpolation, not these plane-degree spaces for general moving repeated CIs. The [global gluing account](transverse_chow_quadric_graph_gluing.md#global-section-gluing-from-the-hilbert-polynomial-to-the-actual-graded-maps) and [actual endpoint lattices](tropical_thickenings_and_endpoint_duality.md#actual-endpoint-lattices-and-the-full-conductor-boundary) should be used for the next comparison. No claim is made that the two central length-\(m\) algebras are isomorphic, that their evaluation ranks are fixed by the spectral polynomial, or that the recovered low-degree space automatically yields a spectral coefficient relation.


## 5. Global ambiguity is the negative splitting of a residual bundle

The strongest relevant classical input is the Noether linkage sequence, as in Franco--Kleiman--Lascu, [Gherardelli linkage and complete intersections](https://arxiv.org/abs/math/0003075), Propositions 2.1 and 2.3 (Gorenstein ambient, locally CM mutually residual subschemes of the same dimension). See also finite-flat duality in [Stacks, 0DWM](https://stacks.math.columbia.edu/tag/0DWM). The following is an application to the whole plane pencil rather than a new general linkage theorem.

Write \(\mathscr P=V(sx_1-tx_0)\subset\mathbf P^3\times\mathbf P^1\), with \(\mathcal O_{\mathscr P}(d,e)\) the restriction of the two homogeneous twists. The total plane CI \(\Gamma=V_{\mathscr P}(F_a,G_b)\) is finite flat over the pencil. Let \(R\) be the flat closure of the residual length-\(m\) family, and \(E\) its residual in \(\Gamma\). These are finite flat over the pencil, even where their supports meet: take the saturated closure of the residual generic summand, which is finite torsion-free over the smooth base curve. Its quotient algebra is locally free; finite-flat Gorenstein duality identifies the annihilator of its kernel with the dual of that quotient, up to the relative dualizing twist. The complementary quotient is locally free (the dual of a locally split exact sequence of base modules), and double annihilation recovers the original ideal. Thus \(R,E\) are locally CM and the classical linkage theorem applies on the smooth threefold \(\mathscr P\). This construction keeps the actual special plane schemes at the collision, rather than asserting a disjoint decomposition there. The analogous construction applies to the opposite pencil.

Put \(c=a+b-3\). Adjunction for the \((1,1)\) incidence hypersurface gives \(\omega_{\mathscr P}=\mathcal O_{\mathscr P}(-3,-1)\). Consequently
\[
 0\to\mathcal I_\Gamma(d,0)\to\mathcal I_E(d,0)
   \to\omega_R(d-c,1)\to0.
\]
For every integer \(j\), the exact incidence sequence from \(\mathcal O(j-1,-1)\) to \(\mathcal O(j,0)\) on \(\mathbf P^3\times\mathbf P^1\) identifies the cohomology of \(\mathcal O_{\mathscr P}(j,0)\) with that of \(\mathcal O_{\mathbf P^3}(j)\), because \(\mathcal O_{\mathbf P^1}(-1)\) is acyclic. The CI Koszul sequence therefore gives \(H^1(\mathscr P,\mathcal I_\Gamma(d,0))=0\) and \(H^0(\mathscr P,\mathcal I_\Gamma(d,0))=(I_Z)_d\). Write \(K_E(d)\subset S_d\) for the homogeneous forms containing the entire moving endpoint family, equivalently its flat closure. Taking global sections and applying Serre duality on the proper CM curve \(R\) yields
\[
 K_E(d)/(I_Z)_d\simeq H^0(R,\omega_R(d-c,1)),\qquad
 \dim K_E(d)-\dim(I_Z)_d=h^1(R,\mathcal O_R(c-d,-1)).
\]
If \(p:R\to\mathbf P^1\) is the residual finite flat cover and \(p_*\mathcal O_R(c-d,0)=\bigoplus_{j=1}^m\mathcal O(e_j)\), the right side is \(\sum_j\max(0,-e_j)\). In particular the exact condition for recovery in degree \(a\) is that \(p_*\mathcal O_R(b-3,0)\) have no negative summands. This is a bundle version of the preceding sufficient rank criterion: generic surjectivity of plane evaluation from the globally generated bundle of degree-\((b-3)\) plane forms implies nonnegative splitting of the target when \(b\ge3\). The converse need not follow merely from nonnegative splitting. This criterion concerns the actual embedded residual family; the cycle polynomial gives neither its splitting nor a proof of nonnegative splitting.

## 6. A solved control: both endpoint families together

Use the existing reduced binomial \((4,4)\) example
\[
 F=x_1^4-x_0^3x_3,\qquad G=x_2^4-x_0x_3^3.
\]
The four homogeneous Chow factors are \([1:\zeta:1]\), \(\zeta^4=1\). In the original plane bundle write \((x_0,x_1)=(s h,t h)\), where \(h\) is a section of \(\mathcal O_{\mathscr P}(1,-1)\), not an affine coordinate. The equation factors as
\[
 F=h^3(t^4h-s^3x_3).
\]
The endpoint family is \(E_\infty=V_{\mathscr P}(h^3,G)\); the residual family is \(V_{\mathscr P}(t^4h-s^3x_3,G)\). Both are finite flat, by proper fiberwise CI and their degrees on the planes; the displayed factors also verify residuality. The first has support \(p_\infty\) on every plane. In degree four its global containing forms are exactly
\[
 K_{E_\infty}(4)=(x_0,x_1)^3_4+kG.
\]
Indeed the Koszul sequence twisted by \((4,0)\) has generator terms \(\mathcal O(1,3)\oplus\mathcal O\) and relation term \(\mathcal O(-3,3)\). The latter has zero \(H^0,H^1\) by the relative plane cohomology. The sections of \(\mathcal O(1,3)\) multiply by \(h^3\) to precisely the degree-four monomials with total \(x_0,x_1\)-degree at least three: the plane variables are \(h,x_2,x_3\), and the coefficients of \(h\) are binary quartics while those of \(x_2,x_3\) are binary cubics. There are \(5+2\cdot4=13\) such monomials, independent of \(G\), so \(K_{E_\infty}(4)\) has dimension 14. Reversing the coordinates gives \(K_{E_0}(4)=(x_2,x_3)^3_4+kF\), also dimension 14. Yet
\[
 K_{E_0}(4)\cap K_{E_\infty}(4)=\langle F,G\rangle.
\]
The two monomial blocks have disjoint support, since degree four cannot have at least three in both pairs of variables. Each actual generator belongs to its corresponding block. Thus individual endpoint families genuinely have global ambiguity (dimension twelve modulo the generator pencil), but the two ambiguities intersect trivially modulo the CI ideal. This explains a reason to retain both families rather than attempt to establish individual nonnegative splitting as a universal theorem. It is an example of joint recovery, not a proof of joint recovery for all repeated CIs.

The next geometric comparison should be the two embedded subspaces \(K_{E_0}(a)/(I_Z)_a\) and \(K_{E_\infty}(a)/(I_Z)_a\) of \(S_a/(I_Z)_a\), rather than only their dimensions or splitting types. Their intersection is exactly the remaining joint reconstruction ambiguity. In the control, the disjoint support of their homogeneous monomial blocks explains why it vanishes. Whether an appropriate global filtration or weight argument controls their intersection for arbitrary actual repeated CIs remains open. The identities and example in these sections have been checked directly by linkage and Koszul cohomology; independent review remains outstanding.
