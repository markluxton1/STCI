# August 2026 source records · sol-medium

Provisional legacy material. Scope identifiers to this particular collection. Labels, citations, open questions and verification claims are those of the historical sources. See the source manifest for original filenames and hashes.

## artifacts / ARTIFACT-20260821-001 · Space curves should have arithmetical rank two

**Content**

Let k be algebraically closed and C an irreducible projective curve in P3_k with homogeneous prime ideal I_C in k[x0,x1,x2,x3]. The question is whether ara(I_C)=2, equivalently whether there are homogeneous f,g with sqrt((f,g))=I_C. The project gives priority to characteristic zero while tracking characteristic-sensitive mechanisms explicitly.

**Epistemic status**

conjectured

**Lifecycle status**

active

**Significance**

The central open problem and root of the research graph.

**Assumptions**

```yaml
- k is algebraically closed.
- C is irreducible and projective of dimension one in P3.
```

**Support**

```yaml
- LIT-20260821-001
```

**Relations**

```yaml
- type: motivates
  target: ARTIFACT-20260821-004
  explanation: The known three-equation theorem measures the one-equation gap.
  confidence: high
- type: motivates
  target: ARTIFACT-20260821-007
  explanation: The rational quartic is the first unresolved low-degree benchmark.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-002 · Twisted cubic as a quadric-cubic set-theoretic intersection

**Content**

In coordinates [x:y:z:w], the twisted cubic C=[s^3:s^2t:st^2:t^3] has prime ideal I_C=(xz-y^2, xw-yz, yw-z^2). Set q=xz-y^2 and F=xw^2-2yzw+z^3. Then sqrt((q,F))=I_C. Indeed C is contained in V(q,F). On x nonzero, q gives z=y^2/x and x^3 F=(x^2 w-y^3)^2, so the reduced locus is the twisted cubic chart. On x=0, q gives y=0 and F gives z=0, leaving only [0:0:0:1], the missing point of C. Thus V(q,F) has support C. Scheme-theoretically the cubic cuts the divisor 2C on the quadric cone q=0.

**Epistemic status**

independently_checked

**Lifecycle status**

active

**Significance**

The smallest nontrivial model: extra ideal generators disappear only after allowing a nonreduced complete-intersection structure supported on C.

**Assumptions**

```yaml
- The field is algebraically closed.
- In characteristic 2, the displayed F still specializes to xw^2+z^3 and the chart identity remains a square.
```

**Support**

```yaml
- Direct chart calculation in this artifact.
- LIT-20260821-001, Example 3.4.
```

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-003
  explanation: Realizes the complete-intersection multiple-structure reformulation explicitly.
  confidence: high
- type: resembles
  target: ARTIFACT-20260821-007
  explanation: The rational quartic is the next monomial rational curve, but its characteristic-zero case is unresolved.
  confidence: medium
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-003 · Seek a complete-intersection multiple structure supported on C

**Content**

The equality sqrt((f,g))=I_C is equivalent to the complete-intersection scheme V(f,g) having reduced support C. Thus the object to construct is not generally C with its reduced scheme structure but a complete-intersection multiple structure Z supported on C. If f defines a surface X, then g cuts an effective Cartier divisor on X supported on C. When C meets Sing(X) finitely, the fixed-surface condition becomes r[C]=m[H] in APic(X) for some positive integers r,m.

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Changes the search space from pairs of generators of I_C to nilpotent thickenings, divisor classes, and deliberately singular supporting surfaces.

**Assumptions**

```yaml
- For the APic criterion, C lies on an integral surface X and meets Sing(X) in finitely many points.
```

**Support**

```yaml
- ARTIFACT-20260821-002
- LIT-20260821-002, Proposition 7.1.
```

**Relations**

```yaml
- type: explains
  target: ARTIFACT-20260821-002
  explanation: The twisted cubic works because the cubic section is 2C on a quadric cone.
  confidence: high
- type: motivates
  target: ARTIFACT-20260821-008
  explanation: A counterexample or construction may hinge on attainable torsion at singularities.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
