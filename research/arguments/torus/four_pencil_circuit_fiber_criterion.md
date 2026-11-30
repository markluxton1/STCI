# Circuit defects determine four-pencil tropical forgetful fibers

**Scoped independent correctness review (2026-11-30):** reconstructed the circuit list, residue branch tests (including the diagonal index-two ambiguity), and the greedy-basis realization of every compatible finite positive contact depth. Follow-up to [four-pencil scaffold comparison](four_pencil_scaffold_comparison.md). Work over an algebraically closed nonarchimedean real-valued field with residue characteristic different from two; allow valued extensions to realize prescribed values. The conclusion concerns supports of tropicalizations of fixed punctured fibers, with labeled incidence coordinates, not initial schemes, weights, CI realizations or a global compactification.

## 1. Existing theory and the question

Yu–Yuster, [Representing tropical linear spaces by circuits](https://arxiv.org/abs/math/0611579), and [Buildings, valuated matroids, and tropical linear spaces](https://arxiv.org/abs/2304.09146) provide the linear framework of circuits and realizable tropical linear spaces. Nabijou's scaffold gives the projection to valuation positions, not the following multiplicative contact-depth calculation. The purpose is to decide whether the already identified mixed-label character-incidence functions contain sufficient information for fixed tropical fibers, rather than adding unspecified residue coordinates.

Use the four primitive directions \(q,\eta,u=\eta/q,\alpha=1/(q\eta)\). Each pencil is an equation \(\chi_j(s)=a_j\), where \(j\) records a direction and label. Repetitions are allowed in this labeled calculation (on a stratum with identical divisors, these coordinates are redundant rather than an intrinsic unit basis). For each primitive minimal integral dependence \(\sum_{j\in J}c_j\chi_j=0\), define
\[
d_J=\prod_{j\in J}a_j^{c_j}-1,\qquad \delta_J=\nu(d_J),
\]
with \(\nu(0)=+\infty\). These are precisely parallel pair defects and the four triple types \(\eta=qu,\ q\eta\alpha=1,\ q^2u\alpha=1,\ \eta^2\alpha=u\), with all relevant label choices. Reversing the circuit changes the defect by a unit when the product has valuation zero. No coefficient \(c_j\) has absolute value exceeding two.

**Claim.** The labeled tropical support of the fixed four-pencil complement embedded by the probe characters and all \(g_j=\chi_j(s)/a_j-1\) is determined by the character valuations \(\nu(a_j)\) and the circuit-defect valuations \(\delta_J\). In particular this extends the generic support comparison across coincident tropical lines and accidental tropical concurrences. Exact vanishing defects are treated as stratum data, not as finite intrinsic torus coordinates.

## 2. Reduction at a fixed position

Fix a probe valuation position \(v\). Inactive indices have \(\chi_j(v)\ne\nu(a_j)\); their heights are forced by \(h_j=\min(0,\chi_j(v)-\nu(a_j))\). Active indices have equality and \(h_j\ge0\). Choose a torus point \(s_0\) with valuation \(v\); after dividing by its character values all active targets are units. Set \(P=\{j:h_j>0\}\) among the active indices and \(Z=\{j:h_j=0\}\) among the active indices. We require a residue torus point satisfying exactly the equations indexed by \(P\), and avoiding those indexed by \(Z\).

For any circuit of active indices the target product has valuation zero, and \(\delta_J>0\) (including infinity) means exactly that the multiplicative circuit holds on reduction. All statements below are independent of the chosen \(s_0\).

## 3. Residue existence using only circuit tests

If \(P\) is empty, choose a generic residue point. If \(P\) has rank one, all its directions are the same; parallel-pair tests decide compatibility and whether a zero-height parallel pencil has the same reduced value. A generic point on the resulting one-dimensional translated subtorus avoids every other zero-height pencil.

If \(P\) has rank two and contains a unimodular independent pair, that pair determines a unique residue point. A further direction is either parallel to a basis direction (use a parallel circuit), or dependent on both (use a fundamental triple circuit). Because the basis is unimodular, the coefficient of the further direction in its primitive fundamental relation is one up to sign. Its equation holds at the unique residue point if and only if the corresponding circuit has positive defect valuation. Test all remaining \(P\) for equality and all \(Z\) for inequality.

The only rank-two case with no unimodular pair in \(P\) is when it contains just the two diagonal directions \(u,\alpha\) (with possible repetitions). Choose one positive target of each. On reduction their equations have two solutions exchanged by \((q,\eta)\mapsto(-q,-\eta)\). Parallel tests decide all remaining diagonal conditions. A zero-height \(q\) or \(\eta\) target excludes one of these two points exactly if its squared fundamental circuit holds on reduction; otherwise it excludes neither. For targets that exclude one point, the relation of their excluded points is determined as follows:
* Two \(q\) targets, or two \(\eta\) targets, exclude the same point exactly when their parallel circuit holds.
* A \(q\) target and an \(\eta\) target exclude the same point exactly when their reduced values satisfy \(\eta=qu\), tested using the chosen positive \(u\) target.
A residue point remains if no targets exclude a point or all the exclusions refer to the same point. These tests use only the specified circuit valuations. The squared tests alone would miss this compatibility: with \(u=\alpha=1\), the solutions are \((1,1),(-1,-1)\); forbidding \(q=1,\eta=-1\) excludes both, whereas forbidding \(q=1,\eta=1\) leaves the negative solution.

## 4. Exact positive depths: necessity and sufficiency

For each circuit contained in \(P\), the exact relation
\[
\prod_{j\in J}(1+g_j)^{c_j}=(1+d_J)^{-1}
\]
implies that the minimum of \(\delta_J\) and all \(h_j\) in the circuit is attained at least twice. Indeed all valuations are positive, the linear coefficients are units, and every higher-degree term has strictly larger valuation than the least probe valuation. This also covers exact zero defects.

Conversely suppose the residue test succeeds and all such circuit conditions hold. Choose a maximum-height index \(e_1\) of \(P\); if \(P\) has rank two choose a maximum-height index \(e_2\) independent of \(e_1\). Let \(E\) be the resulting basis (rank zero needs no contact choices). For each nonbasis positive index \(j\), write its primitive fundamental relation
\[
n_j\chi_j=\sum_{e\in E}b_{je}\chi_e
\]
using only nonzero coefficients. The greedy choice implies \(h_j\le t_j:=\min_{b_{je}\ne0}h_e\). For parallel-to-\(e_1\) indices this follows from maximality of \(e_1\); for other indices from maximality of \(e_2\). Let \(\delta_j\) be the corresponding circuit-defect valuation. The tropical circuit condition is then equivalent to \(h_j=\min(t_j,\delta_j)\): if \(h_j<t_j\) the only possible second minimum is the defect, and if \(h_j=t_j\) the defect cannot be smaller.

Choose exact solutions of the basis pencil equations lifting the selected residue point, with valuation \(v\). In rank two this follows from the character isogeny (determinant one or two, invertible in the residue field); the chosen residue branch lifts by Hensel after completion/valued extension. In rank one the direction is primitive, and the remaining parameter is free. Now prescribe the basis ratios \(1+g_e\) with the required heights \(h_e>0\) and generic leading coefficients. Lift through the same local isogeny, preserving the residue branch. For each \(j\), the displayed fundamental relation yields
\[
(1+g_j)^{n_j}=\left(\prod_e a_e^{b_{je}}/a_j^{n_j}\right)
\prod_e(1+g_e)^{b_{je}}.
\]
All relevant integer coefficients are units, so the leading nonconstant term on the right generically has valuation \(\min(t_j,\delta_j)\). Genericity can be imposed for all finitely many \(j\) at once: the leading expression in the independent basis corrections at minimum valuation is either a nonzero constant or a nonzero affine linear polynomial in their leading coefficients. The residue field is infinite. On the chosen branch \(\nu((1+g_j)^{n_j}-1)=\nu(g_j)\), since \(n_j\) is a unit. Hence all positive heights are obtained simultaneously. Zero-height conditions persist because the residue point was chosen to avoid those pencils. Inactive heights are forced. This proves sufficiency, without requiring a convergent logarithm or residue characteristic zero.

This is an exact test for finite prescribed heights in the value group, or after extension to realize them. Taking closures gives equality of fixed-fiber tropical supports for configurations with identical labeled character/circuit valuations, using a common sufficiently large valued extension. If the base is the generic discriminant complement with all proper circuit defects as units, and a total valuation vector is realized over some configuration with the same base intrinsic valuations as a specified configuration, it is also realized over the specified configuration after extension. This is a pointwise lifting comparison; a formal global family statement, including boundary strata, tropical scheme structures and any closure/base-change subtleties, is not claimed.

## 5. Implications and limitations

The original four-pencil intrinsic-torus proposal has a precise sufficiency result for valuation support: its incidence defects are not merely possible discriminants, but determine the relative tropical complement fiber. Together with the scaffold this gives a finite piecewise-linear description (the residue branch tests use the signs of defect valuations on active circuits). In residue characteristic two the diagonal isogeny and linear coefficients are not units; this argument does not apply. The rank-two special feature is that the only nonunimodular pair has index two and its branch ambiguity is resolved by unimodular triple circuits. General toric arrangements can have more complicated torsion compatibility; no general theorem for all character configurations is inferred.

The result concerns the four-pencil complement, not the endpoint interpolation determinantal loci or the full embedded scheme. The distinguished fixed-endpoint models remain the longitudinal LM and the quotient-side scaffold/log FM constructions, not ordinary stable-curve moduli. The spectral sum is not a character-circuit function; in particular the existing four-pencil incidence valuations alone do not certify algebraic \(M_1=0\). Over a trivially valued constant field, generic configurations have all nonzero circuit defects of valuation zero, regardless of whether their spectral sum vanishes. The [spectral resonance and endpoint interpolation account](spectral_resonance_endpoint_interpolation.md) identifies the additive arrangement supplied by all deletion maps, establishes its exact primitive-balanced deletion geometry, and realizes all its hyperplanes as normalized endpoint interpolation determinants on a fixed cubic carrier, including spectral Cartier collisions. It also proves generic balanced and unbalanced configurations can share all four-pencil valuations for at least three labels. Extension off that carrier to actual CI sources and a global compactification comparison remain open.
