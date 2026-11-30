# Part III — nilpotent flags, the redirect, and spectral forgetful maps

[Conversation index](README.md) · [Part II](02-symplectic-directions.md)

Reconstructed chronological dialogue, 2026-11-30. The bundle and multiplication calculations below remain provisional; the final redirection is a research decision, not a theorem that these routes can never prove UM1.

## Turn 11

**User:** Ok. Let's continue the recommended investigation from this last chat

**Assistant:** Let \(\widetilde S=\operatorname{Bl}_0\mathbf A^2_{z,w}\) with exceptional divisor \(D\simeq\mathbf P^1\); pull back the finite free CI algebra \(\widetilde E\). In the sole-support hypothetical case \(m[C_0]\), the rank-four orbit algebra \(\mathcal R\) is the pullback of the tautological family from the \(A_3\) resolution. There is a canonical surjection \(\widetilde E\twoheadrightarrow\mathcal R\), because the original CI equations vanish on the generic reduced orbit and the orbit algebra is flat. Its kernel \(\mathcal F^1\) is exactly the saturated extension of the generic nilradical. No further flattening is necessary for this layer.

On \(D\), the orbit ideals are
\[
 J_{[r:s]}=(xy,sx^2-ry^2,x^3,y^3)
\]
including the special endpoints. The graded pieces are \(\mathcal O_D\), \(\mathcal O_D^{\oplus2}\), \(\mathcal O_D(1)\) in degrees zero, one and two, respectively. In degree two the moving relation has bundle \(\mathcal O_D(-1)\) inside the constant two-dimensional space spanned by \(x^2,y^2\). Thus
\[
 \mathcal R|_D\simeq\mathcal O_D^{3}\oplus\mathcal O_D(1).
\]
This is the restriction of the tautological McKay bundle to the middle exceptional curve. Since \(\widetilde E|_D=B\otimes\mathcal O_D\), the first layer has
\[
 \mathcal F^1|_D\simeq\mathcal O_D^{4m-5}\oplus\mathcal O_D(-1).
\]
The relative Gorenstein pairing (trivialize the relative dualizing line using the fixed equations) identifies \(\mathcal S=\operatorname{Ann}(\mathcal F^1)\) with \(\mathcal R^\vee\), so
\[
 \mathcal S|_D\simeq\mathcal O_D^{3}\oplus\mathcal O_D(-1).
\]
If the generic transverse algebra is curvilinear, \(\mathcal S=\mathcal F^{m-1}\), the last saturated layer.

Every \(\mathcal F^j=\widetilde E\cap N_K^j\) is a saturated submodule of a vector bundle on a smooth surface, hence reflexive and locally free. Its successive quotient need not be locally free. The opposite annihilator filtration \(\mathcal A^j=\operatorname{Ann}(\mathcal F^j)\) is related by the Gorenstein pairing. If the generic associated graded is Gorenstein, \((\mathcal F^j)^\perp=\mathcal F^{\ell-j}\); the equality follows on the generic fiber and extends by saturation. Otherwise the discrepancy contains more information. Iarrobino's symmetric decomposition of Artin local Gorenstein Hilbert functions uses powers of the maximal ideal and their annihilators and gives an established model for the relative intermediate-layer problem.

There must be a degeneration of the layer structure even in the generically curvilinear case. One might hope the layers extend as invertible \(\mathcal R\)-modules and multiplication gives tensor powers of the first layer. On the exceptional curve an invertible \(\mathcal R|_D\)-module \(\mathcal L\) has
\[
 \deg_D\mathcal L=1+4\deg_D\mathcal L_{\rm red}.
\]
Here reduction means tensor with the augmentation \(\mathcal R|_D\to\mathcal O_D\), and the augmentation filtration computes the degree. The final layer has degree \(-1\), not congruent to \(1\bmod4\). Thus the hoped-for invertible layer model fails; the endpoint orbit fibers are themselves non-Gorenstein, with two-dimensional socles.

