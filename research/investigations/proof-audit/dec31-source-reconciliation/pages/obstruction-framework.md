# STCI Obstruction Framework

Research map • 23 November 2026

The objective is an obstruction to arbitrary pairs of homogeneous equations cutting out an irreducible curve set-theoretically in projective three-space. The smooth rational quartic is the test object, not the ultimate scope. Three complementary descriptions of a hypothetical complete intersection are now available: its radical via a Jacobian colon, its support cycle via finite-projection determinants and moments, and its infinitesimal structure via duality and attachment data. The central question is whether their simultaneous realizability imposes a constraint that none of them imposes separately.

# 1. Problem and status

Let S = k[x₀,x₁,x₂,x₃], C ⊂ ℙ³ an integral projective curve with homogeneous prime ideal I, and J = (F,G) a homogeneous regular sequence of degrees a,b contained in I. Put Y = V(J), d = deg C. A set-theoretic complete intersection (STCI) means √J = I. If so, [Y] = m[C] and ab = md. Conversely, because a proper complete intersection is unmixed, the cycle condition [Y] = m[C] implies the support condition. In general [Y] = m[C] + R, with R an effective cycle not containing C, and ab = md + deg R.

| Component | Status |
| --- | --- |
| Jacobian colon recovers the radical in characteristic zero under finite projection | Established; classical socle/trace theorem and R-0081 |
| Four minimal homogeneous generators for the monomial rational quartic | Established; not a lower bound on arithmetical rank |
| Finite-projection trace and determinant formulas for translated cycles | Established under the stated support/projection hypotheses |
| Mixed jet residue criterion for M₁ = 0 | Established identity in recovered discussion; normalization must be checked in proof home |
| Every translated-cycle CI satisfies M₁ = 0 | Conjectural in general; selected cases proved |
| Attachment and local rigidity identities | Established in specified strata; not arbitrary multiplicity |
| Generic irreducible projective curve in characteristic p is not STCI | Research conjecture, not a theorem; must specify a Hilbert component |

# 2. Radical recovery and the four-generator gap

## 2.1 Finite-projection theorem

Assume characteristic zero. Choose a projection to ℙ¹ whose center avoids Y, so that S/J is finite over A = k[x₀,x₃]; the displayed projection coordinates are chosen accordingly. For the quartic these are the original coordinates. The CI algebra B = S/J is finite free over A (Cohen–Macaulay over a polynomial Noether normalization). Write K = Frac A and set

```math
D=F_{x_1}G_{x_2}-F_{x_2}G_{x_1},\qquad B_K=B\otimes_A K.
```

Over a separable splitting field of K, the zero-dimensional CI algebra decomposes into local Artinian CI factors. In characteristic zero the Jacobian determinant generates the socle of each factor. Thus the annihilator of D in B_K is the nilradical. Since B is A-torsion-free, this identity descends by contraction to B. In particular:

```math
J:D=\sqrt J,\qquad (J:D)/J=\operatorname{Ann}_B(\bar D).
```

