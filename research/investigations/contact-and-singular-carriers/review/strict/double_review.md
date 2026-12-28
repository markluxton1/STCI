# Independent verification of the two double-plane arguments

24 December 2026. I checked [the cluster bound](../../exceptional/double_plane_clusters.md) at `950ac64bd63c6b65464dd70d43c1abb2cf8f4401` and [the marked contraction](../../exceptional/double_attachment.md) at `1e4e1fdeba2e1d0f12810ff91fcb68367283a22f` against the preceding [rank](review.md) and [ramification](ramification_review.md) proofs. Both pass at their stated hypotheses.

## Exact scope

Start from a proper actual pair of equal degree \(a\le4e\), minimum normal order \(e\ge2\), sole reduced support the fixed rational quartic in characteristic zero, and full generic ordinary normal initial ideal a binary complete intersection \((e,e+n)\). With reduced horizontal divisor \(D\), there must be a repeated common multiplier fiber. Some repeated common fiber must have fewer than \(e\) distinct horizontal directions or have both next coefficients identically zero. The next coefficients are the actual coefficients after common-order division. The proof leaves arbitrary nonsimple attachments over repeated common fibers open. Simple common fibers can have arbitrary ramification, and no minimum multiplicity of the local Cartier index is imposed. The proof never assumes integral \(w/\alpha\) on a repeated fiber.

## The analytic double plane