Test with an actual balanced arrangement:
\[
 f=x^4-z^3w,\quad g=y^4-zw^3,\quad
 F=f^2,\quad G=g^2+z^3xf .
\]
This is a sign-breaking CI, four translates each of multiplicity four; the generic transverse algebras are curvilinear and \(M_1=0\). The proposed saturated flag has layers \((f,g)\supset(f)\supset(fg)\supset0\) below the whole algebra. They have free successive quotients over the projection base in this control. Multiplication degenerates by \(g^2=-z^3xf\); in particular (up to the generator's grading shift)
\[
 \frac{\mathcal F^2}{(\mathcal F^1)^2}
 \simeq k[z,w,x,y]/(f,g,z^3x).
\]
This gives an actual multiplication defect with moment zero. Thus neither flag flatness nor existence of multiplication defects alone distinguishes the conjecturally impossible cycles. The next suggested maps were
\[
 \operatorname{Sym}_{\mathcal R}^j(\mathcal F^1/\mathcal F^2)
 \longrightarrow\mathcal F^j/\mathcal F^{j+1}
\]
and their comparison with the opposite annihilator filtration. Their kernels, cokernels, determinant divisors and duality relations might encode more, but no implication for the pairing was shown. Novelty relative to the existing normal-filtration literature not established.

## Turn 12

**User:** I'm not sure I follow but it seems like you're saying this is a dead end to showing that a CI, or any arrangement that's a limit of a CI, has M_1 = 0

**Assistant:** Yes: diminishing returns for the nilpotent filtration as a proof of moment zero. \(M_1\) is a cycle invariant and we were increasingly studying scheme structures forgotten by Chow. The geometric restrictions are genuine but also occur in actual zero-moment arrangements; no mechanism connects them to the value of the moment. That is not a proof that such a connection is impossible.

Retain the exact spectral and symplectic interpretations
\[
 M_1=\operatorname{Tr}(\mathsf Q),\qquad
 \Phi^*\omega=2M_1\,dz\wedge dw
\]
with \(\mathsf Q\) on the degree-one generic fiber in the first identity (the degree-four fiber trace is \(4M_1\)). Redirect to the Chow image:
\[
 \overline{\operatorname{Chow}(\mathscr{CI}^{\rm arr}_{a,b})}
 \subseteq V(M_1)\subseteq\operatorname{Sym}^m(\mathcal B)
\]
is the desired inclusion, still unproved for arbitrary actual pairs. Once it holds for actual entire translated-cycle CIs, it holds for their Chow limits; no control of limiting embedded structures needed. Limits of arbitrary CIs outside that locus need a separate argument.

Return to birational geometry of Chow configuration spaces: forgetful maps and fibers, compactification distinguishing the two endpoints, first-moment hyperplane and tropical balancing. Park nilpotent filtration work as a resource about realization fibers, not the next active line.

## Turn 13

**User:** Let's try it

**Assistant:** Use the spectral endpoint-special compactification \(\overline L_m=\overline M_{0,(1,1,\varepsilon^m)}\), Losev–Manin. Its dense torus parametrizes \([q_1:\cdots:q_m]\in(\mathbf G_m)^m/\mathbf G_m\), allowing moving-mark collisions and distinguishing 0 and infinity. The toric blowdown \(\pi_m:\overline L_m\to\mathbf P^{m-1}\) identifies the closure of the moment locus with the strict transform of \(H_m=V(\sum q_i)\). Feichtner–Sturmfels' [Matroid polytopes, nested sets and Bergman fans](https://arxiv.org/abs/math/0411260) provides the uniform matroid \(U_{m-1,m}\) and the maximal wonderful model of the coordinate hyperplane arrangement restricted to \(H_m\).

The forget-one morphism \(f_i:\overline L_m\to\overline L_{m-1}\) is the universal chain (Di Rocco–Schaffler). On the dense torus the moment locus gives the unique completion \(q_i=-\sum_{j\ne i}q_j\), so the restricted map is birational. A boundary retained chain has blocks \(I_1|\cdots|I_r\) with dominant block \(I_1\) nearest infinity. If \(S_1=\sum_{j\in I_1}q_j^{\rm lead}\ne0\), the missing point must be on the dominant component at the unique coordinate \(-S_1\). If \(S_1=0\), it can be anywhere on the tail below the dominant component, including the nodes and zero endpoint. This follows from the initial hyperplane equation, linear on the dominant block and independent of the smaller blocks. Positive-dimensional exceptional fibers, when the tail has components, detect partial balance.

Proposed general criterion: an irreducible permutation-invariant hypersurface \(W\) in the projective spectral torus, with \(m\ge3\), all of whose forget-one maps are birational onto the full retained torus, is given by \(e_k(q_1,\ldots,q_m)=0\) for some elementary symmetric polynomial. Indeed forgetting degree one implies coordinate width one, so after monomial normalization the equation is multiaffine; homogeneity and symmetry force \(e_k\). (The later proof explicitly excludes the sign character by Vandermonde divisibility.) The possibilities range from \(e_1=0\), trace zero, to \(e_{m-1}=0\), reciprocal trace zero. Tropicalization distinguishes them:
\[
 \operatorname{Trop}(H_m)=\{[w_i]:\min_i w_i\text{ attained at least twice}\},\qquad
 \operatorname{Trop}(V(e_k))=\{w_{(k)}=w_{(k+1)}\}.
\]
If the spectral image is an irreducible symmetric hypersurface, the maps are generically birational, and no tropical vector has a unique minimum, the criterion would force \(k=1\). But none of those hypotheses is known for arbitrary CI spectral images; lower-dimensional strata need separate treatment. Investigate actual degrees of the forgetful maps. The reduced quartic case has unique spectral completion, but it may simply be reflecting the known moment identity.

## Turn 14

**User:** let's do that and then put this whole chat in the repo so that we don't lose it

**Assistant (current follow-up, full analysis in the linked owner):** The proposed generic forgetfulness criterion does not reach the unknown cases. For an irreducible component \(W\) of the actual spectral image closure, if \(W\) meets the distinct-root locus, its dense distinct-root realizations are reduced by purity and already satisfy UM1. Any component not contained in the moment hyperplane is contained in the spectral discriminant.

In fact, for \(b=\max(a,b)\ge6\), the existing single-double, single-triple, and two-double residual-speciality criteria cover every spectral partition of collision excess \(\delta=m-r\le2\), where \(r\) is the number of distinct roots. Actual curve multiplicities refine the spectral partition. Thus any nonzero-moment component of the spectral closure has ambient codimension at least three. This is an immediate consequence of the existing theorem, not a new source constraint.

Even the reduced spectral image need not be a hypersurface: in equal degree \(d\), the two intrinsic weight spaces for reduced actual generators have dimensions \(N(d)=\#\{(i,j)\ge0:3i+4j\le d\}\), so the reduced spectral image has dimension at most \(2(N(d)-1)\). At \(d=6\), \(m=9\), the upper bound is six before scaling, versus the eight-dimensional centered hyperplane; after scaling five versus seven. The established (3,4) and (4,4) images do fill the centered polynomial space, but cannot be extrapolated.

Forgetting a repeated occurrence is birational onto its image for a trivial reason: another copy determines it. Even the forbidden small diagonal enjoys this property for every deletion. The meaningful deletion removes a whole distinct support block with multiplicity \(n_i\). Weighted balance predicts \(q_i=-\sum_{j\ne i}n_jq_j/n_i\), but for unequal weights the fixed stratum lacks full permutation symmetry and ordinary tropicalization cannot recover the weights in a linear equation. There is no block-deletion test on the singleton stratum itself. The existing fixed-endpoint and relative tropical branches also demonstrate that ordinary cycle tropicalization forgets moment data; augmenting with the sum section detects the moment but does not force its vanishing.

The next geometric investigation should compare actual repeated weighted support-block images and their collision specializations using the full paired Chow factors and endpoint evaluation systems, rather than attempt universal degree-one forgetfulness of the generic full occurrence space. Establishing a source-compatible collision closure or a weighted source equation would be new; assuming repeated spectra can be smoothed to centered spectra would be circular. The directional filtration is parked as a complementary resource. The new owner [spectral forgetful collision strata](../../arguments/torus/spectral_forgetful_collision_strata.md) includes the precise criterion, dimensional calculation, established literature and limitations. The existing draft PR #184 is updated, not merged.
