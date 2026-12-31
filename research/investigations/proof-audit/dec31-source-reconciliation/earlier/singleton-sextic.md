# Singleton sextic · historical audit cards

Recovered from the static source and claim tables of the saved mathematical audit. The labels reflect the source date. The review queue and interactive controls are omitted. Branch and pull request statuses may have changed.

## Historical source key

- reduction — Sextic pair reduction (main)

- duality — R-0092 complementary saturated pairings

- spectral — R-0091 single spectral quadric

- resultant — Local resultant graph and blowup

- ramification — Ramification / socle controls

- pr222 — PR #222 (OPEN, branch-only)

- pr221 — PR #221 (MERGED)

- pr220 — PR #220 (MERGED)

- commit — Main commit 0026455b

- chow — Chow resultants / Schubert pencils

- pipeline — Cofactor and Chow resultant

- lit1 — Craighero–Gattazzo 1989 (cubic exclusion)

- lit2 — Moh 1985 (positive characteristic)

- lit3 — Drézet, primitive multiple curves

- lit4 — Stacks, dimension of fibres

## C01 · The curve, quadric and normal bundle

C = [s⁴:s³t:st³:t⁴] ⊂ ℙ³, q=x₀x₃−x₁x₂. C has class (1,3) on the smooth quadric Q; N(C/ℙ³) ≅ O(7)⊕O(7).

Historical label *established*. Source keys reduction.

## C02 · Sextic singleton implies generic length nine

For a proper (6,6) pair supported on C, degree(C)=4 and degree(Y)=36 force [Y]=9[C]. The main-branch reduction shows its generic transverse algebra is k(C)[v]/(v⁹), including mixed normal orders.

Historical label *established*. Source keys reduction.

## C03 · Saturated sextic divisor profile

Let L=O(−l), l∈{5,6,7}. With A=D₂, B=D₃, T=D₄: (D₀,…,D₈)=(0,0,A,B,T,2T−B,2T−A,2T,2T), subject to 0≤A≤B≤T, 2A≤T, A+2B≤2T (coefficientwise).

Historical label *established*. Source keys reduction, duality.

## C04 · Degree / torsion budgets

The l=5,6,7 rows have deg T=3,7,11 and total ordinary-layer torsion lengths 27,63,99. The saturated duality does not assert ordinary layers are flat.

Historical label *established*. Source keys reduction, duality.

## C05 · Perfect pairings for saturated powers

Under R-0092 hypotheses (actual lci thickening, pure single support and generic binary CI of orders 2≤r<s), Pᵢ=sat(Jⁱ), d=r+s−2: Ann(Pᵢ)=P(d+1−i) and B(d−i)=Hom(Bᵢ,S). Do NOT transfer this theorem unchanged to the generically curvilinear order-(1,1) case.

Historical label *established*. Source keys duality.

## C06 · Quadric-power cuts detect the profile

For the singleton sextic let Θ be the zero divisor of first normal q and Δₖ the punctual torsion divisor in O_Y/(qᵏ). Then Δₖ=k(9−k)Θ+2kT−2Σᵢ<ₖ Dᵢ and Δₖ=Δ₉₋ₖ. First four cuts recover Θ,T,A,B.

Historical label *established*. Source keys reduction.

## C07 · A genuine basepoint-free pencil cannot be replaced by scalar images

The source distinguishes the actual normalized socle pencil from raw numerators. In a scoped quartic-ancestor argument, the target pencil span(1,z²) and its basepoint freeness yield a contradiction after an exact two-point comparison. This does NOT prove a sextic singleton exclusion.

Historical label *established*. Source keys ramification.

## C08 · Wronskian as geometric ramification datum

R-0091 constructs a degree-four ruling pencil from cofactor binary quartics A,B when two distinct translates lie on one spectral quadric; its nonzero characteristic-zero Wronskian controls a residual contact contradiction. This is a translated-cycle theorem, not the order-(1,1) singleton classification.

Historical label *established*. Source keys spectral.

## C09 · Section plus vertical fibers: branch-level geometric constraint

Open PR #222 states that the sextic cycle forces a horizontal section and vertical fibers on the exceptional surface. Its corrected proof route must be checked in the PR before elevation to main-branch established status. Attachment multiplicities and compatibility with both global sextics remain unresolved.

Historical label *inferred*. Source keys pr222.

## C10 · Withdrawn terminal graph construction

PR #222 withdraws terminal examples: graph y=f(x) has type (3e,1); reversing type requires length-3e gluing along each line. Finite thickened-graph results are explicitly scoped; no terminal existence theorem remains.

Historical label *superseded*. Source keys pr222.

## C11 · Prolongation with varying earlier lifts