```

## artifacts / ARTIFACT-20260821-004 · Every projective space curve is cut out set-theoretically by three surfaces

**Content**

For every curve C in P3 there exist homogeneous f,g,h with sqrt((f,g,h))=I_C. Hence every irreducible curve has arithmetical rank at most three, and the open problem is exactly whether the upper bound always drops to the codimension two lower bound.

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Fixes the global baseline and suggests studying the obstruction to removing one equation rather than searching without an upper bound.

**Assumptions**

```yaml
- Projective curve in P3 over a field in the setting of the cited theorem.
```

**Support**

```yaml
- LIT-20260821-001, Section 6, citing Kneser and later generalizations.
```

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-001
  explanation: Gives ara(I_C) in {2,3} for irreducible curves.
  confidence: high
- type: motivates
  target: ARTIFACT-20260821-005
  explanation: Koszul cohomology interprets the three-equation condition and isolates what is missing for two.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-002
```

## artifacts / ARTIFACT-20260821-005 · Local cohomology codepth and quasi-cyclicity frame

**Content**

Put A=k[x0,x1,x2,x3], I=I_C, and M=H_I^2(A). Subject to the standard vanishing H_I^i(A)=0 for i>2, C is a set-theoretic complete intersection exactly when M has I-codepth two, meaning that M admits a coregular sequence of length two. Codepth at least two implies that M is quasi-cyclic. Thus failure of quasi-cyclicity for one irreducible curve would be a counterexample. Weaker geometric questions, such as whether C lies on a surface X with X minus C affine, correspond to codepth at least one.

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Provides exact and weaker falsifiable module-theoretic targets that do not require guessing the final two equations first.

**Assumptions**

```yaml
- Standard graded coordinate ring and homogeneous ideal.
- The higher local cohomology vanishing stated in the cited criterion.
```

**Support**

```yaml
- LIT-20260821-001, Theorem 3.1 and Sections 4-7.
```

**Relations**

```yaml
- type: generalizes
  target: ARTIFACT-20260821-004
  explanation: Places the three-equation Koszul condition and the two-equation codepth condition in one module-theoretic
    setting.
  confidence: medium
- type: motivates
  target: ARTIFACT-20260821-007
  explanation: The rational quartic already passes some weaker codepth tests, sharpening the remaining obstruction.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-006 · Ordinary supporting surfaces force self-linkage and genus growth in characteristic zero

**Content**

Let C be smooth and a set-theoretic complete intersection on a surface X with ordinary singularities, with C not contained in Sing(X), over a field of characteristic zero. The cited results force C to meet the double locus only at pinch points and force 2C to be a complete-intersection divisor on X. Consequently C is self-linked and satisfies strong numerical bounds; in particular, for smooth self-linked C of degree d and genus g, g >= (sqrt(2)/2)d^(3/2)-(7/4)d+1.

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Shows that any low-genus counterexample to positive construction must use supporting surfaces with singularities outside the ordinary regime, or exploit a different mechanism.

**Assumptions**

```yaml
- C is smooth.
- Characteristic zero.
- X has at most the ordinary singularities specified by the source.
- C is not contained in Sing(X).
```

**Support**

```yaml
- LIT-20260821-002, Proposition 7.5 and Theorem 7.8.
```

**Relations**

```yaml
- type: specializes
  target: ARTIFACT-20260821-003
  explanation: Adds ordinary-singularity and characteristic-zero consequences to the APic reformulation.
  confidence: high
- type: motivates
  target: ARTIFACT-20260821-008
  explanation: Focuses attention on nonordinary singularities and common singular loci.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-007 · Rational quartic as the first unresolved characteristic-zero benchmark

**Content**

Let C4 be parametrized by [s:t] -> [s^4:s^3t:st^3:t^4]. Its homogeneous prime ideal has one quadratic generator and three cubic generators, which may be taken as xw-yz, y^3-x^2z, xz^2-y^2w, and z^3-yw^2. The literature inspected states that C4 is the smallest-degree curve not known to be a set-theoretic complete intersection in characteristic zero, while it is one in every positive characteristic. It is not linearly normal. Under Jaffe's hypothesis that two defining surfaces have disjoint singular loci, their possible degrees form a finite list; cubic lower-degree surfaces and quartic surfaces with rational singularities are excluded in characteristic zero.

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

A concrete testbed where explicit algebra, surface singularities, local cohomology, and characteristic dependence can be compared.

**Assumptions**

