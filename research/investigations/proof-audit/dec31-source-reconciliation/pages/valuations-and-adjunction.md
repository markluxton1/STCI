# Intrinsic Geometry of STCI — Valuations, Relative Tropicalization and Adjunction in Families

**Research synthesis — December 7, 2026. Status: exploratory framework, not an obstruction theorem.** **Reconciled with the consolidated intrinsic-geometry archive, December 7, 2026 (ET).** **Updated December 21, 2026 (ET): §8 establishes the controlled hübsch test-curve model and reconciles kernel characters with arbitrary-degree apolarity and residual tests; the singleton obstruction remains open.** **Updated December 22, 2026 (ET): §9 connects collision-preserving quotients to the two-endpoint supported deformation problem through the relative weighted image and its specialization defects; the next question concerns actual two-sided lifting and source-sensitive movement, not an obstruction theorem.** **Updated December 28, 2026 (ET): §10 distinguishes orbit and predecessor splitting, reconstructs the latter from compatible old moment pairs, and identifies the normalized residue rank with the earlier-equation test. The current gap is the global constraint on the same quotient’s endpoint multiplication, not an arbitrary-degree obstruction theorem.** **Updated December 30, 2026 (ET): §11 compares the framed punctual pencil and the two endpoint plane pencils on the existing simultaneous joining-line model; the new all-order normal-jet contraction comparison separates rational descent, physical regularity and prescribed-degree lifts. A common embedded family across residual attachments remains unresolved.**

## Motivation and scope

Our conversations originating in resolution of singularities explored valuations as intrinsic geometric objects, the canonical smooth projective model of a one-variable function field, End(P¹) and projective symmetry, adjunction as dimensional descent, minimal models and finite generation, and schön/hübsch compactifications. This note records connections with the STCI program for the smooth rational quartic C = [s⁴:s³t:st³:t⁴] ⊂ P³, lying on the unique quadric Q with class (1,3). Work over an algebraically closed field unless stated otherwise; the characteristic-zero obstruction is the primary target, but characteristic two is a known positive case. Do not force these directions into a single proof strategy.

### The explanatory objective

The broader archive makes the motivation more precise: the rational quartic is a laboratory for understanding how local geometric information becomes globally compatible, not a reason to reduce the independent intrinsic-geometry program to STCI. Distinguish an answer, a proof, and an explanation. A determinant identity, a finitely generated ring, or a list of necessary numerical conditions may give the first two without explaining the phenomenon. The desired connection should reveal why the geometry of the boundary, the available functions, and the global obstruction are related. This was explicit in the September 5 discussions and the later reconsideration of toroidal geometry as primary (archive: MP-I03, MP-I05, CP-I05–06, work-account W-D/G).

## 1. Valuations and birational models

For hypothetical STCI equations F,G of degrees a,b, let J denote their ideal sheaf (locally trivializing their line bundles). Divisorial valuations centered on C give v(J)=min(v(F),v(G)). The normalized blow-up of J provides its Rees valuations, which determine the integral closures of powers of J. This is an established bridge from infinitely many valuations to finite distinguished data. Generic normal orders, exceptional multiplicities, endpoint jumps, and successive normal layers might be different aspects of this structure. Rees valuations do not recover the entire ideal; the missing non-normal and nilpotent information matters. Do not assume normality of the carriers. Jaffe's *Applications of iterated curve blow-up to set-theoretic complete intersections in P³* is directly relevant, with hypotheses on surface singularities in its degree-bound results.

### What different valuative presentations forget

The historical program distinguished three objects: the valuation space of the function field, finite systems of functions used to observe it, and toroidal models or birational centers. Their relationship is classical in substantial part: the Riemann–Zariski space records valuation rings (not positive real rescalings), while quasi-monomial retractions on suitable log-smooth models recover real valuations by inverse limits under the relevant hypotheses. The archived all-observables reconstruction requires finite joint invertibility; it is not a statement about any chosen finite collection of units. The September curve and surface usefulness tests did not uncover a new mechanism beyond classical divisor and valuation theory; the broad architecture was therefore parked. Do not reopen it merely to rename our blow-up calculations. (V02–03, SP-I06–07.)

For STCI, the concrete loss of information is more consequential. The generic transverse formal neighborhood over k(C) does not record how its coefficients specialize at points of C; the full formal neighborhood retains this additional variation. Along C, distinguish the initial forms of F and G from the initial ideal of (F,G): cancellation between generators can produce new initial equations. The associated graded of the intersection and the Rees family retain scheme information not determined by the two displayed orders or by the normalized blow-up. In particular, distinguish a cycle, its support, its defining ideal and the associated graded of that ideal. A torus-invariant cycle need not come from a pair of eigenforms. The archive's earlier investigations of normal layers and vertical residual pieces motivate this distinction; no universal multiplicity-tree or torsion criterion has been established. (MP-I05, TP-I07–08, quartic-context Q02.) The question is whether any of this extra information is necessary for the specific endpoint compatibility we seek, not whether valuations can replace schemes.

## 2. Relative tropicalization: multiple valid torus models

The fact that P³ ∖ C is not very affine is not a barrier to the program. Set r=gcd(a,b), and remove both carriers:

$$U=\mathbb P^3\setminus(V(F)\cup V(G)),\qquad U\to\mathbb G_m,\quad h=F^{b/r}/G^{a/r}.$$

The relative tropical direction is

$$v(h)=\frac br v(F)-\frac ar v(G).$$

The combination is invariant under a common local trivialization of O(1). It measures relative vanishing, whereas v(J) measures absolute vanishing. The map to Gₘ is not necessarily an embedding or a faithful tropicalization; this is the point of considering a smaller torus. Just as in our discussion of canonical linear systems with smaller-dimensional images, a selected collection of functions can retain meaningful intrinsic information without separating everything.

Remove the coordinate hyperplanes as well to obtain a very affine open: inside T=(Gₘ)³, invert the Laurent polynomials representing F and G, and use their graph embedding into T×(Gₘ)². One can also use the intrinsic torus of this open, other suitably chosen auxiliary opens, or log tropicalization of a boundary pair. These are complementary presentations, not mutually exclusive options. In particular the coordinate-torus model retains the toric endpoint structure while the pencil map isolates relative vanishing. Investigate which features survive different choices of units and models, rather than treating a single torus embedding as canonical. Existing context: Tevelev's *Compactifications of subvarieties of tori*; Ulirsch's *Functorial tropicalization of logarithmic schemes*; Hacking–Keel–Tevelev's work on stable pair/tropical compactifications and the log canonical fan in the hübsch setting. No schönness or hübschness has been established for the proposed opens.

### Observation, deletion and descent are different operations

The archive distinguishes (1) deleting divisors, which changes the open variety and possibly its intrinsic unit lattice; (2) adding chosen graph coordinates, which changes its presentation; and (3) enlarging to the full intrinsic unit lattice. These operations need not agree. On a normal projective compactification, supported principal divisors describe the unit lattice via the kernel of the boundary-divisor map to the divisor class group. Local equations of Cartier divisors instead give piecewise-linear functions on suitable boundary cone complexes. Descent to their tropical images requires compatibility wherever distinct valuations are identified. A graph presentation does not guarantee a single-valued tropical modification. The archived D3 evaluation retained graphing as a useful presentation model, not a replacement for deletion or a new intrinsic theory (V05, TP-I02).

Three distinct tests are relevant to a relative projection: real rank of the local order map, integral surjectivity/index, and global separation of strata or cones. Primitive images of individual rays do not ensure a saturated joint image; neither local full rank nor local integral visibility ensures global injectivity. The earlier C4 ambient-coordinate defect was not an intrinsic obstruction. Nor does an integral visibility condition decide residual smoothness or separability. In the quartic, the two endpoints, the relative pencil coordinate and the ambient torus may distinguish different strata. Treat these as complementary observables and ask which joint relations are necessary for the desired geometry, rather than demand that each projection be faithful. (SP-I01–03, TP-I01.)

**Recorded warning example.** In the December discussion, X=(Gₘ)² minus V(x−y) and V(xy−1), with intrinsic coordinates x,y,x−y,xy−1, and deletion D=V(x−1), reportedly gives two valuations with the same tropical point (0,0,1,2) but different values 1 and 0 of x−1, even though X, D and X∖D are schön in the setup. The archive treats this as a counterexample to the overly general single-valued modification claim, not to a conditional schön deletion lemma. It also records an earlier failed proof that assumed initial ideals of graph presentations were generated by the displayed initial equations. The exact examples and hypotheses require their source proofs before reuse. (T01–02, T06, SP-I08–11.) Thus even a small torus image is useful, but recovering the relative pencil from another tropicalization is a separate descent problem. Joint realizability also need not follow from consistency on each individual projection; the historical M₀,5 cross-ratio experiments illustrate why mixed additive relations matter (TP-I03; calculation not independently verified).

## 3. Finite generation and global linear systems

The blow-up X=Bl_C(P³) is a smooth Fano threefold (the rational-quartic blow-up in the Mori–Mukai classification). In characteristic zero, the log Fano/Mori dream space theorem (BCHM), together with Hu–Keel, implies finite generation of the Cox ring. It organizes the spaces

$$H^0(X,dH-mE)=H^0(\mathbb P^3,\mathcal I_C^m(d)),\quad m\ge0.$$

This may unify our separate degree and vanishing-order calculations. Questions: how do normal forms arise from generators and relations; do endpoint degeneracies correspond to distinguished contractions or walls; can one distinguish recurrent mechanisms from genuinely new behavior at higher degrees? Finite generation is not a bound on the complexity of two-generated ideals, nor does it imply subsequent blow-ups are Mori dream spaces.

### The specific finite-generation question

The earlier quartic work already identified a more precise possible mechanism than general Cox-ring finite generation: for a fixed carrier S, distinguish its cut algebra and the semigroup Γ_S of actual degree–multiplicity pairs (e,m) from the ambient symbolic or ordinary Rees algebra. When the residual degree is de−4m (d=deg S) and the cut assumptions hold, the boundary of the realized cone is the meaningful object. Finite generation of Γ_S would force an extremal slope to be attained; it is not needed in principle if boundary attainment can be shown otherwise. Neither finite generation of the ambient Cox ring nor non-finite-generation of a different algebra settles this. A valuation semigroup need not be finitely generated just because the Cox ring is. (B05, SP-I21, W-E.)

A related earlier question is how to lift tropical weights to a Picard-graded section algebra. Equal-degree ratios give degree-zero observables, whereas sections and their addition retain more information. The original monomial-in-initial-ideal language was corrected: a monomial relation in the associated graded can rule out a proposed weight realization; it does not mean that the original nonzero section vanishes. The unresolved intrinsic formulation asks what this means for sections of line bundles trivial on the open, without reducing everything to a chosen torus embedding. For STCI this could connect cancellation of normal forms to the global section spaces that realize them. It remains a question, not a claimed canonical basis or filtration theorem. (SP-I19, TP-I04, MP-I04.)

## 4. Intrinsic P¹ and resolved pencils

Equalizing degrees gives a morphism P³ ∖ C → P¹, [F^{b/r}:G^{a/r}]. Resolving its base ideal gives a projective birational model mapping to P¹. Exceptional components over C have two natural directions: position on C ≅ P¹ and the pencil parameter P¹. The generic transverse surface over k(C) brings in the established theory of dicritical divisors of pencils and Rees valuations (Abhyankar and subsequent work). This is a geometric origin for families of maps between projective lines, ramification, inseparability, and degeneration. Possible links to our endpoint projections, trace/endomorphism work, End(P¹) viewpoint and degeneration of multiplicative to additive group laws. These links are not yet theorems; no arbitrary exceptional component is assumed to be a product or to map nontrivially to the pencil.

The broader symmetry discussion starts from P¹ as the canonical smooth projective model of k(t), its closed points as discrete valuation rings trivial on the base field, and the actions of Aut(P¹) and End(P¹). On the punctured curve, fixing two distinguished points produces multiplicative symmetry; a third puncture changes both the available units and log geometry. In our pencil, distinguish the intrinsic curve, its marked endpoints, the chosen functions and the symmetry of the resulting maps. The projective/valuation viewpoints are compatible on curves without automatically extending to a canonical higher-dimensional incidence reconstruction. The historical comparison also distinguished sections of a linear system from an arbitrary choice of coordinate generators. Do not assume a projective symmetry, a root system or a stabilizer explains the geometry merely because it describes it. (projective-symmetry.md; CP-I02, MP-I06; W-D/F.)

## 5. Adjunction through a family: preserve what is intrinsic

The suggestion is to find a family where ordinary adjunction has a transparent geometric interpretation on the generic fiber, and transport its canonical information to a limiting case of interest. For flat Gorenstein families of curves the relative dualizing sheaf is invertible and commutes with base change (Stacks Project, chapter on moduli of curves, section on relative dualizing sheaves). For a relative complete intersection of degrees (a,b) in P³, it is O(a+b−4). This does not require a normal carrier. The key question is not whether the dualizing sheaf specializes, but which geometric information carried by its generic interpretation specializes.

### Motivation from intrinsic adjunction

This family is a way to investigate a more general question from the resolution conversations, not the same question itself: can adjunction be understood as an intrinsic operation on geometric information, rather than a formula depending on a selected model? The earlier Jacobian explanation was rejected because it presupposes a map; the proposed Poisson operation likewise lacked a natural motivation. Canonical b-divisors retain compatible canonical information across models, but do not by themselves explain intrinsic residue/adjunction or recover nilpotent schemes. The family gives a concrete setting where the descent operation and its loss of information can be examined. The formal identity involving K+D and the determinant of a logarithmic normal bundle in the earlier schön discussion was explicitly judged insufficient as an explanation of the mechanism. Retain the distinction between identifying the line bundle and understanding why its sections or gluing maps impose a global condition. (W-D, CP-I05, MP-I03.)

### A deformation keeping the distinguished curve fixed

Take F_t=F+tF′ and G_t=G+tG′ with F′,G′ in the corresponding graded pieces of I_C. Restrict the parameter base around the special fiber so that the pair remains a relative complete intersection and the family is flat. If the chosen linear systems permit a generic reduced linkage situation, Z_t=C∪R_t with R_t residual and meeting C properly; transverse intersections are the simplest case. This generic behavior is conditional on the available degrees and linear systems, not automatic. At t=0 the hypothetical CI is supported entirely on C, with multiplicity m=ab/4. The residual cycle has multiplicity m−1 on C. Do not confuse a cycle limit with a flat scheme limit or assume the latter is reduced.

On a generic nodal union, D_t=C∩R_t is the gluing divisor. Ordinary adjunction gives

$$\omega_{Z_t}|_C\simeq\omega_C(D_t),\qquad\omega_{Z_t}\simeq\mathcal O_{Z_t}(a+b-4).$$

Therefore O_C(D_t) ≅ ω_C⁻¹⊗O_C(a+b−4), and since deg O_C(1)=4 and deg ω_C=−2,

$$\deg D_t=4(a+b)-14.$$

This is classical liaison/adjunction, not a new STCI obstruction.

### The invariant that survives the limit

Finite duality for the closed immersion of C into the Gorenstein curve Z_t identifies

$$\mathcal Hom_{\mathcal O_{Z_t}}(\mathcal O_C,\omega_{Z_t})\simeq\omega_C,$$

hence

$$A_t:=\operatorname{Ann}_{\mathcal O_{Z_t}}(\mathcal I_{C/Z_t})\simeq\omega_C\otimes\mathcal O_C(4-a-b).$$

The same identity is valid relatively over the base for the fixed family C×B in the flat Gorenstein family Z, and specializes fiberwise. Generically A_t is the residual ideal in Z_t; restricting its inclusion to C gives O_C(−D_t)→O_C. At the special fiber A_0 is the annihilator of the nilpotent ideal of C in Z_0, and is the socle at the generic point. The map A_0→O_C is zero for a multiple structure of generic multiplicity >1 (zero at the generic point implies zero globally on integral C). Thus the bundle survives, but the gluing divisor itself does not survive through the naive restriction map. Higher-order deformation information or a suitable enhanced limit is needed. This is the precise gap between transporting a line bundle and transporting useful geometric conditions.

### Normal determinant and first nonzero specialization

The two conormal sections give

$$dF_t\wedge dG_t\in H^0(C,\det N^*_{C/\mathbb P^3}\otimes\mathcal O_C(a+b)).$$

The notation means the conormal classes of the equations along C, not ambient differential forms without twists. In the transverse linkage situation its divisor is D_t; this agrees with deg det N=14 and deg D_t=4(a+b)−14. For a nonreduced CI supported on C of multiplicity >1, the determinant vanishes identically. Along a family where it is generically nonzero, divide by its first nonzero power of the parameter and specialize, or take the limit in the projectivized space of sections. This retains a divisor but is not yet an invariant of the special fiber: deformation dependence is the central issue. Possible comparisons with higher normal filtrations, endpoint determinant conditions and the trace/endomorphism framework.

### Linkage, gluing and the distinction between limits

The earlier August and October work had independently proposed flat families of transverse surface pairs and a shift from assuming an STCI to treating C as a possibly multiple component of an arbitrary complete intersection. This suggests keeping track of residual support rather than assuming the entire intersection has reduction C throughout the family. Hilbert and Chow parameter spaces answer different questions: the Hilbert limit retains scheme structure under flatness, the Chow limit retains a cycle. A degeneration of cycles into repeated translates is not a deformation theorem for the underlying CI schemes. Common-factor boundary points require separate handling. (SP-I21, MP-I05, TP-I07.)

The December endpoint-gluing discussions also separated normal-layer contributions from finite point-scheme corrections in Euler-characteristic identities for arrangements on groups of quadrics (TP-I10). This is a possible link to the relative-annihilator description: compare what gluing information is retained in a dualizing family with what is recorded by local layer and point-scheme data. The precise earlier formula and its hypotheses need retrieval from the operative proof before use. Do not replace this comparison by the superseded arrangement-only M₁/UM₁ residue or matroid-balancing conjectures (SP-I22). The remaining pair-dependent trace condition has a different scope.

### Candidate families and consequential questions

1. Which parts of the limiting gluing divisor are independent of the chosen deformation? Can deformation dependence itself be described geometrically?

2. How do annihilator/socle and normal filtrations encode the successive coefficients or contact orders of a family?

3. Can our arrangements of translates supply a sufficiently rich class of generic fibers with explicit adjunction data? We have not shown arbitrary hypothetical STCI thickenings deform to such arrangements, and flatness and CI conditions must be proved.

