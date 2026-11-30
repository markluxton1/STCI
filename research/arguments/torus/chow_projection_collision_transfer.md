# Projected collisions, Gelfand–MacPherson and the CGK comparison

**Status.** November 29, 2026. Established external theorems and applications to the framed Chow configuration, including nonextension of the natural CGK-to-Grassmannian comparison and a birational contraction in the opposite direction. Independent correctness review on November 30 reconstructed Sections 1–4 and the elementary coefficient and recentered-subset maps in Section 5; novelty and publication priority are not established. The reason for the comparison is to understand the geometry of projection and forgetting at collisions, not to replace the active UM1 problem with a general compactification problem.

## 1. The spectral projection is a marked contraction

Use the [residual plane zero-cycle Chow form](chow_section_spectral_geometry.md), with the distinguished projection center \(P=[1:0:0]\) and marks \(E_2=[0:1:0]\), \(E_3=[0:0:1]\). On the general-position open the labeled plane configuration \((P,E_2,E_3,P_1,\ldots,P_m)\), modulo projectivity, is the Gelfand–MacPherson quotient of \(\operatorname{Gr}(3,m+3)\) by the maximal diagonal torus. To see the correspondence, form the matrix with columns representing these points; row operations preserve its row space and rescaling columns preserves the projective points. On the Chow quotients this is Kapranov's Theorem 2.2.4, not just an identification of interiors.

In these coordinates the \(P\)-column is \((1,0,0)^{\mathsf t}\); intersect the row space with the \(P\)-coordinate hyperplane and omit that coordinate. The resulting rank-two row space has columns \((u_i,v_i)^{\mathsf t}\) together with the projected \(E_2,E_3\) marks. Its configuration is the spectral divisor with ordered infinity and zero. Omitting a curve instead projects the row space onto the complement of its column. By Kapranov, Theorem 1.6.6, both operations extend to morphisms of the **generic projective configuration Chow quotients**:
\[
 \operatorname{Gr}(3,m+3)//_{\rm Ch}T
 \longrightarrow \operatorname{Gr}(2,m+2)//_{\rm Ch}T',
 \qquad
 \operatorname{Gr}(3,m+3)//_{\rm Ch}T
 \longrightarrow \operatorname{Gr}(3,m+2)//_{\rm Ch}T'' .
\]
The deletion maps and contraction commute wherever both composites are defined generically, hence on their common Chow quotient by separatedness. Interpret the rank-two quotient as \(\overline M_{0,m+2}\). The projective plane frame consisting of the three ordered noncollinear marks leaves diagonal transformations; the quotient forgets their two scaling parameters. The spectral quotient retains the ordered marks but forgets common scaling. Centeredness is invariant under that scaling, but actual embedded realization and its collisions should be compared with the framed spaces, not identified with these quotients automatically. For generic configurations these residual diagonal transformations are induced by ambient diagonal projectivities preserving the translated family.

## 2. The question from Giansiracusa–Wu and nonextension of the natural map