```yaml
- Characteristic zero for the unresolved-status and exclusion statements.
- Smooth rational quartic in its standard monomial embedding.
- Disjoint surface singular loci only for Jaffe's finite degree list.
```

**Support**

```yaml
- ARTIFACT-20260821-009, exact parametrization-kernel computation.
- LIT-20260821-001, Example 7.10.
- LIT-20260821-003, Theorems 11.8, 11.11, and 13.1.
- LIT-20260821-004, bibliographic-level cubic exclusion.
```

**Candidate degree pairs under disjoint singular loci**

```yaml
- - 3
  - 4
- - 3
  - 8
- - 4
  - 4
- - 4
  - 7
- - 6
  - 26
- - 9
  - 48
- - 10
  - 28
- - 12
  - 18
- - 13
  - 16
- - 17
  - 220
- - 18
  - 118
- - 19
  - 84
- - 20
  - 67
- - 22
  - 50
- - 28
  - 33
```

**Relations**

```yaml
- type: specializes
  target: ARTIFACT-20260821-001
  explanation: First unresolved low-degree instance in characteristic zero.
  confidence: high
- type: challenges
  target: ARTIFACT-20260821-006
  explanation: Any positive construction must escape the ordinary/rational singularity restrictions documented
    there.
  confidence: medium
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-008 · Common and nonordinary singularities are a discriminating frontier

**Content**

Existing geometric exclusions become strong when supporting surfaces are normal with rational singularities, have ordinary singularities, or have disjoint singular loci. For the rational quartic, the residual unexplored region is therefore not generic smooth surface geometry but configurations with common singularities along or near C, nonrational singularities, or nonordinary nonnormal behavior. This may be either the mechanism enabling a multiple structure or the source of a sharper obstruction.

**Epistemic status**

speculative

**Lifecycle status**

active

**Significance**

Identifies a concrete discriminating region shared by the surface-divisor and low-degree frames without claiming it must solve the problem.

**Assumptions**

```yaml
- The seed literature map is incomplete.
- The stated residual region is relative to the hypotheses of the inspected results.
```

**Support**

```yaml
- ARTIFACT-20260821-006
- ARTIFACT-20260821-007
- LIT-20260821-003
```

**Relations**

```yaml
- type: derived_from
  target: ARTIFACT-20260821-006
  explanation: Ordinary singularities are highly restrictive.
  confidence: high
- type: derived_from
  target: ARTIFACT-20260821-007
  explanation: The rational-quartic degree search leaves singularity hypotheses as a main gap.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-009 · Exact graded pieces of the Macaulay rational quartic ideal

**Content**

For C4=[s^4:s^3t:st^3:t^4], degree-d monomials in x,y,z,w map to binary monomials of degree 4d. Grouping source monomials by the exponent of s computes the kernel exactly. The dimensions dim(I_C4)_d for d=1,...,10 are 0,1,7,18,35,59,91,132,183,245. The coordinate-ring Hilbert function is 4 at d=1 and 4d+1 for 2<=d<=10, agreeing with a degree-four genus-zero Hilbert polynomial from degree two onward. In degree two the unique relation is xw-yz. Modulo its four linear multiples, the seven-dimensional cubic kernel requires three new cubic generators, which may be chosen as y^3-x^2z, xz^2-y^2w, and z^3-yw^2. Products of these four proposed generators span the full computed kernel in every degree from two through ten.

**Epistemic status**

computationally_supported

**Lifecycle status**

active

**Significance**

Supplies exact low-degree search-space dimensions, verifies the non-linear normality signature, and corrects the initial generator list before it can propagate into later experiments.

**Assumptions**

```yaml
- Computation uses the standard monomial parametrization of C4.
- Rank is exact because distinct binary monomials are linearly independent over every field.
```

**Support**

```yaml
- experiments/rational-quartic/graded_pieces.py
- Direct output from the script on 2026-08-21.
- Exact rational row reduction verifies generator-span dimensions through degree ten.
```

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-007
  explanation: Verifies the explicit ideal data and low-degree linear systems for the benchmark.
  confidence: high
- type: motivates
  target: ARTIFACT-20260821-008
  explanation: The unique quadric is smooth and natural cubic pairs leave residual support, pushing searches toward
    singular or higher-degree configurations.
  confidence: medium
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

## frames / FRAME-20260821-001

