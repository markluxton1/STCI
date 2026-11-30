# Crossed endpoint plane filtrations and recovery of the global source

**Scope.** Characteristic zero; actual proper homogeneous CI \(Z=V(F_a,G_b)\), \(a\le b\), with entire translated-quartic cycle \(\sum n_i[C_i]\) and \(ab=4m\). This is a continuation of the [homogeneous Chow and plane-pencil geometry](chow_endpoint_coordinate_geometry.md#the-two-longitudinal-pencils-and-their-endpoint-multiplication-pencils). The homogeneous factors are \([w_i:u_i:v_i]\), the spectral marks \([u_i:v_i]\), and both simultaneous ambient symmetry actions are retained. The statements below use classical liaison and finite flatness; the crossed-family recovery criterion is a direct application. Independent correctness review on November 30 reconstructed Sections 1–9: the finite-flat split families, crossed residual Hilbert functions, global equation-recovery criterion, one- and two-blowup linkage identities, binomial control, connecting-map comparison and scheme-theoretic spectral factorization. The review does not assert universal rank, nonnegative splitting, joint recovery or moment vanishing. No assumption that the embedded ideals are invariant is made.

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

The next geometric comparison should be the two embedded subspaces \(K_{E_0}(a)/(I_Z)_a\) and \(K_{E_\infty}(a)/(I_Z)_a\) of \(S_a/(I_Z)_a\), rather than only their dimensions or splitting types. Their intersection is exactly the remaining joint reconstruction ambiguity. In the control, the disjoint support of their homogeneous monomial blocks explains why it vanishes. Whether an appropriate global filtration or weight argument controls their intersection for arbitrary actual repeated CIs remains open. The identities and example in these sections have been independently reconstructed by linkage and Koszul cohomology; the open universal-intersection question is unchanged.


## 7. Simultaneous blowup: one liaison problem for both endpoints

Let \(X=\operatorname{Bl}_{L_0\sqcup L_\infty}\mathbf P^3\) for \(L_0=\langle e_0,e_1\rangle\), \(L_\infty=\langle e_2,e_3\rangle\), with exceptional divisors \(D_0,D_\infty\) and hyperplane pullback \(H\). The centers are disjoint. The two morphisms to the pencil lines have pullback classes
\[
 P=H-D_\infty,\qquad Q=H-D_0.
\]
They give the projective line bundle over \(\mathbf P^1\times\mathbf P^1\) of points on the joining lines: in homogeneous bundle notation
\[
 (x_0,x_1,x_2,x_3)=(sh,th,Tk,Sk),
 \quad h\in\mathcal O_X(H-P),\quad k\in\mathcal O_X(H-Q).
\]
Here \(h=0\) is \(D_\infty\), \(k=0\) is \(D_0\); they are sections, not global affine coordinates. The coordinates on the pencil factors are \([s:t],[S:T]\). The two blowups together are the common graph of the two coordinate projections. The canonical divisor is \(K_X=-4H+D_0+D_\infty\).

The total-transform intersection \(\Gamma_X=V_X(F,G)\) is a proper CI of divisor classes \(aH,bH\). Indeed outside the two exceptionals it is the original curve; each center meets the reduced support only at its distinguished endpoint, above which the blowup fiber is a projective line, so there is no surface component. Let \(W\) be the strict transform of the actual embedded curve, defined by saturating the total-transform ideal by the two exceptional divisors. Its scheme is pure and locally CM: saturation removes exactly the associated components in those divisors from the pure CI and retains the other primary components. The residual \(E\) linked to \(W\) in \(\Gamma_X\) is likewise locally CM and pure by Peskine--Szpiro linkage. At the generic points of the exceptional lines it agrees with the previous moving endpoint families; by purity their closures are exactly its two disjoint pieces \(E_0,E_\infty\). The strict transform need not be disjoint from either residual exceptional curve. This description keeps their full scheme structures at the special marks. Both \(W\to Z\) and the maps \(W\to R_0,R_\infty\) to the one-center strict transforms are finite, being proper with finite geometric fibers (on each reduced quartic the two projections extend over the endpoints, with unique limit). They are isomorphisms off the corresponding boundary, including the embedded structures. The strict transform is finite flat of rank \(m\) over either pencil, by purity and the degree-one map of each reduced component.

Apply the classical Noether linkage sequence on the smooth threefold \(X\), with the line bundle \(\mathcal O_X(H)\), which need not be ample. See Franco--Kleiman--Lascu, [Gherardelli linkage and complete intersections](https://arxiv.org/abs/math/0003075), Props. 2.1 and 2.3, hypotheses and formula (2.3.1) checked against the paper's accessible HTML text. The sequence is
\[
 0\to\mathcal I_{\Gamma_X}(dH)\to\mathcal I_E(dH)
 \to\omega_W((d-a-b+4)H-D_0-D_\infty)\to0.
\]
For the blowup map, \(\pi_*\mathcal O_X=\mathcal O_{\mathbf P^3}\), \(R^j\pi_*\mathcal O_X=0\) for \(j>0\); this is the standard smooth-center blowup cohomology, here also obtained successively for the two line centers by the projective-line fibers and incidence bundles. Projection formula and the Koszul sequence give \(H^1(\mathcal I_{\Gamma_X}(dH))=0\) and \(H^0(\mathcal I_{\Gamma_X}(dH))=(I_Z)_d\). Consequently the exact **joint recovery** identity is
\[
 \dim(K_{E_0}(d)\cap K_{E_\infty}(d))-\dim(I_Z)_d
 =h^1\!\left(W,\mathcal O_W((a+b-4-d)H+D_0+D_\infty)\right).
\]
Here each \(K\) is the space of global homogeneous forms containing the whole endpoint family, as before; pulling to the other blowup does not change that condition since its center is disjoint from the family. Serre duality on the proper CM curve \(W\) yields the identity. In particular for \(d=a\), joint recovery is equivalent to the vanishing of \(H^1(W,\mathcal L)\), where
\[
 \mathcal L=\mathcal O_W((b-4)H+D_0+D_\infty)
 =\mathcal O_W((b-2)H-P-Q).
\]
This is the joint counterpart of the one-pencil splitting criterion. It has degree \(4b-10\) on each reduced component: \(H\) has degree four, \(P,Q\) have degree one, and each exceptional restriction has degree three. Positive degree on the normalized branches is not sufficient to establish vanishing for the actual curve, since attachments and nilpotent structure matter. This is an exact reformulation, not a universal recovery assertion.

## 8. The additional endpoint removes a specific cohomology subspace

For instance let \(R\) be the one-center strict transform for \(L_\infty\), so \(R\) is the residual family in Section 5. Write \(f:W\to R\) and \(\mathcal L_\infty=\mathcal O_R((b-4)H+D_\infty)\). The other exceptional divisor restricts to an effective Cartier divisor on \(W\), since no associated component lies in it. The canonical injection
\[
 0\to\mathcal L_\infty\to f_*\mathcal L\to T_0\to0
\]
has zero-dimensional cokernel at the other endpoint. For the first inclusion use \(\mathcal O_R\hookrightarrow f_*\mathcal O_W\) (isomorphism on the dense open and purity) and then the Cartier inclusion of \(f^*\mathcal L_\infty\) in \(\mathcal L\). Its cokernel has length \(\ell(f_*\mathcal O_W/\mathcal O_R)+3m\), by the successive quotient sequence, Cartier intersection with the fundamental cycle, and finiteness of \(f\). Since \(f\) is finite, the resulting map gives an exact sequence
\[
 H^0(T_0)\xrightarrow{\partial_0} H^1(R,\mathcal L_\infty)
 \longrightarrow H^1(W,\mathcal L)\to0.
\]
Under the linkage/Serre-duality identifications the dual of this last surjection is the natural inclusion of the joint ambiguity into the one-endpoint ambiguity (the comparison follows from finite duality, or directly from the nested residual ideals on the two blowups). Thus the second endpoint removes exactly the image of a connecting map, not just a number of dimensions guessed from Smith factors. The analogous construction holds exchanging endpoints. The unresolved issue is the rank of this connecting map on the actual residual family; neither its cokernel length nor positivity on the reduced branches determines it. These are applications of ordinary finite-modification and Cartier-divisor exact sequences, not a new general liaison theorem.

## 9. The spectral divisor on the common base

On the joining-line base \(\mathbf P^1_{[s:t]}\times\mathbf P^1_{[S:T]}\), each reduced component maps isomorphically to the \((1,1)\) graph
\[
 v_i tT-u_i sS=0.
\]
The map from the actual \(W\) to this base is finite, since it is so on reduced components. Moreover it factors scheme-theoretically through the weighted spectral divisor
\[
 \Delta_Z=V(\mathcal H_Z(tT,sS)).
\]
At each generic component the corresponding equation is in the maximal ideal of an Artinian local algebra of length \(n_i\); its \(n_i\)-th power vanishes, and purity globalizes the membership. Different curves with the same spectral mark map to the same graph, and nilpotent directions are not recovered from this equation. In particular \(W\) is not presumed to be that divisor. The joint ambiguity is the first cohomology of the finite pushforward of \(\mathcal L\) on \(\Delta_Z\). This is the common geometric object relating the two endpoint reconstruction problems to the homogeneous spectral polynomial; the remaining work is to understand this sheaf and its gluing, not to infer a relation among \(h_j\) from its support alone. Both simultaneous ambient actions lift to this construction. The two-blowup linkage and connecting-map comparison have been independently reconstructed with the actual pure strict transform and its finite modifications retained. No new universal recovery or moment-vanishing result is claimed.


## 10. Spectral presentation and the conductor interpretation

See [Spectral sheaf presentation and the cores of the endpoint ideals](chow_endpoint_spectral_module_and_cores.md). The actual Sylvester cokernel has a canonical quotient obtained by removing its fixed-divisor-supported torsion, and its multiplication maps recover the twist needed here. Huneke--Trung's one-dimensional core theorem identifies the intersection of the moving endpoint plane conditions with the exceptional ideal times the conductor of the corresponding strict-transform ring. The two conductor conditions give the same joint reconstruction space as the simultaneous liaison identity. Both blowup rings satisfy the characteristic relation supplied by the homogeneous spectral polynomial; the actual lattices and their conductors retain the additional embedded information. The precise independent review scope for these core and conductor applications is recorded in that owner.