The adjunction generator and normality identify holomorphic two-forms on the punctured surface with coefficients \(P+uR\) extending across the origin. The \(uR\) contribution is integrable. The remaining test on the base is \(|P|^2/|\Delta|\). This computes geometric genus by the local square-integrable quotient, as stated by [Fulger §2.1](https://www.numdam.org/item/10.5802/aif.2815.pdf#page=37), citing Yau. The quotient can also be recovered by resolving the germ and using relative duality with Grauert–Riemenschneider vanishing. The analysis is local at the singularity, with no boundary growth condition on a fixed neighborhood.

On the split base \(z=t^M\), the graph centers on the consecutive exceptional curves never coincide with older crossings. A new exponent \(2h+2-d\) is zero for even \(d\) and one for odd \(d\). Previous nonnegative exponents can be dropped in a sufficient integrability test. Dividing only after the required vanishing gives a linear map at each stage on the kernel of all earlier conditions. Preserving those conditions under multiplication gives the ideal property. Thus dependent conditions do not invalidate the upper bound on colength.

The full system of occupied centers and orders is invariant under \(t\mapsto\zeta t\). Finite-group averaging represents each quotient character by the same character before taking the quotient. With the pullback action using \(\zeta t\), character \(j\) is represented by \(t^j R_0\), \(R_0=\mathbf C\{y,t^M\}\). Multiplication by \(t\) surjects from character \(j\) to \(j+1\) for \(j<M-1\). The necessary Jacobian power sends base coefficients to character \(M-1\), of smallest dimension. Its vanishing in the quotient suffices for integrability, giving \(p_g\le\dim Q_{M-1}\le\operatorname{length}(Q)/M\). This handles nonfree orbits of centers and the case of unequal character dimensions. The number of successive occupied levels equals the length in contact depth times \(M\). Hence (14) follows.

The polar identity is valid for a reduced branch and finite projection in the displayed coordinate. The [negative index formula](https://arxiv.org/pdf/2612.26121#page=6) applies to the isolated hypersurface. In the norm argument \(l\ge b\) follows by setting \(z=0\). The two factors have equal Gauss valuations below \(a/2\), and each center lies on one of them. Their slopes are equal and positive at all retained noncritical levels. Grouping the centers with the same inverse depth counts each cluster once, and root counts in the norm identity give even size \(d\). All omitted parts are nonnegative after subtracting the upper bound for \(2p_g\). Both inequalities of (13) then follow, including the integer step for \(d=2\).

**Attribution.** Double-plane resolution and the adjoint ideal are established methods, for example [Calabri and Ferraro §14](https://arxiv.org/pdf/math/9911183#page=25). I found no basis for a priority assertion about the contact-integral inequality or the norm bounds. This review checks the supplied proof and makes no claim of novelty.

[Exact controls](double_plane_clusters_check.py) and [their log](double_plane_clusters_check.txt) include 442 one-level covers, independent matrix ranks for five two-level cluster examples with nontrivial characters, and four Chebyshev norms. For \(y^6-z^5\) the six dimensions are \(3,3,3,3,2,1\), illustrating why the choice of character matters.

## The marked contraction

The preparation map has bounded invertible linearization in the specified convergent series algebra. Matching the constant term by \(1/U_0\), the linear term by \(T\), and then dividing by \(T^2\) gives its bounded inverse. The subsequent unit change preserves both marked curves. I checked both projective charts and the perturbed formulas directly. No extra singularity appears over the origin because the finite-chart derivative in \(z\) is \(T^2\) on the exceptional line and is a unit at infinity. The origin of the contracted double plane is isolated after shrinking by properness and the isomorphism off that point. Its branch is reduced since a repeated factor would give a curve of singularities.

The extended maximal ideal is exactly \((y,z)\), cutting the reduced exceptional line even at the given singularity. The successive quotients are generated by the base monomials. As quotients of sums of \(\mathcal O_{\mathbf P^1}\) they have zero \(H^1\), including any supported torsion. Formal functions applies to the proper analytic contraction and coherent sheaves, by [Grauert §6, Hauptsätze I and II a](https://www.numdam.org/article/PMIHES_1960__5__5_0.pdf#page=58) or [Riemenschneider, Theorems 19.57 and 19.59](https://www.math.uni-hamburg.de/home/riemenschneider/bookchap30.pdf#page=43). Only a representative modulo the maximal ideal of the completed direct image is required for trivialization on the entire exceptional line. Since the line is compact, the representing section generates on a neighborhood. The same comparison gives vanishing of higher direct images of the structure sheaf, using the same filtration for \(H^1\) and dimension for higher cohomology. Leray then gives equality of geometric genera.

The degree restriction of \(J\operatorname{div}(z)\) on the exceptional line is \(l+J+\alpha\deg(JV)=0\). At the infinity section the conjugate norm quotient has order \(\alpha b_0-J=l\), and restriction to the two sheets gives \(l\ge\alpha\). The deformation replaces the quadratic constant coefficient by \(zC+\epsilon\). The contracted equation becomes \(u^2=\Delta-4\epsilon z\), smooth at the origin for nonzero \(\epsilon\). Over \(z\ne0\) regular values suffice, and at \(z=0,y\ne0\) the two roots are separated. The deformed quadratic has no projective fiber and gives the same smoothing, including its infinite chart. The outer boundary is in the isomorphism locus. Excision and relative local triviality outside the inner Milnor ball thus replace Euler characteristic one by two on the central space and add \(\mu_f\) on the deformed space. This proves \(\mu_X=\mu_f+1\), hence \(\nu_X=\nu_f+1\). Both substitutions in (15) are correct.

## Fiber and global comparisons

At a repeated fiber \(JV=nE-W\) and \(JD=\alpha W-wE\) give \(J>0\), with \(w\ge\alpha\) also immediate by setting the exceptional parameter to zero at the generic point. Simple derivative zeros give integral \(J/j_i\) by the end marking. The degree \(e+1\) gives \(2h\le s+1\), hence \(h\le s\), where \(h\) counts attachment orders at least three and \(s\) counts smooth points. The smooth surplus pays the full worst deficit of each high-order attachment when \(N\ge21/4\). Below that threshold the variance-adjusted target is nonpositive, including the closest endpoint orders \(e=3,7\). The sum of the weighted variance terms restores the earlier Cauchy bound. For \(e=2\) the triple case has \(7/2<N<4\) whenever a positive estimate is required, so \(\alpha=2\) is impossible. Three split singularities suffice for larger \(\alpha\). In the other cases the simple-zero surplus pays the shortfall for \(1\le w'<2\).

[Exact checks](double_attachment_check.py) and [their log](double_attachment_check.txt) cover both charts, the rank inequalities and five direct Milnor number comparisons from Jacobian standard monomials. Three further examples have a nonisolated critical locus and were excluded. These check the hypotheses and formulas, without asserting existence of any global pair.

## Optional stronger integer estimate

An additional deduction for fresh verification is
\[
 \nu_X+2b-1\ge a\,\frac{(2j+1)b-l}{j(j+1)}
 \quad(j\in\mathbf Z_{\ge1}).
\]
Indeed for even \(d=2m\) and positive integral \(h\),
\[
 \frac{F(2m)}h\ge\frac{2((2j+1)m-h)}{j(j+1)}.
\]
For \(m=1\) this is \((h-j)(h-j-1)\ge0\). For \(m\ge2\), \(F(2m)\ge5m^2/2\), while the right hand side times \(h\) is at most \(9m^2/4\) by completing the square. Sum over the balls and integrate as in (13). Choosing \(j=\lfloor l/b\rfloor\) improves the first bound when \(l/b\) is not integral and recovers the second throughout \(1\le l/b\le2\). This refinement is unnecessary for (15).
