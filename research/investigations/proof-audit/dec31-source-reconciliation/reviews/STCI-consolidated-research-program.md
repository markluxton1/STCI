# STCI research program: consolidated assessment and task portfolio

30 December 2026 · Consolidated working plan incorporating the historical review, current review, synthesis, independent second review, and formal-neighborhood follow-up

## 1. Literature gates and source crosswalk

### Established baseline inherited from the synthesis

| Existing baseline | What remains open in our program |
|---|---|
| [Craighero–Gattazzo (1989)](https://www.numdam.org/item/RSMUP_1989__81__171_0/) excludes any cubic carrier for smooth rational quartics in characteristic zero; [Djaljapayan, Dec 16](https://arxiv.org/abs/2612.26121) states both degrees at least five; [Dec 21 preprint](https://hexagonmath.org/pdf/2612.05475v1) claims both at least six. | The project's fixed-quartic carrier exclusion is established. The quintic preprint uses computer-assisted arguments not completely independently accepted in the project. Compare with it before degree-five research; no new low-degree exclusion project. |
| Bănică–Forster [Multiplicity Structures on Space Curves](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf), Vatne [Multiple Structures](https://arxiv.org/abs/math/0210042), and Bayer–Eisenbud [Ribbons](https://www.math.columbia.edu/~bayer/papers/Ribbons_BE95.pdf) give CM filtrations, locally free intermediate quotients for suitable pure structures on smooth support, and square-zero extensions. | Which full extension classes and section maps occur in actual degree-limited embedded algebras, beyond the first ribbon. |
| Ordinary residual sequences, [liaison and the Noether sequence](https://arxiv.org/abs/math/0003075) in Gorenstein schemes under pure CM hypotheses, and hypersurface matrix-factorization/periodicity under nonzerodivisor hypotheses. | Variation of higher **actual** maps and global lifts at the relevant twists, not another formulation of standard exactness or linkage. |
| [Eisenbud–Schreyer](https://arxiv.org/abs/math/0111040): the Chow form of the associated cycle is the determinant of its Chow complex. [Haiman–Sturmfels](https://arxiv.org/abs/math/0201271), Thm. 3.6, gives finite supportive-degree reconstruction for a fixed multigraded Hilbert function; nested Hilbert/Quot schemes and [Evain](https://arxiv.org/abs/math/0107041) organize incidence and deletions. [Tevelev](https://arxiv.org/abs/math/0412329) gives tropical compactifications with flat torus multiplication; [Li](https://arxiv.org/abs/math/0611412) treats building-set arrangements under intersection hypotheses. | Relative images of constrained homogeneous motions and limiting kernels, including rank/purity/postulation changes. Neither tropicality nor fixed Hilbert function reconstruction settles flatness of all embedded deletion maps. |
| [Hartshorne–Polini](https://arxiv.org/abs/1301.3222), Prop. 7.1 and conductor sequence: fixed-carrier positive almost-Cartier divisor relation in the appropriate hypersurface setting, with finitely many singular points along the curve. | Actual descent through incomplete section algebras and full conductor, particularly when the carrier is generically singular along $C$. |
| [Granger (1983)](https://www.numdam.org/item/MSMF_1983_2_8__1_0/) gives constant-colength order-lowering for complex punctual plane ideals of order at least two; [Graber–Harris–Starr](https://arxiv.org/abs/math/0109220) gives a section over a smooth curve for proper families with rationally connected general fiber in characteristic zero. | Function-field descent, bounds on homogeneous degree, attachments, and existence of actual moving families. The hypotheses are not automatic. |
| [Hartshorne–Polini, Quasi-cyclic modules](https://arxiv.org/abs/1907.05472), Example 5.3(c): codepth at least two implies quasi-cyclicity; STCI gives the relevant necessary condition. | Direct-system multiplication through unbounded degrees. Not equivalence of one two-target ancestor test to STCI. |

The source reviews contain further literature-specific gates, including primitive multiple structures (Ellia), singular incidence congruences, and monomial/binomial constructions in positive characteristic. The proposed milestones below are old, identified gaps or their consolidation, not conjectural new derivations.

**Additional formal-geometry and carrier gates.**

| Existing theorem/theory | Scope and remaining gap |
|---|---|
| [Hironaka–Matsumura, *Formal Functions and Formal Embeddings*, Thm. 3.3](https://doi.org/10.2969/jmsj/02010052): a connected closed subscheme of positive dimension in projective space over an infinite field is universally G3. | Applies to \(C\), supported thickenings, and connected positive-dimensional full intersections in the ambient projective space. The global field of formal rational functions along \(C\) equals the ambient function field. This does not automatically extend the G3 conclusion to either carrier, identify arbitrary formal ideals with homogeneous schemes, or remove degree restrictions. Compare actual marked formal diagrams and the algebraization/lifting already present. |
| [Calaque–Căldăraru–Tu](https://arxiv.org/abs/1306.5260) encode the formal neighborhood of a smooth closed embedding in smooth algebraic geometry by Lie-type structures on the shifted normal bundle. [Abate–Bracci–Tovena](https://arxiv.org/abs/math/0612449) study the holomorphic splitting/linearization problem. | The normal bundle and its determinant are not the entire formal neighborhood. Use appropriate existing smooth-embedding theory; the two possibly singular carriers and nonreduced intersection, together with their maps, require the actual diagram rather than a claim about each smooth embedding separately. |
| [Stacks, completion for Noetherian rings](https://stacks.math.columbia.edu/tag/0BNH): exactness on finite modules and flatness; [Migliore–Nagel, liaison](https://arxiv.org/abs/math/0205161). | Completion preserves colon/linkage data on the formal domain, but the geometry of successive distinguished filtrations and full residuals is not settled by the base-change identity. Completion along \(C\) omits disjoint residual components. |
| [Benoist](https://www.numdam.org/item/BSMF_2011__139_4_555_0/), [Brevik–Nollet, Thm. 1.1](https://arxiv.org/abs/0806.1243), and [Cools–D'Adderio–Jensen–Panizzut](https://arxiv.org/abs/1709.07254). | Family Bertini bounds, very general normal surfaces with base locus under the relevant generation/degree/embedding dimension hypotheses, and gonality of curves on a quadric are baselines for K. Do not use a generic normal statement to rule out exceptional or generically nonnormal carriers. The seven-point project notes already give a stronger special-purpose same-degree descent and recognition test. |

### Full coverage and assignment crosswalk

| Previous topic | Past P | Current C | Revised assignments |
|---|---|---|---|
| T1 — filtered ideal, torus limits, broken quadric, endpoint comparison | D, F, I.1 | 1, 2 | A1; share actual maps with F2/F3 |
| T2 — static predecessor, normal layers, higher extensions | E static, B local | 3, 7 | A2; share intrinsic extension comparisons with F1 |
| T3 — residual absorption, weighted attachment | E moving | 4, interface 2 | A3; formal power towers F3 are a different experiment |
| T4 — spectral/Chow fibers, relative moduli | G, H | 5, 6 | B1 and B2 independently |
| T5 — normalization, pointed curves, opposite pencils, inverse support | C, I.2 | 8 | K1a/K1b, K2 and E1 separately |
| T6 — ruled normal pairs and rational descent | I.3 | 9 | K3, not K1 or A3 |
| T7 — global marked root towers and multipliers | B global | interfaces 3,7,9 | R1, optional R2 |
| T8a — local cohomology and common ancestors | A | background | L1 audit/conditional |
| T8b — complement/nonstable generation and Rees geometry | M | background | Archive distinct paths |
| T9 — sextic contact profiles | K | controls 1,4 | A1/A3 benchmarks |
| T10 — flags, incidence, projections, tropical tetrahedra | L | interfaces 1,2,6 | Use only for relevant A1/B2/F2 comparisons; K2 has a separate exact question |
| T11 — arithmetic constructions/lifts | J | controls | Presentation-stability benchmark |
| Simultaneous formal neighborhoods | DR01–04, DR16; partly overlaps D/E/F/I in P | partly overlaps 1–4,7–8 | F1, F2, F3 promoted; not captured by identifying just q-adic layers or CM predecessors |

Every recorded T-topic and P/C inventory entry retains a disposition. The formal work is restored as an explicit program because the earlier synthesis did not separately account for it. Additional archive recovery can reveal further distinct questions; do not interpret this review as proof of exhaustive past-conversation coverage.

## 2. Decision-ready portfolio

| Task | Main mathematical output | Status |
|---|---|---|
| A1 · Actual homogeneous filtered source | First changing higher source image on real families, plus new attained-section information | Active |
| A2 · Embedded pure multiple structures | Actually realized higher extension/multiplication and effect on equation/minimum/attachment spaces | Active independently |
| A3 · Relative absorption and attachments | A real homogeneous arc and first new source/attachment specialization | Bounded shared task |
| B1 · Translated realization | Relative image and closure of allowed equation kernels; genuinely constrained motion | Active |
| B2 · Embedded moduli/deletions | Exact reconstruction fiber, missing compatibility datum, full Hilbert versus pure hull | Active bounded independently |
| K1a · Intrinsic carrier recognition over K | Valid singular marked completions or exact ambiguity; constant-equation locus | Promote to active bounded |
| K1b · Mate divisors over K | Actual positive Cartier-divisor and section image across a recognized family | Active workstream, needs usable family |
| K2 · Opposite endpoint common lifts | Actual two-full-cut compatibility, thick common-line remainder, conductor | Conditional bounded |
| K3 · Ruled-punctual completion over K | One rational special motion and actual two-degree lift/attachments | Conditional bounded |
| F1 · Formal neighborhoods of C and Z | Distinguished ideal filtrations, embedding/retraction/extension geometry, beyond graded normal data | Recover/audit, then active bounded |
| F2 · Simultaneous carrier neighborhoods | Compatibility and variation of the two actual embedded hypersurface formal germs and their common intersection | Active bounded after selecting comparison |
| F3 · Formal neighborhoods of S,T and residuals | Two-axis surface-thickening/residual system and comparison of forced versus genuine attachment data | Active bounded pilot |
| E1 · Elliptic inverse support | Full length-12 supported inverse locus, then actual four-section descent | Queued bounded |
| R1 · Moving marked towers | First-unmarked existence and attainable affine trace offsets as earlier lifts vary | Strongest original dormant restart |
| R2 · Octic multiplier geometry | Parameterized multiplier/fixed-divisor/joint-generation geometry | Optional bounded |
| L1 · Local cohomology | Resolve provisional quartic-ancestor proof, then study new multiplication | Audit/conditional |

The four programs are not four unrestricted exclusion campaigns, nor are all these assignments concurrent. The main review priority remains actual mathematical development; choosing a new active assignment should depend on the maturity of its inputs and the distinctness of the first product.

## 3. Program A: separate homogeneous source, intrinsic extensions and actual motion

The original unification remains useful: all three tasks ask how an actual degree-limited homogeneous intersection gets its embedded structure. But the mathematical mechanisms differ.

### A1. Global filtered ideal and homogeneous source images (T1)

**Input:** a proper homogeneous pair, its actual ideal, and the moving quadric or common joining-line geometry.

**Known:** the local monomial-string gluing calculation describes adjacent-colon jumps and universal attachment contributions in its scope. Standard residual sequences give the missing-lift space. For \(J_r=(\mathcal I:q^r)\), \(\mathcal C_r=\operatorname{im}(J_r\to\mathcal O_Q)\), \(k=d-2r\), use
\[
0\to J_{r+1}(k-2)\xrightarrow{q}J_r(k)\to\mathcal C_r(k)\to0.
\]
A q-step costs two ambient degrees. Universal Tor in the broken-quadric restriction of a free module is not a new defect. The residual sequence is not itself a new lifting theorem.

**Question:** how do the changing actual higher connecting maps and degree-compatible section images arise when lower normal rows coincide?

**First deliverable:** explain the already observed R-0150 difference in the degree-\(5j\), contact-\(3j\) mate section space for the moving carrier \(F+\lambda q^2\) via the first genuinely changing map, then determine an additional attainable contact space or linked attachment rather than merely rediscovering the jump. Compare with a second actual family, such as the powered \((8,10)\) fixed-cycle shear with two occupied quadrics. Retain all occupied quadrics and the actual equation/pure-hull distinction; do not assume \(q^N\in I\) unless it holds.

**Why previous searches stopped:** independently maximizing scalar endpoint capacities failed; the correction to a pure hull can have either sign. Opposite pure hulls can agree while parameter torsion differs (the recorded (20,8) comparison). Moving all axes still measures pullbacks of the same Chow divisor. A flat limit need not retain a CI presentation. The Cartier model of a multiple of C on Q is locally CI yet does not admit the desired homogeneous realization because of its ruling imbalance. Keep these controls, not independent obstruction campaigns.

**Endpoints and full initials:** keep joint transport, gluing, common axes and the distinction between coefficient torsion and forced attachment here. Only separate further if a precisely defined simultaneous source-map comparison supplies information not recovered by A1. Independent coefficient capacity maximization has already failed.

**Gate:** stop new local formalism if it produces only the standard colon sequence or a new calculation of a known length. Source images and not just scalar dimensions should matter.

Sources: [filtered gluing], [R-0150](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/quartic_pencil_contact_slopes.md), [occupied quadric linkage](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/occupied_quadric_residual_linkage.md).

### A2. Actually realized embedded multiple-structure extensions (T2)

**Input:** an embedded pure multiple curve on \(C\), including nonprimitive and nongenerically-Gorenstein examples; its canonical CM/predecessor filtration, multiplication, and ambient equation spaces. This is not automatically equivalent to the q-adic filtration or the degeneration-parameter filtration of A1.

**Known:** [Bănică–Forster](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf), [Vatne](https://arxiv.org/abs/math/0210042), [Bayer–Eisenbud](https://www.math.columbia.edu/~bayer/papers/Ribbons_BE95.pdf), plus project results already describe successive CM layers, square-zero extensions, and numerical/linkage recognition. In the stated pure \(m[C]\), \(m\ge2\) setting, R-0209 gives \(s\ge14-4a-16m/a\) for the largest socle splitting degree \(s\) and least equation degree \(a\), with equality recognizing a homogeneous CI. Re-proving or assuming strictness is not the task.

**Why previous searches stopped:** shorter subintervals, graded degrees and even first normal actions can leave a top-to-bottom extension ambiguity. The direct product test cancels; small length-four/five comparisons and deeper line-supported CI controls show finite-depth information can miss later minima. These are not quartic all-degree exclusions.

**Question:** what higher *actual embedded algebra extensions* are possible, and how does their variation change the homogeneous equation spaces? The first ribbon or a list of splitting types does not reconstruct the full algebra.

**First deliverable:** choose an existing varying length-four/five (or suitably simple higher) family with a noncanonical rank-two layer and characterize one realized higher extension image and its effect on a subsequent quotient, minimum, or actual homogeneous section. Preserve the ambient embedding, including actual actions and higher relations. Use one calibration example shared with A1, but the family need not itself be a CI and need not be the R-0150 carrier. The test is new information about a *realized* embedded algebra, not abstract Ext dimension.

**Interface:** A2 supplies explicit extension classes and how degree minima change; A1 supplies the actual degree-source maps. Their outputs can be compared where a given family supports both descriptions. Neither project should stop if the other is unable to progress. Both can inform B1/B2.

**Gate:** no general small-length classification unless the explored stratum reveals a mechanism that survives variation. No proof attempt based solely on R-0209 strictness, numerical normal partitions, or assuming a unique intermediate double.

Sources: [R-0209](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/least_surface_socle_bound.md), [successive extensions], [length-four geometry], [length-five geometry].

### A3. Actual relative residual absorption (T3)

**Input:** an actual homogeneous arc with a moving primary scheme and residual, not an arbitrary formal punctual deformation.

**Known:** the quartic partial-absorption family and CC1–CC8 already track several changes, including once-link and effective support jets. In the sextic example R-0049 two thick marks merge with multiplicity transfer \(3+3\to6\), while a twelvefold line remains. R-0217 and R-0223 give scoped last-unit fixed-predecessor exclusion and attachment relations; R-0221 retains weighted top multiplication information.

**First deliverable:** on an actual partial absorption with the original degrees preserved, describe the first additional change in the homogeneous section image and relate it to weighted multiplication, full versus reduced attachments, parameter torsion and base change. Explicitly distinguish a movement of an existing residual from a genuine absorption. A2 supplies relevant local predecessor extension comparisons; A1 supplies degree-source tools.

**Logical boundary:** no evidence in these examples proves that every hypothetical singleton CI admits a suitable incoming homogeneous arc. That assertion would be an independent theorem, not a conclusion from an attachment inequality, local smoothability, or K3's local rational motion. Record the missing theorem as a dependency **only for a universal last-collision strategy**, not for useful A3 work. Do not spend effort attempting it until actual family geometry supplies a reason.

**Gate:** if the calculation only repeats the existing CC results or R-0049, simplify rather than extending a list of degree-specific examples.

Sources: [R-0217](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/moving_predecessor_and_attachment.md), [R-0223](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/canonical_degree_and_attachment.md), [R-0221](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/limiting_attachment_and_top_multiplication.md), [CC1–CC8](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/relative_chow_collision_control.md), [R-0049](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/sextic_residual_absorption.md).

## 4. Program B: distinguish realization from reconstruction

The [27 December working agreement] asks, over a prescribed marked cycle in fixed projective space, which embedded *pure schemes* occur and which are homogeneous CIs. It also expressly asks for symmetric reconstruction through all single-deletion maps, including boundary and infinitesimal information. The moduli task therefore cannot be made contingent on B1 finding a new complete intersection.

### B1. Actual scheme/CI fibers over translated cycles

**Input:** a specified cycle \(\sum n_i[C_{p_i}]\) in a fixed frame, and a relative embedded Hilbert stratum; preserve both the allowable homogeneous equations and the target cycle.

**Known:** R-0147 is a smooth \(\mathbf G_m\)-family of ideals over a fixed cycle, but a single longitudinal torus orbit; it is not an intrinsic numerical-rank jump. The existing \((8,8)\) fixed-cycle family \(I_\tau=(P^2+\tau HQ,Q^2)\) has a specified weight-four split liftable at \(\tau=0\) and not otherwise. The powered \((8,10)\) shear changes higher marked data on a fixed full cycle. These demonstrate information lost by moments and Chow data, not new targets to recompute.

**Why previous searches stopped:** R-0089 disproved universal first-moment vanishing for actual weighted translated arrangements. Central rank alone does not distinguish the known (3,2) nonempty versus (4,1) empty locus in the marked apolar realization; its middle coefficient does in that scope. Fixing spectrum forgets still more than fixing the full cycle. Use these as calibrated source comparisons, not new conjectures that a finite number of moments suffices.

**First deliverable:** track the actual relative image and closure of allowed degree-compatible equation kernels at one rank or purity boundary over varying embedded predecessors on a specified stratum. Compare full limiting ideals, pure hulls and the special-fiber kernel. Demonstrate one further constrained translated motion or a precise failure of a lift in the translated incidence subspace. The larger ambient CI-to-Chow tangent space is not a substitute.

**Gate:** do not add a finite invariant merely because it separates examples already separated by recorded data. Do not overclaim a fixed embedded predecessor: under the fixed-polynomial one-copy hypotheses in the synthesis, if one top is a CI in the stated degree range, the other coincides. Vary predecessors where appropriate.

### B2. Embedded moduli, deletion and reconstruction

**Input:** configurations and actual embedded schemes with specified marking/deletion choices, Hilbert strata and relative quotient data. Distinguish the three objects: configuration compactification, full flat Hilbert family, and pure hull. Flatness of the last two is not interchangeable.

**Known:** the project has an exact one-step pointwise extension/restriction criterion. The signed triples share specified lower collision data and have different quintics; the larger signed-cluster example has differing CI status with common proper *cluster* deletions. This does **not** establish equality under every proper subset or deletion outside the cluster. Specific S12 or endpoint-quartic flatness failures constrain those designs, not every alternative.

**Why earlier constructions stalled:** Fulton–MacPherson screens alone can forget the Hilbert collision type; the particular S12 and endpoint-quartic designs have specific flatness failures. These failures are scoped to those designs. The symmetric reconstruction, hübschness, flat forgetful maps, fibers embedded in broken toric varieties, and tropical recovery as a linear slice remain goals where they help recover the embedded family. They are not imposed as prerequisites to understanding the first fiber.

**First deliverable:** determine a precise relative deletion fiber on one collision stratum, including the missing higher compatibility or extension datum, and show how it behaves for an additional deletion outside the known cluster when relevant. Record what is recovered by the joint deletion map and what remains undetermined, including infinitesimal directions where feasible. Work with a specified full flat family and its pure quotient separately. A non-CI family is a legitimate starting point; no need to wait for B1 to find a new realization.

**Established theory gate:** use [Evain's configuration compactifications via Hilbert schemes](https://arxiv.org/abs/math/0107041), nested Hilbert/Quot incidence, and [Haiman–Sturmfels, Theorem 3.6](https://arxiv.org/abs/math/0201271), which gives finite supportive-degree reconstruction for a fixed multigraded Hilbert function. These do not solve deletion faithfulness for arbitrary positive-dimensional thick curves, compatible choices of subschemes on repeated support, or simultaneous flatness across Hilbert-function changes. The M0n closed-immersion theorem and type-D toric family results referenced in the working agreement are models, not direct theorems for this setting.

**Gate:** only undertake a new fan, blowup, tropical embedding or simultaneous flatness construction after showing that the added parameters address a missing actual scheme/equation distinction. The question *which* schemes a deletion retains comes before proving desirable properties of a candidate compactification. Preserve these desiderata but do not turn each into another simultaneous research campaign.

**Interface:** B2 can supply new parameters or relative extensions that B1 measures using equation kernels. B1 can supply constrained examples and distinguish what is necessary to remember; B2's reconstruction is independently valuable even on schemes not cut by two surfaces.

Sources for B1/B2: [R-0147](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/quartic_quintic_ideal_fiber.md), [actual constrained motions](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/actual_ci_chow_deformation_geometry.md), [signed cluster note], [full Chow scheme fibers](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/full_chow_scheme_fibers.md).

## 5. Program K: function-field geometry of carriers

The general seven-point construction is distinct from individual normalized-carrier constructions and from opposite-plane common-lift tests. The project question is no longer just fixed-carrier recognition; it is variation of actual carriers and pointed curves, and their attainable divisors.

### K1. The intrinsic geometry of surfaces as pointed curves over K

**Existing project mathematics.** For a fixed integral carrier \(S=V(F_a)\) containing \(C\), take a general binary septic \(D\) and quadratic lifts
\[
A|_C=sD,\qquad B|_C=tD.
\]
The chosen pencil restricts to \(u=t/s\) on \(C\). Let
\[
X=V(F_a,B-uA)\subset\mathbf P^3_K,\quad
Y=X\setminus\{p_1,\ldots,p_7\},\quad P=c([1:u]).
\]
Here the \(p_i\) are the fixed marks from \(D\), and \(P\) is K-rational. The [one-rational-point note] establishes, for the indicated general pencil with integral reduced members and an off-C base point, a **same-degree** equivalence for every \(b>0\): global mates on \(S\), up to \(k^\times\), correspond to sections of \(\mathcal O_Y(b)\) with zero set exactly \(\{P\}\), up to \(K^\times\).

This includes carriers generically singular along \(C\); the actual local ring at \(P\), not merely its normalization, is retained. No additional arbitrary pole condition at the seven omitted marks is imposed. The project's descent argument clears whole reduced vertical fibers and uses the surviving off-C base point and the S2 property. This has already addressed degree-preserving descent **in this construction**. It would be a mistake to make K1 wait for a separate normalized-surface conductor test.

For existence in some degree there is also a partial normalization criterion at \(P\): a positive relation involving the points above \(P\) and the pulled-back polarization suffices after taking a power through the conductor, while all other singular local rings are retained. This is not the same as prescribed-degree lifting from an arbitrary normalization. For \(a>2\) the existence question has a formulation using a positive power of the actual dualizing bundle of the marked affine curve. Neither equivalence determines the possible marked curves as \(S\) varies.

The [recognition note] is already substantial. Under its stated generality hypotheses write \(Z\) for the intrinsic completion regular at the added boundary, \(h\) for the total branch degree and \(\delta\) for the normalization colength at the mark. It records
\[
\#(Z\setminus Y)=7h,\qquad (a-1)^2=p_a(Z)+7\delta.
\]
It supplies a linear-series, constant-frame and saturated degree-zero defining-line test for recovering a carrier from its pointed curve. Suitable rank-four series recover a projective cut on a smooth quadric; a defining line of degree zero in the moving quadric equation bundle \(\mathcal V_a\) is precisely the existence of a constant degree-\(a\) polynomial in the specified frame. Smooth-mark recovery is unique in the stated setting; uniqueness of the successful completion when \(P\) is singular is explicitly unresolved. A family \(F_0+uF_1\) with negatively twisted defining line is an existing non-descending control despite the correct bidegree and marks.

The same note relates \(\operatorname{Pic}(Y)\) to \(\operatorname{APic}(S)\) and the remaining exceptional base points, with a free cokernel in the specified situation. The local unit kernel \(\bar R^\times/R^\times\) survives in \(\operatorname{Pic}(Y)\) and disappears upon normalizing the mark. Consequently this is not simply a problem about the normalized Jacobian.

**What is genuinely unfinished? Two assignable work packages within K1.**

- **K1a — Carrier recognition and variation.** Study the image and fibers of the construction as carriers and admissible auxiliary pencils vary. In one explicit generically singular family, determine the ambiguity in valid projective completions/linear series at the singular mark, or characterize a scoped image of the constant-equation locus. Distinguish dependence on the chosen auxiliary pencil from intrinsic data of the carrier, and test a further comparison beyond the known negative-degree example. Recovering the actual carrier is a goal independent of finding a mate.
- **K1b — Attainable supported divisors on actual marked curves.** With a realized pointed family and polarization \(H\), examine the image of effective Cartier local equations supported at \(P\) in the actual Picard group and the degree-compatible section locus. Distinguish fixed-degree descent from some-degree descent after powering; retain the local ring and normalization-unit contribution, and compare branch orders and conductor data when needed. A meaningful deliverable is a description of this relative image or an exactly delimited empty/nonempty locus, not another equivalence saying that a mate is a section with one zero.

K1a and K1b are different questions. K1b requires an actual recognized family, **not a complete solution of K1a**. Start with an existing family; do not make both depend on solving the general classification of singular completions. The quartic-pencil ratio work below supplies useful local information for either package.

**Prior stopping point:** the initially asserted general normal-carrier exclusion was withdrawn because smoothness along C matters. Normalization classes and low-order joining-line ratios miss higher conductor/mixed-ring data; recovering a complete local germ is not the same as a degree-limited global section. These limits motivate the two separate work packages rather than another fixed-carrier numerical criterion.

**First pilot task:** pick one actual singular carrier family from the existing notes, fix the seven-point pencil where its hypotheses hold, and compare the recognized completed cuts and genuine supported divisor/section data in a nontrivial variation. Determine what is explained by existing class and local-ring results and what changes with the actual family. If the geometry gives a recovery/ambiguity theorem without finding a mate, that is success. If it yields only the established fixed-carrier equivalence or a generic smooth-carrier Noether–Lefschetz exclusion, stop rather than covering arbitrary K-curves.

**Why the literature does not already dispose of this task.** [Benoist's family Bertini bounds](https://www.numdam.org/item/BSMF_2011__139_4_555_0/) are the starting point for the special pencil; the project notes give the strengthened nonplane quadric argument used here. [Hartshorne–Polini, Proposition 7.1](https://arxiv.org/abs/1301.3222) gives the positive APic relation exactly when the curve meets the singular locus in at most finitely many points. It is not a direct theorem for all generically nonnormal carriers. [Brevik–Nollet, Theorem 1.1](https://arxiv.org/abs/0806.1243) gives the free generators of the class group of a very general normal surface with the prescribed supported base locus under the stated embedding-dimension, generation and degree hypotheses. Use it before undertaking generic carrier classifications. Exceptional carriers and generically nonnormal ones remain outside that conclusion. Generalized Jacobians, relative Picard schemes, conductor exact sequences, and Gorenstein Abel maps describe general ambient machinery, not the particular image of admissible marked Cartier divisors on these actual cuts. [Cools–D'Adderio–Jensen–Panizzut](https://arxiv.org/abs/1709.07254) is relevant to bidegree curves and gonality; the project already has its own recovery argument for the two ruling pencils. On smooth projective cuts, prescribed pluricanonical zero strata are also established geometry (e.g. [Bainbridge et al.](https://arxiv.org/abs/1610.09238)); this does not determine the realizable constant-equation locus, nor the singular affine case.

### K2. Opposite endpoint generic cuts and common polynomial descent

**Independent mathematical object.** Opposite plane pencils use two embeddings of the longitudinal function-field coordinate into the common surface field, agreeing on \(C\) but not necessarily on \(S\). This is not the seven-point construction with all vertical members integral, and it is not the universal broken-quadric source comparison in A1.

The [two endpoint pencils note] already separates:

1. the relation on each individual generic plane curve;
2. compatibility of representatives on the generic joining-line finite algebra, where equality of norms, branch orders, or classes does not force a common rational section;
3. the polynomial common-lift test via the full remainder on the common line, including nonreduced intersections;
4. the global conductor/vertical conditions in singular cases.

The note gives exact polynomial matching tests and counterexamples to unqualified matching in stated domains. The related [quartic pencil and blowups note] is an especially important interface: two systems can have identical labelled residual classes (degree-46 examples) but different second transforms. The three actual ratios in a common frame, with joint multiplication, recover the completed first transform and local data with conductor-bounded jets under the stated hypotheses. Do not derive that local recovery again. Compare what framed local information does and does not supply for **global** common lifts.

**First deliverable:** in an actual singular neither-axis carrier family with two prescribed full generic cuts, identify whether failure (or success) lies in matching their rational sections, the thick common-line condition, or the degree-limited lift through the full conductor. An exact structural failure in a specified family would be progress even without a successful mate. If such a family is not available, first define its realizability problem precisely; do not simply generate unrelated ratios or compare class lists.

**Gate:** use existing class/vertical restriction and polynomial matching theory; if the next statement only recasts the already known criterion, hold K2 dormant. It may share carrier examples with K1, but one is not a logical prerequisite of the other. Do not mix K2 with T1 endpoint conductor capacities, which concern a different global source comparison.

### K3. Ruled pencils and function-field descent of lower normal terms

**Independent mathematical object.** Fix an ordered coprime top pair in the two transverse variables over \(K\). The task is about a parameter variety of lower-term **punctual pair completions**, length preservation and whether its points over \(K\) give original-degree equations globally along \(C\). It is not a classification of fixed carriers over K. A length-preserving local deformation also need not absorb a residual component.

Use [Granger (1983)](https://www.numdam.org/item/MSMF_1983_2_8__1_0/) before redoing local order-lowering. It gives constant-colength order lowering of complex punctual plane ideals of order at least two, not rational sections over the function field or simultaneous bounded homogeneous lifts. [Graber–Harris–Starr](https://arxiv.org/abs/math/0109220) requires the appropriate proper family with rationally connected general fiber. These hypotheses are not automatic for completion spaces. The recorded cubic depth-two genus-one normalization and very-general no-rational-section statement are provisional scoped results, not an exclusion of special tops.

**First deliverable:** verify the provisional completion-space claim to the extent needed for a particular rational special motion. Select one existing nontrivial special rational lower-term motion compatible with the actual top sources, follow its coefficients including poles/bad-top behavior, and decide the lift into the two original homogeneous degree spaces and full endpoint attachments. The ruled pencil retains its exceptional-section base scheme, not merely its length. This is a separate task even if the resulting lift can supply an experiment to A3.

**Gate:** only promote to a broader investigation if a transferable descent mechanism or a meaningful structural description of failure emerges. Do not classify all deeper completions or seek rational connectedness for a general space before the first actual test.

Sources: [ruled-surface pencils], [depth-two cubic cover], [R-0226](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/rescaling_and_descent_of_normal_forms.md).

## 6. Program F: simultaneous formal neighborhoods and residual geometry

### Why this is a distinct program

The December 8–9 discussion was about the entire diagram of embeddings, not merely the algebra of the multiple curve. DR01 explicitly preserves the user correction to retain the actual intersection, not just the reduced support. DR02–03 pursued ribbon extension, the missing monomial and higher normal motion of both equations. DR04 pursued longitudinal and transverse actions in opposite endpoint frames, and DR16 retained the joint ambient/paired-projection mixed-term question.

This work did not disappear because its mathematical objective was exhausted. It was partly absorbed by the later filtered-ideal and predecessor work, and partly remained in a provisional recovery archive. It is important to distinguish a genuine formal geometry question from merely re-expressing A1 or A2: Program F compares the **maps of formal embeddings** and their higher-order compatibility. It is also distinct from the generic transverse algebra over \(k(C)\), which does not on its own contain the transitions along all of \(C\).

For the singleton case the diagram is
\[
C=Z_{\mathrm{red}}\subset Z=W=S\cap T\subset S,T\subset M.
\]
For actual comparison families with residual \(R\), keep \(C\subset Z\subset W\) and the full residual in the diagram. There is no requirement that a candidate comparison already be an STCI.

**Four distinct formal objects to retain:**

- The ambient formal schemes \(\widehat M_C\) and \(\widehat M_Z\), together with the distinguished ideals \(I_C,I_Z\) and their separate powers.
- The formal neighborhoods of \(C\) and \(Z\) inside each of \(S,T\), and the maps to the ambient completion induced by their actual inclusions.
- The global formal schemes \(\widehat M_S\) and \(\widehat M_T\) along the surfaces themselves, not just the carrier germs along the curve.
- The full common intersection formal system and the residuals/attachments, including components away from \(C\).

Since the reductions of \(Z\) and \(C\) agree, their ideals define cofinal topologies in the Noetherian ambient space:
\[
\widehat M_C\simeq\widehat M_Z.
\]
This is a standard fact, not a proposed new result. The **marked ideals and their finite towers** are nevertheless different. For \(W\) with residual support, one cannot identify the completion along all of \(W\) with completion along \(C\). Treat the intrinsic nilpotent extension \(C\subset Z\), its ambient embedding, and the two carrier maps as distinct parts of the same diagram. Retain the polarization and the actual degree-labelled defining sections rather than quotienting out every ambient or formal choice.

### F1. Ambient formal neighborhoods of C and Z

**Question:** What geometry of the embedding is retained by the entire \(I_C\)- and \(I_Z\)-adic towers, not just their associated graded structures or the normal bundles? In particular, where do retractions, higher transition classes, and multiplication/normal actions distinguish actual embedded thickenings?

**Existing calibration and evidence.** On the normalizing line \(C\simeq\mathbf P^1\) the normal sequence from \(C\subset Q\subset M\) is
\[
0\to\mathcal O_C(6)\to\mathcal O_C(7)^{\oplus2}\to\mathcal O_C(8)\to0.
\]
It is nonsplit, but the determinant gives the same adjunction conclusion. A distinct tangent/conormal extension controls first-neighborhood retraction. The ruling projection \(Q\to\mathbf P^1\) gives a retraction along \(C\) (with the ruling restricting isomorphically), and the previously reported ambient nonretraction of the first infinitesimal neighborhood needs actual source/proof recovery. Do not conflate a nonsplit normal sequence, the conormal extension, extension of a vector bundle, and the retraction of a formal neighborhood.

DR02 reported a primitive ribbon example with a conormal line \(\mathcal O_C(-6)\), an exceptional-section normal sequence on the blow-up, a chosen tangent-plane map supplying the omitted \(s^2t^2\) in the quartic linear series, and higher extension obstructions. Its precise parameterizations and some proof details were not recovered. Treat these as recovery targets, not a new multiplicity-four exclusion. Earlier general symbol-lifting exact sequences are known, and the archive's missing-section dimension formulas are not usable as theorems without the original definitions and scope.

**First product:** recover and audit the simplest actual retraction/transition comparison for \(C\subset Q\subset M\), then compare one actual embedded higher structure \(Z\) whose lower normal information agrees with another but whose distinguished embedding/tower data changes. State explicitly which order and which compatibility map carries the difference. Use current A2 length-four/five examples when suitable; do not require a CI or primitive structure. The deliverable must tell us something about an embedding or the compatibility of a lift, not merely list the graded normal symmetric powers.

**Literature gate:** the conormal sequence, smooth-embedding formal splitting theory and Hironaka–Matsumura are available. Use the simplest applicable established theory. Do not launch a full classification of formal neighborhoods of all rational curves or automatically infer carrier G3 from ambient G3. The existence of globally defined formal rational functions is not the same as arbitrary finite local functions at the generic point having bounded-degree ambient lifts.

**Interface with A2:** A2 starts with the actual embedded CM predecessor algebra and asks which of its extensions are realized. F1 starts with the ambient/formal embeddings and asks which transition and lifting geometry induces and distinguishes them. Both can study a common example without either becoming a prerequisite to the other.

### F2. Simultaneous formal neighborhoods of the carrier surfaces along the intersection

**Question:** How do the two actual carrier neighborhoods map into the same ambient formal scheme, and which data of their joint diagram is not determined by either separately?

Use the entire diagram of the two formal quotient structures by the actual hypersurface ideals, their restrictions to \(Z\) and to its successive embedded thickenings, and the compatibility of chosen normal directions and higher lifts. If both \(F\) and \(G\) have normal order at least two, they share the first ambient infinitesimal thickening of \(C\); this is a reason to study the higher comparison geometrically, not to assume smoothness along \(C\).

The old DR03 discussion recorded proposed missing quadratic sections and a common-normal-motion extension comparison, but exact definitions and some numerical hypotheses were not recovered. DR04 compares opposite endpoint frames and their monomial transformations. DR16 retains the two paired cubic restrictions, their residual colon conditions and mixed terms not determined by axial cuts. The detailed [intrinsic STCI geometry page] is a source to reconcile, not another result to assume. Recover the underlying formulas and check the project catalog before using them.

**First product:** choose one actually realized pair with both defining equations carrying higher normal order, or an existing actual distinguishing family if available. Compare the two formal carrier germs in the common frame through the first higher layer where lower individual measurements fail to determine their joint embedding. Track the actual multiplication/transition and restriction maps to the full intersection or a specified \(C\)-primary structure. Determine an actual compatibility that varies, or prove exactly what is already determined on that family. Then compare the degree-labelled actual homogeneous lifts in A1. Do not assume that an abstract pair of formal germs is realized by the prescribed global degrees.

**Relationship to A1 and K:** A1 asks for actual global degree-source images and broken-quadric gluing. F2 asks how the compatible formal ambient/individual carrier diagram induces those maps, not whether q-adic lengths work independently. K1 studies recognized pointed curves over \(K\), retaining the actual mark, but does not alone determine transition data along \(C\). A useful comparison exchanges actual extension classes and transition data between these views. F2 does not depend on solving the carrier's mate problem.

**Stop gate:** if it merely rewrites the standard symbol-lifting sequence or the first ribbon in new notation, stop. Continue only when another part of the joint diagram is explained or distinguished. A local formal automorphism, normal-coordinate split, or equivalence does not automatically algebraize as a prescribed homogeneous motion.

### F3. Full surface formal neighborhoods, intersections, and residual linkage

This is the part of the user's later correction that most clearly deserves a separate task. It goes **from the surfaces downward** rather than only from \(C\) or \(Z\) outward.

For an actual proper pair \(W=V(F,G)\), let
\[
S_r=V(F^r),\qquad T_s=V(G^s),\qquad
W_{r,s}=S_r\cap T_s=V(F^r,G^s),\quad r,s\ge1.
\]
The two-axis family compares the two surface-adic filtrations in the actual ambient space. Its diagonal subsystem is cofinal with the \(I_W=(F,G)\)-adic tower, but the separate ordered \(F\)- and \(G\)-powers and the maps between the rectangular thickenings should be retained. This does not make every powered pair a new geometric example: the powers already impose standard cycle multiplicity, complete-intersection and associated-graded information. The interesting question is the geometry of their **distinguished embedded structures and residuals**.

For a specified pure subscheme \(Z_0\subset W_{r,s}\) in the linkage domain, the residual is defined by the colon ideal
\[
I_{R_{r,s}}=(I_{W_{r,s}}:I_{Z_0}).
\]
There are two different comparisons worth keeping explicit:

- Link a fixed embedded predecessor/primary subscheme through the altered surface intersections, where it is contained in them.
- Track the varying \(C\)-primary part \(Z_{r,s}\) of each \(W_{r,s}\), when it is specified, and its residual and attachment.

These are not the same colon operation. Some residuals may still carry \(C\)-supported structure, especially in the first comparison; do not silently call every residual the off-\(C\) component. Preserve schemes and actual zero-dimensional attachments/embedded effects as appropriate. Use the usual liaison hypotheses before interpreting the link as a dual pure residual.

Noetherian flat completion commutes with these colon ideals on the domain of completion. This gives an essential baseline but **does not** identify the global residual solely from the completed \(C\)-germ: components disjoint from \(C\) may be lost. The full \(\widehat M_S,\widehat M_T\) and their intersection systems keep the whole surface support and actual global data. Similarly, a fixed reduced carrier or a leading surface symbol does not encode its entire degree-labelled family of transverse neighborhoods.

**First product:** start with a geometrically transparent actual pair with an explicitly known \(C\)-primary structure and nonempty residual (a recorded quartic/sextic partial-absorption example is a candidate). Retain both surface towers and the full common-intersection tower. Analyze the induced restriction and colon maps as one surface thickness increases, while holding the other fixed, then compare the reverse order. Separate universal powering and standard linkage contributions from changes attributable to the given pair's embedding or mixed higher terms. Determine a concrete new relationship among the full primary algebra, residual scheme, attachment, and simultaneous surface filtrations. Compare with a second actual pair or a genuine family only if required to show a difference.

**Independence from A3:** A3 varies the actual pair along an arc and follows transfer of multiplicity and attachment. F3 initially holds the actual base pair fixed and varies the two formal neighborhood orders. Neither standard powering nor an Artinian punctual completion proves that a singleton has an incoming global absorption arc. F3 may yield a useful geometric description even without a deformation or an obstruction. A3 supplies examples with known attachments; F3 can reveal which features are forced by the formal surface towers versus actual motion.

**Independence from A1:** The broken-quadric filtration tracks one comparison geometry and degree images. F3 examines the two actual surfaces as closed subschemes of \(M\), their entire neighborhoods and residuals, not merely powers of the auxiliary quadric. An A1 global-lifting comparison may use F3 outputs, but an identity about a complete intersection or another q-adic budget does not count as an F3 result.

**Stop gate:** no expansion through arbitrary \((r,s)\) if the outcome is just the textbook regular-sequence filtration or multiplication of Bezout multiplicities. If the first exact comparisons show no extra information, record that scoped conclusion and shift to genuine family variation rather than increasing depth. Do not infer a universal obstruction from a formally constructed necessary or sufficient criterion without the realization and domain conditions.

### Program F recovery/audit and independent value

Before doing a new calculation, recover the statements and definitions in DR01–04/DR16 and reconcile them with current results. The clearest items to check are the first retraction comparison, the chosen tangent-plane linear series, the joint missing-section maps in both-singular cases, and the paired-projection mixed-term/colon constructions. These are partly unverified archive reports, not established exclusions. Use the present result catalog as authoritative when earlier reports disagree or lack hypotheses.

The mathematical value is the geometry of a simultaneous diagram, which remains worthwhile without a proof of STCI nonexistence. The three tasks should share the same notation and at least one actual comparison family, but the geometry of full surface neighborhoods and residuals need not wait for completion of the intrinsic formal problem.

**Sources:** [December recovery supplement, DR01–04/DR16], [roadmap, §§10,12], [intrinsic STCI geometry]. The literature gate is given in §1. This section incorporates the later user/coordinator review; it is not represented as an independent agent vote.

## 7. Other independent, conditional and archived lanes

### E1. Elliptic inverse support is not part of K1

This remains the synthesis's concrete bounded normalized-carrier construction: determine whether the full length-12 inverse scheme is supported at the mark throughout the established five-parameter family, including nonreduced data. R-0076 already supplies a degree-24 augmented-column rank test (rank 613 in its formulation). The next product is the structure of the support locus, not another rank evaluation. Only after finding full support does one restrict to a suitable birational survivor, then study actual powers through the same incomplete four-section algebra and full conductor.

The problem could have an empty support locus, which would still settle the proposed construction. It need not either prove or disprove the general pointed-curve workstream. Queue it separately.

Sources: [R-0076](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/elliptic_inverse_support.md), [elliptic double-inverse construction](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/carriers/elliptic_double_inverse_construction.md).

### R1 and R2 — Marked lifts versus octic multiplier geometry (T7)

R1 is the strongest **original dormant** restart (as distinct from K1, which is current work underrepresented in the synthesis). The four-parameter first-root slice had compatible roots but no compatible sextic there, and the actual octic reaches length eight while retaining residual degree 32. These outcomes did not justify larger root tables. The existing R-0152 middle-degree affine interpolation correction assumes a fixed earlier lift and one existing unmarked lift under its range and transversality hypotheses. It does not determine existence or trace offsets when earlier admissible lifts move.

- **R1 first product:** describe the existence domain of the first unmarked lift and the attained affine trace images as previous lifts vary in one actual family. Test whether their union fills an apparent deficit or leaves a restriction. Either is meaningful.
- **R2 conditional product:** in a separately realized octic family characterize parameterized multiplier kernels, fixed divisors, joint generation and embedded residuals. This is not the same root tower. Its status should be a bounded optional assignment when it can determine a new attainable residual or transferable family-level mechanism, not another table or mandatory prerequisite for R1.

The advocate would allow R2 a more immediate independent assignment on its constructive merits. The skeptic and adjudicator prefer that the concrete additional output be identified first. Adopt the latter as the scheduling gate, preserving the distinct question.

Sources: [R-0152](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/marked_tower_interpolation.md), [root-lift framework](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/frameworks/spectral-roots/open_root_lifts.md), [octic multiplier kernels](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/frameworks/residual-construction/octic_multiplier_kernels.md).

### L1 — Local cohomology, quasi-cyclicity and direct-system multiplication (T8a)

This merits an independently owned proof audit, not a new open-ended obstruction campaign. [Hartshorne–Polini, *Quasi-cyclic modules and coregular sequences*](https://arxiv.org/abs/1907.05472) show that codepth at least two implies quasi-cyclicity, with relevant necessary implications for STCI. A finite calculation on one pair of target classes does not characterize the unbounded direct system or prove sufficiency.

**Audit:** reconcile the open quartic-ancestor framework with the provisional Dec 24 saturated-identity proof; retain its exact hypotheses and result status. Only after the audit, test whether a separator persists under the genuinely added multiplication in the target-preserving shift, and keep properness versus shared quadric factors explicit. Continue the mathematical investigation only if it yields a plausible structural persistence beyond the chosen finite step.

Sources: [open quartic ancestors](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/frameworks/local-cohomology/open_quartic_ancestors.md), [provisional proof](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/mathematical-simplification/checks/ancestor/proof.md).

### Archived nonstable complement and Rees geometry (T8b)

**History and scope.** The equalized map $\mathbf P^3\setminus C\to\mathbf P^1$ reformulates equal-degree STCI after powering. Graded codimension-two Gorenstein recognition is already equivalent to CI. Normalized Rees centers detect support and weighted degree $m$. Stable $K_0$, continuous and primary twisted Chow–Witt tests detect divisibility and already pass (1,4), where no geometric pair exists. Generic fibration/orbifold arguments have their own hypotheses. The archive does not give a fully documented reason for every historical stop, but the mathematical limitations are clear.

- **Advocate:** The nonstable extension with class $\pm[1/(FG)]$, prescribed middle $\mathcal O_U(a)\oplus\mathcal O_U(b)$, or the exceptional cover's branching/conductor might still discriminate actual generators.
- **Skeptic:** Complement equivalence and stable classes are exhausted as current obstruction prospects. Powering changes the blowup; even line-supported examples give unbounded principalization complexity. Affine splitting theorems do not automatically apply to this nonaffine complement.
- **Adjudication:** **Shelve independently; reuse conditionally.** Reopen only for a specified operation preserving the middle bundle or actual exceptional-cover comparison beyond weighted degree. Do not start a new stable-class, foliation, or general fibration investigation. If proposed as useful for T8a or T2, test it on a realized pair first.

Sources: [open quartic ancestors](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/frameworks/local-cohomology/open_quartic_ancestors.md); [provisional proof](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/mathematical-simplification/checks/ancestor/proof.md); [polynomial dual](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/local-cohomology/polynomial_duals_and_affine_pencils.md); retrospective §A and §M.

### T9. Sextic pencils and degree-specific thick contact profiles

**Idea and history.** The (6,6) case requires transverse length nine in the singleton situation. Independent quadric restrictions, mixed orders and general-pencil ADE/primitive cases are genuinely different lanes. Dependent restrictions with a first-order member have the scoped sharp length-five bound; residual gcd at least ten is a necessary singleton condition in the indicated lane. The local profiles proliferated without actual simultaneous source control; some that pass local slice tests fail actual moving-symbol bounds. The (6,16) root-lift question is separate.

**Advocate.** Worth retaining as a first frontier laboratory: one actual independent-restriction decomposable pencil or the same five-dimensional source on both mixed cuts. Understand how actual contact and residual interact, potentially transferring to higher degrees.

**Skeptic.** General pencils need not have ADE or primitive transverse type. A new numerical row, surviving local contact profile or fixed-degree classification is not the main objective. Use a proper actual pair and require a mechanism beyond the chosen row.

**Adjudication and decision: BENCHMARK ONLY.** The (6,6) controls may be excellent for T1–T3, especially when already computed. Promote only if a transferable actual-source comparison is exposed. Stop another full sextic exclusion campaign or enlarging contact tables.

Sources: retrospective §K, KG07 and [sextic residual absorption](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/sextic_residual_absorption.md).

### T10. Special flags, lines/planes, osculation, bitangents and tropical tetrahedra

**Idea and history.** The omitted middle coordinate of the parametrization affects the flag and projection geometry; affine radical pairs leave residual infinity on homogenizing. Some classical incidence counts and flag geometry have been recorded, including R-0026. The earlier local osculation bounds were not universally established. Tropical tetrahedron searches and local classifications were paused when they did not control the actual two homogeneous surfaces. Changing frames may change the very affine curve and its punctures, not just the fan.

**Advocate.** Finite-flat incidence algebras, particularly multiplication at branch points, may differ between sources with equal coarse incidence. With actual equations and fixed coefficient frame, this could offer a simple intrinsic comparison for T1/T2 or relevant extra collision information for T4.

**Skeptic.** Classical secant/bitangent geometry of $C$ is not the joint initial ideal of two surfaces. Merely counting contact, changing frames or refining tropical fans supplies no new section image.

**Adjudication and decision: FOLD INTO T1, SELECTIVELY T4.** Retain this as geometric vocabulary and a control. Pursue only where finite-flat multiplication or jets on the same source separate an actual equation behavior invisible to cycle/low-order data. No standalone fan searches.

Sources: retrospective §L; [Kohn–Nødland–Tripoli, Secants, bitangents and their congruences](https://arxiv.org/abs/1701.03711).

### T11. Arithmetic constructions and mixed-characteristic lifts

**Idea and history.** Compare characteristic-zero hypothetical equations to positive-characteristic constructions and arithmetic collision. Explicit binomial pairs exist in positive characteristic, and constructions known in the project grow with $p$. A uniform nonexistence strategy needs information over *all* presentations, e.g. divergence of the minimum larger defining degree along primes, not a lifting failure for one selected presentation. R-0085 excludes a specified non-eigen (16,p) presentation for $p\ge43$ at the first unramified jet, with concrete scope restrictions; ramifications, powers and new presentations remain uncontrolled.

**Advocate.** Reuse the actual (4,5) sign collision becoming sole support mod 2 as a control for which root/endpoint/attachment data depend on generating choices. Separate generator changes from powering. This may teach how filtered data behaves under arithmetic collision without asserting a characteristic-zero obstruction.

**Skeptic.** A further prescribed Witt/jet calculation cannot manage the unbounded quantifier over presentations. Equalizing/powering the pair also changes its scheme and can change its blowup. One nonlift does not say anything uniform about the minimum possible defining degree.

**Adjudication and decision: DORMANT; RESERVE AS A CONTROL.** Only promote if an invariant persists under a meaningful class of presentation changes, or if evidence bears specifically on minimum degree across primes. Otherwise retain known constructions as falsification and comparison examples, not a freestanding lifting campaign.

Sources: retrospective §J and KG10; compare the positive-characteristic literature recorded there.

## 8. Opposed assessments and adjudication from the previous reviews

| Lane in synthesis | Constructive advocate | Mathematical skeptic | Independent adjudication |
|---|---|---|---|
| T1 — filtered ideal, broken quadric, joint endpoint geometry | Separate global degree-limited source task. The local monomial strings and forced attachments now make global source images the natural frontier. | No new scalar capacity, new diagram or equivalent colon identity. Work on actual ideals and keep other occupied quadrics; do not substitute a pure hull. | Separate **A1**. Retain joint endpoint transport here, not independent endpoint budgets. |
| T2 — static predecessor and higher algebra extensions | Independent task in same umbrella; not required to use the R-0150 example. The small pure cases can reveal actual extension variation even when A1 is stuck. | Distinguish q-adic and intrinsic CM/normal filtrations. Abstract Ext dimensions, classification of partition types and isolated first-ribbon information do not determine realized extensions. | Separate **A2**. Share a calibration family with A1 and exchange actual quotient/degree maps, but allow different laboratories. |
| T3 — absorption, weighted moving predecessor | Own bounded task on actual relative motion; interesting in its own right. | An actual arc is more than a first-order tangent; full and reduced attachments differ. Cannot infer an incoming absorption family for every singleton. | **A3** as a separate bounded assignment. Record universal incoming-family necessity as a deferred theorem, not a prerequisite for useful A3 work. |
| T4 — translated realization | Distinct actual scheme/degree-kernel fiber task. | Restrict to translated incidence, not all CI-to-Chow tangents; distinguish fixed predecessor and varying predecessors. | **B1**. Study an actual relative image and its closure, not just spectral data. |
| T4 — embedded moduli/deletion | Independent recovery task even without equations giving CIs; exact missing extension data in collision fibers. | Signed cluster example does not show equality of *all* proper deletions; no gratuitous fan refinement, guessed universal compactification or unproved flatness. | **B2**. Start with one exact deletion fiber and full Hilbert family. Flatness and symmetry matter, but do not launch every desideratum as an independent project. |
| T5 — seven-point pointed curves over K | Elevate strongly: degree-preserving fixed-carrier reduction, recognition of carriers and family geometry already far beyond a numerical test. | The equivalence already solves descent for the actual pointed curve. Do not redo it, or introduce an unnecessary new conductor-descent hurdle. Study actual families, including singular marks. | **K1**, promoted. Distinct work packages: carrier recognition/completion and geometry of mate divisors. Neither is conditional on the elliptic construction. |
| T5 — opposite endpoint cuts | Own conditional gluing task; two subfields and nonreduced common lines are different from seven-point pencil construction. | Only invest with actual full principal cuts or a precise scoped obstruction. Matching orders or norms does not match rational sections. | **K2**, separately tracked conditional task, related to K1 only through shared carriers. |
| T5 — elliptic inverse support | Valuable bounded constructive lane; determine all supported inverse schemes, then descent on survivors. | The existing degree-24 rank-613 test is known; do not simply enumerate ranks or assume birationality at support stage. | **E1**, separate bounded queue. It is not the gate for K1 or K2. |
| T6 — ruled punctual completion | Independent function-field investigation. Study actual rational special motion and bounded lifts. | Granger gives geometric local deformation, not K-rational motion or ambient lift. Very-general genus-one obstruction does not exclude special tops. | **K3**, separate conditional experiment, sharing A3 only where a connection to an actual absorption can be demonstrated. |
| T7 — marked tower and octic multipliers | First-unmarked-lift geometry deserves revival. Octic kernel/joint-generation problem could independently yield a bounded construction. | Tower existence/offset is not a fixed-lift conditional interpolation. Octic is distinct, but avoid a new kernel classification unless it changes attainable residuals. | **R1** remains the strongest dormant restart. **R2** optional bounded work package, not a prerequisite or co-primary program. |
| T8 — ancestors and complement | Audit direct-system multiplication separately; retain nonstable and Rees questions as distinct archival possibilities. | No finite ancestor-stage result proves quasi-cyclicity or its failure unboundedly; stable complement tests already pass insufficient examples. | **L1** audit; conditional extension only. Archive T8b paths separately. |
| T9–T11 | Potential laboratories for transfer if actual source behavior changes. | Casework, flags and arithmetic are not inherently new global constraints. | Controls. Explicit reopening thresholds below; no standalone open-ended searches. |

The roles were in unusually strong agreement on task separation. The constructive reviewer was more willing to assign octic multiplier geometry its own bounded task given its independent constructive output; the skeptic and adjudicator require a specific parameterized or transferable output before doing so. The advocate would also let A2 and B2 start without waiting for their paired tasks; the skeptic agreed, with sharper gates on retaining actual equations in A2 and demonstrating which deletion data is missing in B2.

The adjudicator independently identified the intrinsic recognition/mate distinction within K1 before seeing the full opponent reports. This is a further useful refinement of the previous synthesis.

**Formal-neighborhood addition:** F1–F3 were recovered and separately scoped after this opposed-review process. The older archival evidence is provisional where explicitly noted. A future proof/task audit should not attribute the program promotion to the earlier agents; it is a later correction motivated by the original requested diagram.
