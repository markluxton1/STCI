# Projected collisions, Gelfand–MacPherson and the CGK comparison

**Status.** November 29, 2026. Established external theorems, elementary applications to the framed Chow configuration, and a candidate negative answer to the natural CGK/Grassmannian Chow-quotient isomorphism. Proof pending independent review; novelty not established. The reason for the comparison is to understand the geometry of projection and forgetting at collisions, not to replace the active UM1 problem with a general compactification problem.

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

## 2. The question from Giansiracusa–Wu and a candidate negative answer

Work over \(\mathbf C\) as in [Giansiracusa–Wu, arXiv:1909.13333](https://arxiv.org/abs/1909.13333), Theorems 1.2–1.3 and §6. Write
\[
 Y_{d,m}=\operatorname{Gr}(d+1,m+d)//_{\rm Ch} S,
\]
where \(S\) has block sizes \((d,1,\ldots,1)\), with \(m\) singleton blocks. Their generalized Gelfand–MacPherson theorem identifies \(Y_{d,m}\) with the quotient of
\(\mathbf P\operatorname{Hom}(\mathbf C^d,\mathbf C^{d+1})\times(\mathbf P^d)^m\)
by \(\mathrm{GL}_{d+1}\), where the first factor parameterizes a framed hyperplane on its full-rank open. The dense configuration quotient is birational to \(T_{d,m}\), the smooth projective CGK compactification of distinct points of \(\mathbf A^d\) modulo translation and homothety. Gallardo–Giansiracusa [arXiv:1509.03608](https://arxiv.org/abs/1509.03608) identify \(T_{d,m}\) with the normalization of the nonreductive Chow quotient for the group fixing the hyperplane pointwise. The question is whether the natural birational map \(T_{d,m}\dashrightarrow Y_{d,m}\) is an isomorphism.

**Candidate proposition.** For \(d\ge2\) and \(m\ge d+3\), this natural birational map does not even extend to a morphism. In particular passing to the normalization of \(Y_{d,m}\) cannot repair it.

**Proof.** By Giansiracusa–Wu Theorem 1.2, projection away from the entire size-\(d\) block defines a morphism
\[
 Y_{d,m}\longrightarrow
 \operatorname{Gr}(d+1,m)//_{\rm Ch}(\mathbf G_m)^m .
\]
By the ordinary Gelfand–MacPherson theorem, on the generic framed-configuration open this forgets the parameterized hyperplane and keeps only the projectivity class of the \(m\) labeled points. The target is projective and separated. It contains the quotient of the generic projective configurations as a dense open.

Choose two ordered general affine configurations \((x_i,y_i)\), \((x_i,y'_i)\) in \(\mathbf A^1\times\mathbf A^{d-1}\), with the same pairwise distinct \(x_i\), that are not projectively equivalent. They exist: take the first \(d+2\) points identical and forming a projective frame, then vary a remaining point in its positive-dimensional affine fiber over \(x_i\). Keep all configurations in the generic quotient open. A projectivity fixing the frame is the identity. For \(d=2,m=5\), an explicit choice of points has \(x_i=0,1,2,3,4\), the first four \(y_i=x_i^2\), and last ordinate \(16\) versus \(17\); all triples are noncollinear and the first four are a frame. If needed use generic choices in this construction so both are in the chosen generic quotient open.

Define two families by \((x_i,t y_i)\) and \((x_i,t y'_i)\). They are morphisms from the affine parameter line to the distinct-affine configuration space and hence to the interior of \(T_{d,m}\), even at \(t=0\), where both are the same distinct collinear configuration. For \(t\ne0\) the projectivity \(\operatorname{diag}(1,1,t^{-1},\ldots,t^{-1})\) identifies each family with its own fixed general projective configuration. The images in the projective configuration quotient are therefore two distinct constant points. The claimed extension would, after composing with block deletion, give two distinct values at the common special point, contrary to separatedness. This also rules out extension to the normalization by composing with normalization's finite morphism. QED.

This disproves the natural extension, not arbitrary abstract isomorphism of the underlying varieties. It does not resolve the other values of \(d,m\) or the general Borel-transfer question. It uses the presence of distinct collinear configurations in the CGK interior, not a collision of actual points. The mechanism is that a projection/forgetting operation degenerates in rank even when the configuration itself does not collide. It is important not to conclude from this that all additional boundary data in \(Y_{d,m}\) have been identified.

## 3. Direct transfer: full Chow collisions and spectral collisions are different

On the interior residual-plane open \(U\subset\mathbf A^2\) take affine coordinates \((p,q)=(1/v,u/v)\) as read from the residual zero-cycle points. The projection \(q:U\to\mathbf A^1\) is smooth. Distinct points in \(U\) can project to a repeated root; FM on \(U\) alone does not resolve the projected collision. There is a precise failure of functoriality of the configuration compactifications:
\[
 U[m]\dashrightarrow \mathbf A^1[m].
\]
On the locus where the projected points are pairwise distinct this is the usual map. It does not extend at an interior configuration with three distinct points having the same projected value.

Indeed choose distinct nonzero \(p_1,p_2,p_3\), a common nonzero \(q_0\), and two triples of distinct scalars \((a_1,a_2,a_3)\), \((a'_1,a'_2,a'_3)\) not equivalent under translation and homothety. The families \((p_i,q_0+t a_i)\) and \((p_i,q_0+t a'_i)\) have the same limit in the distinct locus of \(U[3]\). In the target, the blowup of the small diagonal records the two different projectivized directions \([a_2-a_1:a_3-a_1]\). The pair diagonals for a smooth curve are Cartier, so their blowups do not remove this distinction. Thus the projected FM limits differ. With four labels, take the fourth \(q=-3q_0\) and slopes of the first three summing to zero, e.g. \((1,0,-1)\) and \((1,2,-3)\). The example then lies in the centered locus throughout; choose a fourth nonzero \(p\) and work over a trait (or remove the exceptional parameter values). It establishes a genuine issue for the centered configuration geometry, not an assertion of actual CI realization.

The repair, where projected FM data are needed, is to retain the graph of the projected configuration map. On the distinct full-configuration open \(\operatorname{Conf}_m(U)\), its graph closure is precisely the pullback of \(\mathbf A^1[m]\to(\mathbf A^1)^m\) by \(q^m\): the map \(q^m\) is smooth and its restriction to the distinct full-configuration open is smooth, so the iterated diagonal blowups commute with this flat base change. Equivalently one blows up the pulled-back spectral diagonals, even where the full points are distinct. Over the centered affine spectral locus, the same construction can be restricted by the translation splitting (below), without treating spectral collisions as full collisions. Over the full FM space one can take the main component of the fiber product, i.e. the closure of the common open graph; its smoothness or a minimal simultaneous wonderful model is not asserted.

## 4. Centeredness already extends in the full affine FM model

Let \(V=\mathbf A^d\), and let \(\ell:V\to\mathbf A^1\) be a nonzero linear functional. On ordered configurations the affine mean
\[
 \mu=\frac1m\sum_i\ell(P_i)
\]
defines the centered hypersurface \(B=\mu^{-1}(0)\). Choose \(e\) with \(\ell(e)=1\). Simultaneously translating all points by \(-\mu e\) gives a linear isomorphism \(V^m\simeq\mathbf A^1\times B\). Every partial diagonal is the product of \(\mathbf A^1\) with its intersection with \(B\), because all differences are translation invariant. By the FM iterated blowup construction and flat base change, \(V[m]\simeq\mathbf A^1\times B^{\rm FM}\), where \(B^{\rm FM}\) is the iterated blowup of the centered hyperplane along the corresponding diagonals and their transforms. This also follows by equivariance of the blowdown and translation action. The centered fiber is the closure of centered distinct configurations, is smooth, and has the induced normal-crossing boundary: the FM boundary is invariant under translation, hence has the same product form. The same splitting applies on the line target, and on suitable opens of the original affine configurations via restriction, without global translation invariance of the nonzero coordinate open being necessary. In characteristic zero arbitrary positive weights with nonzero total similarly give a mean and a splitting.

For our arrangement this proves that the **ambient centered locus** has uncomplicated extension across full point collisions in the affine residual-plane FM model. It does not resolve the spectral-to-FM map at projected-only collisions or show that the actual CI locus is dense in that centered fiber. The remaining geometry is which points, relative directions, and embedded CI structures occur in the image of actual realizations. The classical Chow projection and the unique centered completion still constrain only the spectral coordinate; further equations may determine the point on the carrier. Thus the CGK comparison is useful principally for identifying what information a simultaneous compactification has to retain, not for proving the actual CI centroid condition directly.

## References and scope

See [literature connections](../../literature/chow_realization_connections.md#gelfandmacpherson-cgk-and-the-loss-of-projection-data) for the checked theorem numbers and relevant weighted/flag configuration work. Independent reconstruction is needed before promoting the candidate negative answer or the FM applications. The counterexample concerns a natural map of compactifications and is independent of the special quartic; the centered extension and projected-collision comparison transfer directly to our problem.