**Interpretation**

The problem asks whether every reduced curve supports some nonreduced codimension-two complete intersection. On a chosen first surface X, this is a torsion or divisibility problem for [C] relative to the hyperplane class, with local surface singularities controlling possible torsion.

**Central structures**

```yaml
- complete-intersection multiple structures
- APic(X) and local APic groups
- self-linkage
- normalization and conductor data of singular surfaces
```

**Organizing artifacts**

```yaml
- ARTIFACT-20260821-002
- ARTIFACT-20260821-003
- ARTIFACT-20260821-006
- ARTIFACT-20260821-008
```

**Organizing neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
```

**Relevant literature**

```yaml
- LIT-20260821-002
- LIT-20260821-003
```

**Major bottlenecks**

```yaml
- Construct or obstruct suitable torsion when the supporting surface has nonordinary singularities.
- Control global divisibility rC=mH from local class-group data.
- Avoid silently assuming the first surface is normal or mildly singular.
```

**Unexplained or misaligned evidence**

```yaml
- Positive characteristic produces the rational quartic by a mechanism not yet integrated into this frame.
- The local-cohomology criterion is exact but not visibly computable from APic data in general.
```

**Competing frames**

```yaml
- FRAME-20260821-002
- FRAME-20260821-003
```

**Discriminating questions**

```yaml
- For the rational quartic, what local APic classes can arise on explicitly constructed low-degree singular surfaces?
- Can common singularities of the two surfaces enable a multiple structure forbidden in the ordinary case?
```

**Changes from prior frame**

```yaml
- Initial frame; no predecessor.
```

**Evidence basis**

```yaml
- ARTIFACT-20260821-002
- ARTIFACT-20260821-003
- ARTIFACT-20260821-006
- LIT-20260821-002
```

**Uncertainties**

```yaml
- The useful singularity class may be too wild for current APic calculations.
- Self-linkage may describe only a narrow positive subclass rather than the general mechanism.
```

## frames / FRAME-20260821-002

**Interpretation**

The obstruction to replacing three equations by two is encoded in the internal structure of M=H_I^2(A): two equations correspond to codepth two, while quasi-cyclicity and codepth one offer weaker falsifiable tests.

**Central structures**

```yaml
- local cohomology H_I^2(A)
- coregular sequences and codepth
- quasi-cyclic modules
- Koszul cohomology of a three-equation presentation
```

**Organizing artifacts**

```yaml
- ARTIFACT-20260821-004
- ARTIFACT-20260821-005
- ARTIFACT-20260821-007
```

**Organizing neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-002
```

**Relevant literature**

```yaml
- LIT-20260821-001
```

**Major bottlenecks**

```yaml
- H_I^2(A) is large and not finitely generated, making quasi-cyclicity hard to test directly.
- The exact codepth criterion can become a restatement unless finite computable proxies are found.
- It is unclear how to extract a counterexample from finite graded truncations.
```

**Unexplained or misaligned evidence**

```yaml
- The rational quartic satisfies the known codepth-one/affine-complement test but remains unresolved.
- The geometric meaning of quasi-cyclicity is not yet connected to singular supporting surfaces in the project
  state.
```

**Competing frames**

```yaml
- FRAME-20260821-001
- FRAME-20260821-003
```

**Discriminating questions**

```yaml
- Can failure of quasi-cyclicity be certified in a finite graded window?
- For monomial curves, can the directed system defining H_I^2(A) be encoded combinatorially?
- How does a fixed surface equation h change M to M/hM in explicit examples?
```

**Changes from prior frame**

```yaml
- Initial frame; no predecessor.
```

**Evidence basis**

```yaml
- ARTIFACT-20260821-004
- ARTIFACT-20260821-005
- LIT-20260821-001
```

**Uncertainties**

```yaml
- Finite computation may produce suggestive patterns without a valid passage to the direct limit.
- Quasi-cyclicity may hold too broadly to discriminate examples.
```

## frames / FRAME-20260821-003

**Interpretation**

Progress may come from fully resolving the smallest unknown example rather than attacking arbitrary curves. The rational quartic has an explicit binomial ideal, passes some weak local-cohomology tests, and is subject to strong conditional restrictions on supporting surface degrees and singularities.

**Central structures**