4. Could descent of regular differentials, or the relative dualizing sheaf together with its gluing maps, explain endpoint trace conditions rather than merely reproduce a degree constraint?

5. Which operations and compatibility conditions survive in positive characteristic, and where does inseparability change them?

## 6. Model-independent adjunction and canonical boundaries

The sequence P³ ⊃ S ⊃ C motivates adjunction as an inductive geometric mechanism. Log adjunction, discrepancies and b-divisors offer established model-independent canonical information under appropriate hypotheses; they must not be applied to non-normal surfaces or nonreduced intersections without verifying the relevant framework. The family above is a complementary way to avoid assuming normality. For hübsch varieties, the log canonical fan provides a canonical target refined by tropical fan structures in the applicable theory. Explore whether auxiliary arrangement spaces, complements in the quadric, or pencil parameter spaces admit similarly distinguished compactifications. The objective is to identify intrinsic boundary phenomena, not merely to tropicalize more equations.

### One curvature-centered birational program

The larger motivation is not to treat ordinary MMP and log MMP as two unrelated programs. The canonical class measures a kind of intrinsic geometric positivity; the log canonical class is the corresponding quantity after boundary conditions are imposed. Ordinary MMP is the zero-boundary instance. For a smooth projective curve B with reduced boundary D,

$$\deg(K_B+D)=2g(B)-2+\deg D.$$

On P¹, removing two points gives Gₘ and log canonical degree zero. Removing a third point, say 1 after choosing a coordinate, adds the unit t−1, breaks the multiplicative torus symmetry and gives positive log canonical degree. The same function field has different log geometry. The curvature analogy motivates the signs but is not a higher-dimensional metric theorem; neither a canonical model nor Proj of a canonical ring recovers every minimal model. The broader program asks whether toroidal geometry and global compatibility explain why K and K+D are effective invariants, rather than presupposing they are the primitive objects. (B00–03, CP-I01–03/06, W-D/E.)

The useful STCI connection is to understand how the boundary chosen for relative tropicalization changes the geometry of the complement and which canonical information is independent of that choice. We should not expect a unique canonical open determined by the bare rational function field. Likewise walls where unit lattices or visibility change need not coincide with log-canonical chamber walls. The earlier local-to-global analogy with a locally exact sheaf sequence that fails on global sections was a motivation, not an established identification with logarithmic geometry (CP-I04).

### Residual symmetries, fan coarsening and boundary geometry

Under the applicable HKT hypotheses, log canonicity of a schön compactification is related to log minimality of its open strata, equivalently absence of positive-dimensional subtorus stabilizers there. The striking phenomenon motivating the discussion is that nonminimal directions may be torus-like and admit toroidal contraction descriptions. Distinguish a torus contained in a stratum from one stabilizing it, local birational fan coarsening from a global quotient by a common stabilizer, and individual component stabilizers from common ones. Reducibility itself is not the proposed obstruction: incompatible stabilizers may prevent a common coarsening. The H4B-Irr question (whether appropriate irreducibility permits all such coarsenings) remains open in the recovered notes. A canonical coarsest fan is a consequence of hübschness under the appropriate hypotheses, not an assumption for arbitrary tropicalizations. (T03–05, SP-I10, CP-I02.)

For arrangements and resolved pencils, this suggests examining whether endpoint or collision strata possess residual symmetries compatible with the chosen compactification, and whether these can explain which boundary directions are redundant. Avoid asserting a coarsening algorithm, the unrestricted two-out-of-three deletion/filling principle, or a toric degeneration merely from schönness, Cox finite generation or a Newton–Okounkov body. The positive-characteristic question about sufficiently small schön opens remains separate from resolution. Pure inseparability in the characteristic-two STCI case is not the same as valuation defect: set-theoretic collapse can retain multiplicity and nonreduced scheme structure. (T02/06–07, SP-I23, W-E/G.)

## 7. Synthesis and research posture

Valuations describe vanishing across models; relative tropicalization selects relationships among functions; resolved pencils supply geometric families; relative adjunction transports canonical information through degenerations; finite generation organizes the global linear systems; and schön/hübsch ideas may distinguish essential boundaries from model-dependent ones. Their intersection is potentially more valuable than any isolated special-case exclusion. Initial objective: understand which information survives, which is lost, and which additional structures are needed. Do not claim a new obstruction or prioritize a route before understanding it. In particular, previously disproved arrangement-only M₁/UM₁ conjectures must not be revived by confusing the newer pair-dependent trace with an arrangement invariant. The consolidated notes also require a negative control: if an investigation only recovers classical divisor theory, a coordinate-dependent visibility statement, or the same numerical adjunction degree, record that outcome and do not promote it to a new obstruction framework. The useful cross-connections are the ones that explain a specific loss or compatibility: generic-to-endpoint, selected-to-joint observables, cycle-to-scheme, or local-to-global realization. Keep the independent intrinsic geometry research questions distinct from these applications.

## References and provenance

- Source: project conversation of December 7, 2026, connecting resolution of singularities discussions to the STCI rational quartic; includes the user's correction on relative tropicalization and suggestion of adjunction-preserving families. This is a synthesis, not a transcript or an exhaustive recovery of earlier conversations.

- Consolidated source: *Intrinsic Geometry Research Archive 2026-12-07 — Augmented*, latest 44-file snapshot `intrinsic-geometry-full-archive.zip` in the Library. Relevant thematic sections: `valuations.md` V02–05; `tropical-localization.md` T01–07; `birational.md` B00–05; `quartic-context.md` Q01–03; `projective-symmetry.md`; `work-supplement.md` W-D/E/F/G; `Second Pass/valuations-addendum.md` SP-I01–07, `Second Pass/tropical-addendum.md` SP-I08–11, `Second Pass/birational-addendum.md` SP-I19–24; `Third Pass/valuations-third-pass.md` TP-I01–04, `Third Pass/geometry-third-pass.md` TP-I07–10; `Curvature Pass/curvature-and-log-mmp.md` CP-I01–07; `Motivation Pass/conceptual-trajectories.md` MP-I03–06. Source and idea IDs refer to the archive's own inventories. The archive distinguishes original source evidence, retrieved digests, historical reported results and abandoned proposals; this page inherits those distinctions. Reconciliation is not a new proof verification or a current GitHub audit.

- Related research notes: [STCI Obstruction Framework](obstruction-framework.md), [Chow Forms and Cross-Ratio Geometry](chow-and-cross-ratios.md). See also Degeneration of Group Laws and Quartic Arrangements; Geometry and Algebra from Symmetry; Exploration Before Solving.

- Jaffe, *Applications of iterated curve blow-up to set-theoretic complete intersections in P³*; Rees valuation theorem; Mori–Mukai classification; Birkar–Cascini–Hacon–McKernan, *Existence of minimal models for varieties of log general type*; Hu–Keel, *Mori dream spaces and GIT*.

