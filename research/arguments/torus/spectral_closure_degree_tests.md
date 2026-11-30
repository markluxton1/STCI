# Spectral realization in cubic and quartic carrier degrees

**Status: independently reconstructed degree tests, 2026-11-30.** Independent correctness review covers the invariant-generator reduction, quartic-mate eliminant and projective resultant, its strictness, the exact (4,6) spectral image, and the (3,4k) balanced construction, including the coordinate-boundary checks. No universal UM1 claim. The [conversation record](../../investigations/nov30-spectral-closure-chat/chronology.md) preserves the exploratory discussion; this file owns the mathematical statements. Work over an algebraically closed field of characteristic zero. Full Chow coordinates are primary; the slice coordinate below is used solely for this elimination.

## Existing theory and repository boundary

Read [AGENTS](../../../AGENTS.md), [first-moment proof boundary](universal_first_moment_proof_boundary.md), [realization/moment separation](chow_realization_moment_separation.md), [exceptional quartic limits](quartic_hilbert_chow_limits.md), and [sign-invariant ACM result](../../results/chow_acm_parity_vanishing.md). The exceptional actual (4,4) CI cycle 2[C_{1,1}]+2[C_{1,-1}] is outside the **full** invariant realization closure; its toric limits retain the Chow point and CI Hilbert series but acquire embedded endpoint structure. This refutes full fixed-degree distinct-CI density. The depressed quartic spectral surjectivity is already established in the repository; do not claim it as new. Both phenomena explain why a full-Chow nonclosure does not imply spectral nonclosure.