```yaml
- the Macaulay rational quartic
- bounded-degree linear systems in I_C
- radicals and saturations of pairs of forms
- singular loci of candidate surfaces
- comparison across characteristics
```

**Organizing artifacts**

```yaml
- ARTIFACT-20260821-002
- ARTIFACT-20260821-007
- ARTIFACT-20260821-008
- ARTIFACT-20260821-009
```

**Organizing neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
```

**Relevant literature**

```yaml
- LIT-20260821-001
- LIT-20260821-003
- LIT-20260821-004
```

**Major bottlenecks**

```yaml
- A finite search cannot disprove existence at all degrees without an independent bound.
- Jaffe's finite degree list requires disjoint surface singular loci.
- Radical equality over characteristic zero is computationally expensive at high degrees.
```

**Unexplained or misaligned evidence**

```yaml
- The curve is a set-theoretic complete intersection in every positive characteristic but no characteristic-zero
  lift is known.
- Cubic and mild quartic supporting surfaces are excluded, suggesting any solution is geometrically singular or
  high-degree.
```

**Competing frames**

```yaml
- FRAME-20260821-001
- FRAME-20260821-002
```

**Discriminating questions**

```yaml
- What is the smallest bidegree (a,b) not excluded by direct computation and known geometry?
- Can positive-characteristic defining pairs be normalized into a pattern whose failure to lift is measurable?
- Do all low-degree candidate surfaces force a common singularity configuration along C?
```

**Changes from prior frame**

```yaml
- Initial frame; no predecessor.
```

**Evidence basis**

```yaml
- ARTIFACT-20260821-007
- ARTIFACT-20260821-009
- LIT-20260821-001
- LIT-20260821-003
- LIT-20260821-004
```

**Uncertainties**

```yaml
- The rational quartic could be atypical and consume effort without informing general curves.
- Existing low-degree exclusions may leave only computationally inaccessible cases.
```

## literature / LIT-20260821-001 · Quasi-cyclic modules and coregular sequences

**Bibliographic identity**

```yaml
authors:
- Robin Hartshorne
- Claudia Polini
title: Quasi-cyclic modules and coregular sequences
year: 2019
venue: arXiv preprint
doi_or_identifier: arXiv:1907.05472
url: https://arxiv.org/abs/1907.05472
```

**Inspection**

```yaml
level: full_paper
portions_inspected:
- Introduction
- Sections 3-7
- Example 7.10
- references
access_notes: arXiv PDF downloaded and text-extracted with pdfplumber
```

**Content**

The paper reformulates codimension-r set-theoretic complete intersections in terms of vanishing local cohomology and codepth r of H_I^r(A). For curves in P3, quasi-cyclicity of H_I^2(A) is necessary. It also interprets the known three-equation theorem via Koszul cohomology and lists a ladder of weaker questions whose negative resolution would disprove the main conjecture.

**Relevant results or ideas**

```yaml
- For codimension r, set-theoretic complete intersection is equivalent to H_I^i(A)=0 for i>r and codepth(H_I^r(A))=r
  (Theorem 3.1).
- Any curve in P3 is the set-theoretic intersection of three surfaces (Section 6, citing Kneser).
- The rational quartic is the smallest-degree curve not known to be a set-theoretic complete intersection in characteristic
  zero (Example 7.10).
- Existence of a containing surface X with X minus C affine is equivalent to codepth at least one (Question 7.5
  and Proposition 5.2).
```

**Unresolved questions**

```yaml
- Is H_I^2(A) always quasi-cyclic for an irreducible curve?
- Does every irreducible curve admit a containing surface with affine complement?
- Can the three-equation Koszul condition be upgraded to a two-element coregular sequence?
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Supplies an exact algebraic frame and several potentially easier falsification targets.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-005
  explanation: Source for the codepth and quasi-cyclicity reformulation.
  confidence: high
- type: supports
  target: ARTIFACT-20260821-004
  explanation: Source for the general three-surface theorem.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

## literature / LIT-20260821-002 · Divisor class groups of singular surfaces

**Bibliographic identity**

```yaml
authors:
- Robin Hartshorne
- Claudia Polini
title: Divisor class groups of singular surfaces
year: 2015
venue: Transactions of the American Mathematical Society 367, 6357-6385
doi_or_identifier: arXiv:1301.3222
url: https://arxiv.org/abs/1301.3222
```