Test whether section–fiber intersections impose a joint obstruction on both endpoint lifts when the earlier exceptional tower is allowed to vary. Fixed-lift codimension alone is insufficient.

Historical label *open*. Source keys pr222.

## C12 · Resultant graph is blowup on a specified open

For regular cofactor restrictions in the h₂=0 common-quadric stratum, the actual resultant ideal equals the square of the reduced center ideal and the graph is its blowup. Positive h₂ changes the infinitesimal base structure; the same reduced support need not give the same blowup.

Historical label *established*. Source keys resultant.

## C13 · Locate fiber dimension jumps geometrically

Determine from the incidence/resultant scheme, not just a scalar vanishing condition, which restriction-gcd and attachment strata produce positive-dimensional fibers. Distinguish set-theoretic jump locus from nonreduced Fitting / Rees structure.

Historical label *open*. Source keys resultant, pipeline.

## C14 · Distinguish annihilators of powers from annihilator of an exceptional equation

A saturated J-adic annihilator identity does not itself identify Ann(q) or Ann(h) for an exceptional equation h. For the curvilinear generic algebra k(C)[v]/v⁹, if h has valuation e and unit leading coefficient, Ann(h)=(v⁹⁻ᵉ) generically; globalization needs Cartier, saturation and attachment checks.

Historical label *inferred*. Source keys duality, reduction.

## C15 · Global exceptional-equation annihilator across attachments

Compute the sheaf Ann(h) and its filtration by hᵏ at section–fiber nodes; compare with the dualized saturated filtration and record torsion at the attaching points. Avoid assuming a global splitting.

Historical label *open*. Source keys reduction, duality, pr222.

## C16 · Ramification support does not imply scheme containment

A checked local normalization example has reduced inverse support equal to a smooth curve but the Fitting ramification scheme is not scheme-theoretically contained in that curve. Prevents a tempting attachment shortcut.

Historical label *established*. Source keys ramification.

## C17 · Classical exclusions and characteristic boundary

Craighero–Gattazzo exclude a nonsingular rational quartic on a cubic carrier in characteristic zero. Moh proves monomial curves are set-theoretic CI in positive characteristic. Neither resolves the characteristic-zero unrestricted sextic case.

Historical label *established*. Source keys lit1, lit2.

## C18 · Order-(1,1) labels are normal orders, not divisor bidegrees

Keep generic normal-order (1,1) for the two equations separate from divisor types (d,e) on E and from orders along the section. Reconcile notation whenever reading PR #222.

Historical label *inferred*. Source keys reduction, pr222.

## C19 · General STCI obstruction remains independent

The wider Chow/resultant program asks which Chow cycles arise from actual homogeneous CI ideals; it cannot infer singleton nonexistence from projected cycles, nor identify all embedded ideals from a cycle. Keep this track separate from a local sextic attachment test.

Historical label *open*. Source keys chow, pipeline, pr221.

## C20 · Universal M₁=0 and cyclic rank-loss tests

Merged PR #221 gives a cyclic endpoint counterexample; uniform first-moment vanishing is false for actual translated-CI sources. Do not impose rank loss as a universal singleton/sextic obstruction.

Historical label *superseded*. Source keys pr221.

## C21 · No terminal singleton sextic in source

The PR #222 notes explicitly leave both sextic branches unresolved, and main sextic reduction leaves realization of the divisor profiles and actual homogeneous lifts open.

Historical label *open*. Source keys pr222, reduction.

## C22 · Two-cut divisor reconstruction is necessary, not sufficient

Δ₁=8Θ+2T, Δ₂=14Θ+4T, Δ₃=18Θ+6T−2A, Δ₄=20Θ+8T−2A−2B. Divisor constraints are necessary for sole-support lifts but do not manufacture actual global equations.

Historical label *established*. Source keys reduction.

## C23 · Merged and open are distinct repository states

PR #220 and #221 are merged; #222 was open on inspection. Main commit search last surfaced 0026455b (Dec 11), but this is not a guaranteed remote-head timestamp; inspect branch SHA before proof migration.

Historical label *established*. Source keys pr220, pr221, pr222, commit.

## C24 · CI validation is maintenance evidence

PR #222 reports 178 research records, 759 Markdown link checks and 51 tests. Passing these checks establishes repository consistency, not mathematical existence or a new STCI exclusion.

Historical label *inferred*. Source keys pr222.

## C25 · Attachment defects may govern the obstruction

Candidate organizing conjecture: any hypothetical order-(1,1) singleton sextic forces a nonzero point-supported discrepancy between the horizontal-section filtration and the global dual annihilator filtration at the section–fiber attachments. This is unproved and may be false.

Historical label *conjecture*. Source keys pr222, duality.
