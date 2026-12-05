# Degree-nine residual gcd in a singleton sextic pair

**Degree-ten gcd bound (R-0130), independently reconstructed and accepted on PR #214.**
This account separates the global implication from the local case analysis
in the [frontier source](https://github.com/markluxton1/STCI/blob/research/translated-cycle-frontier-review/research/investigations/translated-cycle-frontier/milnor-budgets-and-marked-cuts.md).
The [moving-symbol bound R-0124](../../results/singleton_sextic_residual_gcd_nine.md)
gives \(\deg E\ge9\). The fixed-point strengthening
\(\deg E\ge10\) still leaves the higher gcd degrees open.

## Global reduction

Assume a proper characteristic-zero singleton \((6,6)\) CI on the
fixed rational quartic. The [all-pair reduction](sextic_pair_reduction.md)
gives a general normal carrier with isolated singularities, generic
length nine and quadric order one. The saturated conormal quotient is
\(L=\mathcal O(-\ell)\), \(\ell\in\{5,6,7\}\), with top defect
\(D_8=2T\), \(\deg T=4\ell-17\).
Write \(s_P\) for the local order of the actual first symbol of this
general carrier (not the order of an arbitrary equation), and \(T_P\)
for the coefficient of \(T\). Both are nonnegative integers.
The first-symbol divisor has degree \(\ell+10\).

If the residual quadric gcd has degree nine, the general carrier has
nine moving \(A_8\) points with \(s=1,T=0,\mu_-=8\).
Thus at the fixed points,
\[
 \sum s_P=\ell+1,\qquad
 \sum T_P=4\ell-17,\qquad
 \sum\mu_-(P)\le13.
\]
All points are on the marked quartic.

If every point is Du Val, the [ADE reduction](sextic_ade_reduction.md#the-rank-budget-and-the-surviving-row)
gives \(\ell=6,D_2=0\). Each permitted fixed ADE row satisfies
\(\mu_-\ge2T\), so they would require fourteen negative directions.
Hence a fixed non-Du-Val point is necessary.

## The local target and its global implication

The [marked ADE table](sextic_ade_reduction.md#marked-local-models-and-exact-defects)
gives, except for its \(k=4\) row,
\[
 T_P\le s_P,\qquad \mu_-(P)\ge2T_P,\qquad
 \mu_-(P)\ge8(s_P-T_P).
 \tag{1}
\]
For the exceptional row, \(s=4h,T=6h,\mu_-=9h-1\), \(h\ge1\);
the last inequality in (1) still holds.

The frontier's principal local claim is that every non-Du-Val fixed
point within the thirteen-direction budget satisfies all three
inequalities (1). The detailed case analyses are organized as:

- [Multiplicity-three points and cubic cones](sextic_degree_nine_cubic_cones.md).
  This includes the negative-index formula after the point blowup,
  the actual mixed Cartier condition at a crossing, reduced and
  nonreduced cubic cones, and the weighted gradient bound.
- [Multiplicity-two double planes](sextic_degree_nine_double_planes.md).
  This includes the discriminant norm, normalized double cover of
  the blown-up plane, and the final weighted Weierstrass blowup.

Assuming these local claims, the global contradiction is immediate.
For \(\ell=5\), the fixed sums are \(s=6,T=3\), requiring at least
\(8(6-3)=24\) negative directions by the last inequality, even if an
exceptional ADE row is present.
For \(\ell=6\) the sums are \(s=T=7\). Without exceptional rows,
the second inequality requires fourteen directions. With an
exceptional row, \(T=7\) allows just one with \(h=1\); it consumes
\(s=4,T=6,\mu_-=8\), and the remaining points require at least
\(8(3-1)=16\) more.
For \(\ell=7\) the sums are \(s=8,T=11\). Only exceptional rows
can have \(T>s\). The total of their \(h\)'s is at most one,
since two consume \(T=12>11\). Even one gives total
\(T\le s+2=10\), contradiction.

This proves the degree-nine exclusion conditional on the coverage
and correctness of the two local accounts. No numerical enumeration
of surface equations is needed for this global step.

## Why multiplicity at most three suffices

An isolated hypersurface surface singularity of multiplicity \(r\)
has \(\mu\ge(r-1)^3\) by the local intersection multiplicity inequality
applied to its gradient. The [Milnor budget](milnor_negative_index_budget.md)
uses the Steenbrink formula \(\mu=\mu_-+2p_g\) and
[Enokizono's strict signature inequality](https://arxiv.org/abs/1805.04999)
at a non-Du-Val hypersurface point:
\(\mu_--\mu_+>2p_g+e\), where \(e\ge1\) counts minimal exceptional
components. Hence \(\mu<2\mu_- -e\).
With \(\mu_-\le13\), this gives \(\mu\le24\); equality would force
\(\mu_-\) even by the Steenbrink formula, hence at most twelve,
contradicting the same strict inequality. Thus \(\mu\le23\).
In particular \(r\ge4\) is impossible. At multiplicity two, Hessian
rank at least two gives an isolated \(A\)-type singularity by the
splitting lemma. The only non-Du-Val multiplicity-two sector
is therefore the rank-one double plane.

## Intrinsic adjunction comparison

The [marked different and socle comparison](marked_different_and_socle.md) expresses the actual defect as \(2T=8s-9\delta\), where \(\delta\) is the classical different of the marked pair. Its transformation formula recovers the mixed nodal crossing calculation without lifting the saturated quotient generator. In particular, D1 and D2 in that account provide an explicit independent calculation of the nodal socle order from the full mixed Cartier correction. This comparison provides a separate check on the local cases; the deferred inequalities are not joint premises of R-0130. The candidate minimal-resolution estimate \(\delta\ge1+1/\operatorname{mult}S\) and primitive deformation estimate \(\mu_-\ge8s\) when \(T=0\) reduce the small-symbol non-Du-Val sector to \(s=2,T=1,2\). In multiplicity two only \(T=1\) survives. These refinements still require independent review; they do not establish the entire local target.

## A smaller double-plane target via link topology

The [odd-Cartier double-plane budget](odd_cartier_double_plane_budget.md)
combines the discriminant norm parity, Seifert-matrix link bound
and Enokizono's signature inequality. It proves, as a review
candidate, that every non-Du-Val double-plane point admitting a
smooth odd-Cartier mark has \(\mu_-\ge8\).
Within the thirteen-direction budget there can therefore be only
one non-Du-Val fixed point if a double plane occurs. The ADE
remainder has \(s=T=j\le2\). The global rows force the double
plane to have \(s=\ell+1-j\), \(T=4\ell-17-j\); hence it has
\(s\ge4\). It suffices for the double-plane exclusion to prove
\(s\le4\) and rule out the remaining \((s,T)=(4,1)\) case.
In that case the ADE remainder uses at least four directions,
so the double-plane point has \(\mu_-\le9\).
This is a reduction of the review target, not acceptance of
the full degree-nine exclusion. It also gives the discriminant
branch bound \(r\le3\) and \(p_g\le3\) in the fixed budget.

## Reusable proof ownership

The [marked surface modification lemmas](marked_surface_modification_lemmas.md) now own the cubic-blowup Milnor formula (including the normal nonreduced exceptional case), mixed Cartier congruence at a residual node, and weighted gradient estimate. The [double-plane norm lemma](double_plane_cartier_norm.md) owns odd-index branch parity, even-index compression under its sign hypothesis, and the arrangement extension. The two case analyses reference these proofs rather than duplicate them. The alternative different and odd-Cartier budget approach is preserved but deferred; no additional proof search is required for this integration review.

## Review record and outstanding obligations

The lead reconstructed the global inequalities and multiplicity
reduction and checked the main sources of the local case analyses.
The integer systems for a marked crossing of a line and conic,
a marked triangle crossing, and the two-direction quartic
discriminant were independently replayed over their full stated
integer ranges. The first has the marked parameter choices
\((n,p)=(3,1),(6,2)\) when \(a=b=3\), and
\((n,p,k)=(4,3,3)\) when \((a,b)=(5,2)\); for \((3,1)\)
the unmarked parameter \(k=1,2,3,4\) is allowed numerically.
The other two systems have no solutions. These are numerical
necessary cases, not existence statements.

A targeted follow-up on PR #214 reconstructed the concurrent-line
and tacnodal numerical intersections, expanded the coordinate changes
and marked source fractions, corrected the \(k=3\) arithmetic in
the two-direction quartic discriminant, and cross-checked the weighted
Weierstrass transfer against the marked different identity. These
checks found no counterexample to the required inequalities. The
follow-up also makes the mixed nodal quotient-generator lift
explicit via its linear normal class, and spells out the Hessian
and gradient-length comparison for the nonreduced-cone perturbation.
The [independent correctness review on PR #214](https://github.com/markluxton1/STCI/pull/214#pullrequestreview-6200821431)
reconstructed both local branches and the transfers of the marked
Cartier and socle data, including the nonreduced exceptional cubic,
normalized plane blowup and weighted Weierstrass case. It also replayed
the finite numerical systems. The two local analyses and the global implication are accepted as R-0130. The deferred estimates retain their separate review status.