**Inspection**

```yaml
level: full_paper
portions_inspected:
- Introduction
- Sections 6-7
- references
access_notes: arXiv PDF downloaded and text-extracted with pdfplumber
```

**Content**

The paper computes almost Picard groups of nonnormal surfaces and applies them to curves supported on complete intersections in P3. For a curve C on X meeting Sing(X) finitely, being set-theoretically cut on X is equivalent to rC=mH in APic(X). Under ordinary-singularity and characteristic-zero hypotheses, smooth such curves are self-linked, and strong degree-genus restrictions follow.

**Relevant results or ideas**

```yaml
- The APic torsion criterion rC=mH for set-theoretic intersection on a fixed surface (Proposition 7.1).
- Local APic torsion constrains how a smooth curve can pass through surface singularities (Corollaries 7.2-7.4).
- Under ordinary singularities in characteristic zero, a smooth example is self-linked: 2C is a complete intersection
    (Proposition 7.5).
- For smooth self-linked C of degree d and genus g, g is at least (sqrt(2)/2)d^(3/2)-(7/4)d+1 (Theorem 7.8).
- The paper constructs non-ACM characteristic-zero set-theoretic complete-intersection curves of degree 8 and
  genus 5.
```

**Unresolved questions**

```yaml
- How much of the torsion/self-linkage mechanism survives for worse or nonordinary singularities?
- Can one design the singular locus of a supporting surface to realize prescribed torsion for a rational quartic?
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Makes singularities a resource and an obstruction simultaneously, and turns the problem on a fixed surface into a divisor-class torsion question.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-003
  explanation: Source for the APic/multiple-structure frame.
  confidence: high
- type: supports
  target: ARTIFACT-20260821-006
  explanation: Source for conditional self-linkage and degree-genus restrictions.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
```

## literature / LIT-20260821-003 · Applications of iterated curve blowup to set-theoretic complete intersections in P3

**Bibliographic identity**

```yaml
authors:
- David B. Jaffe
title: Applications of iterated curve blowup to set-theoretic complete intersections in P3
year: 1994
venue: arXiv preprint
doi_or_identifier: arXiv:alg-geom/9410008
url: https://arxiv.org/abs/alg-geom/9410008
```

**Inspection**

```yaml
level: full_paper
portions_inspected:
- Introduction
- Sections 10-13
- references
access_notes: arXiv PDF downloaded and text-extracted with pdfplumber
```

**Content**

Jaffe associates local type invariants to a surface-curve pair through iterated blowups and derives numerical restrictions when two surfaces meet set-theoretically along a smooth curve. The strongest finite degree bound assumes the two surfaces have no common singular points.

**Relevant results or ideas**

```yaml
- If C is not a complete intersection and Sing(S) intersects Sing(T) trivially, both surface degrees are less
  than 2 deg(C)^4 (Theorem 13.1).
- For a rational quartic, the same hypotheses leave a finite explicit list of candidate degree pairs.
- If a supporting surface S is normal and deg(C)>deg(S), then a characteristic-zero set-theoretic complete intersection
  C must be linearly normal (Theorem 11.8).
- A rational quartic cannot occur on a quartic surface with only rational singularities (Theorem 11.11 combined
  with non-linear-normality).
```

**Unresolved questions**

```yaml
- Which candidate degree pairs can actually occur?
- Can common singularities evade the blowup constraints, and what local types would be required?
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Converts part of the rational-quartic problem into a finite search and points directly at common or nonrational singularities as the escape route.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-007
  explanation: Source for the bounded rational-quartic search space.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
```

## literature / LIT-20260821-004 · No rational nonsingular quartic curve can be set-theoretic complete intersection on a cubic surface

**Bibliographic identity**

```yaml
authors:
- P. C. Craighero
- R. Gattazzo
title: No rational nonsingular quartic curve C4 in P3 can be set-theoretic complete intersection on a cubic surface
year: 1989
venue: Rendiconti del Seminario Matematico della Universita di Padova 81, 171-192
doi_or_identifier: EuDML 108133
url: https://eudml.org/doc/108133
```

**Inspection**

```yaml
level: abstract
portions_inspected:
- bibliographic record
- title
- abstract metadata
access_notes: Full proof not yet inspected; use only for the title-level exclusion.
```