Work over \(\mathbf C\) as in [Giansiracusa–Wu, arXiv:1909.13333](https://arxiv.org/abs/1909.13333), Theorems 1.2–1.3 and §6. Write
\[
 Y_{d,m}=\operatorname{Gr}(d+1,m+d)//_{\rm Ch} S,
\]
where \(S\) has block sizes \((d,1,\ldots,1)\), with \(m\) singleton blocks. Their generalized Gelfand–MacPherson theorem identifies \(Y_{d,m}\) with the quotient of
\(\mathbf P\operatorname{Hom}(\mathbf C^d,\mathbf C^{d+1})\times(\mathbf P^d)^m\)
by \(\mathrm{GL}_{d+1}\), where the first factor parameterizes a framed hyperplane on its full-rank open. The dense configuration quotient is birational to \(T_{d,m}\), the smooth projective CGK compactification of distinct points of \(\mathbf A^d\) modulo translation and homothety. Gallardo–Giansiracusa [arXiv:1509.03608](https://arxiv.org/abs/1509.03608) identify \(T_{d,m}\) with the normalization of the nonreductive Chow quotient for the group fixing the hyperplane pointwise. The question is whether the natural birational map \(T_{d,m}\dashrightarrow Y_{d,m}\) is an isomorphism.

**Proposition.** For \(d\ge2\) and \(m\ge d+3\), this natural birational map does not even extend to a morphism. In particular passing to the normalization of \(Y_{d,m}\) cannot repair it.

**Proof.** By Giansiracusa–Wu Theorem 1.2, projection away from the entire size-\(d\) block defines a morphism
\[
 Y_{d,m}\longrightarrow
 \operatorname{Gr}(d+1,m)//_{\rm Ch}(\mathbf G_m)^m .
\]
By the ordinary Gelfand–MacPherson theorem, on the generic framed-configuration open this forgets the parameterized hyperplane and keeps only the projectivity class of the \(m\) labeled points. The target is projective and separated. It contains the quotient of the generic projective configurations as a dense open.

Choose two ordered general affine configurations \((x_i,y_i)\), \((x_i,y'_i)\) in \(\mathbf A^1\times\mathbf A^{d-1}\), with the same pairwise distinct \(x_i\), that are not projectively equivalent. They exist: take the first \(d+2\) points identical and forming a projective frame, then vary a remaining point in its positive-dimensional affine fiber over \(x_i\). Keep all configurations in the generic quotient open. A projectivity fixing the frame is the identity. For \(d=2,m=5\), an explicit choice of points has \(x_i=0,1,2,3,4\), the first four \(y_i=x_i^2\), and last ordinate \(16\) versus \(17\); all triples are noncollinear and the first four are a frame. If needed use generic choices in this construction so both are in the chosen generic quotient open.

Define two families by \((x_i,t y_i)\) and \((x_i,t y'_i)\). They are morphisms from the affine parameter line to the distinct-affine configuration space and hence to the interior of \(T_{d,m}\), even at \(t=0\), where both are the same distinct collinear configuration. For \(t\ne0\) the projectivity \(\operatorname{diag}(1,1,t^{-1},\ldots,t^{-1})\) identifies each family with its own fixed general projective configuration. The images in the projective configuration quotient are therefore two distinct constant points. The claimed extension would, after composing with block deletion, give two distinct values at the common special point, contrary to separatedness. This also rules out extension to the normalization by composing with normalization's finite morphism. QED.

This disproves the natural extension, not arbitrary abstract isomorphism of the underlying varieties. It does not resolve the other values of \(d,m\) or the general Borel-transfer question. It uses the presence of distinct collinear configurations in the CGK interior, not a collision of actual points. The mechanism is that a projection/forgetting operation degenerates in rank even when the configuration itself does not collide. It is important not to conclude from this that all additional boundary data in \(Y_{d,m}\) have been identified.

### A positive replacement: a birational contraction to CGK

**Opposite-direction contraction (independently reconstructed; priority not established).** For \(d\ge1,m\ge2\) over \(\mathbf C\), the natural birational comparison extends in the opposite direction:
\[
 Y_{d,m}\longrightarrow T_{d,m}.
\]
It is proper birational, compatible with forgetting labels, and not an isomorphism in the range of the preceding nonextension argument. The proof uses Kapranov's [Theorem 0.4.3](https://arxiv.org/abs/alg-geom/9210002) (Chow quotient maps to every nondegenerate reductive GIT quotient), Giansiracusa–Wu Theorem 1.2 (block deletion), and the defining FM graph closure/CGK deepest fiber. These inputs were checked in primary texts. No new general Borel-transfer theorem is required.

Let \(V=k^d\) and \(W_J=V^J/V_{\rm diag}\) for any subset \(J\) of at least two labels. The usual affine FM graph construction identifies \(T_{d,m}\) with the reduced closure of the map sending a distinct affine configuration modulo translation and homothety to all its projective shapes \([P_i]_{i\in J}\in\mathbf P(W_J)\). Indeed the blowup of each linear diagonal is the graph of the corresponding projective difference map. In the FM product of these blowups the deepest fixed-origin fiber embeds as a closed subvariety of the product of the projective difference spaces. Scaling a distinct configuration to the origin realizes its shape tuple there. The dense one-screen locus of the smooth irreducible CGK fiber consists of precisely these tuples, so its image is their closure. This uses the original FM graph definition and [CGK](https://arxiv.org/abs/math/0505296), §3.1 and Theorem 3.3.1.

We construct a morphism \(Y_{d,m}\to\mathbf P(W_{[m]})\) by a single GIT linearization. Put \(L=2m-1\). In the Plücker coordinate ring of \(\operatorname{Gr}(d+1,d+m)\) take the degree-\(L\) linearization with block weight \(dL-1\) and weight 2 for each singleton (total \((d+1)L\)). Divide by the ineffective scalar torus. This is an interior weight of the projected hypersimplex: each singleton normalized weight \(2/L\) lies strictly between 0 and 1, and the block weight \(d-1/L\) is strictly between its allowable extremes. Hence generic full-support points are stable for the effective torus and Kapranov's theorem applies.

On the dense matrix slice with hyperplane columns \(\binom{I_d}{0}\) and point columns \(\binom{P_i}{1}\), a Plücker minor using \(k\) singleton columns is, up to sign, a homogeneous translation-invariant determinant of degree \(k-1\) in the affine points. The minors using all \(d\) hyperplane columns and one singleton, denoted \(D_i\), evaluate to 1. Minors replacing one hyperplane column by a second singleton are the components of \(P_i-P_j\), up to signs. Every monomial of degree \(NL\) and weight \(N(dL-1,2,\ldots,2)\) therefore restricts to a degree-\(N\) polynomial in the differences: its total deficit in hyperplane columns is exactly \(N\). Plücker generators span the homogeneous ring, and restricting a semi-invariant to the slice is injective, since row operations and block scaling saturate a dense open (the fixed degree accounts for row determinants). Conversely every linear difference occurs in degree one of this regraded invariant ring: multiply its minor by \(D_i D_j\prod_{\ell\notin\{i,j\}}D_\ell^2\). This has degree \(2m-1\), each singleton weight 2, and block weight \(dL-1\). Products span all homogeneous polynomials on \(W_{[m]}\). Consequently the regraded invariant ring is precisely \(\operatorname{Sym}(W_{[m]}^\vee)\), and the GIT quotient is \(\mathbf P(W_{[m]})\). The generic map is the affine shape projection.

Block deletion followed by the same GIT construction for every \(J\) now gives a morphism from \(Y_{d,m}\) into the product of all shape spaces. Its image is exactly the CGK graph closure: the generic maps agree, the source is proper and irreducible, and its reduced image is that closure. The morphism factors through the closed reduced CGK variety since the source is reduced. It is birational on generic configurations, and compatible with deletion by equality on the dense open and separatedness. Independent correctness review reconstructed the GIT invariant ring, checked the nondegenerate-linearization hypothesis against Kapranov and the block-deletion hypothesis against Giansiracusa–Wu, and identified the subset-shape closure with the CGK deepest FM fiber. For \(d=1\) the original equality is already Kapranov's theorem, \(T_{1,m}=\overline M_{0,m+1}\). For higher \(d\), characterizing the fibers of the contraction and its equality range is a nontrivial follow-up, not resolved by the proof. The new point is that the block-torus Chow quotient appears to refine, rather than coincide with, the CGK screen compactification. The 2018 nonreductive normalization theorem remains a different established equality. Targeted searches did not establish priority for the contraction.

## 3. Direct transfer: full Chow collisions and spectral collisions are different

Use the residual-plane interior \(S^\circ=\{[w:u:v]:wuv\ne0\}\subset\mathbf P^2\) and the spectral line interior \(P^\circ=\{[u:v]:uv\ne0\}\subset\mathbf P^1\), with smooth projection \(\pi_{\rm sp}([w:u:v])=[u:v]\). The projected pair diagonal has homogeneous equation \(u_i v_j-u_j v_i=0\); a full diagonal also requires \(w_i v_j-w_j v_i=w_i u_j-w_j u_i=0\). Distinct full marks can project to coincident spectral marks. FM on \(S^\circ\) alone does not resolve the projected collision: the rational map
\[
 S^\circ[m]\dashrightarrow P^\circ[m]
\]
does not extend at an interior configuration with three distinct full points having the same projected value.

Indeed choose distinct nonzero \(w_1,w_2,w_3\) and nonzero homogeneous spectral representative \([u_0:v_0]\in P^\circ\). For triples of distinct scalars \((a_i)\) and \((a_i')\) not equivalent under translation and homothety, the families
\[
 [w_i:u_0+\tau a_i:v_0],\qquad [w_i:u_0+\tau a_i':v_0]
\]
have the same limit at \(\tau=0\) in the distinct locus of \(S^\circ[3]\). The leading terms of the spectral brackets are \(\tau v_0(a_i-a_j)\) and \(\tau v_0(a_i'-a_j')\). The blowup of the small diagonal in the target records the two distinct projective normal directions \([a_2-a_1:a_3-a_1]\) and \([a_2'-a_1':a_3'-a_1']\). The pair diagonals for a smooth curve are Cartier, so their blowups do not remove this distinction. With four labels choose \([w_4:-3u_0:v_0]\) and triples with zero sum, e.g. \((1,0,-1)\) and \((1,2,-3)\). The homogeneous first coefficient \(h_1\) is zero throughout, by the product formula. These are homogeneous one-parameter families over a trait (or remove the exceptional parameter values); the first three full marks remain distinct. This establishes a genuine issue for the centered configuration geometry, not an assertion of actual CI realization.

The repair, where projected FM data are needed, is to retain the graph of the projected configuration map. On the distinct full-configuration open \(\operatorname{Conf}_m(S^\circ)\), its graph closure is precisely the pullback of \(P^\circ[m]\to(P^\circ)^m\) by \(\pi_{\rm sp}^m\): this map restricted to the distinct full-configuration open is smooth, so the iterated diagonal blowups commute with flat base change. Equivalently one blows up the pulled-back spectral diagonals even where the full points are distinct. The centered locus is \(h_1=0\); the affine translation splitting below explains its geometry on the finite spectral chart, without treating spectral collisions as full collisions. Over the full FM space one can take the main component of the fiber product, i.e. the closure of the common open graph; its smoothness or a minimal simultaneous wonderful model is not asserted. This construction is equivariant under the simultaneous ambient actions and restricts to their interior quotients. 

## 4. Centeredness already extends in the full affine FM model

The following is an existing affine-configuration theorem, not a new global coordinate convention. For transfer to the quartic program, use the finite spectral chart of the homogeneous space: the centered hypersurface is the restriction of \(h_1=0\), where \(h_1=-\sum_i u_i\prod_{k\ne i}v_k\) for marked occurrences. The corresponding affine mean and translation splitting are chart descriptions, not symmetries of the projective CI realization problem. The full homogeneous spectral coefficient map is \((\mathbf P^1)^m\to\mathbf P H^0(\mathbf P^1,\mathcal O(m))\) by factor multiplication; it is the usual finite symmetric quotient. The homogeneous first-coefficient equation and simultaneous scaling actions remain primary. See [homogeneous Chow and Plücker geometry](chow_section_spectral_geometry.md#homogeneous-intrinsic-invariants-and-the-classical-chow-factor).

Let \(V=\mathbf A^d\), and let \(\ell:V\to\mathbf A^1\) be a nonzero linear functional. On ordered configurations the affine mean
\[
 \mu=\frac1m\sum_i\ell(P_i)
\]
defines the centered hypersurface \(B=\mu^{-1}(0)\). Choose \(e\) with \(\ell(e)=1\). Simultaneously translating all points by \(-\mu e\) gives a linear isomorphism \(V^m\simeq\mathbf A^1\times B\). Every partial diagonal is the product of \(\mathbf A^1\) with its intersection with \(B\), because all differences are translation invariant. By the FM iterated blowup construction and flat base change, \(V[m]\simeq\mathbf A^1\times B^{\rm FM}\), where \(B^{\rm FM}\) is the iterated blowup of the centered hyperplane along the corresponding diagonals and their transforms. This also follows by equivariance of the blowdown and translation action. The centered fiber is the closure of centered distinct configurations, is smooth, and has the induced normal-crossing boundary: the FM boundary is invariant under translation, hence has the same product form. The same splitting applies on the line target, and on suitable opens of the original affine configurations via restriction, without global translation invariance of the nonzero coordinate open being necessary. In characteristic zero arbitrary positive weights with nonzero total similarly give a mean and a splitting.

For our arrangement this proves that the **ambient centered locus** has uncomplicated extension across full point collisions in the affine residual-plane FM model. It does not resolve the spectral-to-FM map at projected-only collisions or show that the actual CI locus is dense in that centered fiber. The remaining geometry is which points, relative directions, and embedded CI structures occur in the image of actual realizations. The classical Chow projection and the unique centered completion still constrain only the spectral coordinate; further equations may determine the point on the carrier. Thus the CGK comparison is useful principally for identifying what information a simultaneous compactification has to retain, not for proving the actual CI centroid condition directly.

## 5. All spectral coefficients and Keel–Tevelev

Write \(V_m=\{\sum r_i=0\}\subset k^m\) and \(B_m=\{(p_i,q_i)_{i=1}^m:\sum q_i=0\}\subset(\mathbf A^2)^m\). Thus \(B_m\) denotes the ambient centered locus, not actual realizability. The full coefficient map factors through the trivial affine bundle of ordered spectral roots followed by the finite symmetric quotient. In characteristic zero the fundamental theorem of symmetric polynomials and the freeness theorem for the symmetric-group reflection representation give \(k[q_1,\ldots,q_m]\) finite free of rank \(m!\) over \(k[e_1,\ldots,e_m]\); it is étale off the discriminant. With \(\mu=e_1/m,\ r_i=q_i-\mu\), the translation decomposition is equivariant for permutations, and
\[
 H(T)=\widetilde H(T-\mu),\qquad
 (\mathbf A^2)^m\simeq\mathbf A^1\times B_m
 \longrightarrow \mathbf A^1\times(V_m/\mathfrak S_m),
 \quad (\mu,\mathbf p,\mathbf r)\longmapsto(\mu,[\mathbf r]).
\]
Here \(V_m/\mathfrak S_m=\operatorname{Spec}k[e_2(\mathbf r),\ldots,e_m(\mathbf r)]\). Thus the mean factor is still trivial, but the full map is not a trivial bundle; the finite root-ordering sheets ramify at repeated roots. On the marked side its geometric fibers over distinct roots are \(m!\) copies of affine \(m\)-space in the ambient model. This is the classical coefficient quotient, not a new invariant-theory theorem.

For \(m\ge3\), the distinct-root open of \(\mathbf P(V_m)\) is exactly \(M_{0,m+1}\), with infinity distinguished: divide affine configurations by translation (center them) and homothety. Kapranov's \(\psi_\infty\) blowdown from \(\overline M_{0,m+1}=T_{1,m}\) is the wonderful model of the projectivized braid arrangement, with target \(\mathbf P(V_m)\). It is equivariant under permutations of the \(m\) roots. Taking symmetric invariants gives
\[
 \overline M_{0,m+1}/\mathfrak S_m\longrightarrow
 \mathbf P(V_m)/\mathfrak S_m=\mathbf P(2,\ldots,m),
\]
a proper birational morphism. In the actual translated-family interior restrict to \(e_m\ne0\). For distinct roots this open remembers the distinguished zero as the centroid mark, an open of the centered locus in \(M_{0,m+2}\) identified by forgetting zero with the corresponding open of \(M_{0,m+1}\). Arbitrary translations are not symmetries of actual CI realizations in the fixed spectral pencil; the centroid normalization here describes shapes.

The exact connection to forgetful maps is recentered deletion. For \(I\subset[m]\) with \(|I|\ge2\), set
\[
 d_I:V_m\to V_I,\qquad
 (r_i)\longmapsto(r_i-|I|^{-1}\sum_{j\in I}r_j)_{i\in I}.
\]
On projectivization these are linear projections, undefined where all retained roots coincide. They extend on the stable-curve model by forgetting the complement (retaining infinity), then applying the Kapranov map for infinity. This also gives the projective subset shape maps of CGK in rank one. Centering a retained subset is different from preserving its original marked origin; the latter is the operation used in the unique centered *completion* problem. For example, deleting label \(j\) from a centered configuration shifts every surviving coordinate by \(r_j/(m-1)\) when recentering.

[Keel–Tevelev, Equations for the stable rational curve space](https://arxiv.org/abs/math/0507093), Theorems 1.1–1.2 (characteristic zero), proves that the log-canonical embedding of \(\overline M_{0,n}\) factors through a product \(\mathbf P^1\times\cdots\times\mathbf P^{n-3}\) for each flag of subsets of marking labels. The sum of the corresponding Segre ideals cuts out the log-canonical image scheme-theoretically; its ideal is generated by quadrics of rank at most four and its coordinate ring is Koszul. These factors involve cotangent-line maps on successive forgetful spaces (the distinguished marking need not be the same in each factor). The all-subsets shape maps above share the same standard representation/difference-space geometry, but are not literally every factor of the Keel–Tevelev embedding with a fixed infinity. For explicit multiprojective equations use [Gillespie–Griffin–Levinson](https://arxiv.org/abs/2209.06688), proving Monin–Rana's determinantal equations scheme-theoretically. Thus boundary compatibility for the *ambient* stable spectral configuration is established; a comparable result for a sublocus of actual CI arrangements requires identifying its extra incidence equations and their behavior under forgetting. The Keel–Tevelev theorem does not imply that arbitrary realization loci are recovered by intersections of their forgetful inverse images. The useful question is which relations on spectral coefficients and which full Chow incidence conditions are compatible with these subset maps and survive the collision boundary.

## References and scope

See [literature connections](../../literature/chow_realization_connections.md#gelfandmacpherson-cgk-and-the-loss-of-projection-data) for the checked theorem numbers and relevant weighted/flag configuration work. The independent correctness review covers the nonextension, opposite-direction contraction, projected-collision counterexample, smooth-base-change graph construction and affine centered FM splitting. It does not identify the contraction fibers, settle priority, or establish an extension of actual CI realization loci. The counterexample concerns a natural map of compactifications and is independent of the special quartic; the centered extension and projected-collision comparison transfer directly to our problem.