- [Stacks Project](https://stacks.math.columbia.edu/), relative dualizing sheaves and finite duality; Hartshorne–Polini, [*Divisors Class Groups of Singular Surfaces*](https://arxiv.org/abs/1301.3222), for related singular-surface STCI duality methods.

- Tevelev, *Compactifications of subvarieties of tori*; Ulirsch, *Functorial tropicalization of logarithmic schemes*; Hacking–Keel–Tevelev on stable pairs and tropical/log canonical compactifications; Abhyankar on dicritical divisors; Shokurov on log adjunction. These are starting references carried forward from the discussion, not a newly verified exhaustive bibliography.

## Companion direction — Valuation cones and Galois reconstruction (7 December 2026)

See the new addendum to [Geometry and Algebra from Symmetry] for the broader framework: quasi-monomial valuations, boundary selection and discrepancy, finite covers and towers of fields, birational anabelian geometry, canonical subfields, tame ramification and relative patching. The possible connection to STCI is that a log model adapted to the carriers or resolved pencil may organize valuations into cones, while distinguishing essential boundary information from refinements. The pencil alone is not a finite cover of P¹ in dimension three; a generically finite map would require a full transcendence basis or restriction to a suitable curve. No new obstruction or canonical boundary has been established. Preserve this as an independent research direction rather than forcing an application to the quartic.

## 8. December 21 synthesis — Hübsch test curves, character realization and transverse adjunction

**Status: relative log geometry established in a controlled model; arbitrary-degree recognition available; intrinsic singleton obstruction still open.** The December 20–21 “Branch · Analyze Logarithmic Poles” discussion moves the question from compactifying the ambient pencil to compactifying a family of *marked test curves*. The important distinction is between the log canonical line, its cycle-selected section, and the space of sections which two homogeneous equations can actually realize. Only the last distinction can exclude a singleton.

### 8.1. Existing mathematics and the precise gap

- [Hacking–Keel–Tevelev, *Stable pair, tropical, and log canonical compact moduli of del Pezzo surfaces*](https://arxiv.org/abs/math/0702505), Theorems 1.11, 1.16, 1.18, 10.17 and Proposition 10.15: in type D, M₀,ᵣ is hübsch, its stable compactification is its log canonical compactification, and the forgetful universal curve is flat and log smooth. Its ambient toric map is flat with reduced stable toric fibers; the curve meets their strata transversely. The relative multiplication proposition requires a flat reduced-fiber toric map, smooth toric target, smooth multiplication maps for both embeddings, dominance and log smoothness of the map of compactifications. These hypotheses hold for the universal marked rational curve (the three-mark base is elementary).

- [Keel–Tevelev, *Equations for M̄₀,ₙ*](https://arxiv.org/abs/math/0507093), Lemmas 2.3, 2.5 and Corollaries 2.6–2.7: the extra cotangent line is the relative dualizing sheaf twisted by the old markings; residues canonically trivialize its direct image, and the absolute log canonical line factors by the forgetful map. The line is very ample on each stable fiber. [Tevelev, *Compactifications of subvarieties of tori*](https://arxiv.org/abs/math/0412329), Theorem 1.4, identifies the log canonical line of a schön compactification with the determinant of its normal bundle in the ambient toric variety. This is log adjunction, not an extra constraint on the equations.

- [Luxton–Qu, *On Tropical Compactifications*](https://arxiv.org/abs/0902.2009), Theorems 1.4–1.5 and §3: in characteristic zero a variety has a schön very affine open; a sufficiently large collection of auxiliary general very ample boundary divisors in their construction can also make K+Δ ample. This existence statement does not choose the intrinsic boundary of an equation-realization space or make its natural forgetful maps log smooth.

- [Elias–Rossi, *The structure of the inverse system of Gorenstein k-algebras*](https://arxiv.org/abs/1705.05686), Theorems 3.8, 3.11, and [Kleiman–Kleppe, *Macaulay duality and its geometry*](https://arxiv.org/abs/2210.10934), provide the classical positive-dimensional and relative apolarity framework. The binary Gorenstein case is a two-generated ideal; its catalecticant rank test is the rational-normal-curve secant test ([Bernardi–Gimigliano–Idà, Remark 9](https://arxiv.org/pdf/0908.1651)). [Trung–Valla, Theorem 1.1](https://archive.mpim-bonn.mpg.de/id/eprint/3773/1/preprint_1993_71.pdf) gives the complementary Hilbert-function identity in an Artinian graded Gorenstein ring. Finite syntomic duality identifies the Jacobian determinant with the trace under the duality pairing ([Stacks 0BWH](https://stacks.math.columbia.edu/tag/0BWH), [0FKD](https://stacks.math.columbia.edu/tag/0FKD)).

- For the exact STCI problem, the recent [Djaljapayan preprint, *Smooth rational quartics and set-theoretic complete intersections*, Theorem 1.1 (16 Dec 2026)](https://arxiv.org/abs/2612.26121) asserts that both degrees must be at least five for any smooth rational quartic over an algebraically closed field of characteristic zero. This is a posted preprint claim, not a new proof verification here. It extends the classical cubic exclusion of Craighero–Gattazzo and the earlier prohibition on quartic pairs; it does not settle arbitrary degrees. The formulation below retains all degrees, including low-degree arrangements as controls and characteristic two as a separate positive case.

Thus the existence and factorization of the canonical line, residue calculus, apolar duality and residual Hilbert-function symmetry are already supplied by established theory. What is missing is a condition on the image of the space of homogeneous pairs in the marked character space that survives all multiplicities and excludes the small diagonal. We should not try to prove an obstruction already implicit in a definition, nor claim novelty for applying a classical theorem.

### 8.2. A genuine log-smooth model — distinguish the test point from a curve in P³

Use coordinates [z:x:y:w]. Let the unweighted support consist of N distinct interior translates Cᵢ=[1:t:uᵢt³:vᵢt⁴], with uᵢvᵢ nonzero. Put

```math
q_i=u_i/v_i,\qquad h_i^+=1/v_i,\qquad h_i^-=u_i^4/v_i^3,\qquad
h_i^+h_i^-=q_i^4,\qquad \tau_i^\pm(S)=q_i+Sh_i^\pm .
```

The test point is T, *not* the parameter t along an embedded quartic. Its moving punctures are τᵢ(S) and infinity. S chooses the member of a framed pencil. The original quartics supply these marks and their possible multiplicities, but no homogeneous generators enter the construction.

**Established construction for fixed marks.** For N≥2 take B=P¹ minus the reduced set of actual collision parameters of the chosen pencil(s), together with any explicitly designated comparison values, e.g. 0 and infinity and where a trajectory meets the zero reference. Choose at least three punctures; a fixed pencil with these reference values meets that requirement. The marked positions define a map B→M₀,N+1; its stable extension yields the test curve Ē over B̄ as a pullback of M̄₀,N+2. The extra point is forgotten by π:Ē→B̄. Only the N+1 actual poles are markings on this curve: deleting other comparison points from the base does not make them poles.

**Conditional general base-change statement (source: STCI-hubsch-test-curves.md, §2).** Let B be a smooth irreducible very affine variety with a hübsch compactification B̄ in its intrinsic torus, and let B→M₀,ᵣ be a regular classifying map, r≥3. The type-D fan is convexly disjoint (HKT 1.15–1.16), so the image of each source cone lies in a target cone; this supplies the extension to the compactifications, even for a nondominant classifying map. Form Ē=B̄×_{M̄₀,ᵣ}M̄₀,ᵣ₊₁ and X_E=X_B×_{Xᵣ}Xᵣ₊₁. In the universal stable-tree fan, the relevant charts are projection charts or xy=s, with torus factors. Toric base change gives xy=χᵃ; the chart monoid is saturated (separate nonnegative and negative powers of x), hence the chart is normal, even for higher boundary contact. The stable curve pullback has the corresponding log structure and is log smooth, though its total scheme need not be ordinarily smooth.

Normalize three old sections to 0, 1, infinity. The units T−zᵢ for the remaining finite pole coordinates (including 0 and 1) freely generate the relative unit lattice: over k(B) this is the divisor calculation on a punctured rational line, and an additional unit descending to k(B) descends to a base unit by faithful flatness. Thus there is an exact sequence of intrinsic tori, up to choice of origins, and the character group of the kernel is

```math
1\longrightarrow K\longrightarrow \mathbb T_E\longrightarrow\mathbb T_B\longrightarrow1,
\qquad X^*(K)=\{(r_1,\ldots,r_r)\in\mathbf Z^r:\ \sum_j r_j=0\}.
```

The HKT universal relative multiplication map is smooth and surjective: each orbit of a stable toric fiber corresponds to a placement of the extra point, including a node or marking. Base-change that map and compose with the smooth surjective multiplication for B̄ (using a splitting of the torus sequence). This gives schön multiplication for Ē. The determinant calculation below gives ampleness as well, so the pullback model is hübsch under these hypotheses. This is a special genus-zero construction, not a rule for arbitrary fiber products of hübsch varieties.

At a boundary point the fiber is a stable pointed rational tree inside a reduced broken toric variety with K acting on it as ambient torus. The induced K×(test curve)→(toric fiber) is smooth and surjective. A reducible toric fiber does not have a single dense torus; the normalized components punctured at their s special points are individually hübsch in their own intrinsic tori of rank s−1 (K has rank r−1=N for the whole test fiber). The assertion is relative, not that the reducible fiber is an ordinary subvariety of one torus.

**Varying the marks.** There is an explicit framed chart, valid for every N≥2, B_N=M₀,N+3 × M₀,₄ᴺ⁺¹: use distinct pᵢ=qᵢ+Shᵢ avoiding 0, 1, infinity, ratios ρᵢ=qᵢ/pᵢ avoiding 0, 1, infinity, and S avoiding 0, 1, infinity. Recover qᵢ=ρᵢpᵢ and hᵢ=(1−ρᵢ)pᵢ/S. This product is hübsch, and deleting a translate forgets pᵢ and drops its ratio factor, a log-smooth map of relative dimension two between the product compactifications. Retain just pᵢ and infinity in the universal test curve (reference labels stay on the base only). The opposite pencil has its own such chart. Treat both on a common hübsch base if both classifying maps exist; the relation h⁺h⁻=q⁴ must be imposed jointly. The full common realization locus is not known to be hübsch or to have log-smooth forgetful maps. In particular removing only pairwise translate diagonals (codimension two) from the normal torus does not create a very affine configuration space or log positivity. Forgetting a translate does not preserve the CI degree budget or realization automatically.

### 8.3. Relative log cotangent determinant: what the curve actually measures

For these log smooth pairs let Δ_B, Δ_E be their reduced boundaries and Σ the old marked sections. The exact logarithmic cotangent sequence gives

```math
\begin{gathered}
0\to\pi^*\Omega^1_{\bar B}(\log\Delta_B)
 \to\Omega^1_{\bar E}(\log\Delta_E)
 \to\Omega^1_{\bar E/\bar B,\log}\to0,\\
\mathcal L=\det\Omega^1_{\bar E/\bar B,\log}
          =\omega_\pi(\Sigma)=\psi_{\rm test},\\
\omega_{\bar E}(\Delta_E)\simeq
\pi^*\omega_{\bar B}(\Delta_B)\otimes\mathcal L .
\end{gathered}
```

The node generator is dlog x=−dlog y relatively. On each component with s special points the degree of ℒ is s−2, positive by stability. The ψ system is globally generated and finite on fibers, so the product map to B̄×Pʳ⁻² is finite onto its image. Pullback of the ample exterior product of the base log canonical line and O(1) proves the absolute log ampleness used above. The relative cotangent bundle is a line only because a single *test point* is forgotten; higher-dimensional forgetful maps require a top wedge, not just one character. Tevelev's normal determinant is the normal bundle in the schön toric embedding, not det N_{C/P³}; neither it nor dF∧dG on the original support is canonically identified with this specific section. Indeed the ordinary conormal wedge on a multiply supported smooth C vanishes identically.

There is also a useful relative normal determinant description. In the toroidal pullback model the restriction of relative toric log differentials is the trivial bundle with fiber X*(K)⊗k. The relative quotient is generated by dlog of the characters, with kernel the relative logarithmic conormal bundle ℛ. Equivalently, the relative multiplication map is smooth with relative cotangent at the identity section identified with ℒ, so restricting its differential to the K-direction gives this same quotient. Taking determinants,

```math
0\to\mathcal R\to X^*(K)\otimes_{\mathbf Z}\mathcal O_{\bar E}
 \xrightarrow{d_{\rm rel}\log}\mathcal L\to0,\qquad
\mathcal L\simeq \det(X^*(K)\otimes k)\otimes(\det\mathcal R)^{-1}.
```

The constant determinant factor depends only on the lattice (an orientation chooses its trivialization); for a regular transverse toroidal embedding this is the relative version of the normal determinant in Tevelev's adjunction theorem. It yields positivity and ampleness in the stable model, but supplies no distinguished character before the cycle or equations enter. The kernel could also be described by the relative log Gauss/Kapranov map, whose evaluation of a character is the section below.

For an actual proper CI of arbitrary degrees a≤b with entire translated support, let m=ab/4=Σnᵢ with nᵢ positive integers. Assume m is integral. The character specified by the cycle has divisor (n₁,…,n_N,−m) in the kernel's residue lattice; it is represented modulo base units by P(S,T)=Π(T−τᵢ(S))ⁿⁱ. The relative derivative is independent of the lift. The residue isomorphism π_*ℒ ≅ X*(K)⊗O_B̄ identifies every hyperplane in the relative Kapranov system with a nonzero residue vector up to scale. Normalize by the total mass −m at infinity:

```math
\Omega_n=d_{\rm rel}\log P
 =\sum_i\frac{n_i\,dT}{T-\tau_i(S)}
 \quad\in H^0(\bar E,\mathcal L).
```

Along an edge separating labels I from infinity, the relative cocharacter is, up to orientation, Σ_{i∈I}eᵢ in the coordinates dual to T−τᵢ. For example at a collision over (S₀,T₀) with exceptional coordinate ξ=(T−T₀)/(S−S₀), the corresponding factors are (S−S₀)(ξ−hᵢ). The edge residue is the signed pairing Σ_{i∈I}nᵢ. All node and marking residues are nonzero in characteristic zero, so the section is nonzero on every component and misses the special points. Its zero scheme is a finite flat divisor of degree N−1 over the base; each component contributes s−2. If a cluster of k labels lies on a tail with one node, that tail has k−1 zeros. The unstable components are contracted. Over C, the familiar critical-point count is also the curve case of [Huh's maximum-likelihood-degree theorem](https://arxiv.org/abs/1207.0553) for generic logarithmic forms on smooth very affine varieties; positivity of the present residues gives the count with multiplicities without any genericity assumption.

Given a nonzero base log canonical section η, the absolute determinant section π*η∧Ω̃ₙ (local lift) has divisor π*div(η)+Z(Ωₙ). The vertical contribution depends on the choice of η; the relative zero divisor is the cycle information. Adding an artificial puncture of residue zero adds a forced log zero there (or raises its order). It is not evidence of an additional quartic. For N=1 the actual two-puncture line is Gₘ and its log canonical degree is zero; the form m·dlog(T−τ₁) is nowhere zero as a log section. It is not hübsch with that boundary, but this is true of every two-puncture curve regardless of CI realizability. A proof which rejects a singleton merely for failure of stable three-pointed log positivity is circular.

### 8.4. From cycle hyperplanes to transverse schemes — the arbitrary-degree apolarity criterion

The source *STCI-apolarity-and-log-hyperplanes.md* provides a second, different dualizing space, constructed on the **unweighted embedded support**. This is the missing bridge from hyperplanes to homogeneous equations. It is a geometric-point recognition theorem based on classical inverse-system theory, not yet an effective uniform exclusion. It needs neither curvilinearity nor arithmetic Cohen–Macaulayness of the reduced union.

Put d=a+b−4, e=a+b−2 and D=m−N+1. Let W be the union of the Dth ordinary ideal-sheaf thickenings of all Cᵢ (use saturated ideals/symbolic powers of the homogeneous primes). Generic length nᵢ≤D kills the nth power of the local maximal ideal, and purity gives global containment of every candidate CI in W. W is a pure locally Cohen–Macaulay curve, so Serre duality gives V=H⁰(W,ω_W(−d)) ≅ H¹(W,O_W(d))∨. For θ∈V nonzero let Y_θ be cut out inside W by Ann(θ) and rᵢ=length(O_{W,ηᵢ}θ). Thus deg Y_θ=4Σrᵢ.

The missed projection line z=w=0 supplies a binary functional on k[x,y]_e and an a×b catalecticant:

```math
L_\theta(f)=\langle\theta,[f(x,y)/(zw)]\rangle,\qquad
C_\theta=(L_\theta(x^{e-i-j}y^{i+j}))_{0\le i<a,\ 0\le j<b}.
```

The Čech class uses the two covering charts z≠0 and w≠0. The realizable character vectors are precisely (r₁,…,r_N,−m) from projective points satisfying

```math
r_i>0,\quad 4\sum_i r_i\le ab,\quad \operatorname{rank}C_\theta=a .
```

The projective functional lies off the (a−1)-secant variety of the rational normal curve of degree e. For a *prescribed* positive vector n with sum m one may instead use W(n) with caps nᵢ and require rᵢ≤nᵢ plus full central rank; these force equality individually.

**Why this is an exact condition, not just another trace.** Put R=k[z,w], A_W the saturated coordinate ring of W. The Čech pairing gives a graded R-linear functional λ:A_W→R of degree −e (equivalently finite duality). Its bilinear form (f,g)↦λ(fg) has generic rank 4Σrᵢ, since each component has residual field degree four over Frac R. The central binary apolar algebra has socle degree e, with generator degrees c and a+b−c. Full row rank forces c≥a. Lift an invertible central Gram minor to R. Then

```math
ab\le c(a+b-c)=\dim A_{L_\theta}
 \le\operatorname{rank}_{\operatorname{Frac}R}\mathcal H_\lambda
 =4\sum_i r_i\le ab .
```

All inequalities are equalities. Lifts of a central homogeneous basis have Gram determinant of degree zero by Gorenstein symmetry; it is nonzero at the origin, hence a unit. They split off a free perfect-pairing quotient by the radical, whose central binary ideal is generated in degrees a,b. Graded Nakayama lifts two equations, which form a regular sequence by height. Conversely a proper CI has this perfect graded pairing, and its top functional is unique up to scalar. Thus the test gives exactly the embedded CI ideals on the support and selects their residue vectors. It does not assume the form of their normal algebras.

The locus is locally closed in projective inverse-system space with local ranks constant on each connected realization component (ranks can only drop under specialization, and total rank is fixed). Rank caps are determinantal equations; the full catalecticant rank is an open condition. Stratifying the varying marks by endpoint-matrix ranks permits corresponding families of these projective rank loci, but does not prove smoothness, properness, irreducibility or log smoothness. In particular the compact closure can include points where full rank fails. The cycle map has discarded the actual annihilator.

### 8.5. Longitudinal weights are not kernel-torus characters

A kernel character describes puncture residues; a longitudinal weight describes variation of a transverse dual functional along the embedded orbit. These are two different lattices. Their only established bridge here is the rank vector of the annihilator module (one may interpret nᵢ as the dimension of a labeled transverse cyclic summand after splitting the projection; imposing the character on this summand gives the determinant character. This is not a natural action on the entire CI scheme).

Write on z=1,w=t⁴, x=tX,y=t³Y. The generic algebra of the fixed neighborhood becomes the disjoint direct sum of fat quartets

```math
\mathcal A_i=k[X,Y]/(XY-q_i,X^4-h_i^+)^{d_i},
\qquad \mathcal A=\bigoplus_i\mathcal A_i ,
```

where dᵢ is the chosen cap. For M=Σdᵢ, the functional is a sum of Laurent terms t^(i+3j−ρ) ℓ_ρ(XⁱYʲ). The available weight spaces are determined by **both** endpoint conditions: ℓ_ρ must kill every monomial unless

```math
i-j\equiv\rho\pmod4,\qquad i+3j\ge\rho,\qquad
3i+j\ge4e-\rho .
```

Only 4e−(4M−1)≤ρ≤4M−1 are needed, by jet interpolation in XY,X⁴ and in the opposite coordinates. The central coefficient indexed by j is ℓ_{e+2j}(X^{e−j}Yʲ); before local rank equations the available anti-diagonals are independent. The local ranks instead involve *the same sum* of all weight spaces, restricted to each normal fat point over k(t). Its multiplication-pairing minors must vanish as Laurent polynomials, so isolated endpoint conditions or central full rank alone cannot enforce them.

Three useful deductions have precise scope:

- For caps at most two the local rank bounds are automatic: the maximal ideal squares to zero and the multiplication pairing has rank at most two. The endpoint-space/central-rank test therefore decides those profiles without picking directions.

- If a length n local block has a nonzero top moment of transverse order n−1, then the rank cap n forces its associated highest form to be a pure (n−1)st power. If the direction varies nontrivially over the orbit, its powers span an n-dimensional rational-normal-curve space, so at least n distinct longitudinal weights contribute at that order. This observation is conditional on reaching the top layer and variation; it does not cover a noncurvilinear block of smaller socle order. For the singleton we must control all possible local Gorenstein Hilbert functions, not assume the top moment is nonzero.

- If every available ρ has one parity (or the chosen functional uses one parity), its annihilator is invariant under (x,y)↦(−x,−y). The already reviewed [finite-flat sign theorem](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/chow_acm_parity_vanishing.md) implies M₁=Σnᵢqᵢ=0 for actual such quotients. A singleton q≠0 in characteristic zero cannot then occur. The open question is whether the rank conditions force such a symmetry or another restrictive degeneracy in every degree, not whether the parity theorem holds. The proof of the parity theorem measures Tr(dX∧dY)=2M₁ dz∧dw for the commuting degree-one multiplication matrices; only equal-degree blocks of a homogeneous free basis can contribute. A sign-invariant ideal forces those blocks to vanish. This gives a concrete equation-space diagnostic for the possible missing compatibility, and shows why knowing that trace alone adds no new invariant.

**Discriminating example, verified in exact arithmetic.** For the two opposite marks (q,h)=(1,1),(−1,−1), type (4,5), the candidate ranks (3,2) give weights 9,14,19; (4,1) only 9,19. They have identical central pencils up to scaling, with full rank when the two end coefficients A,C are nonzero. In the triple block the quadratic determinant is 4s²⁸(4AC−B²); thus B²=4AC gives a conic minus its ends and allows the moving pure square. The middle weight contributes nothing to the central catalecticant. For (4,1) the cubic minor is 768ACs²⁸, incompatible with the needed pure cube. The accompanying script reconstructs a proper non-eigen quartic–quintic pair from [1:2:1] and verifies its generic colengths independently. Its log zero is T=−(1+S)/5 (tail ξ=−1/5); exchanging labels gives +1/5. The proposed ±3/5 are excluded. Type (4,4) on these marks admits (2,2) alone. The end points of the conic have lower central rank: compactifying the inverse-system locus does not imply that its limits are CI ideals. See also the already established [R-0118 classification](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/quartic_quintic_cycle_image.md). This example isolates the genuinely joint rank condition, rather than supplying a pattern in degrees.

### 8.6. Character constraints, residual planes and what survives smoothing

For any actual homogeneous CI with the entire stated cycle, E=k[z,x,y,w]/(F,G) is graded free of rank ab over k[z,w] because the center misses its support and the equations are a regular sequence. Call A=Σnᵢqᵢ and B₁=Σnᵢhᵢ⁺. The generic residue-field trace and base change give

```math
\operatorname{Tr}_E(xy)=4Azw,\qquad
\operatorname{Tr}_E(x^4)=4B_1z^3w.
```

These are automatic for actual translated CI pairs, not vanishing conditions. On the T-line at infinity, the first log jet is −(m+(A+SB₁)/T+⋯)dlog(1/T). At S=0 group by qᵢ=c, total m_c, and let Z_c be the tail zero multiset in coordinate ξ. Comparing numerator coefficients yields

```math
 B_1=\sum_c m_c\left(\sum_{i:q_i=c}h_i-\sum_{\zeta\in Z_c}\zeta\right).
```

It is again a residue identity for *every* weighted configuration, including a singleton with empty tail zero set. The main and tail numerators recover the relative masses: on a smooth component with outgoing positions τᵢ and the incoming special point at infinity, the normalized residue at τᵢ is the numerator's monic zero polynomial evaluated at τᵢ divided by ∏_{j≠i}(τᵢ−τⱼ). Recursing from infinity recovers the character on a stable tree. The full moving differential in a common frame even recovers every paired (qᵢ,hᵢ,nᵢ). As the [paired transverse spectrum and residue moments](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/residue_moments_and_joint_spectrum.md) explain, ordinary traces and norms still forget the nilpotent multiplication. The two frames and exceptional zeros recover lost *cycle* coordinates, not automatically the embedded scheme.

**A nonautomatic restriction when the equations have extra structure.** When one actual homogeneous generator is a weight-a eigenform normalized at xᵃ, write its terms modulo z⁴ as xᵃ+c z²yx^{a−3}+δ z³wx^{a−4} (absent terms zero). Then A=0 and B₁=−bδ for every proper mate with entire translated support, not just an eigenform mate. Factor into eigenforms and use homogeneous radicals in graded domains to reduce the mate on each factor; the two middle vertices enforce the opposite weight. The trace modulo (z⁴,w²) is the fourth Newton sum −4δz³w times b. The restriction can force residues across different tails. For example if the unweighted support forces a unique irreducible degree-a equation (4N>a² suffices for an irreducible such carrier), its line is invariant, so this extra symmetry is derived rather than imposed. General repeated arrangements need not have it: the actual quartic–quintic [R-0089](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/quartic_quintic_nonzero_first_moment.md) has A=1, refuting unrestricted first-moment vanishing. The earlier [first-moment theorem](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/chow_arrangement_moments.md) already provides its correct scope.

**An independent necessary filter from the unweighted marks.** Intersect with w=z; affine plane section avoids endpoints and infinity and on each label gives a quartet x⁴=hᵢ, xy=qᵢ of length nᵢ at each reduced point. Let R₀ be the unweighted quartets, Z the residual to R₀ inside this plane CI. Local Gorenstein duality removes one socle length per point. With e=a+b−2 and h denoting first difference of the projective Hilbert function, complementary duality (Trung–Valla) gives

```math
h_Z(j)=h_{a,b}(j)-h_{R_0}(e-j),\qquad
\sum_j h_{a,b}(j)t^j=(1+\cdots+t^{a-1})(1+\cdots+t^{b-1}).
```

This formula is automatic for an existing CI; its *comparison against a proposed multiplicity vector* is restrictive. Put rᵢ=nᵢ−1, R₊ the repeated quartets, R_fat their ordinary point powers rᵢ. Since R₊⊂Z⊂R_fat, the same nonzerodivisor linear reduction gives

```math
h_{R_+}(j)\le h_{a,b}(j)-h_{R_0}(e-j)\le h_{R_{\rm fat}}(j).
```

For a,b≥3 and nonempty repeated set, the dimension of conics through Z is h_{R₀}(e−2). If positive, two or more repeated labels must all share q or all share η=q²/h (the conic pencil through a quartet is generated by xy−q, y²−ηx²). The same residual test works removing a layer from any chosen subset. Neither curvilinearity nor ACM of the unweighted space union is assumed. The inequalities need not be sufficient; a suite of planar slices cannot be presumed to lift jointly to homogeneous equations.

**Ten-mark (6,8) control.** The unweighted marks (u,v)=(u,1+u²) are the ten distinct roots of (u²+2)(2u²+1)(12u⁶+27u⁴+22u²+6). Their degree-40 union forces the irreducible sextic x⁶+z⁴y²−z³x²w, and total mass 12 forces degree eight for the mate. The coefficient restriction A=0, B₁=8, together with the unweighted moments A=0, B₁=10, puts the extra two units of mass exactly on the distinct roots u²=−2. On two tails q²=−2 the slopes are −1,2, mass 3; residues (2,1) give ξ=1 rather than ξ=0 after switching weights. The ordinary spectrum cannot distinguish the switches, but the shared first jet demands ζ₊+ζ₋=2. The residual h-vector (1,2,2,2,1) independently forces a conic: switching one tail fails this test, switching both passes it but fails the moment test. The octic in the source realizes the forced assignment. The script verifies the cut factorization, traces (0,32) in the full plane algebra, residual h-vector and opposite conic rank five. This is genuine extra information relative to the single spectral polynomial, but uses the forced equation or plane residual, not mere log positivity.

**Jacobian interpretation and its limits.** The Jacobian J=F_xG_y−F_yG_x of degree e= a+b−2 represents the trace in the perfect residue pairing λ. Its decomposition into component Jacobians Jᵢ, defined via the weighted residue-field traces, yields an exact incidence in the homogeneous equation space:

```math
\sum_i J_i=J,\quad m\bar J_i=n_i\bar J,\quad
(xy-q_i zw)J_i=0,\quad (x^4-h_i z^3w)J_i=0 .
```

Bars mean central reduction modulo (z,w). Given proper pairs missing the center, these relations characterize the full marked cycle (over the generic field the nonzero local socle components force the joint residue values; freeness rules out vertical components). They use the same classical trace machinery as the [full translated support recognition](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/full_translated_support_compatibility.md), not an independent exclusion. On W_J=span(Jᵢ), the relative Kapranov hyperplane is ker(central reduction)=W_J∩zw E_{a+b−4}, evaluated on ΣJᵢ/(T−τᵢ); on a tail use the corresponding restricted sum. The equality follows from quartet trace vanishing in positive degree unless the surviving monomials are divisible by zw, plus perfect residue duality. At a finite ordinary spectral zero of S=0 the plane minimum representative degree drops from e to e−2 (xy test); at a finite exceptional zero it drops to e−4 (x⁴ test, q constant on the group). This is verified by the script as 12,10,8. These drops express the existing first-jet/trace geometry in the graded algebra; they are not yet an inequality incompatible with a singleton.

**Large collisions are not essential.** In *STCI-smoothing-the-collisions.md* a separate reduced (6,8) CI family deforms both dual conics, starting with two groups of concurrent trajectories: F_λ=(x³−z²y)(2x³−z²y)+λz³x²w; G_λ=(y⁴−13xyw²+12zw³)(y⁴−14xyw²+12zw³)+λz²w⁶. For general λ both quotient conics are smooth. Twelve transverse marks persist and exhaust Bézout; no three moving lines in either pencil meet. At λ=1/10000 the supplied exact resultant check gives twelve distinct real roots and separation of q,u and both slope lists. There are 66 simple pair collision points in each framed plane (not necessarily 66 distinct S-values). On the first plane, for a pair collision (S,T) the exceptional equal-weight zero ξ=(hᵢ+hⱼ)/2 satisfies

```math
 (2S+3)T-2(S+1)(S+2)\xi=\lambda .
```

This persists after eliminating all large collisions. It is the divided difference of the common conic equation along the chord, so equality on a connected collision graph specifies a common level, with one mark needed to certify level zero and the opposite equation/properness still required. In higher degree a chord can leave unobserved roots. The exceptional curve itself is a rigid three-pointed line; its frame, not its isolated moduli, remembers the midpoint. Classical projective duality and [Dolgachev–Kapranov, *Arrangements of hyperplanes and vector bundles on Pⁿ*, Theorem 7.2](https://arxiv.org/abs/alg-geom/9210001) give a useful control: over C, for at least seven plane lines in general position, isomorphic log bundles force equal arrangements or tangency to a common conic. Our retained frame, labels and chosen section are strictly more information. The line model for primitive moving-section arrangements is also classical ([Urzúa, Theorem 4.1 and Corollary 4.3](https://arxiv.org/pdf/0910.4928)).

A different loss occurs for nonreduced pairs: a fixed transverse cut need not have length equal to the generic CI multiplicity. In R-0089 the two marks have generic lengths 3,2 but a fixed smooth cut can see only lengths 1,1. The equal-cut differential has tail zero 0 whereas the true cycle zero is −1/5. Repeated simple cut tests cannot recover this missing transverse information; the scheme-sensitive local pairings in §8.4–5 can.

### 8.7. What is automatic, what is restrictive, what is still conjectural?

| Claim or test | Status and information |
| --- | --- |
| Log-smooth stable test curve, kernel residue lattice, log adjunction and positive canonical degree on stable components | Established for M₀,ᵣ and the pullback construction with a hübsch base. Independent of CI realizability. |
| Edge residues, zero count N−1, recovery of masses, first-jet identities and trace/norm recovery | Identities for the cycle or for existing CI pairs; not independent geometric obstructions. |
| Eigenform coefficient/symmetry test and residual Hilbert-function inequalities | Scoped necessary conditions that distinguish candidates on the same unweighted marks. They can fail for candidate characters with the same spectral polynomial. |
| Joint endpoint weight spaces, central full rank plus local caps | Exact arbitrary-degree geometric-point realization criterion; nonautomatic coupling of transverse directions, classical duality underneath. Recognizes an ideal without assuming normal carriers or a curvilinear structure. |
| Existence of hübsch realization spaces with intrinsic boundaries and natural translate-deletion maps | Open. A smaller artificially punctured open and a log-smooth test-point tower do not prove this broader assertion. |
| Universal single-mark exclusion or canonical condition forcing an extra puncture | Conjectural. The singleton log form is nonzero with no zeros for every length; neither the determinant nor its zero count supplies the missing restriction. |

In the singleton case N=1, q=h=1 in the standard frame. For every integral m=ab/4, the precise gap can be stated without any chosen generators: is the central full-row-rank open disjoint from the rank-≤m locus on the projective section space of the mth thickening of C? The existence of this criterion is not a proof of disjointness. Longitudinal weight availability is a linear approximation to a nonlinear compatibility problem. A universal obstruction would have to exploit both endpoint filtrations with the same functional, including the lower-socle-order strata. Similarly the log cotangent determinant should be regarded as an output of the realization problem, not an automatic source of positivity that forbids its own two-pole case.

**Provenance and verification (21 Dec 2026).** Sources: recent “Branch · Analyze Logarithmic Poles” discussion (retrieved excerpts), the four notes STCI-hubsch-test-curves.md, STCI-apolarity-and-log-hyperplanes.md, STCI-characters-and-residuals.md, STCI-smoothing-the-collisions.md, and verify_STCI_apolarity.py, verify_STCI_characters.py. Both supplied scripts and the exact SymPy smoothing check were run successfully; the examples above are verified in their stated scope. Relevant repository results on central length/socle, parity, residue moments, support recognition and R-0089 were consulted. The exact rank formulation is pointwise for prescribed marks and arbitrary degrees; its global compactification and scheme-theoretic moduli interpretation are not established. The literature references above distinguish general theorems from their application here. Research location: [Algebraic Geometry Research].

### 8.8. Consequential next investigations — exploration before solving

Following [Exploration Before Solving], these are competing questions with discriminating tests, not a sequence of proof assignments.

1. **Study the joint endpoint rank locus, not merely the list of weights.** In each degree pair form the two endpoint annihilator filtrations on the same generic fat quartet and map to the binary functional. Determine whether any intrinsic constraint on the local Gorenstein Hilbert function forces the central functional into the secant variety. Separate the top-order pure power lane from all lower-order, noncurvilinear possibilities. The (3,2) vs (4,1) example with identical central pencils is the minimal contrast; a surviving mixed-weight lower-order block would rule out a naive top-power strategy. A uniform incompatibility would exclude the singleton without assuming eigenforms. Mere counting of available weights or increasing degrees is not decisive.

2. **Identify an intrinsic compactification of realization data, not just a configuration space.** Over constant-rank strata of marks, keep the dual functional or an equivalent graded finite-flat algebra and the two endpoint filtrations. Determine which rank-cap degenerations extend as flat schemes and which hit the complement of the central full-rank open. Compare the open conic of (4,5) inverse systems with its two non-CI ends, then actual collision families. What boundary is supplied by the equations themselves? Test whether forgetful morphisms extend as saturated log-smooth maps there, rather than deleting whole trajectories and assuming a CI remains. One should derive relative positivity of an additional scheme-dependent line or section if it exists, or understand why it cannot descend to the Chow/test-curve space.

3. **Compare determinants that are actually functorial.** Seek a map of the relative inverse-system/finite-duality construction to the relative log cotangent quotient, such that its degeneration on the two opposite pencils is compatible with both endpoint filtrations. The rank vector already induces the determinant character, but this construction uses chosen labeled summands and loses their multiplication. Ask which extra normal or conormal determinant, graded multiplication map, or residual layer carries information even when N=1. A map merely reproducing the trace or pulling back the ψ line has no new content. The prior det N_{C/P³} gluing calculation in §5 is a useful test of this distinction.

4. **Separate incidence restrictions from framing artifacts and cycle identities.** Compare the ten-mark repeated example (same ordinary spectrum, distinct tails), the smoothed reduced conics (no large collisions), and the nonreduced fixed-cut failure. Determine whether a new equation-dependent relation can be expressed invariantly using both opposite projection frames and remain nontrivial when all marks merge. The common coefficient test is already understood in its eigenform setting; a generalization must accommodate the nonzero M₁ pair. Residual plane inequalities and component Jacobian incidence can serve as checks, but their combination needs a mechanism that is not already the rank criterion.

5. **Boundary and characteristic controls.** Retain the characteristic-two singleton example and the actual repeated (3,2) family as controls. In positive characteristic nonzero integer weights may vanish as residues, inseparability changes the quartets and the node-zero argument fails. If a putative characteristic-zero obstruction is purely combinatorial or derives just from the number of actual punctures, it cannot explain the difference. A genuine geometric incompatibility should identify the hypothesis (e.g. separable rank/trace, or interplay of endpoint relations) responsible for it. A flat deformation of arbitrary hypothetical singleton schemes into distinct translates remains unproved; do not equate a collision in the symmetric product with that lifting property.

The immediate research objective is understanding which additional geometric object can carry a nontrivial determinant section *on the singleton itself*. If no such object exists on the cycle-only model, this is a useful negative result: the test curve is then a faithful visualization of the weighted arrangement, while the obstruction has to live on a scheme-sensitive refinement. Keep this direction alongside, not in place of, the intrinsic valuation and relative adjunction investigations in §§1–7.

## 9. December 22 synthesis — Endpoint flags, supported motion and collision-preserving quotients

**Status: a common scheme-sensitive framework is available; its deformation and collision compatibility is not yet understood.** The two new investigations clarify why a cycle-only compactification cannot be the entire realization space. The collision quotient remembers the relative locations of marked points, including their eventual locations on the same component. The supported Hilbert family remembers *how the transverse algebra varies at those locations* and how its image closes across the two distinguished endpoints. The natural next object is the relative weighted image (including its specialization defect), not another spectral moment or a larger list of fixed-point types.

Use the notation of §§5 and 8, with C fixed in P³, a≤b, m=ab/4 integral, and P(d)=4md+2m(4−a−b). Work in characteristic zero unless otherwise stated. No restriction to a curvilinear algebra, smooth carrier, special normal order or bounded bidegree is imposed in the general framework. The explicit numerical examples below are scoped controls.

### 9.1. What existing mathematics already supplies

- **Equivariant deformation theory.** For a subscheme of a fixed ambient scheme the embedded Hilbert tangent is Hom(ideal, quotient); imposing incidence with a fixed reduced subscheme restricts the target to its vanishing ideal. See [Alper, Moduli of algebraic stacks, Appendix C, Prop. C.1.3](https://sites.math.washington.edu/~jarod/moduli.pdf) (as cited in the source note) and [Drinfeld, On algebraic spaces with an action of Gₘ, Prop. 1.4.11(vi)](https://arxiv.org/pdf/1308.2604). The tangent to the attracting fiber at a fixed point is the positive-weight part, without assuming smoothness. The assertion does not integrate every such tangent into a nonconstant orbit. The ordinary punctual Hilbert scheme, its reduced space, and the bounded incidence have different scheme structures; see [Bejleri–Stapleton, The tangent space of the punctual Hilbert scheme](https://mathweb.ucsd.edu/~dstaplet/TangentPunc.pdf). Classical Hilbert–Chow theory for points on a smooth surface (Fogarty, Briançon; [Melo–Rapagnetta–Viviani, Facts 3.2–3.3](https://msp.org/gt/2019/23-5/gt-v23-n5-p04-p.pdf)) supplies the embedded transverse collision space and the punctual fibers. It does not give a simultaneous projective closure of a family of such algebras with the required CI polynomial.

- **Toric configurations.** The normalized toric Chow quotient fan is the common subdivision of the projections of all cones (Kapranov–Sturmfels–Zelevinsky; [Di Rocco–Schaffler, §3.1 and Prop. 3.7](https://doi.org/10.1007/s00209-022-03047-y)). [Nabijou, Theorems 3.3 and 3.6](https://doi.org/10.1007/s00209-024-03608-3) supplies the corresponding stacky quotient, intersection of projected lattices, universal weakly semistable toric expansion and rubber configurations. This applies to the specified fan/scaffold and saturated projection, not to a yet-unconstructed embedded-scheme realization space. Hassett's [weighted stable curves](https://arxiv.org/abs/math/0205009) and the two-heavy-point type-A model explain the longitudinal chain boundary. These results do not choose which interior collision data the STCI problem should retain.

- **The exact projective boundary is already known in considerable part.** [R-0037](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/results/supported_hilbert_full_limits.md) makes the bounded supported incidence H_N projective, with both full limits and the uniform N=m bound for actual CIs. [R-0070](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/intrinsic_limits_endpoint_fibers.md) identifies the pure images and the two embedded lengths from a finite flat transverse modification; [R-0115](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/pure_boundary_section_cohomology.md) establishes the full section-cohomology inequalities. [R-0072](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/torus_quotient_movement_bounds.md) already bounds the splitting of the moving algebra and the image rank of its differential from actual homogeneous equations, in arbitrary degrees. [R-0116](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/involutive_weight_limits_and_endpoint_contact.md) locates the remaining involutivity condition in the full endpoint correction, since the pure constant image is automatically involutive. These are the starting points, not new conjectures. The [supported-generator investigation I-0001](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/investigations/supported-generator-incidence/index.md) requires the two full limits of the *same* moving ideal and the proper homogeneous-pair incidence.

The degree-four exclusion mentioned in §8.1 leaves the arbitrary-degree question open; the [December 16 preprint](https://arxiv.org/abs/2612.26121) independently states that both degrees must be at least five. The present targeted literature/repository check identifies an actual gap between known deformation/quotient theory and the global prescribed-degree source, not a new nonexistence theorem or a claim of priority.

### 9.2. One algebra, two endpoint filtrations, and the actual deformation character

On the interior write [z:x:y:w]=[1:r:Ur³:Vr⁴]. Put u=U−1, v=V−1, R_N=k[u,v]/(u,v)^N. A pure H-fixed singleton (H is the intrinsic one-torus of weights 0,1,3,4) is determined by an embedded finite quotient B=R_N/J of length m and its pure closure. In the reversed frame put

```math
s=\frac{q}{r},\quad q=\frac UV,\quad
\alpha=\frac{V^2}{U^3},\quad\beta=\frac{V^3}{U^4},\quad
(\bar u,\bar v)=(\alpha-1,\beta-1).
```

Both frames are functions in the **same** algebra, not two independent punctual schemes. Let Lⱼ⁺R_N and Lⱼ⁻R_N be the spans of monomials of cost 3i+4h≤j in the respective centered coordinates; Fⱼ±B are their images, Kⱼ±=J∩Lⱼ±R_N their relation spaces in the transported common ring. Negative levels vanish. The pure image has chart lattices with weight-j pieces rʲFⱼ⁺B and sʲFⱼ⁻B. If D± are the sums of their jump weights, counted with multiplicity, the Euler characteristic is

```math
\chi(\mathcal O_Y(d))=m(4d+1)-D_+(B)-D_-(B),\qquad
D_++D_-=m(2a+2b-7)
```

where the final equality is for a **pure fixed point of the CI polynomial**, not for every possible full limit.

The supported note calculates the full two-chart tangent intersection. For the Hilbert scheme of V(I_C^N), use M=Hom_R_N(J,B); for the closed incidence I_C^N⊂I_X⊂I_C as in R-0037, use M_C=Hom_R_N(J, n), n=(u,v)B. The distinction is necessary for deformations over dual numbers, even if the geometric-point supports agree. An interior deformation of exponent ℓ is r^ℓφ. Module-linearity and the transport s=q/r give the exact extension condition at both ends:

```math
 T_\ell=\left\{\phi\in M_*:
 \phi(K_j^+)\subset F_{j+\ell}^+,\quad
 q^\ell\phi(K_j^-)\subset F_{j-\ell}^-\quad\text{for all }j
 \right\}.
```

At the opposite chart the image of sʲg is s^(j−ℓ)q^ℓφ(g); the q-factor is multiplication in B, not differentiation of the coordinate change. It can be nontrivial even when q has residue 1. The scheme is pure, so a map zero on the interior cannot have a nonzero endpoint-supported image. This explains why the two restrictions suffice and also exactly why this formula cannot be used unchanged for an embedded full limit. If d± is the highest jump of F±, the range −d₊−4≤ℓ≤d₋+4 suffices (d±≤4(m−1)); the two finite sets of constraints are stacked before taking rank. Their ranks cannot simply be added. On rank-constant strata of embedded quotients, these are kernels of maps of vector bundles after also stratifying the interior Hom and relation spaces. The pointwise formula alone makes no claim of flatness across jumps.

For the geometric action on subschemes the character of r^ℓφ is −ℓ. With the fixed limit prescribed, a nonconstant orbit requires a nonzero negative-exponent space at zero, and a positive-exponent space at infinity. These are necessary first nonzero terms, not necessarily derivatives at parameter order one. More precisely the same finite stabilizer order must be the gcd of the absolute values of some nonempty set of available exponents at each end (possibly different sets). The [one-sign-eigen-equation theorem](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/sign_symmetry_and_actual_sources.md) rules out the sign involution for an actual characteristic-zero singleton CI, so an odd exponent must be available on each attracting side if the corresponding full limit is pure. It need not be the first exponent. The [least-weight criterion](https://github.com/markluxton1/STCI/blob/0026455b175a388342b817b5544e461bc6291e79/research/arguments/torus/endpoint_torus_weight_relations.md) separately recognizes invariant pure CIs by e₀e∞=4m (check their degrees), using the first uncentered polynomial relation with nonzero constant coefficient. It does not exclude moving CIs when the inequality is strict. Neither finite stabilizers nor the count of Tℓ alone supplies the nonlinear orbit or two-equation incidence.

The same flags compute the *position-sensitive* two-end interpolation of R-0115, now decomposed by Laurent exponent:

```math
H^1(\mathcal O_Y(d))_i=
 B/\big(F_i^++V^d q^{4d-i}F_{4d-i}^-\big).
```

For d≥0 only 4d−d₋<i<d₊ can contribute. At the CI canonical twist d=a+b−4≥0, adjunction requires h¹≥1 at either pure boundary image; indeed [upper semicontinuity](https://stacks.math.columbia.edu/tag/0BDN) applies to the full flat limit and finite endpoint torsion cannot change H¹. The numerical inequality d₊+d₋≥4d+2 is weaker than requiring one transported sum to be proper. The all-twist inequalities of R-0115 are stronger still. This is a restriction involving the relative positions of flags, not a consequence of merely knowing the degree or jumping indices.

### 9.3. Why the quotient must preserve collisions before choosing a compactification

Let D=(Gₘ)⁴/Gₘ be the ambient diagonal torus and T=D/H. Coordinates (r,q,η), with q=U/V, η=U²/V, give an integral basis; U=η/q, V=η/q². For two marked evaluations simultaneous D-translation leaves R=r₂/r₁, A=U₂/U₁, B=V₂/V₁, equivalently (R,Q,E) with Q=A/B, E=A²/B. Reversal acts by (R,Q,E)↦(Q/R,Q,E⁻¹), so (R,Q/R,E) is an integral basis displaying both endpoint frames. No integral shift RQᵃEᵇ is inverted by reversal: it would require 2a+1=0.

Component collision is Q=E=1; point collision additionally requires R=1. The family (R,Q,E)=(c,1+t,1) has the same position valuations for all nonzero c, but the points coincide in the limit only for c=1. Three marks with coordinates 1,1+t,1+ct show a second loss: limiting pair ratios all equal one, whereas the ratio of differences on a collision bubble still remembers c. Thus (i) component collision, (ii) collision of evaluations on the merged component, and (iii) infinitesimal collision direction are different data. None by itself specifies an embedded multiple structure.

For component labels I, mark labels J and incidence π:J→I, let L_K=Zᴷ/Z·1 and L_K^∨=ker(sum:Zᴷ→Z). After simultaneous D translation the cocharacter and dual character lattices are

```math
N_\pi=(L_I\otimes N_T)\oplus L_J,\qquad
M_\pi=(L_I^\vee\otimes M_T)\oplus L_J^\vee .
```

Empty-label factors are zero. In valuations (x,y,z) of (q,η,r), reversal is (x,y,z)↦(x,−y,π*x−z). Deletions restrict the arrays and mergers on the component diagonals retain the marks on the merged component. The annihilator of the saturated span of the required ratio/diagonal characters is the largest connected extra translation kernel. Keep all component diagonals and connect two marks whenever their relative ratio or eventual point coincidence must survive; the remaining longitudinal kernel is one scaling per connected block, modulo the common scaling. If every merger with all marks retained is allowed, that graph is connected. **There is no further positive-dimensional translation quotient of this configuration torus preserving these incidences.** This does not classify birational automorphisms or rubber automorphisms of expanded boundary components. If one only needs internal comparisons on the original separate curves, one can quotient more, but the resulting spaces do not support the desired merger maps.

The computations give meaningful boundary choices, not a canonical hübsch space. For two transverse labels, direct normalized Chow quotient has eight rays (the signed rays of the single four-ray Chow fan). Retaining ambient point evaluations first gives the A₃ braid fan for (P³)² modulo D, with 24 chambers and 14 rays. Then forgetting the relative longitudinal coordinate via the normalized Chow quotient gives the smooth twelve-ray transverse fan

```math
\Sigma_{12}(1)=
 \pm\{(1,0),(1,1),(1,2),(0,1),(-1,2),(-1,1)\}.
```

The normalized evaluation graph W of the source repository gives 44 marked quotient rays and the same projected set of twelve rays. The four-pencil fan and the direct eight-ray Chow fan are incomparable; the twelve-ray fan refines both. The six crossing positions over transverse valuation (x,y) are 0, (x−y)/3, (2x−y)/4, (x−y)/2, (2x−y)/3, x. Integral lifts of all crossings require x−y divisible by six and 2x−y divisible by twelve, an index-72 sublattice. This is a projected crossing-lattice index, not the generic stabilizer of the configuration torus, not the index-two contact-pencil comparison, and not the stabilizer gcd of a moving supported ideal. Coarse smoothness does not prove reduced fibers. The proof uses projections of **all** cones, including the middle-order walls of the braid fan; the signed-ray shortcut for a surface cannot just be generalized to three dimensions.

For more labels use the overlay of projected product cones together with all six ambient order comparisons and the desired transverse scaffold; it is compatible with deletion and reversal in the proposed explicit model. Pairwise ray calculations are insufficient: triple concurrence tests in the translated-pencil scaffold and directed cycle inequalities in the ambient comparison model are different (the source exhibits a wall of each kind missing in the other). The complete higher marked Chow tower is not yet identified with this refinement. At the boundary an endpoint-symmetric equal-weight two-factor GIT linearization admits strictly semistable opposite-support pairs; do not assume a symmetric generic stable chamber exists. Interior collisions also cannot be resolved merely by toric subdivisions away from the dense torus. A stable-chain or other collision-direction refinement is a separate moduli choice. Defer hübschness/log smoothness of the realization space until that choice and the actual scheme-dependent maps are understood.

### 9.4. The geometric bridge is a relative weighted image, not an equality of character lattices

Distinguish the endpoints p₀,p∞ on the embedded curve from the two endpoints of the *torus-orbit parameter*. Each full orbit limit has both projective endpoints and hence both flags. The two limits themselves are tied together by one family.

R-0070 furnishes the bridge before any compactification of markings. For an arbitrary pure supported Z, close its transverse family in P¹_r×Spec R_m. Denote the resulting finite flat scheme by W_Z, its algebra by E_Z=π_*O_{W_Z}, and its classifying map by f_Z:P¹_r→Hilb^m(Spec R_m). The named coordinates and unit give E_Z a globally generated rank-m algebra; its degree h=deg det E_Z is the Plücker movement degree. This is not the log canonical determinant of §8, nor det N_{C/P³}. Its support cycle is constant while its multiplication can vary. The familiar smooth-surface Hilbert–Chow collision map is available upstairs; smoothability of a punctual algebra there does not guarantee the projective Hilbert polynomial downstairs or lifting by two homogeneous equations.

In the first actual endpoint chart the weighted subalgebra is A₀=k[[r]][r³u,r⁴v]⊂M₀, with M₀ the full free transverse algebra on that chart. The reversed chart similarly uses s, \bar u, \bar v. The nilpotent unit q in s=q/r means reversal on a moving nonconstant scheme is a change on the full upstairs chart, not simply a base reparametrization by r↦1/r that discards nilpotents. Let δ₀,δ∞ be the actual colengths of the two images, and B₀,B∞ the fibers of f_Z in the common transverse frame. If Z has the prescribed polynomial, the known budget is

```math
\delta_0+\delta_\infty=m(2a+2b-7)+h.
```

For the full flat limit L_i inducing B_i on the interior, let Y_i be its pure closure and T_i=ker(O_{L_i}→O_{Y_i}) the finite correction. With j the other endpoint, R-0070 gives

```math
\ell(T_{i,p_i})=D_i(B_i)-\delta_i,\qquad
\ell(T_{i,p_j})=D_j(B_i)-\delta_j+h .
```

Here limits are indexed by which fiber B_i is induced (the equation-pullback versus geometric-action convention interchanges the orbit parameter). In particular the total embedded length is D₀(B_i)+D∞(B_i)−m(2a+2b−7). These formulas also show why a boundary with excess pure flag cost need not have the wrong full polynomial. They are established, not an additional inequality obtained from the marked fan.

**Retain the map, not just the defect length.** Over a one-parameter orbit degeneration with parameter λ, form the relative image inclusion A⊂M from the weighted columns in the finite flat algebra on an endpoint chart. Write N=M/A. At the matched endpoint the original proof identifies actual embedded torsion by the exact specialization sequence

```math
0\longrightarrow N[\lambda]\longrightarrow A/\lambda A
 \longrightarrow M/\lambda M\longrightarrow N/\lambda N\longrightarrow0.
```

The map sends the class of b to λb modulo λA. Thus the special image alone is insufficient; the extra scheme is the failure of image formation to commute with base change. On a DVR the actual colength is the minimum of the weighted costs plus orders of the corresponding maximal minors, whereas the constant index uses the nonzero minors on the endpoint fiber ([proof and Fitting-ideal description](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus_hilbert_boundary.md#endpoint-fibers-in-the-two-intrinsic-limits)). This is precisely where valuations, relation spaces, and global flat closure meet. It also distinguishes the finite projective correction T from the vertex section/Rao defect of §8 and §5. Neither is determined by the tropical position of the marks.

Adjunction supplies a further established comparison before degeneration: for an actual CI the conductor of the finite modification satisfies π_*c ≅ E_Z^∨⊗O_{P¹}(14−4a−4b), by finite duality and ω_Z=O_Z(a+b−4) (see [actual endpoint lattices and the full conductor boundary](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/tropical_thickenings_and_endpoint_duality.md#actual-endpoint-lattices-and-the-full-conductor-boundary)). The finite conductor quotient carries a Frobenius pairing with the image subalgebra self-orthogonal. This is why one should compare the *multiplication and pairing* in the endpoint specialization, not extrapolate from the scalar length or presume that a conductor pairing on the moving CI automatically extends unchanged to the non-CI boundary. The conductor, finite correction and log cotangent determinant are separate objects.

At a full fixed limit L with pure hull Y let J_L=I_L/I_C^m (an ideal in the bounded ambient scheme, written as a sheaf), n_L=ker(O_L→O_C), n_Y=ker(O_Y→O_C). The exact sequence 0→T→n_L→n_Y→0 gives, by applying Hom(J_L,−),

```math
0\to\operatorname{Hom}(J_L,T)\to
 \operatorname{Hom}(J_L,n_L)\to
 \operatorname{Hom}(J_L,n_Y)\xrightarrow{\partial}
 \operatorname{Ext}^{1}(J_L,T).
```

The groups are taken over the bounded ambient ring/sheaf, or equivalently for Hom using the ideal module and target; take character pieces equivariantly. The middle term is the bounded incidence tangent. The boundary map tests lifting a proposed *full-source* map into Y to one into L. Notice J_L rather than J_Y: the pure formula §9.2 does not determine the image of this arrow. Invisible directions and lifting failures can both occur. This Ext connecting map is a first-order lifting test, not a guarantee of higher-order integrability; keep R-0116's finite contact map on the actual conormal algebra as a separate necessary condition.

**Connection to markings (proposed relative construction).** On the open framed configuration there are evaluation points r_j on the designated curves. For a finite flat algebra above a curve retain its marked evaluation pulled back at r_j in that common frame, not just the support position. Upon collision of components, retain the finite transverse Hilbert–Chow fiber and the relative positions of the evaluations; if the evaluation points collide, distinguish their residues or difference orders. The ambient transverse space for varying component positions should be Hilb^m(T), with Hilbert–Chow support and labels pulled back as needed; the single fixed truncated ring R_m is only the singleton chart, not a global model for distinct supports. On a stratum with a universal embedded transverse quotient, form the weighted evaluation and relation maps in each transported frame and retain their cokernels/derived specialization. These are natural candidates for a scheme-sensitive refinement of the collision-preserving marked space. Constructing a relative flat version across mergers, with the full correction modules and the degree budget, remains open. In particular the quotient by common D should act simultaneously on frames, supports and evaluation data; the H-equivariant weights of the scheme directions must be kept, even if one chooses an anchor to identify the open quotient torus. The kernel of a forgetful map of configuration tori, the residual H acting on a supported ideal, and the character on a deformation module are distinct. There is no asserted canonical map identifying their log cotangent determinants.

### 9.5. Discriminating controls and verified scope

**Pure sextic fixed points.** The supplied supported note proves a classification up to reversal at polynomial 36d−144 by pairing the two monomial staircase costs and then using their actual transport. The surviving algebras have relations u²=uv²=0, v⁷=A u+((41A−270)/8)uv in a length-nine basis. At A=0 the embedding dimension is two. Their flags have costs 94 and 59, highest jumps 24 and 12. In characteristic zero the verifier reproduces the arithmetic certificates and the entire bounded tangent-character computation: total dimensions 65 for A≠0 (symbolic Smith forms over Q[A] with only powers of A as nonunit factors), 83 at A=0, both with odd characters on both sides. But at twist 8 only i=21,22,23 can contribute, and the transported opposite constant fills the missing v⁶ coefficient (28,7,1). Consequently h¹(O_Y(8))=0 throughout this pure fixed family. By the classification in the note and semicontinuity, no hypothetical (6,6) singleton CI can have a pure full intrinsic limit in either direction. Both would have embedded corrections. This is a scoped consequence of the proof, with its arithmetic rechecked; it is not a classification of the embedded full limits, nor an arbitrary-degree exclusion.

**Actual motions without a CI.** The length-ten (5,8)-polynomial algebra U=1+t, V=1+t+t⁸ has both flags (0,3,4,6,7,9,12,15,18,21), total tangent dimension 96 and h¹(O_Y(9))=0. The source integrates motions V↦V+cr^ℓt⁹ for 1≤|ℓ|≤17 by constructing free chart bases (including the reversed one). These are actual one-sided supported orbit degenerations, not merely tangent vectors. Every displayed member lies on (zw−xy)², and the canonical-twist cohomology at the fixed point excludes a CI origin for the entire attracting family. This deliberately separates availability of weights, integrability, and realizability. A better arbitrary-degree discriminator already exists: R-0072 forces multiple positive splitting summands and a rank bound on the image of the generic differential from the actual equations; the one-moving-summand CI-polynomial controls in its linked argument violate that bound. In addition R-0070's moving length-three control explicitly gains endpoint torsion in one direction but not the other. It is valuable for testing specialization maps without a CI hypothesis. The actual non-eigen quartic–quintic repeated arrangement of §8 is a positive equation-realization control, not a singleton; the characteristic-two singleton is a separate characteristic control.

**Fan checks.** The marked-fan script verifies the signed ray sets, adjacent primitive determinants one, the 14 and 44 marked ray counts, their twelve projected directions, reversal symmetry at lattice level, index 72 of the crossing lattice, and the three-label slope obstruction. These exact integer calculations concern the declared two-stage models. The higher-arity cycle-wall analysis is argued in the source, not an exhaustive computation of higher marked Chow quotients.

**Verification and provenance (December 22, 2026).** Read the four supplied files STCI-supported-deformation-weights.md, verify_stci_supported_weights.py, STCI-marked-quotients-and-fans.md and verify_stci_marked_fans.py. Both scripts ran to exit code zero, including the optional --family symbolic Smith-form run. Their assertions check the arithmetic and stated computation; they do not certify arbitrary-degree classification, integrability of every direction, or a global family theorem. Relevant GitHub results and arguments cited here (including the strict-movement and finite-image proofs) were retrieved, and the literature checked under [Exploration Before Solving] in [Algebraic Geometry Research]. No source files were modified.

### 9.6. The most motivated next investigation — deform the weighted image inclusion

The gap is now more precise than “find a singleton obstruction.” Understand which relative endpoint image inclusions of one finite flat transverse algebra can occur as the full two-sided limits of an actual moving ideal. Work in the cycle-preserving Hilbert incidence first; impose two-equation realizability only as a comparison condition. In arbitrary degrees the strongest readily available equation-sensitive test is already R-0072: write E_Z=⊕O(β_i), β_i≥0, k₀=⌊b/a⌋, and L_j=⌈(4(a+b−ja)−7)/7⌉. For actual sole-supported CIs it gives

```math
\#\{i:\beta_i\ge j\}\ge L_j\quad(1\le j\le k_0),\qquad
h\ge\sum_{j=1}^{k_0}L_j,\qquad
\operatorname{rank} df_Z(v)\ge L_1
```

for a general nonzero base tangent (rank means dimension of the image in the finite quotient, not dimension of the image curve). It also bounds the common quotient at r and −r, and relates h to the common quotient of the two actual endpoint fibers and their matched torsion lengths (R-0072, equation (3)). This is a stronger known connection of symmetry, adjunction and movement than simply demanding an odd weight. It uses the actual homogeneous equations and conormal socle, not the marked quotient.

**Proposed investigation, with a concrete gap.** Construct the relative weighted evaluation inclusion over a curve of embedded transverse quotients with its two named-coordinate flags, initially over a DVR and then over rank-constant strata allowing collisions. Describe simultaneously:

1. the change of the weighted minors and the whole specialization sequence, including the multiplication and character grading on N[λ], rather than only its length;

2. the induced character-by-character map from full supported tangent directions to the variation of the transverse evaluation and its relations, including the connecting map ∂ and the finite endpoint contact map;

3. how the ranks and positive-degree splitting filtration of E_Z from R-0072 restrict those **same** directions along a single family, and which restrictions descend under the collision-preserving translation quotient and reversal.

There is an important caution: the rank of the first nonzero term at a fixed endpoint need not equal the generic differential rank. A rank drop at the endpoint can be repaired by higher-order coefficients. Study orders of the minors and their identically-zero loci along the arc; do not substitute the rank of the first coefficient for the generic bound. Nor does an arbitrary collection of first-order maps at the two ends give one f_Z. The same relation and multiplication data must glue, and the full polynomial must remain fixed. Once a geometrically meaningful family has been constructed, the proper degree-(a,b) pair in the saturated ideal is the exact realization gate (a proper pair contained in an ideal of the same CI polynomial defines that ideal). An improper limiting equation pair is not a CI certificate.

**How to learn from this without case enumeration.** Start with the length-three image-base-change control, where the discrepancy module and its nontrivial action can be written down explicitly. Compare with the actual one-moving-summand families and the actual supported motions above: which features of the full correction are forced by finite flatness, which by the Hilbert polynomial, and which genuinely require more positive summands or image rank? Then compare with the repeated (3,2) non-eigen homogeneous CI on distinct translated marks, using endpoint frames and coincident evaluations where defined. It is a test of the relative construction's ability to carry actual equation data; it is not asserted that these marks can be merged in a CI family. Preserve positive-characteristic controls because movement and parity bounds used here are genuinely characteristic zero. If the map from transverse movement to endpoint corrections turns out to be determined entirely by Fitting/base-change identities, record that as a negative result and focus on the simultaneous generator or contact map; if the adjacent rank/splitting restrictions give independent restrictions on the *same* correction modules, isolate the precise uniform compatibility before formulating any obstruction claim.

The immediate deliverable is a functorial description of the two endpoint specialization maps and their character/rank behavior on one family, with a minimal contrasting pair. A plausible eventual connection to the log cotangent determinant is through a scheme-sensitive determinant of these comparison maps on appropriate rank strata; equality with ψ or a positivity theorem on the full marked tower is conjectural and should not be imposed. First learn what this line or map remembers when all component labels coincide. This builds on the explanatory objective of §8.8: the chosen compactification should retain information useful for the geometry, not manufacture an obstruction by deleting the singleton.

## 10. December 28 synthesis — Recovering splitting degrees and the last homogeneous realization

**Outcome.** The information loss identified in §§8–9 is now quite precise. A Chow cycle, coefficient scheme, or even the entire numerical splitting of the separated orbit family is not enough to reconstruct the next embedded thickening. The full embedded moving inverse system *is* enough: its two lowering operators and their actual physical gluing recover the predecessor equation bundle, including its two minima. A simple minimum of the adjunction degree then specifies a unique candidate last layer, not a complete intersection. On the locus where the layer is generically Gorenstein and its normalized residue exists, homogeneous realizability is equivalent to the absence of an earlier surface. The remaining obstruction is to prove that an earlier surface is forced for a singleton on that locus. Neither a finite-degree search nor a classification of local transverse types is needed to formulate it.

Work over an algebraically closed field of characteristic zero. Use the quartic C = [s⁴:s³t:st³:t⁴] in coordinates [z:x:y:w]. For a candidate pair of degrees a ≤ b, write n = ab/4 and m = n−1 for the length of its once-linked predecessor Y. In statements about arbitrary Y, m simply denotes its generic length. Use a,b ≥ 4 for the last-step statements (not a degree cutoff on possible solutions); all admissible higher degrees and multiplicities are included. The external quintic-exclusion preprint discussed below would further narrow possible degrees if its reported proof is accepted.

### 10.1. Established mathematics and what is actually added

The classical foundations are substantial. [Vatne, Multiple Structures, Thm. 2.22](https://arxiv.org/abs/math/0210042) treats locally Cohen–Macaulay enlargements along smooth support by locally free quotients of the restricted ideal; [Kleiman–Kleppe, Macaulay duality and its geometry](https://arxiv.org/abs/2210.10934) develops relative inverse systems. Here the required local duality is the elementary duality of finite free modules over a DVR or polynomial parameter ring. The Koszul resolution of the two transverse parameters gives the restricted ideal module as Tor₁. For vector bundles on P¹, splitting and polynomial-lattice reduction recover successive minima ([Bauch, §1, Thm. 1.12 and Cor. 1.13](https://arxiv.org/pdf/1601.01361)); for a full-normal-row-rank polynomial matrix, Sylvester nullities recover its right minimal indices ([Van Dooren–Dopico, Thm. 3.3](https://perso.uclouvain.be/paul.vandooren/publications/VanDoorenD18.pdf), applied to the transpose when needed).

Linkage ([Franco–Kleiman–Lascu, Prop. 2.3](https://arxiv.org/pdf/math/0003075)) and binary Artin Gorenstein apolarity (two generator degrees summing to socle degree + 2; [Oneto, notes, §3](https://agates.mimuw.edu.pl/images/notes_and_reports/Oneto_Tensor_Decompositions_and_classical_algebraic_geometry.pdf#page=22)) already explain the last quotient and central rank criterion. In the repository, [R-0151 and its fixed-predecessor test](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/penultimate_coordinate_sections.md), the [adjugate sequence](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/normal-geometry/penultimate_equation_bundle.md), the [marked apolar realization](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/marked_apolar_realization.md), and [orbit positive-summand and tangent-attachment bounds](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/orbit_positive_summand_bound.md) are the existing owners. §8.4 above already proves the central rank/length implication; §10 of [Explorations in Intrinsic STCI Geometry] gives its mixed-box version. Recognition of a specified candidate is not the unresolved existence problem.

The new value relative to those results is the **compression and geometric identification of their input**, sharp information-loss examples, and the comparison between two different bundles and their global residue. These are not new versions of Macaulay duality, Grothendieck splitting, liaison, or binary apolarity. No bibliographic priority is asserted. The literature check also found Djaljapayan's [quartic exclusion](https://arxiv.org/abs/2612.26121) and [degree bound preprint, Thms. 1.1–1.2](https://hexagonmath.org/pdf/2612.05475v1#page=1), the latter reporting a computer-assisted exclusion through degree five (one equation of arbitrary degree). This is a reported scoped result, not an independent verification of that proof and not a resolution of the arbitrary-degree characteristic-zero problem.

### 10.2. Two different splitting measurements — do not identify them

The first bundle is the separated finite flat orbit algebra B on the longitudinal P¹ for a single marked transverse algebra of length N. It is globally generated as a quotient of a constant truncated algebra in u−1,v−1, and its degrees β₁ ≤ … ≤ β_N are nonnegative. The second is the *physical* equation bundle E_Y of a pure embedded predecessor Y, whose degrees a₁ ≤ … ≤ a_ρ may be negative:

```math
J=I_C,\quad I=I_Y,\quad
M_Y=I/JI,\qquad E_Y=(M_Y)_{\mathrm{tf}}=
\bigoplus_{i=1}^{\rho}\mathcal O_{\mathbf P^1}(a_i).
```

The Chow cycle determines the marked supports and generic multiplicities, not the infinitesimal algebra or its motion. The usual spectral moments of the Chow cycle, including the weighted first moment, are cycle invariants; they are not the embedded transverse moments. As already established in the actual quartic–quintic controls, the first Chow moment need not vanish for a homogeneous CI arrangement. It cannot by itself decide the singleton question.

**Proved first-order recovery for B.** At a mark of length N ≥ 2, let N_B = 𝔫B be the augmentation ideal and Q = (N_B/𝔫N_B)_tf. If Wη is the moving dual algebra over k(r), then Q∨ is the saturation of its subspace of first-order centered functionals (kill 1 and 𝔫²) in the constant transverse tangent plane. The unit gives the degree-zero summand β₁ = 0. The minimum degree of N_B equals the minimum of Q: a projection to its least line summand, precomposed with a maximal nonzero nilpotent monomial, kills 𝔫N_B. Q is a nonzero quotient of the constant cotangent plane, hence trivial of rank two or a line. Therefore

```math
\beta_1=0,\qquad \beta_2=\deg Q=-\deg Q^\vee=\delta .
```

For a moving tangent line [P:Q₀] the number δ is the degree of the primitive binary pair, or the incidence degree with a general fixed transverse linear form. For a constant direction or the whole plane it is zero. A multiplicity-one mark contributes only a zero; for several separated marks merge the lists, so there are already two zeros if there are two marks. This is first-order minimality, not a claim about the smallest arbitrary encoding of two numbers.

The coefficient ideal (all longitudinal coefficients of both stripped equations) determines the number of zero summands by its local colength, not the least positive degree. The *entire* interpolation pencil, with left relations (right relations of its transpose), determines all βᵢ: the degree-j relation nullity is Σᵢ max(0,j+1−βᵢ). Thus β₂ is the first j ≥ 0 with nullity > j+1. The first-order restriction works by taking the annihilators of 𝔫² on both relation modules, not by reducing them modulo 𝔫² (which instead dualizes to a socle calculation). This restricted pencil retains the transverse actions, unlike an unlabelled list of nullities.

**Counterexamples inside actual homogeneous CI arrangements.** The fixed-cycle shear of the quartic–quintic pair preserves its multiplied Chow cycle: at the positive mark (length 12) β₂ changes from 0 to 5, at the negative mark (length 8) it remains 10. The coefficient scheme changes in the first example. A stronger family in *STCI-first-moments-and-CI-lifts.md*, §4, has fixed type (12k,12), 12k marks each of multiplicity three, identical Chow cycle, coefficient ideals, separated endpoint fibers and interpolation dimensions, but splitting lists (0,k,36k−8−k) versus (0,3k,36k−8−3k). For k=1 these are (0,1,27) and (0,3,25). The two families agree on all relation nullities up to any preassigned cutoff by taking k large. They show that a fixed longitudinal degree cutoff cannot replace the moving pencil on arrangements. They are not counterexamples within a singleton CI fiber, nor do they contradict the known bounded tangent degree of an actual singleton.

### 10.3. Proved predecessor recovery — compatible pairs, not new moments

Pass from B to E_Y. A pure cycle m[C] satisfies J^m ⊂ I by generic nilpotence and purity; its generic embedded moment space W is the annihilator of I over k(r) in the dual of the transverse polynomials of orders through m−1. It is an m-dimensional space closed under both lowering shifts, not merely a list of moment values or an abstract quotient algebra. The embedding and physical chart are part of the input. In the finite chart z=1 use G=y−r³, F=w−r⁴: if the input is in orbit coordinates x₀=u−1,y₀=v−1, then the (i,j) moment is multiplied by r^(3i+4j) before saturation. Put

```math
D=k[r][G,F]/(G,F)^m,\quad L=W\cap D^\vee,\quad
X\lambda=\lambda(G\,\cdot),\quad Z\lambda=\lambda(F\,\cdot).
```

Here L is the dual of the finite free chart algebra of Y. The intersection saturates at *every* finite point, including where a rational frame has a pole; no padding with fictitious higher moments is needed. Form the Koszul cohomology module

```math
P_0=\frac{\{(\alpha,\beta)\in L^2: Z\alpha=X\beta\}}
{\{(X\eta,Z\eta):\eta\in L\}}
\ \simeq\ \Gamma(\mathbf A^1,E_Y^\vee).
```

A pair acts on H=GA+FB in I by α(A)+β(B). Compatibility removes the choice of decomposition and the old-moment boundaries act trivially on I. Conversely any functional on I/JI extends across J/JI because J/I is free on this chart (augmentation splits the finite free algebra); the ambiguity is exactly an old moment. This is also the one-shift enlargement {λ : Gλ,Fλ ∈ L}/L taken in the truncation through order m before quotienting. The compatible-pair construction works entirely inside the old moment space, even when a generator of I has order m. It captures the torsion-free *dual*, not point torsion of M_Y; the latter requires retaining the underlying restricted ideal presentation or its Fitting ideals.

**The extra geometric information is the relative physical gluing of these classes.** At the opposite endpoint the physical longitudinal parameter is t=u/(vr), not simply 1/r. The transverse coordinates are U=t³(v²/u³−1), V=t⁴(v³/u⁴−1). The nilpotent correction is essential on representatives even though t=1/r on C. Transport the full Laurent module by the transpose of this substitution for the constant-coefficient pairing, then saturate. For an unweighted Laurent functional γ=Σ r^k γ_k the transported (i,j) moment is

```math
(T\gamma)(U^iV^j)=
\sum_k t^{3i+4j-k}\gamma_k\left((u/v)^k(v^2/u^3-1)^i(v^3/u^4-1)^j\right).
```

The opposite pair is obtained by expressing U,V as combinations of G,F before applying this transport. Transverse shifts preserve the transported span; boundaries go to boundaries. On the quotient the nilpotent ideal acts by zero, so the gluing is linear over the reduced parameter field. This is the distinction between a relative position of two physical lattices and an arbitrary pair of endpoint flags. An abstract pair of matrices, numerical splitting, or isolated endpoint fibers has forgotten that relative position.

Let P∞ be the saturated opposite module over k[[t]], identified in the same generic frame. For integer d let V_d consist of ξ in P₀ for which t^d times its transported class belongs to P∞. These spaces are H⁰(E_Y∨(d)). The rank of their evaluation at a fixed finite point (equivalently, their generic span) counts independent summands, not polynomial multiples of one class:

```math
h(d)=\dim_k V_d=\sum_i(d-a_i+1)_+,\qquad
a_j=\min\{d:h(d)-h(d-1)\ge j\},\quad j=1,2.
```

Equivalently retain only the first two jumps of the evaluation rank capped at two. If Λ is the opposite lattice in a polynomial basis for P₀ and t^c k[[t]]^ρ ⊂ Λ ⊂ t^(−b') k[[t]]^ρ, its position modulo t^(b'+c) after scaling by t^b' suffices. This is an adapted finite precision for the **relative lattice**, not a uniform jet cutoff on the original moment plane. Reduced-basis cancellation computes all degrees without scanning integers. This uses full rational moment data plus the known coordinate change, not additional measurements of transverse orders beyond m−1. For line enlargements the possible quotient degrees are {a₁} ∪ {d ≥ a₂}, counting repeated minima; the quotient itself must be retained for the next scheme. This holds for arbitrary rank and length, without a local Hilbert-function case split.

**Proved insufficiency statements.** The following comparisons isolate precisely what goes wrong with weaker invariants:

- In the length-m moving algebra x₀=z₀, y₀=A(r)z₀^(m−1), z₀^m=0 (m ≥ 3), the moments through m−2, whether taken by intersection or projection, are independent of nonzero A. Choosing A=r^N/(r−1)^(2N) makes both endpoint jets agree to arbitrary fixed precision while a finite-point relation loses at least 2N degrees at r=1; the least aᵢ becomes arbitrarily negative. Thus the final old transverse order can matter globally.

- In the balanced physical conormal frame O(−7)², take the length-four predecessor obtained from the quotient of Sym²N_C* = O(−14)³ with row [s^D,s^(D−d)t^d,t^D], 0<d<D/2. Its two quadratic kernel syzygies give (a₁,a₂)=(−14−D+d,−14−d). For D=10 and d=3,4 the pairs are (−21,−17), (−20,−18), despite equal total degree and Hilbert polynomial within the pair. Choosing D=2N+10 with d=N+2,N+3 makes the physical moment planes agree through any prescribed N jets at both ends. This is a genuine counterexample to a uniform endpoint-jet substitute, already at length four.

- The length-four pencil in the earlier moving-moments note has constant orbit splitting (0,1,3,4), hence all orbit-pencil numerical relation counts equal, yet E_Y has (−13,−13) at parameter 0 and (−14,−12) at 1/10. Thus even the *whole* numerical orbit splitting plus first tangent direction cannot determine the physical minima. These are pure predecessors; no CI lift is assumed.

**Exact computational evidence.** The supplied stci_moment_pairs.py uses rational arithmetic, polynomial Smith decompositions to saturate L and form the compatible classes, actual substitution on Laurent modes, and leading-vector lattice reduction. Run in SymPy 1.14.0, all assertions passed (exit 0): I_C powers h=1,2,3 give respectively (−7,−7), (−14,−14,−14), (−21,−21,−21,−21); moving length four/rank three gives (−16,−16,−15); a rational input-basis change with finite poles preserves (−10,−9); both pencil and quadratic comparisons give the pairs above. The formula for powers is independently immediate from SymʰN_C*. These are exact checks of examples/implementation, not a proof of an arbitrary-family base-change theorem or evidence for universal nonexistence. The general compatible-pair argument above is separate.

### 10.4. What the two measurements jointly constrain on actual CIs

For an actual singleton CI X of type (a,b) and length n, the predecessor Y=X:C has adjunction quotient T=ω_C(4−a−b), of degree −L_* with L_*=4(a+b)−14. The existing adjugate presentation identifies

```math
E_Y\simeq T\oplus(\operatorname{coker}\operatorname{adj}\phi)_{\mathrm{tf}},
\quad \phi:\mathcal O(-4a)\oplus\mathcal O(-4b)\to\mathcal O(-7)^2.
```

Thus a₁=−L_* is simple; rank is at most three. If both generic first symbols vanish the whole list is (−L_*,−4b,−4a), with no torsion. This is known linkage, not a new moment obstruction.

In the rank-one first-symbol situation (automatic for an actual rank-two E_Y), the generic transverse tangent is a line, unchanged by removing the socle for n≥3. Normalize the orbit direction to [P:Q₀]. Define ε₀=1 if P(0)=0 and ε∞=1 if 2Q₀(∞)−3P(∞)=0 (zero otherwise); c=6+ε₀+ε∞−β₂ is the loss giving the first physical quotient line O(−c). Let t_B be the length of torsion of M_Y. The first-moments note proves the following sharper rank-one comparison, using the common-zero divisor of the actual symbol map and multiplication on saturated normal powers (not a list of special-fiber types):

```math
a_2=c-14-t_B,\qquad
t_B\le (n-1)c-L_*\le\left\lfloor\frac{n-1}{2}\right\rfloor t_B .
```

The equality is the Smith-form image degree; the bounds compare the local first conormal torsion with the determinant length of successive multiplication by a generator of the first saturated line into the socle. They refine the already-known singleton bound β₂≤⌊8−L_* /(n−1)⌋≤7 in the moving-line case. Thus relation degrees 0 through 7 suffice for β₂ of an actual singleton, not for the arbitrary physical predecessor minima. These are conditional constraints; the result does not assume that all generic normal algebras are curvilinear. For non-line generic tangent use the rank-three adjugate outcome instead, not the rank-one formula.

There is also a genuinely sharper *relative-to-the-old-tests* two-mark separator bound: if both opposite marks have positive second degrees δ_i,δ_j and multiplicities n_i,n_j, use first tangent doubles rather than just reduced contact. For an actual CI with only these two marks, the note derives

```math
(n_i-1)\delta_i+2\left\lfloor n_j/2\right\rfloor(5-\delta_j)_+
\le 8(n_i+n_j-1)-L_* ,
```

and the swapped inequality. Its more general form uses intersections with the actual pure doubles for any number of marks; replacing a double by the square of a reduced ideal only weakens the bound. Example: proposed (6,6), multiplicities (5,4), δ=(4,1) gives 32>30, despite passing the separate reduced-contact bounds. The actual quartic–quintic control (3,2), δ=(5,10) gives equality both ways. This is a new exclusion of a proposed numerical stratum relative to those separate contact tests, not an unrestricted singleton theorem or a claim of priority. The rank-one comparison likewise refines a numerical stratum; it must not be applied to arbitrary pure predecessors as if they already had homogeneous sources.

### 10.5. The exact last-step gate — one embedded minimum pair

Fix arbitrary a,b and pure length-m predecessor Y with a₁=deg T<a₂, where T=ω_C(4−a−b). This condition is tested by the two evaluation ranks R₂(deg T−1)=0, R₂(deg T)=1. The simple minimum gives a unique quotient q:I→T up to scalar. Its kernel I_X gives a pure length-n enlargement and no new transverse moment values are required. However a local or numerical minimum alone is not a realization criterion.

**Generic cyclicity test.** Given a genuine embedded representative (α,β) of q over k(r), close the two functionals under both lowering shifts. Its span W′ is contained in the predecessor W. The last transverse algebra is Gorenstein exactly when dim W′=m: extend the pair to a functional on X nonzero on the added socle line; it is cyclic precisely when that line is the whole socle. Then W′=W, so the one pair together with shifts, embedding and known length reconstructs the old generic moment space. Smaller dimension excludes CI. This does not work for two abstract moment vectors stripped of their actions, or determine global generation from cyclicity alone.

**Direct homogeneous test (proved, a compact form of R-0151).** Let S=k[z,x,y,w] and B₀=k[x,y]. Evaluate degree-b forms on W by substituting [1:r:r³+G:r⁴+F] and pairing with the moments; take the kernel H_b over k, not over k(r). Purity gives H_b=H⁰(I_Y(b)). Since T(j) has degree 14−4(a+b)+4j<0 for j≤b, these sections also vanish on X. Let U_b be the binary restriction of H_b to the disjoint projection line z=w=0. Then the exact test is

```math
H_b\cap z^{b-a}S_a\ne0,\qquad
(B_0)_{a-1} U_b=(B_0)_{a+b-1}.
```

The first supplies a degree-a form (z is regular on Y); the second means no common zero on the projection line, hence no surface fixed in degree b. Over an infinite field a coprime mate exists. The CI contains X and has exactly its degree, so purity gives equality. Necessity follows from the binary Koszul resolution of the restrictions of a realizing pair. This is the simplest exact recognition implementation when the embedded W is available.

**Residue test (proved, equivalent).** Put d=a+b−4, e=d+2. For h∈(B₀)_e solve the two-chart coboundary problem on Y,

```math
D_h=h/(zw)-A_z+A_w\in I_Y(d).
```

Apply q(d) to this discrepancy and take the residue in H¹(ω_C). The resulting relation Γ_q ⊂ (B₀)_e⊕k must be a graph: every h must have a solution and the zero-input residue must vanish. Indeed let τ be the image of 1∈H¹(ω_C) in H¹(O_X(d)) and c_h=[h/(zw)]; the relation consists of (h,σ) with c_h=στ. Thus graphhood means τ≠0 and every c_h is in kτ. The zero-input condition is exactly vanishing of the connecting map H⁰(O_Y(d))→H¹(ω_C), equivalently H¹(q(d)):H¹(I_Y(d))→H¹(ω_C) is zero. Without the graph condition the proposed functional might be ambiguous or undefined. When the graph exists, the induced L_q has just a+b−1 binary values:

```math
\operatorname{rank}
\big(L_q(x^{e-i-j}y^{i+j})\big)_{0\le i<a,\ 0\le j<b}=a
\quad\Longleftrightarrow\quad X\text{ is a CI of type }(a,b).
```

For sufficiency use the central Gram determinant proof of §8.4: full rank forces central apolar length ≥ab, bounded by the generic projection rank ab; equality of paired degrees makes the lifted Gram determinant a unit, making the homogeneous quotient free over k[z,w]. Binary generators lift by graded Nakayama. No ACM hypothesis on X is assumed. More generally if τ≠0 one may extend τ↦1 to any θ on H¹(O_X(d)); full rank of its pairing already forces CI and hence graphhood. This distinguishes the normalization condition from solvability for all h.

**Counterexample to sufficiency of local and canonical data.** On the smooth cubic S₀: z²y−x³+y³−xw²=0, C²=2. Take Y=53C and X=54C as Cartier divisors on the cubic, candidate type (12,18). The equation bundle splits (−106,−12); the required simple quotient has degree −106 and gives X. X is lci, has CI Hilbert polynomial 216d'−2808 and is subcanonical ω_X≅O_X(26) (2C−H has an effective representative disjoint from C). Its graph condition passes. But all degree-12 and -18 forms through Y contain the cubic by Bézout on S₀; the apolar rank is at most three, not twelve. This is an embedded global counterexample to sufficiency of simple minimum, cyclicity, adjunction and Hilbert polynomial together. It does not exclude type (12,18) for other predecessors.

### 10.6. Recovering the geometry of the residue rank — a stronger reduction

The subsequent discussion (*STCI-residue-rank-and-least-surface.md*) identifies the rank geometrically, not as an arbitrary numerical statistic. Work on the locus of the prescribed simple minimum, generic cyclicity and τ≠0. A normalized θ is generically generating in ω_X(−d). By [Hartshorne's reflexive Serre correspondence](https://faculty.tcu.edu/snollet/research/NRV00.pdf), for a locally CM generically lci curve with a generically generating canonical section, it determines a rank-two reflexive sheaf:

```math
0\to\mathcal O_{\mathbf P^3}\to\mathcal E
 \to I_X(a+b)\to0,\qquad c_1=a+b,\quad c_2=ab .
```

On any disjoint projection line ℓ, let its splitting be (r_ℓ,a+b−r_ℓ), ordered increasingly. The binary pairing is the connecting map of the restricted sequence twisted by −b−1, by the Koszul boundary h/(zw). Its rank is min(a,r_ℓ). If the general-line rank h is below a, the two splitting summands differ by at least two. The characteristic-zero [Grauert–Mülich theorem](https://ncatlab.org/nlab/files/HuybrechtsLehn.pdf), §3.1, then makes the larger summand descend to the destabilizing line O(a+b−h) in the reflexive sheaf. Twisting the extension gives all degree-j forms through X for j<a+b−h as multiples of a single least equation F_h. In particular there is a unique least surface of degree h and all degree-b equations share it. If rank is full, the apolar criterion gives a CI and least degree a. Because the low-degree source spaces of X and Y coincide, on this locus:

```math
\boxed{\quad
\operatorname{rank}H_{\theta,\mathrm{general\ line}}=\alpha(Y)\le a,\qquad
X\text{ is a CI of type }(a,b)\iff H^0(I_Y(a-1))=0 .
\quad}
```

Here α(Y) is the least homogeneous equation degree of the embedded scheme Y. Full rank on *any* disjoint line is equivalent to full rank on all; smaller ranks can drop further on special lines. In the deficient case the section of the reflexive sheaf associated with F_h has residual zero scheme D of degree (a−h)(b−h); for a disjoint line not contained in D the rank is h−length(D∩ℓ). The cubic pencil extending the example above has unchanged predecessor minima (−106,−12), general rank 3 and fixed-center ranks 0 and 3 at parameters 0 and 1 respectively. This is a further analytic counterexample to determining residue rank from the two splitting numbers. With the CI Hilbert polynomial the equal-degree case cannot have deficient rank a−1 (the residual regular zero curve would be a degree-one line with the wrong dualizing sheaf); that rank gap is a scoped consequence, not a singleton exclusion.

This is a useful genuine refinement of the recognition theorem relative to prior notes: the general-line determinantal strata on the normalized locus are the earlier-equation strata, and rank at a special center has a concrete residual intersection interpretation. The ingredients are classical, and their combination has not been established as novel in the literature. The new result does not *force* any earlier equation.

### 10.7. One endpoint, the four-jet, and the current exact gap

The latest discussion turns the earlier-equation condition into a multiplication problem. Let H=(z=0), w=1; the fixed C∩H has ideal J_H=(x−y³,y⁴)=(x−y³,xy,x²). Set A=O(Y∩H), of length ab−4, with the actual embedded x,y actions. Write 𝔪=(x,y), K_H=𝔪^(b−2)+(y^(b−4)) and V_j=k[x,y]_{≤j}. On the preceding normalized/cyclic locus the [Davis–Geramita–Orecchia residual formula, Gold–Little–Schenck Thm. 1.2](https://arxiv.org/pdf/math/0311129) for mutually residual finite schemes in a plane CI gives the exact equivalence (see *STCI-singleton-endpoint-relation.md*):

```math
H^0(I_Y(a-1))\ne0\quad\Longleftrightarrow\quad
\ker\big[V_{a-1}\to\operatorname{End}_k(K_HA),\ f\mapsto M_f\big]\ne0 .
```

For necessity of injectivity on an actual CI, the predecessor plane section is residual to the four-jet, and degree b−2 interpolates on k[x,y]/K_HJ_H. Conversely a global earlier equation restricts nontrivially to H after removing any H-factor, since z is regular; the normalized rank dichotomy handles the other implication. The quotient A/Ann_A(K_HA) is the relevant numerical/embedded measurement, not length(A) alone. Its dimension below binom(a+1,2) suffices for an earlier relation; equality or larger still needs the actual operator independence. Reflection gives the other endpoint. The ordinary-power cutoff b−4 is valid; the next power b−3 may lose one relation when the tangent-line intersection has length b. This endpoint criterion is conditional on the global dichotomy for candidates, not an assertion that arbitrary pure singleton plane data satisfy it.

**Decisive new counterexamples to using only the minimum.** The latest note *STCI-minimum-quotient-and-endpoint-multiplication.md* constructs pure global predecessors with exactly E_Y=T⊕L^m where L=det N_C*⊗T⁻¹=O(4(a+b)−28) and the correct simple minimum. Using successive primitive line retractions ([Bănică–Forster, Prop. 3.7](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf)) and H¹-vanishing, the length-four jets of the retractions at both ends can be prescribed independently. The plane algebras are k[y]/(y^(4m)) with x=g(y)≡y³ mod y⁴ arbitrary at either end. Choosing g=y³ gives a relation in V_{a−1}; g=y³+y^a makes its multiplication on K_HA injective, even when a=b (the leading exponent cancellation is checked in the note). Both minima, length and even primitive transverse shape stay fixed. One Y can have opposite outcomes at the two ends. The minimum adds a first-symbol layer, however, so the candidate X generically has two socle directions and H¹(O_X(d))=0. These examples fail both cyclicity and normalized residue. They genuinely refute a minimum-splitting-only implication, not the surviving conjecture.

**Proved extra restriction from the global residue.** Let B_H=k[y]/(y⁴). Restrict q to the plane to obtain q_H:I_A→B_H with 0→B_H→O(X∩H)→A→0. If τ≠0 the normalized functional λ on the extended plane algebra kills all polynomials of degree ≤a+b−3 and evaluates an element P of I_A by the y³ coefficient of q_H(P). Orthogonality in the fixed four-jet gives the flag

```math
\begin{aligned}
q_H(I_A\cap V_{a+b-5})&=0,\\
q_H(I_A\cap V_{a+b-4})&\subseteq k y,\\
q_H(I_A\cap V_{a+b-3})&\subseteq\langle1,y,y^2\rangle .
\end{aligned}
```

On every actual CI, V_d surjects onto A and the middle image equals k y; this follows by residual duality and the plane CI Hilbert function. Failure excludes a candidate on the surviving locus. Under these necessary conditions λ is unique locally. For g binary of degree b−1 subtract its y^(b−1) coefficient times xy^(b−4) (a lower-degree term invisible to pairing with f of degree a−1). The resulting g^flat lies in K_HJ_H, so write it as Σ j_i k_i. Choosing a linear lift s:A→V_d gives well-defined probes on K_HA:

```math
\eta_j(u)=[y^3]\,q_H(j\widetilde u-s(ju)),\qquad
H_{\theta,H}(f,g)=\sum_i\eta_{j_i}(M_f(\bar k_i)).
```

The embedding, polynomial reductions and q_H supply the probes; only the multiplication on K_HA enters through f. This is a conceptual bridge from the global residue to the actual endpoint algebra, not just another count of independent coefficients.

**Counterexample to a purely local rank-drop argument.** In the plane algebra R=k[x,y]/(x^a,y^b), the element u₀=x^(a−2)y^(b−1)+x^(a−1)y^(b−4) generates Ann_R(J_H), with x u₀=y³u₀ and y⁴u₀=0. Put A=R/(u₀) and identify the added four-jet via u₀↦1. The top coefficient functional satisfies the flag and surjectivity/equality above; the binary matrix is full row rank a. This is valid plane CI data, not an asserted projective singleton extension. The fixed-minimum global examples and the full-rank local example isolate complementary missing hypotheses: local multiplication and the numerical minimum are individually insufficient.

### 10.8. The most promising next theoretical step — global regularity of the same last quotient

The bottleneck is no longer extracting more moments, finding an equation-degree rank test, or enumerating multiplicities. It is to understand the image of the **same globally regular compatible-pair class** under the two endpoint restrictions and the global connecting functional. On any rank/base-change stratum of the embedded predecessor Hilbert incidence, retain the finite free transverse algebra, both lowering actions and the physical transition in §10.3. Retain the one-dimensional minimum quotient on the locus a₁=−L_*<a₂. The zero-input residue condition is vanishing of H¹(q(d)); it couples the two charts and is linear in q for fixed Y. Use this vanishing *together* with generic cyclicity, not just the two splitting degrees or isolated flags. On this locus examine how the endpoint restrictions of q, the multiplication operators on K_HA, and their probes in §10.7 vary under a family of embedded ideals. The concrete question is whether global regularity and the connecting functional force a nontrivial relation among the degree-≤a−1 operators, or equivalently force a deficient binary matrix. One could seek a canonical factorization through a smaller quotient of the embedded endpoint module, but neither its existence nor a dimension bound is established.

This is now an all-degree test with a precise falsification criterion. A single globally normalized, generically cyclic candidate with injective multiplication would produce an actual STCI; a uniform proof of dependence would exclude every characteristic-zero singleton CI. The full-rank plane control shows that deriving the same flag again locally cannot establish it. The global fixed-minimum controls show that deriving more inequalities solely on a₁,a₂ cannot establish it either. The correct next theoretical work is to identify which global restrictions on the pair-to-endpoint map are *not automatic* for these controls, and explain how they constrain multiplication. This continues §9's two-endpoint specialization program using explicit scheme-sensitive observables, rather than imposing a conjectural log-cotangent determinant identity. It allows arbitrary ranks, transverse Hilbert functions, jumps and multiplicities. A curvilinear example is useful as a discriminator, not a restriction of the target theorem.

**Provenance and status (December 28, 2026).** Sources: *STCI-first-moments-and-CI-lifts.md*, *STCI-predecessor-moment-pairs.md*, *STCI-homogeneous-realization-from-one-pair.md*, *stci_moment_pairs.py*; continuation *STCI-moment-splitting-minima.md*, *STCI-residue-rank-and-least-surface.md*, *STCI-singleton-endpoint-relation.md*, and *STCI-minimum-quotient-and-endpoint-multiplication.md* from the recovering-splitting-degrees discussion. See [Explorations in Intrinsic STCI Geometry] for the mixed-box and endpoint comparisons and [Exploration Before Solving] in [Algebraic Geometry Research] for the distinction between recognition and explanation. The statements above labeled proved have mathematical arguments in the notes; the supplied exact-rational script was replayed successfully. The current repository explicitly marks the recent minima claims as awaiting independent verification; this synthesis checks the mechanism and examples but is not a formal proof audit of all the new bounds or family constructions. No source files or earlier substantive Page sections were altered. The arbitrary-degree singleton exclusion remains open.

## 11. December 30 synthesis — Framed pencils, the joining-line model and homogeneous descent

**Outcome: one common geometric mechanism, with a precise new comparison of normal jets.** Both approaches retain a linear system together with its boundary framing, resolve the loci where the framing is lost, and ask whether the resulting sections descend to one original polarized scheme. They are not the same pencil: the endpoint plane parameters run along C, while the ruled surface in the order-lowering construction runs over the transverse directions at the generic point of C. The relationship is useful because the simultaneous endpoint blowup provides a common ambient model for the two normal frames. Its contraction makes explicit what a generic punctual construction must recover before it can be represented by homogeneous equations.

### 11.1. Existing mathematics and the boundary of the problem

Work over an algebraically closed field k of characteristic zero; write K=k(C), C=[s⁴:s³t:st³:t⁴], and let a,b be arbitrary positive ambient degrees. A proper sole-support CI has generic transverse colength m=ab/4. In an intermediate proper intersection of generic length r the residual degree is ab−4r; a construction preserving r need not absorb any of it. Keep actual ideals, rather than just their cycles.

The literature and repository already give the following distinctions.

- [Laface–Ugaglia, *Cox ring of the generic fiber*, Proposition 2.1(iii–iv)](https://iris.unipa.it/retrieve/2f62da9e-79b3-4556-919f-fa1ef64fa25a/1708.02797.pdf), for their proper dominant morphism of normal varieties with irreducible very general fiber, identify the kernel in the class group with the image of the vertical divisors. The elementary divisor-closure proof applies on a smooth resolved surface fibred over a curve. It does not identify the intersection of two such *class* kernels with the group generated by common vertical primes.

- [Granger, *Géométrie des schémas de Hilbert ponctuels*, Theorem II.1 and Proposition II.6, pp. 33–38](https://www.numdam.org/item/10.24033/msmf.293.pdf) supplies the geometric density of lower-order strata for punctual ideals in two variables and local dimension N−d on the complete-intersection locus of the length-N order-at-least-d stratum. It does not fix a prescribed leading pair, produce a K-point or impose homogeneous coefficient spaces. [R-0226](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/rescaling_and_descent_of_normal_forms.md) supplies the first rescaling for coprime leading symbols of possibly unequal orders, and the exclusion of a single lower degree for general equal-order polynomial pencils over K with the specified positive degree bounds.

- [R-0003](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/fixed_carrier_conductor_criterion.md) already gives an exact fixed-carrier criterion for integral Cohen–Macaulay surfaces: all inverse branches must have positive orders and the off-target full-conductor unit classes must be torsion for a power to descend. The hypothesis excluding isolated inverse-support points matters. Ordinary divisor classes or reduced branch comparisons do not suffice.

- The existing [plane equation bundles](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/plane_pencil_equation_bundles.md) criterion requires the entire finite-flat plane CI family of fixed type (a,b), including its endpoint parts, and trivial minimal generator bundles; it explains how degree-labeled generators, not just the equation ideal on the moving point, descend. The earlier [joining-line/Sylvester module and endpoint cores](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/chow_endpoint_spectral_module_and_cores.md) already use the simultaneous joining-line bundle and its finite modifications on actual CIs. The model is not new. Its use below is to compare arbitrary ambient normal jets *before* taking a particular CI quotient.

- [Djaljapayan, *A degree bound for set-theoretic complete intersections of smooth rational quartics*, Theorem 1.1](https://hexagonmath.org/pdf/2612.05475v1) gives a computer-assisted bound a,b≥6 in characteristic zero. None of the arguments here improves that bound. The [December 28 unrestricted roadmap](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/proof-audit/unrestricted-roadmap.md) rightly prioritizes actual strictness in R-0209 and the embedded attachment over more recognition criteria.

### 11.2. What the two notes establish, and what they do not

**Endpoint pencil (fixed integral carrier X=V(Fₐ)).** Put A=V(y,w), B=V(z,x), u=x/z and v=w/y. Both restrict to t/s on C, but in k(X) they generally determine different subfields. A full generic plane cut of a putative intersection contains the moving length-m scheme together with length 3m at the opposite fixed endpoint. One must not replace the full cut by the moving point or by its reduced support.

On a normal carrier with no fixed axis for the pencil, a rational section principal on the relevant generic fiber has possible vertical corrections. If all plane members have irreducible support, the corrections can be removed by powers and ratios of plane equations (in the original degree when the members are integral). A general integral member alone is not enough. Two such principal restrictions, even with no common vertical line, do not by themselves yield a common rational section: the note constructs nontorsion common classes represented by different sets of vertical primes. That construction concerns classes in general, not necessarily the specific class bH−mC.

For actual off-axis sections gᵤ,gᵥ on the two generic cuts, compare gᵤ/gᵥ on the generic joining-line section. For X≠Q this lives in the finite extension k(X)/k(u,v); a necessary agreement condition is that it lie in k(u,v)*. If neither axis is contained and the sections have the prescribed divisors off the axes, every mixed base curve has a horizontal lift, and equality of the colength at C together with the absence of other horizontal zeroes/poles forces a base scalar to factor as α(u)/β(v). This yields a single rational section g after rescaling. With contained axes the factorization must be checked separately. On Q the two parameters coincide. The scalar-agreement step is unresolved in general for independently constructed sections.

Once matched, clear denominators in their actual affine cut rings. Use S₀=k[z,x,y,w], D∈k[z,x], E∈k[y,w], and homogeneous numerators M,N of degrees b+deg D,b+deg E. The note's constructive lifting criterion is the two-element Koszul calculation:

```math
g=M/D=N/E\pmod F,\qquad R=(EM-DN)/F,\qquad \overline R=0\text{ in }S_0/(D,E).
```

If R=EU−DV, then G=(M−FU)/D=(N−FV)/E is homogeneous of degree b. A lift gives the same decomposition. As D,E are coprime in the polynomial ring, their complete intersection is unmixed; F annihilates the remainder class. Therefore the defect is zero automatically when no joining line of the denominator roots lies in X. Otherwise it is a class on the *thick* common lines (locally modulo the corresponding powers of the two plane equations), not just on their reductions. This is a direct application of [Koszul regularity](https://stacks.math.columbia.edu/tag/062D). Equivalently it is the obstruction to extending the same section across the common missing locus of the two opens; the Čech representative R/(DE) in the ambient two-localization complex is annihilated by F. This explains why two rational presentations are stronger than two principal divisor classes.

If the two *full* plane prescriptions hold and neither axis is contained, the signed extra divisor downstairs is supported on joining lines between A∩X and B∩X. Cutting by the two pencils gives zero sums at every vertex of the bipartite incidence graph. On a normal carrier a forest has no such nonzero balanced assignment; hence the matched section is regular. A line on X disjoint from C precludes a mate immediately. In its absence the allowed joining edges away from the two endpoint vertices form a matching, and a smooth endpoint has valency at most one by the skewness of the two axes and tangency to C. Thus the forest argument applies in the scoped situation of at least one smooth endpoint. It uses no assumption of irreducible special planes. For nonnormal X, pushforward can hide opposite orders on branches and cannot test conductor membership; use actual rings in the Koszul remainder or the full R-0003 descent, not balanced cycles alone. The cubic with fixed axes in the attached endpoint note admits both full generic prescriptions yet contains a disjoint line, so no mate exists even after powering. These two controls separate matching from lifting. If G lifts in degree b with generic colength m=ab/4, Bézout and purity finish the support assertion. This is an all-degree conditional construction, not a proof of matching or of STCI existence.

**Ruled-surface pencil (order-lowering at η_C).** For a coprime top pair W=(U,V) of equal normal order e, divide by the e-th power of the radius and put the inverse q-th radial power on the ruled surface F_q over the line of directions. The zero section T carries the original framed top pair; infinity S represents the origin. A lower-term completion through index n is a pair of sections of D_n=nS+ef, with f a ruling, S²=−q and T=S+qf. It is punctual exactly when all its base points lie over S, with no fixed common component. The degree of the resultant alone is not the condition.

```math
D_n^2=n(2e-nq),\qquad
L=\pi^*D_n-\sum_i m_i E_i^*,\qquad
L^2=0,\qquad L\cdot\widetilde T=e.
```

Here the E_i* are total exceptional transforms of the base-point blowups, and L is the free pencil class, hence nef. The sum of squares of the base multiplicities equals D_n²; only centers on the current strict transform of S consume D_n·S. A fixed cluster is much stronger than a resultant or a list of orders: if it admits two lifts of U,V with no common component, their mutual intersection is zero upstairs, and the lift is unique because an additional section vanishing on T would give an effective L−T with negative L-intersection. Thus a Galois-stable weighted cluster with successful geometric lifts descends to K, without requiring every infinitely near point to be rational. This is the analogous boundary-framing mechanism, proved by the usual intersection and nefness arguments.

The attached ruled-surface note uses Granger plus a substitution/dimension argument and a joint-incidence residue pairing to obtain, on a nonempty good open for each e, pure dimension n for the reduced lower-term locus X_{e−n}(W), geometric reachability of its previous stage, and finite geometrically injective projection to its first term B₁. Its first nonzero degree is e−1 (q=1 on that open). The argument compares completions while the top pair varies freely; differentiating only along C cannot replace those independent top variations. A rational first direction in the projective image difference P Y_n(W) ∖ P Y_{n−1}(W) determines a rational completion. R-0226's one-stage exclusion applies under its general moving-coefficient hypotheses; a positive-dimensional geometric stage and specialization from conjugate first-stage points say nothing by themselves about its K-points. For a rational completion in the good open the note constructs formal deformations retaining arbitrary higher normal terms, flat of rank e² over K[[τ]]. These claims have the arguments in §§2–5 of that note; the present synthesis checks their scope rather than independently auditing every smooth-stratum and symplectic step. They do not establish existence of a rational first direction for n≥2, or an ambient lift.

There is no reason to restrict the underlying geometry to equal ambient degrees or to equal normal orders. In R-0226's coprime unequal-order situation e_F,e_G, the same inverse-radius construction uses divisors n_F S+e_F f and n_G S+e_G f, with intersection n_F e_G+n_G e_F−q n_F n_G. This follows immediately from the ruled-surface intersection form and includes a zero index. There is no free *common pencil* unless the classes match; the equal-order generic dimension, first-term uniqueness and rationality results cannot simply be carried over. The normal-jet comparison that follows has no equal-order or coprimality hypothesis.

### 11.3. One common model: the endpoint blowup as a modification of the normal neighborhood

**Verified geometric comparison.** Use the existing joining-line bundle, now with the same orientation u,v for both parameters. Let Y be the blowup of P³ along the disjoint axes A∪B. It is the closure of the graph of ([z:x],[y:w]), hence the bundle of lines in O(−1,0)⊕O(0,−1) over P¹×P¹. Its fiber is the joining line, and the two distinguished sections map to A and B. This follows directly from the two independent blowup incidence equations, or the [projective bundle and blowup constructions](https://stacks.math.columbia.edu/tag/01OF). Denote the blowdown by π and the strict transform of C by C̃. The preimage of the diagonal in the base is the strict transform Q̃ of Q=V(zw−xy), isomorphic to P¹×P¹. In that surface, C̃ is the graph of [s:t]↦[s³:t³] in the fiber coordinate. In particular C̃ projects isomorphically onto either base P¹, and π|C̃ is an isomorphism. The exceptional sections meet C̃ in 3p₀ and 3p∞ (scheme-theoretically).

At the level of normals, N_{C̃/Q̃}=O(6), the pullback of the normal to the base diagonal is O(2), and the extension splits since H¹(O(4))=0. Compare the physical normal bundle N_{C/P³}=O(7)². The map N_{C̃/Y}→N_{C/P³} is an isomorphism over the generic point, but an elementary modification of length three at *each* endpoint. Thus the two normal bundles look identical over K and are genuinely different longitudinally. This is not a second transverse pencil, nor is the ruled surface F_q the joining-line bundle itself.

The important extra information is the actual morphism of neighborhoods, not merely its length or splitting. On z=1 near p₀ put u=x, j=y−u³, δ=w−uy. The physical curve is (j,δ)=0. On Y use the blowup chart where v=w/y is defined, with h=v−u. Then

```math
\pi^*j=j,\qquad \pi^*\delta=(u^3+j)h.
```

Indeed w=yv, so the physical quadric equation is the product of the axis exceptional equation y=u³+j and the diagonal equation h. At p∞ use w=1, u'=y/w as longitudinal parameter, j'=x/w−(u')³, δ'=z/w−u'(x/w), h'=z/x−u'. The formula is identical with primed symbols. Modulo the square of the normal ideal the map is diagonal in these frames with entries 1,u³ (or 1,(u')³). This proves the claimed modification directly. On the overlap away from the marked endpoints the model is unchanged.

This identifies the two distinct longitudinal coefficient fields in a single formal neighborhood: v=u+h, not v=u as functions on the ambient normal algebra. Re-expanding coefficients expressed in u in terms of v involves the finite Taylor expansion in h on each nilpotent truncation; it mixes normal layers. The Taylor terms express actual changes of coefficient field, not the independent top variations required in the ruled-surface residue argument. The direction along the joining line and the direction transverse to the diagonal are geometrically distinguished on Y, while the physical twist and contraction encode how those directions enter P³.

### 11.4. A uniform, exact descent test for a normal jet

This is the useful new calculation relative to the two notes. It concerns the ambient thickening before choosing an ideal and works for every jet order, carrier degree and prospective multiplicity. It is an elementary specialization of the blowup map and restriction exact sequence, not a claim of literature priority.

Let C_N=V(I_C^N) and C̃_N=V(I_C̃^N) for N≥1. The map C̃_N→C_N induced by π is finite (proper and an isomorphism on reduced support). Away from the two endpoints it is an isomorphism. At p₀ take R₀=O_{C,p₀}, the DVR with parameter u; the physical and modified truncated algebras, in the above charts, are R₀[j,δ]/(j,δ)^N and R₀[j,h]/(j,h)^N. Their map is the displayed substitution. It is injective: after inverting u it is an isomorphism, and the source is R₀-free. At p∞ use the analogous DVR and charts.

Write a modified jet, in the local frame of O(d), as

```math
P=\sum_{\ell=0}^{N-1}h^\ell c_\ell(u,j),\qquad
c_\ell\in R_0[j]/(j^{N-\ell}).
```

Then it descends through the contraction if and only if

```math
\boxed{\quad c_\ell\in (u^3+j)^\ell\big(R_0[j]/(j^{N-\ell})\big)
       \quad (0\le\ell<N).\quad}
```

This is necessary and sufficient by substituting δ=(u³+j)h in every physical power of δ. The expression is written in a convenient frame; the image subalgebra (and the analogous image of the twisted section sheaf) is invariant under compatible changes of frame. The condition is not just divisibility by u^(3ℓ) of each leading coefficient. The entire exceptional equation couples layers. For instance the two modified jets u³h and (u³+j)h agree in first normal degree. The second is the pullback of δ; the first, in order N=3, would require (u³+j)(1+cj)=u³ modulo j², so c=−1/u³, which is not regular. This is a minimal contrasting pair with identical first symbols. It explains why recording normal splitting degrees or the leading tangent divisor loses actual descent. It is a local counterexample, not a global CI counterexample.

The comparison may be recorded intrinsically as a sheaf injection with finite-length cokernel supported at p₀,p∞, with every multiplication action retained:

```math
0\longrightarrow\mathcal O_{C_N}(d)
 \longrightarrow \pi_*\mathcal O_{\widetilde C_N}(dH)
 \longrightarrow \mathcal D_{N,d}\longrightarrow0 .
```

Here H=π*O(1) in divisor notation. The quotient is a module, not a quotient ring by an ideal. There is no need to split it into independent weight spaces. The associated graded of the image has the elementary normal factors above; the ungraded image is the simultaneous system of divisibilities. This construction is related to, but not identical to, the conductor of the finite modification of an *actual CI* in the existing endpoint-core theory: it is the ambient comparison from which one can try to deduce the induced comparison after quotienting by a moving ideal. The divisibility description also holds after adjoining deformation parameters (or at each Artin step): it is a coefficientwise substitution in truncated polynomial algebras; the diagonal powers of u remain nonzerodivisors after extension of the ground field or tensoring with an Artin k-algebra. That assertion concerns the image of the ambient algebra, not flatness of a candidate quotient.

There is now a transparent separation of lifting stages for a *given* rational framed normal jet. First extend it regularly over the modified thickening at every point of C (a K-point is not enough). Then its image in D_{N,d} must vanish. Finally the descended jet on C_N extends to a degree-d form precisely when its connecting class for the sequence

```math
0\longrightarrow\mathcal I_C^N(d)
 \longrightarrow\mathcal O_{\mathbf P^3}(d)
 \longrightarrow\mathcal O_{C_N}(d)\longrightarrow0
```

vanishes in H¹(I_C^N(d)). This exact sequence is classical; the contribution of the common model is identifying the intermediate contraction map explicitly, and the fact that the obstruction involves the whole jet, with its multiplication. Away from the two endpoints regularity is still required (including points where the top pair ceases to be coprime). For an actual section on the entire Y, not merely a jet, π_*O_Y=O_{P³} makes the pullback polarization sufficient for descent. Extending from a neighborhood of C̃ to all of Y is the missing step in that approach.

For the generic local order-lowering family of length N₀=e² in the ruled-surface note, its proven containment of the N₀-th normal power makes N₀+1 a sufficient jet cutoff *for checking the same generic ideal*: errors in that order are in the maximal-ideal multiple of the defining ideal and Nakayama preserves it. It does not bound ambient degrees, supply a global regular framed jet, or ensure that arbitrarily chosen generators lift in a marked deformation. For a specified pair whose two jets descend and lift in the original degrees, preservation of generic colength can be checked on a sufficiently deep jet; if that colength reaches ab/4, Bézout then guarantees sole support. If the colength is smaller, residual attachments must still be controlled. For unequal orders or nonordinary pairs use their actual finite transverse algebra and its own ideal-power containment, not e² or the equal-order reconstruction theorem.

**Induced comparison on a moving embedded algebra.** At either endpoint write A_N⊂B_N for the physical and modified truncated algebras just described, and J⊂B_N for any proposed embedded ideal (not assumed curvilinear). The actual image after contraction is A'=A_N/(A_N∩J)⊂B'=B_N/J. Its discrepancy is exactly the quotient of the ambient image defect by the image of J:

```math
B'/A'\simeq B_N/(A_N+J),\qquad
\mathfrak c_{A'\subset B'}=\operatorname{Ann}_{A'}(B'/A').
```

The first equality is the additive quotient identity, and the second is the definition of the conductor for a finite inclusion. If the endpoint algebras arise by contraction of the strict transform of an actual supported CI, this is the finite-modification conductor used in the endpoint-core framework (with a sufficiently deep truncation). For a candidate ideal it gives the precise map to investigate; it does not assert that the contracted ideal is a CI. Particular framed generators may fail the ambient image test even though the ideal admits other degree-compatible generators that descend. Thus the family should retain the image ideal and the choice of degree-labeled frame, not either separately. In a degeneration the critical question is whether the contraction A_N∩J, and hence this conductor and discrepancy, commute with specialization. Over a single local longitudinal DVR the image inside a torsion-free modified quotient is torsion-free, but this does not supply flatness or base change over a parameter surface. This is where the comparison can act on embedded multiplication rather than just on coefficients.

### 11.5. Where this could give knowledge rather than more recognition criteria

The shared mechanism is **relative extension of framed sections across a resolved boundary**. In the ruled surface the base cluster rigidifies a pencil relative to T, leaving a field-of-definition problem. In the endpoint construction the two restrictions must rigidify one rational section, then the common thick-line defect and possible conductor failure measure its regularity. On the joining-line model the generic normal frame and the actual ambient frame are related by a definite contraction, with exact multiplication by the exceptional-section equation at each endpoint. This gives a concrete place to relate the two approaches, not a theorem identifying their respective obstruction classes. In particular the endpoint Koszul class on common joining lines of a carrier is not automatically the normal jet cokernel D_{N,d} on C.

The most motivated next exploration is to carry a *single family of framed punctual pencils* on the common model and follow its image in the ambient normal truncation. Over the coprime good open of C, the line of normal directions and the radial compactification extend as relative projective bundles, with the top sections carrying their correct longitudinal line-bundle twists. The framed base cluster, rather than a list of its multiplicities, specifies the successful pencil. A rational first direction determines later lower terms in the good equal-order locus. Transport those terms through the **same** chart changes and full contraction condition above, allowing the degree-preserving changes of generators for the two prescribed degrees. This asks whether the geometric family of base points controls the failure of the two regular jet lattices to agree, rather than imposing independent pole bounds on coefficients. One should next study the induced map on the finite algebra and its multiplication, and on the full plane equation bundles, only when a plane completion with endpoint parts exists.

Three discriminating controls guide this exploration.

- Compare actual known homogeneous pairs of translated quartics (including a positive-characteristic sole-support pair as a geometric control, without applying the characteristic-zero trace or generality arguments there) with formal completions over K that differ only in their higher normal terms. The simple u³h versus (u³+j)h example predicts differences invisible at first order. If the base cluster already encodes exactly the contraction image after choosing physical generator frames, this is evidence for a real lifting mechanism; if it does not, isolate the extra cluster/attachment information. Do not infer failure of STCI from failure of one chosen frame.

- Compare a geometrically realizable but nonrational first-stage choice with a rational completion, holding the top data fixed where possible. The special pair (x^e,y^e) permits rational lower terms divisible by x in the second entry even with gaps; it already shows why generic non-descent cannot be made unconditional. In a varying general pencil investigate K-sections of normalized projective completion components with their boundary markings, not just geometric dimension or path connectedness. Tsen's C₁ property alone does not supply a point on an arbitrary projective variety; rational connectedness, if actually proved for a smooth projective model, would bring [Graber–Harris–Starr](https://arxiv.org/abs/math/0109220) into play. Neither rational connectedness nor a rational section of the required *open* stratum has been proved.

- At a point where the generic pair acquires a common tangent or a residual attaches, compare contraction of the moving embedded ideal with its specializations and with the whole residual attachment (R-0218/R-0223 of the roadmap). In a local longitudinal chart the contracted ideal is the inverse image under the finite-algebra injection; its quotient embeds in the modified quotient. The possible failure of image formation to commute with specialization is precisely where the modified pencil may lose information. A relative flatness/base-change result here, compatible with the same degree-labeled sections on both ends, would be substantive. Mere extension of regular coefficients on the good open or equality of resultant degrees is not that result.

**Decision.** Use the common model and full truncated image as a comparison tool for actual families, not as a new parallel obstruction program. The two unresolved gates are (i) existence of appropriate rational completions/matched sections over the distinct coefficient fields, and (ii) passage through the physical extension and attachment conditions in prescribed degrees. A useful advance would show how the first gate constrains the second through a joint embedded family, or exhibit a contrasting pair showing exactly why that inference fails. This is consistent with §9's emphasis on the relative weighted image and §10's insistence on the same globally regular quotient: the added ingredient here is a concrete comparison map of ambient normal neighborhoods. Do not assume that any arbitrary hypothetical STCI arises by order-lowering a general ordinary pencil, or that every fixed carrier is normal. The unrestricted question remains open.

**Provenance and verification boundary (December 30, 2026 ET).** Primary sources: *STCI-two-endpoint-pencils-and-homogeneous-lifts.md* and *STCI-pencils-on-the-ruled-surface.md* (December 29 notes, especially §§2–7 and §§1–5 respectively); the [Exploration Before Solving] methodology and the [Algebraic Geometry Research] context. The literature hypotheses and principal repository comparisons above were checked against the cited sources. The ambient joining-bundle model is already in the repository. The normal modification, exact finite-jet image and contrasting length-three jet are derived directly here; no priority claim beyond their use in this synthesis is made. The supplied notes' larger examples and general open-stratum assertions are recorded with their hypotheses, not represented as a new independent proof audit.