Literature: D'Andrea–Jeronimo, [Rational formulas for traces in zero-dimensional algebras](https://arxiv.org/abs/math/0503721), AAECC 19 (2008), 495–516: multiplication traces in finite-dimensional algebras from generalized Chow forms; sparse-resultant formulas for torus complete intersections. D'Andrea–Sombra, [A Poisson formula for the sparse resultant](https://doi.org/10.1112/plms/pdu069), gives sparse eliminant product formulas with multiplicities. These are the general machinery for the slice; they do not provide an inclusion of arbitrary fixed-cycle CI limits in an invariant realization image. The concrete quartic-mate test below is an elementary consequence of the specific weight support. No exact published version of this test was located in the bounded search.

## A uniform spectral resultant for (4,b)

Let the entire fundamental cycle of a *reduced* proper CI of degrees (4,b) consist of translated quartics. Its ideal is invariant under the intrinsic torus with weights (0,1,3,4). A homogeneous minimal generator basis can be taken semi-invariant by reductivity and graded Nakayama; on the disjoint line V(x0,x3), the two restrictions must be pure powers of opposite variables. After reversing coordinates if necessary (which preserves the spectral parameter q), the degree-four generator is weight 4 and the degree-b generator is weight 3b. Normalize both leading coefficients to 1. The two generators are
\[
 F=x_1^4+A x_0^2x_1x_2+B x_0^3x_3,\quad
 G=\sum_{3i+4j\le b} B_{ij} x_2^{b-3i-4j}x_3^{2i+3j}x_1^ix_0^j,\quad B_{00}=1.
\]
On the slice x0=x3=1, use x=x1,y=x2, q=xy, r=x^4. Then r=L(q)=-Aq-B. Multiplication of the second equation by x^b gives the monic spectral eliminant
\[
 P(T)=T^b+\sum_{i+j>0,\;3i+4j\le b} B_{ij} T^{b-3i-4j} L(T)^{i+j}.
\]
For genuine translates q is nonzero, and at any nonzero root of P, L is nonzero (otherwise P(T)=T^b). On the slice each nonzero q determines r and gives exactly four points counted with multiplicity, by the étale degree-four cover x^4=r. Hence the eliminant is precisely the spectral polynomial, including multiplicities in invariant CI realizations. It has no degree-(b-1) term.

Write R=P-T^b and c_j for the coefficient of T^{b-j}. If L has nonzero slope, let alpha be its root. Then R(alpha)=0. Writing L=lambda(T-alpha), all terms of total index i+j>=2 are divisible by (T-alpha)^2 and have degree at most b-4. The two terms with i+j=1 give
\[
 R\equiv (T-\alpha)(c_2 T^{b-3}+(c_3+\alpha c_2)T^{b-4})
 \pmod{(T-\alpha)^2}.
\]
Consequently
\[
 R'(\alpha)=2c_2\alpha^{b-3}+c_3\alpha^{b-4}.
\]
For b>4, let R_h be the homogenization to degree b-2, and S_h the homogenization to degree b-3 of
\[
 S=R'-2c_2T^{b-3}-c_3T^{b-4}.
\]
The closed equation Res(R_h,S_h)=0 is necessary for every invariant spectral realization. If L is constant, c2=0 and both homogenizations vanish at infinity, so the statement also covers that chart. The resultant is weighted-homogeneous as a vanishing condition under scaling all spectral parameters. It therefore descends to the projective spectral torus and persists on its closure (and after closure in Losev–Manin by taking the strict closure from the torus).

Strictness: choose P=T^b+c2 T^{b-2}+cb with c2 cb nonzero, so S=(b-4)c2 T^{b-3}. The only possible finite common root is zero, where R=cb is nonzero, and infinity is not a root of R_h. This is a balanced spectrum with nonzero constant term excluded by the resultant. Generic such P is squarefree as well. Thus the reduced spectral realization closure of (4,b) is a proper subset of the balanced locus for every b>4, including empty degree types. This also applies to every invariant CI of these degrees, without reducedness. It does not assert that the resultant alone defines the closure.

## Low-degree checks and extensions of the earlier conversation

(4,6): write L=AT+B (renaming signs). The formula becomes P=T^6-(CT^3+DT^2)L+EL^2. For c6 nonzero the relation
\[
 c_5^4-4c_6c_5^2c_4+8c_6^2c_5c_3-16c_2c_6^3=0
\]
is necessary and sufficient for this invariant spectral realization: normalize B=1, E=c6, A=c5/(2c6), D=EA^2-c4, C=-c3-DA. The relation forces the remaining coefficient c2=-CA. The nonzero constant term ensures the coordinate boundary contains only the two endpoints: F at x1=0 forces x0 x3=0; G at x2=0 is E x1^2 x3^4; on x0=0 or x3=0 the pure leading powers force the remaining interior coordinates to vanish. The common torus roots determine the cycle. The parameter space is irreducible and its squarefree nonempty open is dense (e.g. P=T^6+c6 with c6 nonzero). Thus this is also the exact spectral closure inside the torus.

(3,4k): with the weight-three carrier, r=kappa q for kappa nonzero. Multiply the mate equation by x^{4k}, substitute, and divide q^k. Then
\[
 P(T)=T^{3k}+\sum_{3i+4j\le4k,\;i+j>0}
 B_{ij}\kappa^{i+j}T^{3k-2i-3j}.
\]
Every decrement d=2,...,3k is realizable: choose i=0,1,2 for d congruent to 0,2,1 modulo 3 respectively, and j=(d-2i)/3. The degree constraint follows by checking the largest d in each residue class. In particular the constant term arises at (i,j)=(0,k); nonzero constant ensures the coordinate boundary has no curve (on x0=0 or x3=0 the two equations force the endpoint; on x1=0 or x2=0 the carrier and constant mate term do the same). Each spectrum with c1=0 and cm nonzero is realized, and simple roots are dense. Thus the invariant reduced spectral closure is the entire balanced locus, for m=3k. This extends the known depressed cubic case. No statement about all arbitrary cubic mates follows just from this construction.

## Consequences and next test

Full fixed-degree distinct-component closure cannot contain every actual CI cycle; that failure is already proved. Spectral projection can remove the failure in (4,4), where the invariant spectra fill the balanced locus and the exceptional doubled pair has polynomial (T^2-1)^2. For (4,b), b>4, the new test shows that the spectral fixed-degree closure is *also* a genuinely stronger target than UM1. It may fail for actual balanced but non-invariant pairs; no such counterexample for b>4 is established here. Testing it against known non-invariant actual source families (rather than attempting to prove the strong inclusion universally) would distinguish what the moduli image retains from what invariance forces. A more direct question is whether only the first coefficient, rather than the quartic-mate resultant, survives the arbitrary degeneration. The established sign-invariant ACM theorem and its section-defect refinement already identify the obstruction to replacing the actual family by an invariant flat model.

The endpoint-special Losev–Manin compactification, the uniform matroid tropical hyperplane and the weighted residue condition are intrinsic geometry of the *candidate* balanced locus, not proofs of actual-CI containment. The review of the degree tests does not validate every historical assertion in the conversation record or prove that arbitrary actual-CI spectra lie in an invariant realization closure. Repository checks and cross-framework integration belong to the surrounding integration.
