# Spectral forgetful maps: dimension, collision strata and limits of the criterion

**Status (2026-11-30):** research account extending the [directional filtration account](chow_spectral_directional_filtration.md). The geometric deductions independently reconstructed during integration are identified in the review scope below. The existing reduced and residual-speciality theorems are inherited reviewed inputs. Work in characteristic zero; Chow forms remain the primary coordinates.

## 1. Which spectral components could violate UM1?

For actual proper degree-\((a,b)\) pairs with entire translated cycle and \(ab=4m\), project the paired Chow form to the monic binary spectral polynomial \(H_\sigma=\prod(A-q_i B)\), with labels counted with multiplicity. Its first coefficient is \(-M_1\). Use the spectral torus modulo common scaling for the marked compactification, and retain the scale when discussing numerical coefficients. The spectral map forgets paired information; distinct curves may share a root.

Let \(W\) be any irreducible component of the closure of the actual spectral image, in the open of nonzero roots. If \(W\) meets the distinct-root open, its generic actual realizations are reduced (every curve has multiplicity one). They are intrinsically torus invariant by purity. The [existing moment theorem](chow_arrangement_moments.md#the-first-moment-theorem) therefore gives \(W\subset V(M_1)\). More precisely the closure of actual spectra on any open with proved vanishing is in that hyperplane; constructibility/density allows restriction to a dense actual open of \(W\). Thus the unknown components lie entirely in the spectral discriminant. This is not a proof that every repeated-cycle spectrum lies in the closure of the reduced image.

Let \(r\) be the number of distinct spectral roots, \(\delta=m-r\). The actual curve multiplicity partition refines the spectral partition, since distinct components can share a spectral value. The [residual-speciality result R-0083](../../results/chow_moment_residual_speciality.md) proves UM1 for a single double or triple curve component with simple companions in every degree in characteristic zero. Its two-double conductor criterion (RS7) holds for \(b=\max(a,b)\ge6\), since \(b-4\ge\lceil7/4\rceil=2\). Consequently every actual spectrum with \(\delta\le2\) has \(M_1=0\) for \(b\ge6\): the only nontrivial actual possibilities are one double, one triple, or two doubles. The deeper collision locus \(\delta\ge3\) is closed and is a finite union of strata of codimension at least three in the ambient nonzero-root spectral space (ordered or unordered, with or without common scaling). Any irreducible component of the closure of the actual image not contained in \(V(M_1)\) lies in this deeper collision locus. This is a consequence of the existing theorem, not a new independent moment argument. For smaller \(b\) the one-double/one-triple statements still apply; do not claim the two-double conclusion without the separate low-degree results.

The [paired endpoint bound](paired_residual_endpoint_bound.md#uniform-consequence-for-small-collision-excess)
also covers \(\delta\le3\) for \(b\ge8\), by controlling the residual
primary pieces when their lengths differ. In this degree range a
component of the actual spectral-image closure with nonzero generic
moment has \(\delta\ge4\), hence ambient collision codimension at least
four. This uses the same refinement from the actual Chow partition to
the spectral partition and closedness of the deeper collision locus.
The [paired conormal refinement](paired_conormal_endpoint_separation.md)
gives vanishing for \(\delta\le e\) whenever \(4b\ge7e+8\).
For \(b\ge9\) this takes the lower bound on possible nonzero-moment
components to ambient collision codimension five.

## 2. Even the reduced spectral image need not be a hypersurface

The [complete spectral-image calculations](chow_realization_moment_separation.md#13-complete-quadric-spectrum-projections-in-degrees-34-and-44) already identify the full centered monic polynomial space with the image in types (3,4) and (4,4), including all allowed repeated root strata. In those cases deleting a labeled root has unique completion by the known moment theorem; this does not independently prove that theorem.

In equal degrees \(d\), every reduced entire translated CI has actual eigenform generators of intrinsic weights \(d,3d\), normalized at the two projection-center vertices, by the existing invariant-generator lemma and center avoidance. Each corresponding weight space has dimension
\[
 N(d)=\#\{(i,j)\in\mathbb Z_{\ge0}^2:3i+4j\le d\}.
\]
For the weight-\(d\) space, the monomials have exponents \(e_0=2e_2+3e_3,\ e_1=d-3e_2-4e_3\); reversal gives the other space. Thus the reduced spectral image has dimension at most \(2(N(d)-1)\), before common scaling. For \(d=6\), \(N(6)=4,\ m=9\), and the bound is six in the nine-dimensional unordered spectral torus (five after common scaling), whereas the centered hyperplane has dimension eight (seven projectively). Hence the distinct-root image in (6,6) cannot dominate a spectral hypersurface. This is an upper bound, not a dimension equality or claim about the nonreduced image. Asymptotically \(N(d)=d^2/24+O(d)\); for equal degrees with \(4\mid d^2\), the gap grows quadratically. It is therefore not appropriate to assume a universal hypersurface geometry.

## 3. A conditional birational characterization, and why it misses collisions

Let \(T_r=(\mathbf G_m)^r/\mathbf G_m\) and \(W\subset T_r\) be an irreducible hypersurface stable under the entire label permutation group, \(r\ge3\). Assume every forget-one projection to \(T_{r-1}\) is dominant and birational. In the Laurent coordinate ring of the quotient take its irreducible equation, homogenize to total degree zero in the \(q_i\), and multiply by a monomial so that each exponent minimum is zero. The degree of each generically finite coordinate deletion is the width of the Newton polytope in that coordinate: over the rational function field of the retained ratios the irreducible equation has that degree after clearing its lowest exponent (Gauss's lemma). Therefore every width is one. The polynomial is homogeneous and multiaffine, and its normalization makes its support invariant under \(S_r\). The only possible action on the polynomial is via a one-dimensional character. The sign character is impossible: an alternating polynomial is divisible by the Vandermonde, which has degree \(r-1>1\) in each variable. Hence the equation is a scalar multiple of an elementary symmetric polynomial \(e_k\), \(1\le k\le r-1\).

Over a trivially valued field, the hypersurface tropicalization is given by the minimum of sums of \(k\) valuations occurring at least twice, or \(w_{(k)}=w_{(k+1)}\). Thus containment of this tropicalization in the first-moment tropical hyperplane forces \(k=1\). Even without the tropical hypothesis every \(e_k\) is nonzero on the small diagonal in characteristic zero. This conditional criterion does not cover components of smaller dimension, components permuted rather than fixed by the label group, or projection to a proper image. For the actual full occurrence space, a hypersurface meeting the distinct-root open is already covered by the reduced theorem, so this is not a new proof of UM1.

On a fixed ordered collision stratum, forgetting a single occurrence of a repeated block is automatically an isomorphism onto the retained-coordinate locus with that partition: an equal coordinate reconstructs the missing one. The small diagonal itself has this property for every deletion. Replace occurrence deletion with deletion of **an entire support block**, retaining its prescribed weight \(n_i\). The natural expected equation is \(\sum n_i q_i=0\), but full permutation invariance of a fixed weighted stratum is not available for unequal weights. The deletion degree-one condition still implies multiaffinity of a hypersurface, not symmetry or the coefficients \(n_i\).

A useful exact separation: even the tropical hyperplane condition together with a linear equation only detects nonzero support coefficients, not their ratios. All \(\sum c_i q_i=0\) for \(c_i\ne0\) have the same tropicalization with trivial coefficient valuations, and the same qualitative birational completion. For a weighted stratum, identification of \(c_i\) with \(n_i\) needs actual algebraic collision compatibility or another source-level input. At \(r=1\) there is no meaningful block-deletion criterion at all. The hypothesis that every repeated stratum is reached by collision of already-centered spectra would supply the desired vanishing but is not known; it must not be smuggled into the proof.

## 4. Exact endpoint-special compactification of the known moment locus

The spectral Losev–Manin space \(\mathrm{LM}_m=\overline M_{0,(1,1,\epsilon^m)}\) has dense torus \(T_m\); its braid fan records chains with blocks of equal leading valuations. The two heavy marks are the spectral pencil's 0 and infinity, not the longitudinal orbit endpoints themselves. Di Rocco–Schaffler, [Families of pointed toric varieties and degenerations](https://arxiv.org/abs/2110.04842), §4, identifies forgetting an extra light point with the universal chain. The closure of the known moment hyperplane is its strict transform under the permutohedral blowdown to \(\mathbf P^{m-1}\). Feichtner–Sturmfels, [Matroid polytopes, nested sets and Bergman fans](https://arxiv.org/abs/math/0411260), identifies the Bergman fan of the represented matroid \(U_{m-1,m}\) and nested-set/wonderful models. In this uniform case the closure is the maximal wonderful model of the coordinate hyperplane arrangement restricted to the moment hyperplane. These are statements about the known hyperplane, not the CI image.

For a boundary retained chain with blocks \(I_1|\cdots|I_s\), with minimum valuation first (dominant, nearest infinity in the chosen convention), write \(S_1\) for the sum of the leading spectral coordinates in the first block. The strict transform's initial equation on a torus stratum is the sum of the entries in its dominant block. Consequently the restricted forget-one map on the moment closure has the following set-theoretic fibers: if \(S_1\ne0\), the omitted label is in the first block with unique coordinate \(-S_1\); if \(S_1=0\), the whole tail from the node just below the first block through the zero endpoint is allowed, including insertions of a new singleton component at nodes or the endpoint. For a one-block retained curve the balanced case is just its zero endpoint (a new tail), not a positive-dimensional fiber. This follows by evaluating the initial equation for each stratum of the universal chain; no assertion about multiplicities of these fibers is needed. Weighted labels use the corresponding weighted leading sum.

The tropical hypersurface has the ordinary minimum-tie condition; its tropical deletion fiber is a unique point for a uniquely minimal retained value, and a ray otherwise. Algebraic completion at a fixed valued configuration depends on the cancellation depth of the retained sum, so its valuation is a single point even when the tropical fiber is a ray. The constant small diagonal has all equal valuations and is invisible to this minimum-tie test.

Compare the [fixed-endpoint tropical forgetful geometry](fixed_endpoint_tropical_forgetful_fibers.md) and [relative spectral limits](relative_tropical_spectral_limits.md). The latter augments the tropical linear representation with the sum section, detecting the moment by the parallelism of two sections on the resolved spectral divisor; this still needs a source constraint forcing that parallelism. The former records the intrinsic-torus and matroid Schubert model, distinct from the LM quotient.

## 5. Reassessment and next question

The full occurrence space and its forgetful maps describe distinct
marks, weighted support blocks and their collisions. The ambient
hypersurface hypothesis already fails for \((6,6)\) reduced spectra.
The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md) gives a weighted two-block image with nonzero first moment.

For individual strata the full paired image, spectral projection and
block-deletion image remain different comparisons. The full Chow factors
and the two endpoint evaluation systems retain data absent from the
spectral projection. Deletion need not preserve realization. The
nilpotent filtration describes further data in individual fibers.

The [discussion record](../../investigations/spectral-forgetful-chat/README.md) preserves the full sequence of research questions and conclusions, including provisional or superseded claims.

## Independent geometric review scope

The integration review independently reconstructed the distinct-spectrum and collision-excess deductions from the stated inherited moment theorems, the equal-degree eigenform dimension bound, the conditional symmetric hypersurface classification and its tropical consequence, and the set-theoretic forgetful fibers on the moment closure in Losev–Manin space. This covers the distinction between occurrence deletion and weighted support-block deletion, including the failure of ordinary tropicalization to recover coefficient ratios. It does not establish smoothing of actual repeated CI cycles, realization-preserving deletion, a hypersurface description of arbitrary actual images, or a source condition forcing weighted balance. The inherited low-degree spectral-image computations and cited compactification theorems retain their own proof owners.