**Content**

The bibliographic record states that no nonsingular rational quartic in P3 is a set-theoretic complete intersection on a cubic surface.

**Relevant results or ideas**

```yaml
- Excludes all candidate constructions whose lower-degree supporting surface is cubic.
```

**Unresolved questions**

```yaml
- Directly inspect the proof and identify whether the obstruction is divisor-theoretic, singularity-theoretic,
  or numerical.
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Narrows the first unresolved benchmark but is not yet integrated at proof level.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-007
  explanation: Bibliographic support for excluding cubic supporting surfaces.
  confidence: medium
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
```

## literature / LITSEARCH-20260821-001

**Reason for search**

Seed literature memory for the general problem, with special attention to characteristic zero, the first unresolved examples, and usable necessary or equivalent criteria.

**Knowledge gap**

The repository had no stored references, terminology, prior queries, or verified statement of what is known beyond the open problem itself.

**Frame or trigger**

initial project creation

**References found**

```yaml
- LIT-20260821-001
- LIT-20260821-002
- LIT-20260821-003
- LIT-20260821-004
```

**Negative findings**

```yaml
- No primary source surfaced in the focused 2020-2026 search claiming a general solution or a characteristic-zero
  decision for the rational quartic.
- Cohomological dimension alone is not presented as sufficient to decide the rational quartic; stronger module
  structure is required.
```

**Terminology learned**

```yaml
- arithmetical rank
- complete-intersection multiple structure
- self-linked curve
- coregular sequence and codepth
- quasi-cyclic local cohomology module
- almost Picard group APic
- type invariants of a surface-curve pair
```

**New gaps**

```yaml
- Direct inspection of Hartshorne's 1979 positive-characteristic construction.
- A systematic bibliography of constructive families and monomial curves.
- Current computational methods for radicals and multiple structures at bounded degree.
- Whether Jaffe's common-singularity hypothesis can be relaxed effectively for the rational quartic.
```

**Search limitations**

```yaml
- This was a focused seed search, not a systematic MathSciNet or zbMATH review.
- Several older sources were only located bibliographically and were not used for theorem-level claims unless
  corroborated by a fully inspected paper.
```

**Conclusion**

The literature supports a three-frame initial program: multiple structures on singular surfaces, local-cohomology module structure, and low-degree falsification using the rational quartic. The general three-equation theorem is known, while reduction from three equations to two remains the central gap.

**Follow up**

```yaml
- Inspect Hartshorne 1979 and the older rational-quartic exclusions directly.
- Build a reproducible bounded-degree experiment for the Macaulay curve.
- Compare the surface-divisor and local-cohomology criteria on the same examples.
```

## neighborhoods / NEIGHBORHOOD-20260821-001 · Complete-intersection multiple structures and surface divisor classes

**Members**

```yaml
- ARTIFACT-20260821-001
- ARTIFACT-20260821-002
- ARTIFACT-20260821-003
- ARTIFACT-20260821-006
- ARTIFACT-20260821-007
- ARTIFACT-20260821-008
- LIT-20260821-002
```

**Explanation**

These records jointly treat two equations as a complete-intersection thickening supported on C and study its realizability through APic(X), self-linkage, and the singularities of a supporting surface.

**Interpretive status**

supported

**Lifecycle status**

active

**Source artifacts**

```yaml
- ARTIFACT-20260821-002
- ARTIFACT-20260821-003
- LIT-20260821-002
```

**Notes**

Membership records conceptual relevance, not logical implication. The ordinary-singularity obstruction is conditional and does not dominate the whole neighborhood.

## neighborhoods / NEIGHBORHOOD-20260821-002 · Local cohomology, codepth, and equation removal

**Members**

```yaml
- ARTIFACT-20260821-001
- ARTIFACT-20260821-004
- ARTIFACT-20260821-005
- ARTIFACT-20260821-007
- ARTIFACT-20260821-009
- LIT-20260821-001
```

**Explanation**

These records organize the gap between three and two defining equations via H_I^2(A), coregular sequences, codepth, quasi-cyclicity, and Koszul cohomology.

**Interpretive status**

supported

**Lifecycle status**

active

**Source artifacts**