Equivalently, with a perfect relative CI duality pairing λ, the ordinary trace functional is λ(D·−), up to the common normalization. The radical of the Hermite pairing (u,v) ↦ Tr(u v) is the nilradical. Its generic rank is the degree of the reduced support under projection. This is classical algebra, not a new STCI obstruction by itself. See [Eisenbud–Ulrich, Duality and socle generators for residual intersections, Theorem 7.1 and Appendix A](https://www.math.purdue.edu/~bulrich/papers/published%20version%20of%20Duality%20for%20Residual%20Intersections.pdf), building on Scheja–Storch.

## 2.2 The rational quartic

Fix C = [s⁴:s³t:st³:t⁴]. Its ideal has one quadratic and three cubic minimal homogeneous generators (the choices of signs are immaterial):

```math
\begin{aligned}Q&=x_0x_3-x_1x_2,\\ U&=x_1^3-x_0^2x_2,\\ V&=x_1^2x_3-x_0x_2^2,\\ W&=x_2^3-x_1x_3^2.\end{aligned}
```

The scheme-theoretic ideal requires four generators: I₂ is one-dimensional; I₃ is seven-dimensional, with the four-dimensional space S₁Q leaving three new generators. The ideal displayed generates I. This concerns homogeneous equations defining the entire projective scheme, not the number of local generators at a smooth point (two), and not the number of equations defining the underlying set. Indeed this same monomial curve is STCI in positive characteristic.

For any hypothetical characteristic-zero STCI, the four identities QD, UD, VD, WD ∈ J hold. Conversely these four inclusions imply I ⊂ √J; since J ⊂ I the radical equals I. R-0081 further reduces this to the first two inclusions when the original projection [x₀:x₃] is finite on Y: the extra line in V(Q,U) is x₀=x₁=0, which is collapsed by the projection and therefore cannot be a component of Y. Unmixedness eliminates isolated support outside C. Thus

```math
\sqrt J=I_C\iff QD,UD\in J\iff \operatorname{rank}_K\big(\operatorname{Tr}(uv)\big)=4.
```

These equivalences require J ⊂ I_C and the proper CI, characteristic and finite-projection hypotheses. The rank test is on the full generic algebra; the five-row compressed Hermite test reported in the conversation is restricted to the translated-cycle locus and should not be generalized without proof.

## 2.3 What the colon buys us

Unlike a radical computation, the multiplier D is built directly from the defining pencil and has degree a+b−2. If h is a degree-e generator of I and hD ∈ J, it admits a homogeneous certificate hD = AₕF+BₕG with deg Aₕ=b+e−2 and deg Bₕ=a+e−2. The syzygies among the four generators of I must then be compatible with the Koszul syzygy of F,G. This couples the defining equations of the reduced curve to a bounded-degree element of a nonreduced CI, but the bounds still grow with a,b. Merely counting four generators versus two cannot rule out the colon.

Source: Review Merge And Branches (23 November), R-0081; compare R-0080 on failure of bounded tests and R-0082 on arrangement geometry. The exact five-row criterion and its scheme-theoretic scope require rechecking in the repository before reuse.

# 3. Support cycles, moments and jets

## 3.1 Translated-cycle locus

Let Cᵤ,ᵥ denote the transverse torus translates in the conversation's parameter convention, with spectral coordinate q=u/v, so Cᵤ,ᵥ lies on x₁x₂−q x₀x₃=0. This definition fixes the spectral coordinate independently of alternate choices of diagonal scaling. Suppose the ENTIRE CI cycle is a sum of translates, including possible residual translates, with positive integer weights nᵢ and total weight m = ab/4.

```math
[Y]=\sum_i n_i[C_{u_i,v_i}],\qquad M_1=\sum_i n_iq_i,\qquad H(A,B)=\prod_i(A-q_iB)^{n_i}.
```

Here A,B are spectral variables, not the base ring. H has first coefficient −M₁. With finite projection, the generic algebra has four geometric sheets per translated curve in characteristic zero, each with multiplicity nᵢ. Consequently Tr(μₓ₁ₓ₂) = 4x₀x₃M₁. The recovered spectral identity is H(x₁x₂,x₀x₃) ∈ J. To justify the exponent, on each generic local factor (x₁x₂−qᵢx₀x₃) is nilpotent of index at most nᵢ; multiply the factors and contract by torsion-freeness.

Under sole support C the cycle is m[C], all qᵢ=1, and M₁=m. If all translated-cycle CIs were forced to have M₁=0, the characteristic-zero quartic would therefore not be STCI. This argument allows residual translates and is not a fixed-carrier search. Residual curves outside the torus orbit are not covered by this moment formula.

## 3.2 Exact jet gate, not a universal vanishing theorem

The recovered final jet discussion writes F = f₀+x₀p+x₃q+… and G = g₀+x₀r+x₃s+…, using binary leading forms in x₁,x₂ and their first base-direction jets (here q is a jet coefficient, not the spectral coordinate). It records the mixed residue identity

```math
2M_1=\operatorname{Res}_{f_0,g_0}(ps-qr).
```

The source uses a normalized residue for the binary CI. Treat this as the recorded identity in characteristic zero with its center-avoidance and translated-cycle hypotheses; recheck the exact definition and normalization of Res before applying it in another convention. The substantive target is to prove that the mixed pairing on the right must vanish for an arbitrary pair of homogeneous equations with the stated cycle. The identity by itself proves no such vanishing.

An independent resultant description recovered from the same discussion is R(s,t)/R(0,0)=∏(1−qᵢst)ⁿⁱ, so M₁ = −Rₛₜ(0,0)/R(0,0). Here s,t are resultant parameters, not necessarily the curve's normalization coordinates. The opposite ruling identity R′=R³ does not imply a zero mixed coefficient; e.g. a first-order mixed coefficient 1 gives coefficient 3 on the opposite side. Likewise the spectral ideal identity can hide the coefficient of A^(m−1)B at low jet order.

## 3.3 Established scope and open implication

Earlier conversations establish selected invariant/eigenform and low-degree mechanisms (including the reported (3,4) and certain (4,4) translated-cycle cases). They do not establish the implication for arbitrary non-invariant, nonreduced CIs of arbitrary bidegree. Some lower-degree exclusions of the diagonal come from independent arguments. Do not promote those exclusions to a proof of the universal moment identity.

**Open theorem target:** in characteristic zero, every proper scheme-theoretic intersection of two surfaces whose entire fundamental cycle is a weighted sum of transverse translates satisfies M₁=0. Equivalently, the realizable CI locus of such cycles is contained in the moment-zero locus. Establish the implication from the equations, not from a special form chosen for them.

Source: Explain M1 Equals Zero (22–23 November). The recovered final exchange explicitly calls the general implication open even though the desired statement was agreed upon. The precise residue convention, full hypotheses of each low-degree case, and the later two-coordinate resultant coefficients should be verified against their proof homes.

# 4. Determinants and local structure

## 4.1 Joint determinant retains more than trace

Verify PR And Continue Iterations records a joint determinant on the finite-projection algebra using three degree-four forms. To avoid confusing its denominator with the Jacobian D, write B₀=x₀³x₃, P=x₀²Q, and R=x₁⁴−x₀³x₃. On the generic algebra define

```math
\Delta_Y(S,T,Z)=\det\big(S\mathrm{Id}+T\mu_{P/B_0}+Z\mu_{R/B_0}\big).
```

On the translated-cycle locus, the recovered identity expresses this determinant as the fourth power of the normalized transverse cycle form evaluated at (Z,−T,S+T−Z), in the source's homogeneous coordinates. In characteristic zero with the specified projection, ΔY=S^(ab) is the recorded sole-support criterion. Independently, simultaneous nilpotence of P/B₀ and R/B₀ cuts out the desired generic support when their common vanishing locus there is C. This support test does not use division by the multiplicity; its characteristic-p applicability must be checked separately from the characteristic-zero Chow-coordinate formula.

The determinant encodes higher elementary symmetric functions; M₁ is one trace coefficient, while the full determinant records joint spectral support. Recovered discussion also reports coefficient depth 4j for Δⱼ and a source-jet surjectivity bound for a distinguished filtration. R-0080 warns that fixed bounded tests cannot decide support uniformly as degrees grow. Thus use jet depth to locate a structural restriction, not as an assumed uniform finite cutoff.

## 4.2 Attachment and finite-modification constraints

Let T be a multiple structure along C and R a residual structure. The PR #172 review studies attachment via local lattices, conductor/finite modifications, endpoint divisors and graded pieces of the normal filtration. These constrain how a generic Artinian algebra extends across the curve. In the recovered triple stratum the identities are

```math
\tau=D_2,\qquad (H_0,H_1,H_2)=(\tau+\eta,\eta,\tau+\eta),\qquad \operatorname{length}(T\cap R)=2\deg\tau+3\deg\eta.
```

The notation refers to the PR's marked divisors and attachment filtration; the recovered excerpt gives η=2Θ+[R∩J₀]−Bᵧ. These formulas are scoped to the triple hypotheses in TR1–TR7. A recorded quadruple model (tᵈx−y²,x²) has D₂=D₃=d[P] but τ=0, explicitly warning against extrapolating the triple formula. The primitive marked-stratum analysis also reports first base-direction jet rigidity and finite-index/border closure, including f₁(v)≡λv mod v^q in its local normal form.

These are useful mechanisms because they constrain actual equations, not just cycle support. However, the full notation and hypotheses are not recoverable from the conversation excerpts alone. Do not apply them to general thickenings until the proof homes MJ1–MJ4, TS4–TS7 and TR1–TR7 have been checked. [PR #172](https://github.com/markluxton1/STCI/pull/172) is the referenced proof home; its current merge status was not established by this synthesis.

# 5. A unified obstruction mechanism

## 5.1 One duality identity connects the colon, moments and attachments

Standard finite CI duality identifies B with its A-dual up to a grading shift. The Jacobian represents ordinary trace; hence trace moments are evaluations of the same element D whose annihilator is the reduced support. In characteristic zero, if Y is supported on C with generic multiplicity m, the trace on B factors through B → S/I as m times the trace on the reduced finite algebra. More generally one has the sum of weighted reduced-component traces.

On the projective side, duality for the finite subscheme inclusion C ↪ Y gives the intrinsic colon sheaf

```math
\mathcal Hom_{\mathcal O_Y}(\mathcal O_C,\mathcal O_Y)
\cong \omega_C(4-a-b).
```

This uses the Gorenstein CI dualizing sheaf ωY=𝒪Y(a+b−4), with C Cohen–Macaulay. The Jacobian of degree a+b−2, when supported on C in this colon sense, corresponds to a section of ωC(2). For a separable projection C→ℙ¹, its reduced-trace counterpart is the ramification section in this line bundle; for the fixed quartic in characteristic zero, ωC(2)=𝒪ℙ¹(6) and the map [s⁴:t⁴] has ramification divisor 3p₀+3p∞. This explains the reported partial-trace sextic s³t³ and why it is not itself a Rao defect.

Thus the radical colon, the spectral moments, and local attachment conditions are three views of a single dualizing inclusion: the first measures its annihilator, the second its global evaluation against multiplication operators, the third its behavior at exceptional points. The common trace identity is established; a new incompatibility between its different descriptions is not yet proved.

## 5.2 Candidate A: compatibility of generator certificates and local lattices

Start with the graded module (J:I)/J, the annihilator of I/J, whose sheafification is the dualizing inclusion above. Unlike the total Jacobian, this component multiplier exists even when residual support is present. The conversation reports D≡mP_C mod J under sole support, where P_C is the element representing the reduced C-trace with the chosen duality normalization. With residuals D is the total trace representative, not the partial C-trace.

Proposed gap to close: use the four generator certificates and their syzygies to identify the image of this module in the first two base-direction jet lattices. Then compare that image to the mixed residue pairing and the attachment/finite-modification constraints. A usable theorem would exclude the prescribed reduced-trace section, or force its pairing with the spectral multiplication operator to vanish, for all choices of a,b. This is a more specific objective than restating the colon criterion. The duality and syzygy constraints alone may be automatic; isolate a non-automatic global compatibility condition before expanding the computation.

## 5.3 Candidate B: realizability equations on cycle space

On the transverse torus parameter space, regard H and the joint Chow form as homogeneous coordinates for weighted cycles. Instead of choosing a carrier and looking for a mate, study the image of the incidence of pairs (F,G) with a prescribed cycle. The desired obstruction is a polynomial vanishing on this image but not on the small diagonal. M₁ is the leading candidate. Higher coefficients provide alternatives if M₁ cannot be proved universally zero.

Test the proposed relation first against residual translates, collisions, and degenerations where support is nonreduced. Require the equation to follow from actual CI realizability rather than from an already-assumed special torus degeneration. A useful proof should explain the mechanism behind several low-degree exclusions simultaneously. The Chow and determinant identities by themselves are support descriptions, not additional equations on the image.

# 6. The positive-characteristic generalization

## 6.1 What is known

[Cowsik–Nori, Affine curves in characteristic p are set theoretic complete intersections (1978)](https://doi.org/10.1007/BF01390268) proves the affine curve result in characteristic p. It does not assert the homogeneous two-equation result for projective curves in ℙ³. [Hartshorne, Complete intersections in characteristic p>0 (1979)](https://doi.org/10.2307/2373984) supplies positive-characteristic examples including the monomial rational quartic. The literature also establishes that projective monomial curves in positive characteristic are STCI: [Set-theoretic complete intersections (1985)](https://doi.org/10.1090/S0002-9939-1985-0784166-1). The characteristic-zero rational-quartic question is classical and open in the checked survey sources.

No general theorem proving that a generic irreducible projective space curve is not STCI in characteristic p was identified in the retrieved discussions or literature check. Nor was a verified irreducible projective counterexample identified by this search. This is a limitation of the evidence, not an assertion that none exists. Source: Explore Non STCI Curves (23 November).

## 6.2 Precise conjecture and the quantifiers

For a fixed p and an irreducible Hilbert-scheme component H with generic geometrically integral curve, ask whether the geometric generic curve over an algebraic closure of k(H) is non-STCI. One cannot assert this for every component: components parametrizing complete intersections or known STCI families are counterexamples. Choose a genuinely non-CI family, and distinguish one counterexample, a geometric-generic non-STCI theorem, and a dense open non-STCI locus.

For each (a,b), form the incidence of curves and pairs of sections with the prescribed support. Proving its image is not dense in a chosen component would exclude that bidegree generically; doing so for every bidegree excludes STCI at the geometric generic point. The countably many bidegrees do not automatically give a single open non-STCI locus. This is the relevant framework for the user's suspicion, not a dimension count at one fixed degree.

## 6.3 Why characteristic p requires a different invariant

For generically separable projection, the generic local factors after splitting have lengths nᵢ. If p divides one length, ordinary trace vanishes on that factor and the Jacobian need not generate its socle. The Hermite radical can therefore be larger than the nilradical. Example: k[t]/(t^p) is a CI with Jacobian zero and nonzero socle generated by t^(p−1). The same issue makes M₁=m vanish on the small diagonal if p divides m.

Use the full characteristic polynomial or multiplicative norm rather than ordinary trace to retain multiplicities. For a split finite algebra, det(T−μ_f)=∏(T−f(Pᵢ))ⁿⁱ in any characteristic. If a multiplicity contains a p-power, the corresponding binomial coefficients can disappear but the full polynomial still detects the support. The norm is standard; the open task is to derive a CI-specific restriction on its coefficients. One can also use the componentwise reduced-trace multiplier under separable projection, even when the total trace vanishes, but this is not the same as the Jacobian.

Frobenius is a genuine source of STCI presentations, not a pathology to discard. Simply requiring F,G not to be p-th powers does not prove that their local multiplicity is prime to p. A positive-characteristic obstruction must handle inseparability, p-divisible multiplicities and Frobenius constructions rather than importing the characteristic-zero argument unchanged.

# 7. Next research steps

1. **Audit the exact shared identities.** Retrieve R-0081, the mixed residue proof, and PR #172's attachment statements. Standardize the projection, torus parameter and trace normalizations; check which statements hold for the entire translated-cycle locus. Exit criterion: a short set of precise reusable lemmas, each with hypotheses and proof reference.

2. **Construct the graded colon-to-jet comparison.** Use the homogeneous certificates for Q,U,V,W and their syzygies, the CI Koszul relation, and the dualizing inclusion. Determine whether the residue expression ps−qr is constrained beyond the identities true for every CI. Exit criterion: a specific forced relation or a proof that this proposed route gives only tautologies.

3. **Use residuals as a stress test.** Compare reduced trace on C with total trace on Y, and track the difference through the joint determinant and local attachment lattices. Test existing low-degree CI arrangements and collision strata; use the explicit triple and quadruple models to separate multiplicity-specific behavior from a general mechanism.

4. **Establish a cycle-space obstruction or change target.** Try to force M₁=0 independently of bidegree; if the condition fails or is not implied, find the first higher norm/Chow coefficient genuinely constrained by realizability. A successful condition must exclude the diagonal in characteristic zero and not rely on selecting a nice carrier.

5. **Move to general curves and characteristic p.** Choose a non-CI Hilbert component, specify generic projection and degree/genus, replace the trace-only gate by a norm or reduced-component invariant, and test against known positive-characteristic STCIs. Identify exactly which quartic arguments use the torus and which survive for arbitrary integral curves. Aim for a degree-independent obstruction on the geometric generic curve.

Research discipline: do not pursue separate carrier-by-carrier classifications unless they test one of these shared mechanisms; do not substitute local cohomology for an independently checkable obstruction. Neither fixed-degree computations nor reformulations of arithmetical rank count as progress unless they uncover a uniform constraint.

# 8. Source and verification ledger

| Starting conversation | Recovered content | Verification boundary |
| --- | --- | --- |
| Review Merge And Branches (Nov 23) | R-0081, Jacobian colon, four generators, two inclusions, Hermite rank, partial trace | Main theorem independently justified above; exact compressed test and further Rao formulas not checked in proof home |
| Explore Non STCI Curves (Nov 23) | Irreducible projective focus, generic non-STCI suspicion, limitations of local cohomology and good carriers | Conjecture only; affine theorem and known monomial examples checked in literature |
| Explain M1 Equals Zero (Nov 22–23) | Full-cycle target, spectral moment, mixed residue, resultant identities | General vanishing explicitly open; precise normalizations and special-case proof scopes need source audit |
| Verify PR And Continue Iterations (Nov 22–23) | Joint determinant, jet depth, finite-modification and attachment results, PR #172 proof homes | Retrieved excerpts support recorded formulas; complete proof hypotheses and current repository status not independently verified |

Source access note: relevant excerpts from all four named conversations were recovered, but not their complete transcripts or direct chat URLs. The mathematical statements above distinguish independently justified facts, recorded scoped claims and unresolved conjectures. Repository identifiers are navigation pointers, not a representation that the current branch was audited. The two principal reference checks are classical finite CI duality (Eisenbud–Ulrich / Scheja–Storch) and the projective-versus-affine distinction in positive characteristic (Cowsik–Nori, Hartshorne).

**Priority:** establish a non-tautological compatibility condition linking the intrinsic dualizing inclusion to the mixed jet pairing. If that fails, move to the full norm and the cycle-realizability equations rather than accumulating more isolated degree exclusions.