```yaml
- ARTIFACT-20260821-004
- ARTIFACT-20260821-005
- LIT-20260821-001
```

**Notes**

Cohomological dimension alone is deliberately not treated as equivalent to arithmetical rank.

## neighborhoods / NEIGHBORHOOD-20260821-003 · Low-degree benchmark ladder from twisted cubic to rational quartic

**Members**

```yaml
- ARTIFACT-20260821-001
- ARTIFACT-20260821-002
- ARTIFACT-20260821-005
- ARTIFACT-20260821-006
- ARTIFACT-20260821-007
- ARTIFACT-20260821-008
- ARTIFACT-20260821-009
- LIT-20260821-001
- LIT-20260821-003
- LIT-20260821-004
```

**Explanation**

The twisted cubic supplies an explicit positive model; the standard rational quartic is the next monomial rational curve and the first unresolved case in characteristic zero. The pair is a controlled laboratory for identifying which mechanisms fail at degree four.

**Interpretive status**

tentative

**Lifecycle status**

active

**Source artifacts**

```yaml
- ARTIFACT-20260821-002
- ARTIFACT-20260821-007
```

**Notes**

The ladder is heuristic, not a claim that the two ideals differ by a single invariant or that the quartic is a counterexample.

## runs / EVENT-20260821-001

**Outcome**

Architecture and retrieval policies were inspected; literature recall found no prior records.

**Evidence**

```yaml
- Repository research-state directories contained only .gitkeep files.
```

**Summary**

Initial lead cycle started from an empty persistent mathematical state.

## runs / EVENT-20260821-002

**Outcome**

Three viable frames and the rational quartic benchmark emerged.

**Evidence**

```yaml
- LIT-20260821-001
- LIT-20260821-002
- LIT-20260821-003
- LIT-20260821-004
```

**Summary**

Focused seed literature search completed after empty-state recall.

## runs / EVENT-20260821-003

**Outcome**

Recorded one quadratic and three cubic minimal generators and exact graded dimensions through degree ten.

**Evidence**

```yaml
- experiments/rational-quartic/graded_pieces.py
- ARTIFACT-20260821-009
```

**Artifact transition**

```yaml
artifact_id: ARTIFACT-20260821-007
fields_changed:
- content
- support
- provenance
prior_epistemic_status: literature_supported
new_epistemic_status: literature_supported
prior_lifecycle_status: active
new_lifecycle_status: active
prior_interpretation: The displayed quadric and two cubics were described as generating the prime ideal.
new_interpretation: The prime ideal has one quadratic and three cubic minimal generators.
change_reason: Exact parametrization-kernel computation found a seven-dimensional cubic kernel, requiring three
  new cubics modulo the quadric multiples.
supporting_artifacts:
- ARTIFACT-20260821-009
supporting_sources:
- experiments/rational-quartic/graded_pieces.py
```

**Summary**

Exact monomial computation corrected the rational-quartic generator list.

## runs / EVENT-20260821-004

**Outcome**

Surface-divisor, local-cohomology, and rational-quartic experimental frames are active.

**Evidence**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

**Summary**

Three competing initial frames were persisted without ranking them.

## runs / EVENT-20260821-005

**Outcome**

Initial state integrated; rational-quartic bounded experiment selected next.

**Evidence**

```yaml
- LITSEARCH-20260821-001
- MOVE-20260821-002
```

**Summary**

Initial literature/conceptual move completed and experimental follow-up opened.

## runs / LEAD-CYCLE-20260821-001

**Bottlenecks**

```yaml
- Relating local-cohomology module structure to finite computation.
- Understanding nonordinary or common surface singularities.
- Obtaining unconditional degree control for the rational quartic.
- Completing the older literature map, especially characteristic-positive constructions.
```

## tasks / PROJ-20260821-001

**Construction notes**

This is a projection of the project state, not the complete project. Repository literature and search folders were checked before external search.

**Omission policy**

No prior research artifacts existed. The initial projection therefore consisted only of the user problem and the architecture documentation.

## tasks / PROJ-20260821-002

**Construction notes**

This is a projection of the project state, not the complete project. Retrieve surrounding state when missing context could materially affect the work.

**Omission policy**

No incumbent frame is ranked. Detailed examples on unrelated singular surfaces are omitted but recoverable through the literature artifacts.
