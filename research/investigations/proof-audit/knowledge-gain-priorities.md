# Active research direction and retained mathematical questions

**Status:** The canonical active research agenda and retained KG questions. Start at the [active front door](open-items.md) for the overall organization; use the canonical proof/framework owners for mathematical status. The [proof-dependency workbench](README.md) supports specific explanatory improvements, not a competing queue.

## Research selection and coverage

The problem is whether the **fixed** quartic
\(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\) is a set-theoretic complete
intersection in characteristic zero. A proper pair of degrees \(a,b\)
has \(ab=4m_C+\deg R\). Knowledge includes the geometry of actual pairs,
their cycle arrangements, parameter spaces and limits, as well as constructions
and obstructions. Examples, counterexamples and better formulations can reveal
which questions matter before a bridge to an STCI theorem is known. The degree
identity alone does not explain this geometry.

The current research direction is set by the research lead (29 November 2026, implication clarified 30 November): **UM1 is the sole active objective: actual proper homogeneous CI with entire translated cycle implies \(M_1=0\)**. Birational geometry of Chow-coordinate moduli and their forgetful maps is the principal investigation. The converse and classification of all realizable cycles are not objectives; see the [precise target below](#current-choice-and-reassessment). This supersedes the previous comparative ranking; the retained KG entries are a resource for mathematical connections, not competing assignments. Evaluate tasks by what they reveal about the spaces, maps and first-moment geometry. Do not require an immediate obstruction or even a known proof bridge to pursue a promising geometric question.

**Notation and current understanding (30 November).** Retain homogeneous Chow factors \([w_i:u_i:v_i]\), spectral marks \([u_i:v_i]\), and all six dual Plücker coordinates. The homogeneous first coefficient \(h_1\) defines the ambient balanced hypersurface in which UM1 conjectures the actual CI image is contained. The [homogeneous invariant ring, factor expansion, and normal-incidence reconstruction](../../arguments/torus/chow_section_spectral_geometry.md) organize the recent geometric discussion; preserve simultaneous ambient symmetry quotients throughout. The special-line Chow jet explains why the first spectral coefficient is visible before relative within-carrier information enters. Understand the connection of these Chow coefficients and embedded normal incidence to the same two actual homogeneous sections before committing to a new proof route. Keep affine jet and affine configuration comparisons only within their stated scope; do not assume spectral data determine embedded schemes.

## Active and parked research problems

| Status | Stable ID | Question |
| --- | --- | --- |
| Active | KG02 | Understand why actual CI with entire translated cycle should force \(M_1=0\), through Chow-coordinate moduli and their forgetful maps. |
| Parked | KG01, KG03–KG10 | Retain the existing mathematical accounts below; revisit a mechanism only when it informs the active question or the research lead changes direction. |

### KG01. Projective limits on deep generic normal contact

- **Current comparison.** The [same quadratic conductor](../../arguments/linkage/quadratic_covers_and_conductor_descent.md#82-endpoint-capacity-and-fixed-cover-carrier-exclusions)
  has a global postulation lower bound and two actual endpoint-lattice
  capacities. This compares local and global constraints on one object.
  The [weighted endpoint test](../../arguments/linkage/endpoint_lattice_capacity.md#a-weighted-endpoint-test-on-the-actual-carrier)
  excludes all mate degrees on specified nonempty integral carrier families
  in degrees five and higher; the simultaneous source has more than a
  pencil's worth of parameters. These exclusions do not cover arbitrary
  carriers.
- **Coverage after choosing the cover.** Every integral carrier of degree
  greater than two is nonsplit for a general member of the auxiliary
  quadratic-cover pencil in characteristic different from two. Thus the
  [nonsplit postulation onset](../../arguments/linkage/quadratic_cover_choice.md)
  is available after a carrier-dependent choice. In this characteristic-zero
  comparison, both the conormal-moment and uniform all-minors upper bounds
  apply to that same conductor. The actual endpoint
  divisibilities, Smith capacities and conductor lengths can change with
  the cover; favorable estimates in one member do not transfer to another.
- **Fixed-cover closures.** For the fixed cover, all two-lift integral
  split sextics are excluded in every mate degree, without normality of
  the signed cubic. The one-lift sector is excluded when that surface
  is smooth or Du Val along the lift, and the
  [unique generically singular signed cubic](../../arguments/linkage/signed_cubic_normalization_and_cartier_defect.md)
  is also excluded by its full normalization inverse. A surviving
  one-lift signed cubic must be generically regular along the lift and
  have non-Du-Val behavior somewhere on it. Without requiring normality,
  the actual mate and Cohen–Macaulay structure force the symbolic defect
  strata \(g\in\{5,6,8\}\), with some least principal symbolic index
  divisible by three. These are necessary strata for these signed cubics,
  not exclusions of the strata or a classification of
  all sextics or of split first normal cones. See the
  [carrier framework](../../frameworks/carrier-normalization/index.md#quadratic-cover-exclusions-and-the-remaining-one-lift-sector).
- **Settled transverse stratum.** The [actual cyclic control](../../arguments/linkage/endpoint_lattice_capacity.md#transverse-endpoints-throughout-the-cover-pencil)
  gives endpoint capacity \(n(n-1)\), \(n=ab/4\), for every allowed cover
  if some pair member is smooth and transverse to the cover's endpoint
  covector. Even one such endpoint exceeds the displayed scalar
  postulation lower bound. Varying the cover cannot give a contradiction
  from that comparison on this stratum.
- **Smooth-source scalar decision.** The [full smooth-carrier calculation](../../arguments/linkage/conductor_on_a_smooth_carrier.md)
  answers the broad cover-variation question: a dense open of the actual
  smaller-carrier source defeats the scalar comparison for every allowed
  nonsplit cover and mate degree. A deficit requires tangency to the
  containing quadric at both endpoints. For degree at least six the two
  conormal slopes must agree and be nonzero, leaving at most one candidate
  cover; in degree five there are at most two. The restricted remaining test
  is the higher coefficients and nonsplitting at these candidates, or the
  full lattices at singular endpoints. First-symbol data do not decide
  those remaining cases.
- **One-point embedded test.** The [moving-conductor theorem](../../results/moving_quadratic_conductors.md)
  places the entire boundary at one general point. Its Hilbert-function
  upper estimate exceeds the scalar lower bound for every generic
  transverse Hilbert function in scope; on a generically regular smaller
  carrier even the exact length exceeds it. The further test is therefore
  the kernel on actual homogeneous forms, not another comparison of those
  two scalar estimates. On a declared candidate thickening, an independent
  kernel form in degree \(2d+2<b\) would obstruct the proposed mate.
  Every integral quintic is generically regular, so this closes its
  moving scalar test as well. The exceptional osculating ribbon has a
  nonzero primitive-triple class; a compatible higher flag needs at least
  degree-two defect, and an actual generically regular osculating CI
  supplies that flag. The complete triple classification gives a projective
  line at degree two, a determinant condition at degree three, and every
  defect divisor from degree four onward. Thus higher defect placement
  alone supplies no further obstruction. These triples are non-Gorenstein
  at their defects; their higher embedded extensions and actual homogeneous
  sources remain uncomputed. On a fully Gorenstein-admissible completion,
  the [top-socle source vanishing](../../arguments/one_step_boundary_repair.md#exact-fixed-surface-criterion-when-the-top-layer-has-no-source-sections)
  makes the final determinant automatic for \(a,b\ge4\); the remaining
  source test is nonzero section spaces with no common fixed surface.
- **Next exploratory comparison.** In a simultaneous intrinsic torus limit of
  the curve and its selected quadratic graph, the [conductor identity](../../arguments/linkage/toric_limit_conductor_comparison.md)
  is \(\delta_i^{\mathrm{pure}}=\delta_i+\alpha_i-\beta_i\).
  The full base limit supplies \(\alpha_i\); the graph's embedded correction
  \(\beta_i\) must also be computed. Determine what actual global equations
  force on their difference, beginning with a source where both can be
  calculated. The controls show either sign is possible. This corrected
  degeneration question is not restricted to the nontransverse scalar stratum;
  neither a pure limit nor a local control inherits the original global CI
  postulation theorem automatically.
  The [moving-cover graph at the endpoint](../../arguments/linkage/moving_quadratic_covers.md#the-flat-graph-at-the-endpoint)
  now gives a global fixed-source control: \(\alpha=0\),
  \(\beta=\delta_{\rm generic}\), and pure conductor zero. Substitution
  in the limiting square quadric loses exactly that punctual torsion;
  this is not a bound for arbitrary toric graph families.
- **Graph synthesis (scoped review at the proof owners).** [CF1--CF4 and the marked V5 transfer](../../arguments/residuals/first_graph_finite_transfer.md#socle-defects-on-the-two-presentations-of-the-first-graph) turn the divided exceptional resultant into the exact intrinsic top-socle and tangency divisor, and compute the punctual modification defect on the image quintic. On the exact mixed \((6,4q)\) edge generic curvilinearity is recovered on the graph in every order; global graph primitivity is confined to a finite five-row order list over the full edge. The [marked-line obstruction ML9](../../arguments/residuals/marked_line_local_geometry.md#all-orders-the-marked-line-comparison-by-interpolation) eliminates primitivity at the prescribed marked point for every mixed \((3p,4q)\) edge pair with \(2\le p\le q\), without ADE or normality assumptions. Thus the globally primitive mixed \((6,8)\) row is excluded, not merely conditionally: only the mixed slope-four and endpoint slope-five rows remain there, with positive marked defect in the mixed row. Of the five necessary global primitive order pairs on the full edge, mixed directions survive this test only at \((10,4),(21,3)\); endpoint directions remain subject to their separate splitting and line contact. The [full marked finite-modification lattice](../../arguments/residuals/marked_line_local_geometry.md#full-marked-finite-modification-lattice-in-the-primitive-at-the-point-stratum) identifies the completed image ideal for \(q=2\) in the primitive graph stratum as \((y^2-x^2t,t^{2p})\), with multiplication defects \(D_j=2\lfloor j/2\rfloor\); for a generically regular image carrier the local index is two (marked \(D_{2p+1}\)) or \(4p\) (multiplicity at least three). The opposite [smooth marked image-carrier lane](../../arguments/residuals/smooth_marked_image_geometry.md#the-opposite-marked-stratum-a-smooth-image-carrier-and-a-forced-graph-defect) gives strict equations \(xv=t^{2p},v^q=0\), defects \(D_j=\lfloor j/(2p)\rfloor\) and marked index \(2p\) on the strict carrier. A degree-two image mate there would descend to an original degree-four mate by exact conic trace cancellation, so is excluded. For \(q=2\) and an integral smaller image carrier its minimal image mate degree is therefore four; for \(p=2\) an actual index-eight point away from the smooth marked point is forced. These deductions were reconstructed in the scoped November 23 correctness review at their linked proof owners. The next consequential source test is the nonprimitive marked resultant stratum, retaining actual image smoothness and first-layer defects. The degree-two compression preserving conic order uses smoothness at the marked point and must not be generalized to arbitrary image singularities.
- **Decision.** A strict gap on an exceptional source, or an extra
  homogeneous kernel form, would extend the exclusions beyond the
  constructed endpoint-jet families. The broad smooth-source scalar
  question is settled negatively; repeating it adds no coverage. The
  corrected torus comparison remains the exploratory task here because it
  retains embedded information beyond those scalar lengths. The one-point
  map offers another concrete test once a candidate thickening is supplied;
  neither supplies a universal obstruction. The two-lift sextic primary-piece
  calculation is an explanatory control in a closed sector, not a search
  for a surviving mate. The transverse limitation concerns the displayed
  scalar bound; it does not decide stronger postulation information or
  construct a supported pair.

The related deep-contact mechanisms retain their distinct scopes:
[connected normal directions](../../results/connected_normal_directions.md#statement)
force contact beyond depth one (and beyond depth two on the zero
direction-degree boundary); the
[moving-relation theorem](../../arguments/equations/global_lifting_interfaces.md#a-uniform-nonvanishing-theorem-in-relation-degree-at-least-two)
controls saturated degree-one movement with relation degree at least two
and no independent next relation. Nonsaturation and higher order-one
lifts remain with their [formal-normal owner](../../frameworks/formal-normal-geometry/index.md).
The [marked V5 correspondence](../../arguments/residuals/blowup_residual_geometry.md#actual-equations-on-the-zero-direction-edge)
is a separate actual-source and conductor-contact test. These results
neither supply a capacity bound for every cover nor remove its need.

### KG02. Actual Chow arrangements, collisions and full torus limits

The [Chow realization framework](../../frameworks/chow-realization/index.md)
routes to the exact equation conditions and their coverage.

The [clean common-quadric theorem](../../arguments/equations/common_quadric_chow_boundary.md)
settles one boundary chart in every degree: its full special scheme has
a balanced effective quadric subcycle forbidding constant sole support
under coprime cofactors and nonzero first cancellation, including restriction
rank drops. For nonzero cofactor restrictions with gcd class \((h_1,h_2)\),
the normal cancellation image is explicit and the kernel has dimension
\((h_1+2)h_2\). When \(h_2=0\), the ordinary-blowup graph and exact
squared center ideal include common trisecant ruling factors and all
higher-contact arcs. These center points lie outside the closure of the
fixed-degree sole-support locus. At \(h_2>0\) the square-ideal model
fails; its higher-order replacement, zero restrictions and common ambient
cofactors remain open. If a cofactor does not contain \(C\), the reduced
base is still locally the same center, so the missing information is
infinitesimal. Closure of varying translate arrangements remains a separate
question; exclusion from the exact Chow-polytope fibre does not settle it.

- **General cycle constraint.** The [trace-moment theorem](../../arguments/torus/chow_arrangement_moments.md)
  forces \(\sum_i n_i u_i/v_i=0\) for pairs with an eigenform generator
  or the specified actual congruences, including invariant CI ideals and
  every reduced CI arrangement, in characteristic different from two. Its
  linear Chow-coefficient equation separates the entire Chow closure of
  that locus from every \(m[C_{u,v}]\) in characteristic zero. This closes
  the proposed path from distinct-translate CIs to full coalescence even if
  the limiting ideal were allowed to cease being a CI. It does not exclude
  non-invariant CI lifts over repeated cycles outside that closure.
- **Realization geometry.** The [fixed-carrier classification](../../arguments/torus/fixed_carrier_chow_arrangements.md)
  describes every mate on the named quartic toric carrier by a monic root
  polynomial with \(c_1=c_2=c_5=0\) and nonzero constant coefficient.
  In characteristic zero at least three distinct translates remain, but partial
  collisions with \(C\) occur. Root-of-unity arrangements are a special locus.
  On the smooth quadric, the divisor classes instead forbid a mate made only
  of these translates. Fixed-carrier incidence is therefore already informative
  without a general exclusion. Reduced CI arrangements on the quartic are
  covered; a repeated cycle supported there need not have that carrier as an
  actual equation.
  Uniqueness makes every classified fixed-generator ideal invariant, even
  with repeated roots. A non-invariant lift supported on this surface must
  therefore lose the quartic as an actual equation.

- **Known.** Opposite completed ends detect raw parameter torsion; on
  a layer the common kernel is the \((x_0,x_3)\)-power torsion. The
  exact first-layer bound is \(\deg R\ge e_L-\text{missed generic
  length}\) when the stripped extremes have the disjoint line of
  multiplicity \(e_L\). There are actual examples of nonzero classes
  missed by **both** ends. A cycle, splitting profile, or Hilbert
  polynomial alone does not supply the moving generators.
  [R-0073](../../results/endpoint_equation_torsion.md#statement)
  · [Moving comparison](../quotient-hilbert-comparison/index.md#relation-persistence-control-and-remaining-bridge)
  · [Generator incidence](../supported-generator-incidence/index.md).
- **Checked finite pilot.** The [two-parameter residual sextic family](../../results/endpoint_equation_torsion.md#the-complete-detection-stratification-of-a-two-parameter-pilot) has fixed extremes, \(e_L=1\), and a fixed CI polynomial, but its missed length is one on the dense parameter open and zero on a parameter divisor where the flat limit contains \(6[L]\). This exactly identifies the detection strata of that family. It shows why those shared data alone cannot provide the needed strict bound; it is not a supported construction or a closure of KG02.
- **Canonical-source refinement.** The [equation-layer theorem](../../arguments/torus/chow_matched_equation_layers.md) makes each end-adapted raw ideal intrinsic and shows that nonadaptation delays all hidden line layers. The explicit first-length change eight to zero is a generator artifact, not erased cancellation. Endpoint Kummer data alone do not determine that raw first length; opposite optimized generators need not be the same representative. The whole filtered degree-labeled sources of the same ideal are the revised comparison target.
- **Moving-carrier comparison.** [R-0079](../../results/quartic_chow_pencil_classification.md)
  settles all actual \((4,4)\) pencils **in characteristic zero**.
  The explicit characteristic-two sole-support construction is
  separate; full positive-characteristic quartic uniqueness
  is not asserted. Each exceptional
  \(2[C_{u,v}]+2[C_{u,-v}]\) has a non-invariant orbit outside the invariant
  quartic Chow closure, with the same vanishing first moment and opposite
  embedded endpoint corrections of length two. On a
  [retained exceptional carrier](../../arguments/torus/quartic_exceptional_carrier_geometry.md#all-mate-degrees-on-a-retained-exceptional-carrier)
  all translated mates are powers modulo that carrier, in degrees divisible
  by four. Changing the mate degree on this carrier preserves the equal
  multiplicities.
- **Equation-side tests.** The [one-carrier trace tower](../../arguments/torus/chow_trace_cone_jets.md)
  constrains arbitrary-degree presentations without requiring an invariant
  ideal. The [relative different](../../arguments/torus/chow_endpoint_different.md)
  detects support count and normalization colength from the actual endpoint
  algebra. Its value on a given pair provides a test for sole support,
  with no global inequality yet ruling out that value in higher degrees.
- **Geometric explanation in degree four.** The
  [exceptional quartic proof](../../arguments/torus/quartic_exceptional_carrier_geometry.md#two-sided-contact-and-the-nodal-even-eight-carrier)
  identifies its support by coincident cubic jets at **both** endpoints
  and exhibits a ten-nodal quartic K3 resolution with an exact
  eight-exceptional-curve divisibility relation. This gives the
  nontrivial two-torsion Weil class responsible for doubled divisors
  on a fixed carrier. The
  [Hilbert--Burch normal-map locus](../../arguments/torus/quartic_chow_pencils.md#hilbert--burch-and-first-normal-interpretation)
  is now classified among **proper quartic pencils**
  by geometric methods after a torus-coordinate
  support reduction. The
  [residual-linkage argument](../../arguments/torus/quartic_chow_pencils.md#residual-genus-excludes-the-triple-branches)
  eliminates \((3,1)\) and \((1,3)\) because a
  degree-eight genus-seven double of a smooth quartic
  would require a conormal quotient \(\mathcal O(-8)\)
  of \(\mathcal O(-7)^{\oplus2}\). The
  [canonical-module argument](../../arguments/torus/quartic_chow_pencils.md#canonical-module-rigidity-of-the-pencil)
  forces the \(\lambda\)-orbit: the
  [direct \((3,3)\) linkage](../../arguments/torus/quartic_chow_pencils.md#the-residual-line-and-the-canonical-module)
  to that residual line gives
  \(\omega_Y(-2)\simeq I_{L_{\mathrm{res}}}/(A,B)\),
  so the line **both presents the canonical module
  and forces its global generators**. Thus the
  classification of actual quartic generators
  is complete in characteristic zero. The
  geometric proof has received a scoped independent
  correctness reconstruction; it does not by itself
  resolve the separate full-perspective review.
  Neither the abstract Ferrand construction nor the
  even-eight class alone establishes uniqueness. The same
  [quartic family](../../arguments/torus/quartic_hilbert_chow_limits.md#hilbert-over-chow-and-the-characteristic-two-collision)
  supplies an \(H\)-orbit of Hilbert points over
  one Chow point, with a normalized \(\mathbf P^1\)
  compactification whose two embedded endpoint
  limits differ from the two improper Grassmannian
  pencil limits. On the normal nodal carrier the
  [Nikulin cover](../../arguments/torus/quartic_exceptional_carrier_geometry.md#the-nikulin-double-cover-and-a-square-root-of-the-mate)
  exhibits the mate as a square and the even-eight
  class recovers parity of its mate multiplicities.
  The characteristic-two construction remains
  a distinct non-invariant single-support
  \((4,4)\) specialization.
  The state-polytope comparison has not been explicitly computed.
- **Corrected two-translate sextic criterion.** A proper \((6,6)\)
  pair supported on \(C_{1,\pm1}\), with an integral carrier invariant
  under \(x_3\mapsto-x_3\), would yield an STCI if the two
  multiplicities differ. They total nine, but the
  [involution--Bézout inequality](../../arguments/torus/fixed_surface_restriction_lifts.md#involution--bezout-bound-and-the-remaining-sextic-locus)
  \(4|n_+-n_-|\ge6\) **excludes \((5,4)\)**.
  The degree-independent inequality requires that the carrier be
  **regular at both supported generic points**; this is proved
  separately for the integral symmetric sextic by the first-normal
  and Hilbert--Burch argument. Only
  \((6,3),(7,2),(8,1)\) and reversals remain with both components.
  The primitive orbit-lattice construction sharpens their consequences:
  \((6,3)\) would yield a degree-six sole-support mate (multiplicity
  nine), while \((7,2)\) and \((8,1)\) yield mate degrees
  (30) and (42), respectively. Thus the first surviving partition
  would already give an actual \((6,6)\) STCI.
  The same argument together with the local
  \(\mathbf Z/2\) divisor class **excludes every such pair
  on a carrier with only ordinary nodes**. The surviving search
  must use more complicated singularities on the quartics.
- **The actual endpoint frontier.** The [orbit-lattice/contact theorem](../../arguments/torus/fixed_surface_restriction_lifts.md#the-sextic-symmetric-arrangement-must-escape-ade-at-an-endpoint) strengthens the earlier nodal and ADE class calculations and is covered by the scoped independent reconstruction in the proof owner. Off the shared endpoints each local almost-Cartier index divides the gcd of the two multiplicities. Thus (7,2) and (8,1) are smooth along both curves away from those endpoints; the contact/defect budget excludes both endpoints being smooth or Du Val. For (6,3) the same budget forces two index-nine A-type endpoints under that assumption, and the mixed exceptional pairing is too large for two numerical classes \(2H/3\). All three partitions therefore require at least one non-Du-Val endpoint. The new bound is not a normality assumption on the carrier away from the endpoints. The actual worse endpoint strata in the symmetric sextic space remain the source problem; another global ADE lattice enumeration no longer addresses the remaining locus.
- **Remaining equation bridge.** The joint first-layer kernel on a declared
  proper family with \(e_L>0\) remains a distinct question. A bound below
  \(e_L\) would force residual degree there; retain canonical end-adapted
  sources and higher layers. The \(W_0\) control prevents inferring this
  bound from a cycle, a single limit or the shared CI polynomial.

### KG03. Globalizing a marked absorption step

- **Chow control.** The [fixed-quartic collision family](../../arguments/torus/fixed_carrier_chow_arrangements.md#an-actual-partial-collision-in-characteristic-zero)
  is an actual flat family of proper pairs in which marked multiplicity rises
  from one to two and residual degree falls from twelve to eight. Eight is the
  sharp residual floor within this fixed-generator \((4,4)\) translated-cycle
  locus. It provides a realized partial absorption step, not an unrestricted
  iteration or a sole-supported family for the quadratic-graph comparison.
- **Known.** Proper actual families can absorb positive residual degree.
  In R-0049 a moving quartic is absorbed, but a twelvefold residual
  line persists. The marked Quot model separates deforming the marked
  object, lifting its two equations and maintaining properness.
  At a hypothetical endpoint one sufficient embedding vanishing is
  unavailable; the nonzero obstruction **space** is not an obstruction
  class. [R-0049](../../results/sextic_residual_absorption.md)
  · [Marked equation incidence and limits](../../arguments/residuals/marked_deformation_and_absorption.md#7-partial-absorption-and-the-missing-passage-to-sole-support).
- **Scope sharpened.** The [moving twelvefold line](../../arguments/residuals/marked_deformation_and_absorption.md#the-twelvefold-residual-moves-on-the-thick-quadric)
  moves on a fixed carrier but cannot lower the residual degree there.
  A meaningful next step changes the permitted actual equation pair
  and checks the whole residual, not inverse support or line motion alone.
- **First test.** Start with a specified actual proper pair and
  residual component, preferably the twelvefold line control. Compute
  a marked deformation direction that changes the residual component
  and maps to the actual homogeneous two-equation source; compare with
  the full attachment module or prove its obstruction there. Record
  what happens to the generic multiplicity and the full residual cycle
  in the same deformation.
- **Decision.** A reproducible absorption operation preserving actual
  presentations, with a monotone degree budget reaching zero, would
  be a construction. A detected obstruction class gives an informative
  route-specific limit. Adding more twisting, finding local motion,
  or reducing one component is not termination.

### KG04. Residual capacity outside the ordinary open

- **Known.** The [negative-curve correction](../../arguments/curve/normalization_residual_capacity.md)
  annihilates verified negative residual curves and gives the sharp
  half-contact bound on the specified generic single-branch open.
  The split graded family admits a componentwise version. The
  [R-0025 loss identity](../../results/ci_fixed_sextic_jet_rigidity.md)
  instead uses a positive weighted boundary valuation on an actual
  affine-normalization ring. Neither proves the required hypotheses
  on the special closed complement.
- **Checked extension.** The [weighted fixed-residual theorem](../../arguments/curve/normalization_residual_capacity.md#weighted-fixed-quadric-residuals-arbitrary-effective-fixed-divisors) constructs a nonempty actual lifting open for every effective fixed quadric residual of the specified class with no C component, including repeated components, tangencies and shared attachments. It verifies the normalized divisor and local intersections, permits Q-Cartier residuals, and proves the full weighted matrix negative definite by Hodge index on the smooth quadric. Componentwise ruling imbalance is no longer required. Sharp half-contact and even-degree rigidity hold on these opens, not on all lifts of a given residual.
- **Completed pilot.** The [degree-seven, order-two example](../../arguments/curve/normalization_residual_capacity.md#the-degree-seven-pilot-including-the-crossing) is included; repeating its crossing matrix or finding a balanced component inside the now-covered fixed-residual geometry is not the next investigation.
- **First-graph filter (scoped review at the proof owner).** The [normalized branch/first-blowup dictionary](../../arguments/carriers/numerical_surface_pullback.md#branch-valuations-and-the-actual-first-blowup) decomposes the marked-ideal square gap into Hodge imbalance and exceptional principalization; it also requires every exceptional connected component carrying defect to meet a positive-excess branch. No-vertical single-root carriers cannot admit any mate, and the [degree-three-per-order cluster test](../../arguments/carriers/numerical_surface_pullback.md#cartier-test-divisors-and-the-degree-three-per-order-boundary) gives the exact two-branch slope, non-Cartier square and ruling partition restrictions in all orders. At a candidate exceptional lift, first check actual branch valuations and their excess corrections, rather than deriving another scalar capacity inequality from the same first graph. This comparison pertains to the chosen integral carrier, not arbitrary weighted fixed-residual lift data.
- **Next gate.** Identify an actual exceptional lift where the normal-root/simple quadric-direction-root condition, complete normalized inverse divisor, Q-Cartier status, or local graph/intersection identification fails. Determine which failure prevents a capacity argument before testing an alternative divisor or a verified weighted boundary certificate. Repeated residuals, tangencies and shared attachments by themselves are not failures. A resolution introduces hyperplane-null curves and is not a substitute for the finite normalization without checking their contribution.
- **Decision.** A strict capacity gap on a genuinely new carrier stratum excludes every mate degree there; a precise failure of a sufficient hypothesis identifies the method's boundary, not an existing mate or an automatic obstruction to realization. No exceptional lift classification is claimed by the preservation theorem.

### KG05. Full inverse support and descent for the elliptic family

- **Known.** The smooth basepoint-free birational fibers of the
  five-parameter elliptic double-inverse construction have an exact
  length-twelve residual support test. A specified characteristic-zero
  line is excluded, not the whole parameter space. A suitable pure
  power must still descend through the actual four projection sections.
  [Support criterion](../../results/elliptic_inverse_support.md)
  · [Family and descent](../../arguments/carriers/elliptic_double_inverse_construction.md#5-fiberwise-support-and-actual-descending-equations)
  · [Tested locus](../stci-equation-search/index.md#findings).
- **Checked restriction.** The [relative length-twelve scheme](../../arguments/carriers/elliptic_double_inverse_construction.md#the-support-locus-is-a-nilpotence-locus-inside-a-proper-norm-divisor) is finite flat on the smooth basepoint-free open. Its norm is nonzero at the original member, so all full-support candidates lie in a proper norm divisor; a dense open of the entire five-parameter family fails support. Full support is the nilpotence locus, not merely vanishing of the norm. The remaining locus and descent are still unresolved.
- **Sweep update.** The [normalized meeting divisor](../../arguments/carriers/elliptic_double_inverse_construction.md#the-meeting-norm-divisor-and-its-normalization)
  and a meeting fiber failing support bound the closed full-support locus
  by dimension three. The [actual symbol pencil](../../arguments/carriers/elliptic_double_inverse_construction.md#the-horizontal-symbol-and-the-actual-elliptic-pencils)
  and [residual conductor](../../arguments/carriers/elliptic_double_inverse_construction.md#a-finite-descent-test-on-the-residual-quadric-curve)
  give finite gates, not survivors. Search for support on the normalized
  parameter space first.
- **Next test.** Use the divisor of the length-twelve Cartier section
  and the elliptic cover to characterize the support-in-marked-curve
  locus over the **whole** smooth basepoint-free birational open.
  Retain nonreduced fibers and poles of any chosen coordinates.
  Only on a surviving locus, characterize the conductor or graded
  subalgebra obstruction to a pure power descending.
- **Decision.** A support failure on the whole open would close this
  constructive family in all degrees. A positive result at both gates,
  with explicit proper ambient equations, would be a solution. Support,
  Picard identities, and tested finite samples alone decide neither.

### KG06. The nonnormal quintic gap

The [moving quadratic scalar test](../../arguments/linkage/conductor_on_a_smooth_carrier.md#exact-length-at-the-moving-osculating-point)
cannot exclude any integral quintic: restriction to the containing quadric
forces generic regularity, where the exact length exceeds the lower bound.
This does not close the normalization, fixed-endpoint or embedded-kernel tests.

- **Known.** Toric normalizations are excluded, and the nonnormal
  Gorenstein-normalization route is excluded. The non-toric,
  non-Gorenstein nonnormal case remains open; **normal quintics are a
  separate case**. Numerical proportionality on a candidate
  normalization is not a descended equation.
  [Open carrier cases](../../frameworks/carrier-normalization/open_carrier_cases.md#non-toric-non-gorenstein-quintic-normalizations)
  · [Gorenstein route](../../arguments/carriers/quintic_gorenstein_normalizations.md)
  · [Conductor geometry](../../arguments/carriers/quintic_conductor_geometry.md).
- **Sweep restriction.** The [marked Cartier-index defect](../../arguments/carriers/quintic_conormal_and_factor_geometry.md#the-conormal-defect-of-a-marked-cartier-multiple)
  bounds the sum of direction degree and differential rank-drop degree
  by three in the sole-support lane. Compute these on actual remaining
  carriers; a polarization alone does not determine them.
- **First test.** On an actual degree-five nonnormal model outside
  those two excluded classes, determine the possible local Cartier
  indices and full marked inverse and conductor schemes. Separate
  a numerical multiple, a Cartier multiple, and a section that
  is constant along the required conductor identifications.
- **Decision.** A uniform failure of supports or descent here would
  complete a substantial nonnormal lane in every mate degree. A
  model surviving these tests should become a construction target,
  not be treated as an equation. Do not report a new general minimum
  defining degree without the separate normal cases.

### KG07. The genuine sextic frontier

- **Known.** Proper cubic-contact sextic pencils exist in the three
  surviving primitive triple orbits under the general-pencil ADE
  hypothesis. With a first-order member and dependent quadric
  restrictions the sharp generic length is five, not nine. There
  is an exact proper-pencil Chow criterion; a separate normal
  cyclic-cover argument supplies necessary invariants, not a contradiction.
  [ADE contact gate](../../arguments/carriers/sextic_ade_reduction.md#sharp-length-five-for-pencils-with-a-quadric-divisible-member)
  · [Actual sextic incidence](../supported-generator-incidence/index.md#reconciled-fixed-degree-decision-target)
  · [Normal cover](../../arguments/carriers/sextic_pair_reduction.md).
  The [intrinsic source and determinant argument](../../arguments/carriers/sextic_triple_intrinsic_contact.md)
  now explains the complete source dimensions, restricted contact images
  and first-determinant span in this sector. It gives source dimensions
  in every degree at least four and full determinant image for
  \(a,b\ge5\), \(a+b\ge11\), through the three specified triples.
  The equal-quintic corner has a six-jet interpolation gap in the
  geometric proof, separate from KG07's sextic higher-contact question.
  This settles the source/determinant explanation, while decomposable
  proper pencils satisfying the later contact equations remain the gate.
  It does not classify all higher-degree pairs through the curve.
- **First test.** In one named orbit take the full actual sextic
  source with independent quadric restrictions. Express a higher
  normal contact obstruction on the proper-pencil locus that distinguishes
  the length-nine target from the known cubic-contact examples.
  Keep special strata and all actual source directions; a generic rank
  or the dependent-restriction case does not decide this locus.
- **Decision.** A geometric exclusion or actual supported pencil is
  significant. One orbit does not cover the other orbits or all
  sextic pairs; a conclusion outside ADE needs a separate coverage
  argument. The conditional \((6,16)\) incidence is not \((6,6)\).

### KG08. The entire quadratic-root obstruction locus

- **Known.** The first and second obstruction maps impose different
  lifting conditions. The sparse dual pairing excludes a specified seed,
  not the whole smooth first-compatible locus. For a surviving root,
  actual cubic source compatibility, full-root torsion, and properness
  are additional gates. Positive octic first compatibility can coexist
  with residual degree 32.
  [Second obstruction](../../arguments/spectral/quadratic_root_second_obstruction.md)
  · [Actual lift frontiers](../../frameworks/spectral-roots/open_root_lifts.md)
  · [Octic control](../../arguments/spectral/actual_octic_root_lift_comparison.md).
- **Scope sharpened.** The actual elliptic conormal pencil realizes a
  precise spectral line-bundle comparison in its separate family;
  neither torsion nor coverage of the general smooth quadratic-root
  incidence follows.
- **First test.** Characterize the zero scheme of the second dual
  pairing on the smooth first-compatibility locus, retaining all
  pairings and rank-drop strata. If it is nonempty, intersect it
  with the actual embedded-source condition rather than interpreting a
  point of the local locus as an equation. The nonsaturated moving relation
  needs a separate test retaining its divisor twist; the known quadratic
  gap budget does not bound all such contacts.
- **Decision.** Emptiness under the stated root-to-pair bridge excludes
  that smooth quadratic-root sector, not arbitrary normal roots.
  A surviving actual source gives a family for properness and
  residual testing, not automatic sole support.

### KG09. A degree-uniform common-ancestor obstruction

- **Known.** R-0071 reduces a particular quartic two-target question to a
  full multiplication tensor; the surviving linear directions lie on a
  line or a degree-twelve curve. The #159 length-21 fat-point explanation
  concerns the constant rank-drop scheme, not this remainder. A
  quartic exclusion alone does not prove non-quasi-cyclicity of the
  full module.
  [Current finite remainder](../../frameworks/local-cohomology/open_quartic_ancestors.md)
  · [R-0071 proof owner](../../results/quartic_ancestor_direction_reduction.md).
- **Checked comparison.** The [dual-persistence lemma](../../arguments/local-cohomology/polynomial_duals_and_affine_pencils.md#what-persistence-of-a-two-target-dual-actually-requires) identifies the exact excess-intersection condition for changing actual multiplication sources, and a DVR Tor module for specialized duals that do not lift regularly. Fixed-source re-presentation is separated from enlargement of degrees or ancestors. These standard comparison arguments do not establish the needed all-degree maps or decide the remaining incidence.
- **Conductor limitation.** The [separated-cover conductor quotient](../../arguments/linkage/endpoint_lattice_capacity.md#fixed-local-cohomology-targets-and-what-they-cannot-see)
  kills the two fixed socle targets. Transfer must preserve the actual
  multiplication image and values; the first quadric shift still has
  five source directions to evaluate.
- **Next test.** Find a principal-parts or duality formulation of a
  covector separating the two targets on the remaining line and
  curve, including lower corrections and ambient coprimality. Ask
  explicitly whether it is compatible with the maps between orders
  and with higher-degree actual multipliers.
- **Decision.** A proof on this finite source is useful as a test
  of the mechanism. Only persistence through the full direct system
  and the needed incidence bridge would give the general payoff.
  A new rank certificate with no such interpretation is a lower
  priority than the bridge.

### KG10. Arithmetic tests that survive changing the equations

- **Known.** Supported examples exist in every positive characteristic.
  The prescribed quartic lifting obstructions concern specified families;
  some actual traits carry a nonzero endpoint defect. Effective transfer
  is conditional at unrestricted degrees and does not classify reductions
  of arbitrary hypothetical characteristic-zero pairs.
  [Arithmetic lifting interfaces](../../frameworks/arithmetic-supported-lifts/index.md)
  · [Bounded-degree transfer](../../arguments/arithmetic/effective_characteristic_transfer.md).
- **Sweep restriction.** Compatible actual endpoint lattices give
  a [specialization lower bound on generic conductor length](../../arguments/linkage/endpoint_lattice_capacity.md#arithmetic-control-and-comparison-of-traits),
  not the generic upper bound needed for a contradiction. This is not
  the lower-root endpoint defect.
- **First test.** For a specified powered source, construct the
  comparison predicted for an actual supported trait between its
  endpoint defect and the full conductor or annihilator. Start with
  an explicit control where both sides are available. Then test
  whether the comparison retains the endpoint algebra and is intrinsic
  under changing the degree-labeled presentation. The prescribed
  supported trait itself is not assumed to exist.
- **Decision.** A presentation-independent obstruction plus a coverage
  theorem for reductions would be meaningful. A stronger nonlift
  for just the prescribed source still says nothing about unrelated
  characteristic-zero pairs.

### Cross-framework reassessment

The [actual-pair attachment comparison](../../arguments/local-cohomology/actual_pair_coregularity.md#actual-attachment-equation-modules-are-the-dual-annihilator-layers) closes the local duality part of KG09: constrain the first attachment quotient by the actual homogeneous source, rather than seek a direct higher-local-cohomology map from a module already supported on the curve. The [toric primary calculation](../../arguments/torus/fixed_carrier_chow_arrangements.md#all-order-primary-structure-and-attachment-on-the-classified-carrier) gives an all-order calibration for KG02 on the already classified carrier; new work must change the carrier or actual equation incidence. For KG03, reduced attachment and full thick attachment can move in opposite directions. For KG04, [complementary-layer defects](../../arguments/residuals/layerwise_attachment_and_triples.md#layerwise-attachment-duality-on-a-non-gorenstein-primary-component) and [signed interior transfer](../../arguments/residuals/first_graph_finite_transfer.md#signed-finite-transfer-throughout-the-interior-equality-boundary) give concrete lower bounds and a canonical ideal target, subject to actual-primary hypotheses. Prioritize new constraints on these shared targets, not additional isolated sextic exclusions. Revisit rankings after independent review.

### Further source-first refinement

The [finite-image border-product gate](../../arguments/residuals/marked_line_local_geometry.md#finite-index-rigidity-of-higher-marked-jets)
is an exact local complement to
the determinant and resultant tests:
on the primitive marked edge its
correct index comes from the actual
finite modification, while extra
products can violate the image-algebra
condition. For \(q\ge3\) the first
base jet of its smooth equation has
only the permitted \(xv\) term modulo
\(v^q\); endpoint line contact adds
a second-jet coefficient. This is
currently conditional on marked
primitivity and does not affect the
still-open nonprimitive mixed sextic
row. It gives a narrow but *mechanism-level*
test for actual source coverage.

The [R0019 residual-corrected extension](../../arguments/normal-geometry/actual_equation_filtration.md#residual-corrected-r0019-and-the-actual-equation-source)
is independently calibrated by the
[explicit \((4,6)\) non-lci triple](../../arguments/torus/fixed_carrier_chow_arrangements.md#an-actual-non-lci-curvilinear-triple-the-conormal-torsion-is-visible).
The serious remaining general challenge
is a constraint on the \(Q_1\) attachment
quotient *from* the actual homogeneous
source: a positive complement-layer
defect is already sufficient for
some actual residual, but no theorem
forces one in all degree pairs.
Treat the toric example as a
hypothesis test, not a basis for
a universal monotonicity claim.

The [BF triple and actual-pair attachment TR1--TR4](../../arguments/residuals/layerwise_attachment_and_triples.md#triples-the-full-attachment-has-only-two-independent-divisors) is a precise model for the sought general synthesis in KG03/KG04/KG09: one classical local presentation plus the *actual equation source* identifies the intrinsic multiplication divisor, the primary conormal torsion, the reduced attachment and every thick attachment layer through only two divisors \(\tau,\eta\). In the actual \((4,6)\) test \(\tau=2p_0\), \(\eta=5p_0+9p_\infty\), and full attachment has length 46. A next all-order argument would have to show which further syzygy/Fitting data are indispensable at multiplicity four and above, rather than extrapolate the triple identity. The linked Bănică–Forster fourth-order calculation already supplies the first boundary: an lci quadruple can have zero conormal torsion while both multiplication divisors are nonzero. Higher-order work must retain independent multiplication and saturated-syzygy/Fitting data, and compare any proposed new formula with the applicable higher-multiplicity classifications. No new experiment is justified just to reproduce another triple example.

## Current choice and reassessment

The sole current research objective is the universal first-moment conjecture, \(M_1=0\) for the entire translated-cycle locus of actual proper homogeneous pairs in characteristic zero. Within the birational geometry of the moduli and their forgetful maps, the leading question is what the actual equation families force on their weighted Chow images. The prior task comparisons below are retained as mathematical resources; they do not authorize independent work on other lanes.

**Logical target.** In the [proof-boundary notation](../../arguments/torus/universal_first_moment_proof_boundary.md#target-and-proved-coverage), prove \(R_{a,b}\subseteq V(M_1)\) for every degree pair; no converse or equality is sought. For the fixed \(C\), a hypothetical sole-supported CI has cycle \(m[C]\) and \(M_1=m\ne0\), giving the intended contradiction. A balanced cycle without a CI realization, further necessary equations on the image, or failure of a proposed smoothing does not refute UM1. Complete image descriptions, sufficient realization criteria and universal smoothing are auxiliary questions, not missing parts of this proof obligation. Bound any such exploration by the understanding it could supply.

**Parked: the one-quadric locus.** Its moment is already determined
(\(M_1=mq\ne0\) for a nonzero common mark). The unknown is whether an
actual CI lands there. The [smooth/nodal ruling exclusion](../../arguments/carriers/quadric_rulings_and_nodal_carriers.md)
and [crossed-branch controls](../../arguments/torus/crossed_endpoint_residue_geometry.md)
remain available at their proved scope, but neither a wider carrier
case list nor a separate common-singularity probe is an active task.
Computing the same moment or testing transfer of an unspecified
section would not constrain the actual image.

**Closed: smoothing the given embedded source from reduced translates.**
The [closed sign fixed locus](../../arguments/torus/actual_ci_chow_deformation_geometry.md#embedded-smoothing-from-reduced-translated-arrangements-is-closed)
contains every embedded limit of reduced translated arrangements.
In particular it misses the balanced non-invariant sheared \((8,8)\)
sources. Do not test universal embedded smoothing as a route to UM1.
This leaves open the distinct question of closure of reduced images
in Chow space, which need not lift back to the given embedded scheme.

### The current Chow question

**Test the first coefficient on exact source incidence.** Start
with actual homogeneous CI sources. The question is whether the first
coefficient vanishes on their entire translated-cycle incidence. Let \(\mathcal U_{a,b}\) be the proper CI-ideal source,
\(\chi_{a,b}\) its Chow map, and \(\mathcal C_m^{\rm tr}\) the
entire translated-cycle locus. The controlling space is
\[
 \mathcal T_{a,b}
   =\bigl(\chi_{a,b}^{-1}(\mathcal C_m^{\rm tr})\bigr)_{\rm red},
 \qquad ab=4m.
\]
The global source retains the same degree-labelled equations in every
projective slice, the polarized Koszul resolution, and the requirement
that the mate be one global Cartier section on its actual carrier.
The whole-cycle condition excludes all residual curve components.
These constraints act together in \(\mathcal T_{a,b}\), whereas
fiberwise duality or a fixed-cycle degeneration can forget that coupling.
As the carrier varies, what part of the divisor relation cut out by
the mate survives on the marked spectral cusp, with all the actual
intersection multiplicities? [The spectral plane-section question](../../literature/cuspidal_periods_relative_classes.md#open-question-on-recovering-a-spectral-plane-section)

The [geometric synthesis](../../arguments/torus/geometry_of_translated_intersections.md)
identifies what an actual source would have to provide. The effective
Cartier criterion on the intermediate surface and the separator on
the two endpoint planes give concrete forms of the same conclusion.
In the known carrier cases, the mate supplies a regular section
before its boundary coefficient is read. In the successful sign
link, the two plane cuts on an auxiliary residual coincide as
divisors, and their ratio identifies the marked classes. Look for
an analogous geometric relation imposed across slices by one actual
pair. The fixed-carrier Cartier/Hodge criteria handle a specified
carrier's mate problem and provide exact input where their
hypotheses hold.

The [integrated transfer comparison](../../arguments/torus/actual_pair_to_chow_transfers.md) now has an exact first-link step. [Every split can be linked inside a given CI](../../arguments/torus/spectral_subcycle_linkage.md#deletion-inside-a-specified-actual-complete-intersection), and the strict graph preserves both colons. A linked dualizing section survives exactly in the conductor submodule, so matching colons or their lengths is insufficient. A [family of actual fixed-carrier sources](../../arguments/torus/spectral_subcycle_linkage.md#the-discrepancy-can-occur-over-a-family-of-actual-proper-pairs) has compatible original linkage but a punctual error on its flat canonical factor images, even with Cartier total image. These are transfer criteria for a section supplied by an independent argument, not a new source constraint; no conductor calculation or second-link construction is queued on that basis alone.

The [moving-cut comparison](../../arguments/torus/quadric_pencil_endpoint_residues.md#the-cuts-with-one-sided-extension-are-the-zeros-of-a-log-differential)
formulates the same source question on the pencil. The spectral log
differential locates the cuts admitting the separator, and the actual
equations must explain why the distinguished cut is among them. The
[marked conductor diagram](../../arguments/torus/tropical_thickenings_and_endpoint_duality.md#functions-marked-actions-and-tangent-data-in-the-gluing-diagram)
specifies what an upstairs action would have to preserve at the physical
ends. The spectral compactifications describe the marked target and its
boundary. The source comparison still needs the endpoint gluing and its
operators.

The [actual source differential](../../arguments/torus/actual_ci_chow_deformation_geometry.md)
shows that two embedded sources over the same paired Chow point
have different Chow differentials in the ambient CI space. Its
distinguishing direction exits the exact translated incidence. Use
that result to test whether a proposed map forgets essential source
data. An investigation of the realization image
itself should explain how the marked scheme restricts the
integrable directions on generically repeated components, or
how an actual specialization transfers a vanishing condition to
the component. A computation within a fixed cycle already has the
coefficient fixed, and another computation of unrestricted
tangents adds evidence only if it distinguishes a constraint on
the exact translated incidence.

**Preceding boundary investigation (November 30).** Following the research lead's
correction, this investigation pursued **deformation to invariant ideals**, without requiring
the original source to be invariant or the limit to remain a CI.
The [fixed-Chow boundary formulation](../../arguments/torus/chow_source_parameter_geometry.md#deforming-to-an-invariant-boundary-and-preserving-the-coefficient)
preserves the entire cycle and \(h_1\). The existing ACM parity
theorem applies to an invariant pure hull; the newly resolved
[full \((8,8)\) limit](../../arguments/torus/chow_spectral_directional_filtration.md#an-actual-boundary-with-an-acm-pure-hull)
has a length-128 embedded correction and an ACM \((4,16)\) pure
hull. The remaining conceptual question is the contribution of
mixed-sign section defects compatible with an actual CI origin.
The exact source-specialization maps already exist; automatic
vanishing of that contribution does not. The bounded comparisons below
inform the reassessment above; the earlier task comparisons remain resources rather
than a requirement to reopen coefficient or conductor calculations.

**Boundary follow-through.** The
[head comparison](../../arguments/normal-geometry/source_specialization_and_linkage.md#the-section-defect-head-survives-endpoint-removal)
now proves that endpoint removal does not change the Rao \(B\)-head;
for a saturated full graded fiber it identifies that head with twisted
parameter torsion in the actual family. The
[free multiplication filtration criterion](../../arguments/torus/chow_section_parity_defect.md#4-a-multiplication-filtration-is-sufficient)
allows nonzero Rao defect and opposite signs in equal degrees if those
signs lie in separate operator-stable layers. Its strictness witness
is pure and non-ACM but cannot come from a degree-64 CI boundary.
The [symmetric AS7 probe](../../arguments/torus/chow_spectral_directional_filtration.md#a-further-actual-source-test)
has both pure hulls ACM. The [selected-block construction](../../arguments/torus/intrinsic_limits_linked_rao_defects.md)
gives actual sources whose two pure hulls are both non-ACM. The subsequent source comparison proves that
[pulling back the Rao filtration](../../arguments/normal-geometry/source_specialization_and_linkage.md#why-lifting-the-rao-filtration-cannot-give-a-free-flag)
cannot supply a free flag: proper preimages have full rank and nonzero
finite quotient, and reflexive saturation erases them. A different
flag only [modulo the square of the base ideal](../../arguments/torus/chow_section_parity_defect.md#5-only-the-first-order-pairing-needs-to-vanish)
would suffice, but the needed scalar conclusion is weaker still:
the two trace cross-pairings must agree. This expresses the known
moment detector and adds no automatic cancellation from CI origin.

The [flat transform of the actual degeneration](../../arguments/torus/chow_hilbert_source_geometry.md#5-a-flat-transform-retaining-the-actual-degeneration)
is a positive replacement for demanding ACMness: on a proper modified
base it is finite flat, generated by the original \(x,y\), and equal
to the pullback of the full Rees algebra modulo parameter torsion.
Its two-form still equals \(2M_1\rho_B^*(dz\wedge dw)\).
Exceptional vanishing is automatic and does not force \(M_1=0\).
The bounded comparison stops at the missing source-derived cancellation;
it does not make a global free flag, one ACM hull, or a further expansion
of the same pairing into prerequisites or automatic follow-up tasks.
Further work needs a new compatibility from the actual two-equation
family, or a distinct geometric question with a stated expected gain.

**Marked-source follow-through.** Review of the existing Koszul, residue,
contact and degeneration owners preceded the
[flat-transform duality test](../../arguments/torus/chow_flat_transform_marked_duality.md).
The actual equations determine a regular inverse-duality map of fixed
degree and character. On the smallest exceptional quartic control its
degeneration is a loss of the retained presentation, although the actual
flat algebra at the strict central generic point is still CI. The
marked residue pole and Jacobian zero cancel exactly. The entire
weighted residue functional is nonzero even though its value at the
unit is zero. Thus neither an extra numerator order nor vanishing of
that whole functional is a valid replacement target. This completes
the bounded test of automatic residue extension and determinant orders;
do not enqueue larger pairing matrices or further pole calculations
without a distinct source-dependent geometric reason. UM1 remains the
necessary scalar implication, with unchanged universal coverage.

Use the homogeneous Chow form as coordinates, with component products on the marked space and the full paired coefficient presentation on cycles. The binary spectral form \(\mathcal H_\sigma=\prod_i(v_iA-u_iB)^{n_i}\) is a projection. Its distinguished coefficient is \(h_1=[A^{m-1}B]\mathcal H_\sigma\); on the translated interior \(M_1=-h_1/h_0\). Study the induced torus action on Chow forms where its geometric structure is relevant; do not maintain transverse torus coordinates as a parallel description. Start from [F-0010](../../frameworks/chow-realization/index.md#current-research-direction), [marked forgetful geometry](../../arguments/torus/marked_arrangement_forgetful_geometry.md), [marked boundary](../../arguments/torus/marked_chow_configuration_boundary.md) and [relative projectivities](../../arguments/torus/transverse_chow_product_models.md#relative-projectivities-and-moving-joining-line-surfaces).

In characteristic zero, the [cycle product isomorphism](../../arguments/torus/marked_chow_configuration_boundary.md#the-product-chow-image-is-the-symmetric-power) identifies the full Chow cycle base with \(\operatorname{Sym}^m S\), including repeated and toric boundary factors. Its plane-section inverse recovers cycle parameters. A comparison with actual source spaces can now use the symmetric-power local rings directly, including along the collision strata.

Study the marked and unmarked configuration spaces, the images and fibers of factor-deletion maps and subcycle correspondences, and compatible birational models, including collision strata. Ask what the actual two-equation source forces on the distinguished coefficient, and which information these maps retain or lose. The reduced quartic models are established controls; vanishing for arbitrary repeated-cycle actual CI presentations remains unresolved. Recovering the full realization locus is not required. Do not assume that deletion preserves CI realizability or that a compactification of cycles supplies a family of actual embedded CIs. Seek structural explanations and use existing moduli theory before inventing new constructions.

**Stopping decision (30 November, homogeneous endpoint conversation).** The [conversation coverage map](../../arguments/torus/chow_homogeneous_endpoint_conversation_coverage.md) records the endpoint and corner-conductor calculations and why further calculations of that kind are parked. Plane liaison, joint recovery on the two-line blowup, the actual Sylvester quotient, ideal cores, and the universal spectral corner conductor give precise source-to-cycle comparisons. The final dualizing-frame identity is ordinary adjunction; the exact logarithmic descent criterion is again equivalent to the existing separate-residue condition \(h_1=0\), without a new mechanism forcing it. Do not continue calculating conductor layers, splitting types, or numerical bounds merely to elaborate this same condition. Return to the actual Chow realization locus and its forgetful maps; draw on these tools only when a concrete geometric question warrants them. Independent correctness review reconstructed the source-recovery and core applications; the actual cyclicity hypotheses and the absence of a universal joint-recovery or vanishing theorem are retained.

### General geometric program and useful examples within KG02

The aim is a structural understanding of the moduli and their maps, guided by existing geometry and the UM1 conjecture:

- **Moduli:** Identify the natural marked and unmarked spaces of Chow polynomials, their product images and normalizations, and their relations to established configuration and moduli spaces. Understand what the ambient spaces parametrize and what their boundaries mean.
- **Forgetful maps:** Study their images, fibers, birational properties, exceptional loci and compatibility, including the difference between marked deletion and unmarked subcycle correspondences. Use established moduli theory to identify general mechanisms and which features require additional data.
- **Necessary constraints from actual CIs:** Understand how the actual two-equation source constrains the first coefficient, including on repeated cycles, and how those constraints interact with the maps above. Full image classification or sufficiency of the constraints is not required. Intermediate geometry remains valuable without immediately proving vanishing.

The [classical Chow restriction and spectral geometry](../../arguments/torus/chow_section_spectral_geometry.md) gives a particularly direct organizing model: the residual plane zero-cycle Chow form recovers the arrangement, and projection of its points yields the spectral polynomial. On the centered locus, spectral completion constrains each forgetful fiber to a distinguished carrier quadric, not a unique full Chow factor. Ask which source constraints explain this first-coefficient relation; additional equations may illuminate that geometry without becoming targets for a complete realization criterion. Fulton–MacPherson can carry distinct-translate geometry across collisions, but the full fixed-degree reduced-CI Chow closure does not contain every actual repeated-cycle realization: the [exceptional (4,4) cycle](../../arguments/torus/quartic_hilbert_chow_limits.md#chow-closure-and-full-opposite-limits) already lies outside it. Containment after spectral projection is a separate unresolved question, and the [quartic-mate degree tests](../../arguments/torus/spectral_closure_degree_tests.md) show that invariant spectral closure is a stronger target than UM1 for (4,b), b>4. The centered condition holds on finite spectral limits of reduced CIs, but proving every actual spectrum arises that way is only one possible route to vanishing. Failure of that route would leave the necessary-condition conjecture open.

These are connected questions, not a prescribed sequence of tasks or a demand for a complete general theory before using examples. Choose particular families, computations or examples when they illuminate the geometry, suggest a general statement, distinguish possible models or test a proposed construction. A genuinely new phenomenon in an example can be a reason to pursue it. Feed what is learned back into the structural questions; do not classify multiplicity partitions for their own sake.

Several existing examples have specific roles in this program. The partial \((2,1,1)\) collision in the centered quartic family in the [marked arrangement account](../../arguments/torus/marked_arrangement_forgetful_geometry.md) provides a known actual embedded CI family against which one can compare the behavior of proper-subset evaluation kernels and forgetful maps. Its value is to clarify the relation between extension of the marked Chow model and extension of embedded realization data: the subset kernels need not extend by the rules for the full CI. It is a useful example if that comparison would reveal the general behavior or identify missing hypotheses, not a designated first task. The [spectral origin-forgetting example](../../arguments/torus/marked_arrangement_forgetful_geometry.md#forgetting-the-spectral-origin) exhibits a positive-dimensional boundary fiber and can guide the study of exceptional loci. The [moving joining-axis limit](../../arguments/torus/transverse_chow_product_models.md#relative-projectivities-and-moving-joining-line-surfaces) shows why degeneration paths or framing can matter for restricted Chow divisors. The [boundary factor recovery](../../arguments/torus/marked_chow_configuration_boundary.md#geometric-recovery-of-boundary-factors) separates geometric uniqueness of factors from the scheme-theoretic properties of the product map.

Select and reassess the next investigation by its expected contribution to the general questions, including insights that arise from examples; no fixed example order or classification program is imposed.

The leading comparison asks which constraints from the actual two-equation
source force weighted first-moment vanishing on collision strata, and what
marked support-block forgetful maps reveal about them. It does not ask for a
classification of the actual paired-Chow image. Distinct spectra already
satisfy UM1. Residual speciality covers collision excess at most \(e\)
when \(4b\ge7e+8\), including \(e=4\) for \(b\ge9\). The remaining
vanishing question concerns the deeper collision strata.
The known symmetric-power cycle base removes the normalization-only question;
it does not recover actual CI presentations over its singular strata.
The [spectral closure degree tests](../../arguments/torus/spectral_closure_degree_tests.md)
further distinguish the reduced/invariant \((4,b)\) spectral closure from
the balanced locus when \(b>4\). That stronger closure question cannot be
identified with UM1, and no balanced non-invariant counterexample in those
degrees is claimed.

**Two-question reassessment (November 30; independently reviewed).** The
[actual-source probe](../../arguments/torus/actual_ci_chow_deformation_geometry.md)
establishes different full CI-to-Chow differential images over the same
repeated cycle, using a homogeneous perturbation. It also proves that this
direction leaves the exact translated incidence and that first-moment
variation has zero linear term and an explicit possible quadratic term
at the displayed zero-first-layer sources. The
[opposite-endpoint probe](../../arguments/torus/opposite_endpoint_moment_compatibility.md)
factors the missing-coefficient determinant into moment and cyclicity;
its rank loss alone cannot force balance on noncyclic algebras. An
independently constructed depressed divisor with proportional actual root
lengths would suffice, without requiring a full classification or uniform
module flatness. Neither probe enlarges unconditional UM1 coverage.

**Current question.** What relation between the moving equations and the
marked Chow factors explains the first coefficient? A generic relation
extends throughout its incidence component by the closed condition
\(h_1=0\). Components with generically repeated support need their own
argument. The [source and Chow synthesis](../../arguments/torus/chow_source_compatibility_synthesis.md)
identifies the same question in three forms: the Hamiltonian direction
on paired Chow configurations, the marked linkage-to-jet map, and descent
of the weighted spectral determinant. These descriptions guide comparison
of the maps furnished by the original equations.

The [relative collision theorem](../../arguments/torus/relative_chow_source_jets.md)
shows that the first projection-normal layer of the sign-invariant support
quotient commutes with base change. The induced nilradical jet image can
lose classes through Tor. Passing from the flat support to the special
fiber's own reduction can add a different layer. The
[actual quartic collision](../../arguments/torus/relative_chow_collision_control.md)
identifies that layer by linkage and the marked branch map. It contributes
a new quintic jet and restores the missing spectral weight, while the
actual equation jets specialize without correction. The source stays
inside the proper finite-flat CI locus. This comparison distinguishes the
two support extensions in an actual collision. The exact incidence still
includes components with generically repeated support.

**What the new source geometry settles.** For simple and double sources,
the [global conormal incidence](../../arguments/torus/marked_pairing_rao_socle.md#the-conormal-incidence-of-actual-simple-and-double-sources)
uses the same two equations as the marked Rao pairing. The wedge of their
normal derivatives vanishes along each marked double, and degree exhaustion
fixes the multiplicities. At a double the normal rank is one, so the pure
double comes from the unique common point on the exceptional normal line.
The conormal description supplies the global incidence. The
[residual-line comparison](../../arguments/torus/marked_pairing_rao_socle.md#a-residual-cut-by-the-projection-line-forces-a-cyclic-pair)
supplies vanishing for every such source with smaller degree \(a\) and
mate degree \(b\ge 2a-2\). For a coprime sign-conjugate pair
\((F,\tau F)\), its residual to the whole reduced support meets the
disjoint projection line in length \(a\). At equality it has degree
\(a\), so two general planes through the line cut the same scheme.
The ratio of the plane equations then controls both marked Rao classes
through the two liaison identifications. One class vanishes or both
belong to one cyclic submodule. Factor additivity covers reducible lower equations.

The [quintic support bound](../../arguments/torus/chow_source_parameter_geometry.md#a-quintic-generator-can-contain-at-most-four-supports)
excludes the simple/double locus in lower degree five, including
the previously contemplated five-double \((5,8)\) equality case.
The broader residual-line comparison applies in its stated range.
The
[quartic three-support theorem](../../results/quartic_three_support_vanishing.md)
covers any multiplicities with at least three quartic supports, and the
[cubic continuation](../../arguments/torus/chow_realization_moment_separation.md#multiple-supports-in-every-mate-degree)
keeps its all-mate scope. For the remaining simple/double question,
\(a\ge6\) and \(a\le b\le2a-3\), before the other covered classes are removed.

The [complete-family comparison](../../arguments/torus/chow_source_parameter_geometry.md#what-a-complete-moving-pencil-forces-on-every-mate)
also explains the geometry of known realizations. A nonconstant complete
unequal-degree family at fixed Chow has a negative higher dual-generator
degree. The scheme base of the lower span is the common scheme
intersection of the family. When that span is a pencil, division by
its exceptional Cartier divisor forces \(b=ka\) and ideals
\((F,H^k)\) in the pencil. For a moving quartic with four supports two
intrinsic translates give such a pencil. The
[complete all-double comparison](../../arguments/torus/chow_source_parameter_geometry.md#extracting-a-square-from-a-complete-all-double-family)
gives a separate square construction at \(b=2a-2\) under its stated
hypotheses. This explains
the reduced CI on that support in addition to its vanishing. Completeness
of a source orbit remains a separate geometric condition.

**Lead source comparison on the cuspidal cubic.** Start from an
actual proper pair and its weighted spectral divisor \(D\). The
question is what the same two equations force on \(D\) that puts
it in \(|mO|\) on the [marked spectral cubic](../../literature/cuspidal_periods_relative_classes.md#the-spectral-cusp-and-its-boundary-class).
The [plane-section formulation](../../literature/cuspidal_periods_relative_classes.md#open-question-on-recovering-a-spectral-plane-section)
requires contact orders at repeated marks. Compare how the actual
second equation enters in two settings. On the fixed cubic in type
\((3,4)\) it restricts to a line section. On the normalized invariant
quartic chart, the allowed weight-\(3d\), degree-\(d\) mates are
exactly the zero locus of a carrier-dependent generalized Jacobian class.
The first condition of that class is descent to the ordinary cusp.
This suggests looking for the common consequence of such relations as
the carrier varies. The map from a general pair remains open.
[The quartic mate calculation](../dec01-cuspidal-family/relative-conductor-realization-audit.md#4-actual-quartic-carrier-why-the-relative-zero-is-the-mate-fiber)

In the [nodal line comparison](../../arguments/torus/elliptic_line_and_translated_quartics.md#what-the-residual-line-tells-us),
the residual cycle stays \(8L\) while the translated part has moment
\(-\delta\). Any explanation through that boundary must retain how the
equations meet it. In the [two-block tangent test](../../literature/cuspidal_periods_relative_classes.md#a-conic-and-a-secant-give-the-mixed-profile-a-tangent-test),
the actual once-link singles out the doubled block. The source
identity that would force the tangent incidence there is open.

The [pole and coalescing modulus](../../arguments/torus/spectral_cusp_pole_and_addition.md)
identify what must survive in the actual norm: its identity in the
rank-two conductor quotient. With one spectral mark fixed, a
nonempty fixed spectrum cannot give a torsion section through
coalescence. With two moving marks, a [non-diagonal equal-norm branch](../../arguments/torus/framed_norm_torsion_coalescence.md)
exists exactly when the actual norm ramifies at infinity. These
characterize the requisite class.

The [moving-cut comparison](../../arguments/torus/spectral_cusp_pencil_descent.md)
and [ramified determinant](../../arguments/torus/ramified_slice_norm_and_endpoint_divisors.md)
separate the aggregate norm from fixed-point corrections.
The [separated weighted cuts](../../arguments/torus/separated_longitudinal_cusp_cut.md)
push to the same \(D\) and recover its class only with the frames
on the original scheme. The [two-endpoint contraction](../../arguments/torus/spectral_cusp_endpoint_contraction.md)
has its own contact divisor. The [first-order shear](../../arguments/torus/factorable_frame_shear.md)
excludes flat transport by changing a single factor. These
comparisons isolate the information a map from the actual
equations must retain.

The [original embedded cuts](../../arguments/torus/two_endpoint_cut_frames.md)
determine the common mixed residue. One-end scaling, [joint endpoint
exchange](../../arguments/torus/matched_endpoint_exchange.md) and
[middle-coordinate reflection](../../arguments/torus/framed_cusp_middle_reflection.md)
force cancellation under their respective symmetry hypotheses.
[Local framed reflection](../../arguments/torus/nilpotent_endpoint_reflections.md)
can work at a single endpoint to first order, but balanced actual
pairs can lack even a bare lift. The [mixed Jacobian transfer](../../arguments/torus/endpoint_jacobian_transfer.md)
forces cancellation in the nonreflecting control by uniform
multiplicity and residue duality. The [paired conormal
refinement](../../arguments/torus/paired_conormal_endpoint_separation.md)
gives the uniform sufficient bound \(4b\ge 7e+8\) at spectral
collision excess at most \(e\), and [tilted jets](../../arguments/torus/tilted_endpoint_conormal_jets.md)
extend specified residual cases. [Eigen-cut precision](../../arguments/torus/intrinsic_eigen_cut_precision.md)
improves jet determination in the intrinsic eigenframe. General
cuts still lack a source relation that forces the common residue
to vanish.

The structural comparison is between the
[actual graph order](../../arguments/torus/marked_cusp_trace_modules.md#the-marked-trace-at-one-endpoint)
and the
[full attachments on used quadrics](../../arguments/torus/quadric_higher_order_attachment.md#the-all-order-attachment-relation).
Look for a map of the marked objects from the same equations before
taking their traces. A useful map must explain how the global
ambient sections constrain their simultaneous restrictions as
the quadric and its marked factors move. Local attachment schemes
can have those types at arbitrary positions on a relative pencil.
Ordinary normalization pullback can cancel the first jet with
torsion, and a strict graph gap of constant length can carry a
varying trace. These give concrete ways to check what a proposed
map retains. The [unequal collision](../../arguments/torus/marked_cusp_trace_modules.md#fixed-chow-fiber-powered-equations-and-nonfree-summands)
is useful when testing a map that ought to retain the terms lost
by reduction. The comparison has substance when it determines
an ambient relation or explains why the relevant extension map
fails. Recovery of the known determinant or of an attachment
length settles neither question.
[Arbitrary positions with fixed local attachment types](../../arguments/torus/quadric_attachment_positions.md#the-ambient-source-imposes-the-positional-relation)

The [exact crossed-parity incidence](../../arguments/torus/sign_source_controls.md#exact-translated-cycle-incidence-in-the-parity-family)
gives a complementary source check. At nonzero moment, each curve
component of translated parameters is a whole fixed-Chow hyperbola
and forces an actual balanced subcycle. Without a balanced subcycle
the reduced parameter locus is finite. For hypothetical sole support
all such parameters are on \(st=1\), with at most \(a+b\) values.
A moving reduced probe for such sources needs changes to the
equation rows beyond independent parity rescaling. The bounded
cusp comparison above can test a different source map by checking
the marked residual attachments before taking traces.

**Bounded diagnostic for the sign link.** Ask how the sign-conjugate
link changes when its residual degree first exceeds the line-cut length.
The \((6,8)\) simple/double profile with seven distinct supports
has five doubles and two simple supports. Its original residual
to the reduced support is the reduced union of the five doubles.
The [two-line endpoint separators](../../arguments/torus/paired_conormal_endpoint_separation.md#five-reduced-residual-branches-in-type-68)
cover the locus where neither endpoint has four collinear doubled
marks. Start the diagnostic only where at least one endpoint has
four collinear doubled marks and the other vanishing criteria
leave the case open. Realization there is unverified.

After the sign-eigen and cubic-factor cases, the remaining source
would have integral \(F\) and a coprime auxiliary pair \((F,\tau F)\).
The auxiliary pure residual \(R\) has degree eight and meets the
projection line \(L\) in length six. The [plane-cut parity calculation](../../arguments/torus/marked_pairing_rao_socle.md#the-auxiliary-plane-cut-dichotomy)
gives two cases. If the general fiber off \(L\) has length two, the
line section is Cartier and the ratio of general planes is a unit
along \(L\). If the general fiber is empty, both excess units lie at
one binary root. The line section is non-Cartier and the plane ratio
fails to be regular there.

The [small-excess bound](../../arguments/torus/marked_pairing_rao_socle.md#a-small-excess-controls-the-conjugate-normal-directions)
already gives independent generic normal directions for \(F,\tau F\)
on all seven curves, since a shared translated component would cost
four units of excess. Thus \(J:\tau F=J:I_Y\) in the original CI.
The comparison can use this explicit once-residual ideal, while
retaining the possible failure of \(\overline{\tau F}\) to generate
the nilradical at closed points.

The [equivariant residual comparison](../../arguments/torus/marked_pairing_rao_socle.md#what-the-rao-class-still-has-to-satisfy)
asks whether the even degree-two \(k[z,w]\)-socle-to-head image of
\(Q_R\) vanishes. The ambient lifts of both plane multiples vanish
on \(L\). Use the ratio's regularity in the relevant case to test
whether a class dies in the head. If the image survives, use the common
quotient \(S/(F,G,\tau F)\) to test what the actual mate forces on that
class. The marked moment still depends on the specific classes of the
actual pair.

This is a test of how a proof fails when its numerical equality is lost.
Even a vanishing theorem for this profile would leave the central
higher-multiplicity source problem. Use the case when a wider mechanism
predicts something about its marked classes.

**Higher nilpotence and the source of the cofactor defect.** The
[whole-cycle cofactor comparison](../../results/whole_cycle_cofactor_and_spectral_comparison.md#what-the-whole-cycle-mate-condition-supplies)
shows that an integral carrier regular at the marked generic points has
at most one mate line at fixed Chow. The conjugate mate is generically
divisible by the conjugate smaller generator on the actual residual.
The remaining obstructions lie at singular points of the conjugate
carrier and, after local liftability, in
\(H^1(\mathcal I_T(2a-4))^\vee\). Under the generic order-one
hypothesis \(T\) is the actual pure truncation to lengths at most
two. A balanced actual source has a local cofactor defect. When the
smaller marked class has zero Rao-head image, the target is the
critical functional on the actual graded cofactor class. The local
obstruction can carry that functional only if it first descends through
the cohomological kernel. The [distinguished different section](../../arguments/torus/annihilator_spectral_endomorphisms.md#3-the-different-supplies-one-distinguished-regular-spectral-product)
\(qJ_{xy}=2J_{zw}\) identifies the same central scalar. The
[common-character two-support quartics](../../arguments/torus/two_support_quartic_source_reduction.md)
offer an explicit comparison sector. Existence of actual sources in the
remaining one- and two-order interpolation cases is open. Use the
conditions to distinguish effects of a common cubic from properties of
the marked global functional.

**A different moving-source test.** The [common translation graph](../../arguments/torus/spectral_translation_projection_graph.md)
keeps the generic embedded algebra and all root lengths while the
projected endpoint lattices can change. Its marked zero is supplied by
the exceptional line in the actual full pullback. The [quartet
comparison](../../arguments/torus/spectral_translation_quartet_projection.md#the-flat-image-and-its-endpoint-correction)
shows that projection changes the genus and that flat specialization
retains the missing length as an endpoint correction. Compare the
motion of these endpoint lattices with a genuine moving-source direction
in the exact translated incidence, allowing changes of the generic
embedding. This can distinguish a projection-induced defect from a
constraint on the same two ambient equations. Realizability of the motion
depends on the moving source. The intrinsic torus limit fixes both the
cycle and the moment and gives a separate comparison of marked
multiplication. The
[selected-block family](../../arguments/torus/intrinsic_limits_linked_rao_defects.md)
already has two non-ACM pure hulls with nonstandard Rao-head parity.
Its endpoint corrections can vary at fixed Chow. Use those controls
when a proposed relation retains the equations and the multiplication
through the correction, in keeping with the
[limit guidance](../../../AGENTS.md#current-research-direction).

### Retained complementary source comparisons

The following existing actual-source comparisons can inform the active geometric investigation. They are not independent priorities.

**Reviewed source-response boundary.** The [first-jet gate](../../arguments/torus/first_jet_source_compatibility.md) imposes restrictions on prescribed monomial-center first jets that higher corrections cannot repair. The [second-layer classification](../../arguments/torus/second_layer_source_compatibility.md) separates rank two at powers of independent linear forms from rank three elsewhere. Yet for every regular binary center and \(a,b\ge5\), suitable first and second layers lift to actual containing pairs with arbitrary \(\Theta\), all five specified low trace values and the leading Jacobian class; for \(a,b\ge6\) the pair can be reduced with normal integral carriers. Full translated-cycle support is not imposed, and these controls have multiplicity one on \(C\). This complements the [fixed-depth characteristic-coefficient controls](../../results/fixed_depth_determinant_incidence.md), whose degree bounds grow with the requested coefficient weight. Neither result identifies the full realization image with its finite tests. The [mixed residue tower](../../arguments/torus/residue_moments_and_joint_spectrum.md) recovers the full paired Chow cycle, including spectral collisions, while the [fixed-cycle source family](../../arguments/torus/residue_cycle_and_scheme.md) shows that embedded multiplication can still vary. These comparisons locate distinct data forgotten between actual presentations, Chow configurations and spectral projections.

The [two-slot boundary control](../../arguments/torus/spectral_toric_boundary_jet_control.md#matching-all-five-low-trace-values-at-arbitrary-boundary-depth)
strengthens the comparison simultaneously: for any finite opposite block-action
boundary depth \(N\), suitable actual proper containing pairs in degree
\(D=4(2N+4)\) match a reduced translated CI at both boundaries and have
arbitrary \(\Theta\) while satisfying all five low trace targets and the
leading Jacobian class. Their residual components remain outside the translated
family. The degree grows with \(N\); exact growing-depth support criteria
and fixed-rank whole-support tests retain their scope.

The [endpoint-slope calculation](../../arguments/torus/residue_cycle_and_scheme.md#endpoint-slope-cyclicity-can-change-in-the-same-fixed-cycle-family)
sharpens this distinction: in that fixed-cycle \((8,8)\) family the slope's
minimal-polynomial degree changes from twelve to the full rank sixteen,
while its characteristic polynomial, central binary CI and first residue
stay fixed. Thus the endpoint cyclicity hypothesis is genuine embedded
source data even when the entire paired Chow cycle has been recovered.

**Spectral collision-stratum comparison.** The [forgetful-map audit](../../arguments/torus/spectral_forgetful_collision_strata.md) shows why generic full-occurrence deletion does not reach the unknown cases. Distinct spectra satisfy UM1, and residual speciality covers excess at most \(e\) when \(4b\ge7e+8\). Study weighted support-block deletion and collision compatibility of actual paired Chow images, using the existing endpoint systems and realization controls. Smoothing into centered spectra and hypersurface structure are separate questions.

**Directional spectral filtration (scoped independent review, November 30).** The [quartet spectral account](../../arguments/torus/chow_spectral_directional_filtration.md#retained-construction-the-saturated-nilpotent-filtration) gives a complementary source-lift probe within the current Chow geometry. The outer layers of the saturated flag on the blown-up projection base have now been described; a balanced actual control exhibits a multiplication defect. Park further investigation of the flag unless a new link to the moment emerges. The known normal-layer and embedded-quotient comparisons remain resources. The scalar Loewy bound and its first-order borderline do not decide the pairing. Preserve the distinction between a flattened flag, its exceptional corrections, and an actual source. Stop if this only reproduces known socle budgets or trace identities. This does not supersede the leading marked configuration/forgetful-map questions.

An independent **actual conjugate-pair presentation** gives another interface. For \(J=(F,G)\), retain \(J\), \(\tau J\), both Koszul
presentations, \(K=J+\tau J\), and the section-hull algebra
\[
 (S/J)\times_{(S/K)/H^0_{\rm irr}(S/K)}(S/\tau J).
\]
The [direct source-defect theorem](../../results/sign_symmetrized_source_defect.md)
already identifies its missing sections and character twist. No unspecified
Rees-to-defect map has to be constructed first. Nonsaturation can be cheap:
when \(K^{\rm sat}=I_C\), low-degree equations absent from \(K\) already
give it. An abstract defect module also does not recover the value of the
moment. Even its entire signed free-generator profile is forced in that sector.
Along the parity homotopy for \(\lambda\ne0\), the actual parity-part
quotient and its torsion are fixed while the differential varies. The expected gain must concern
the marked extension, multiplication or compatibility of the two actual
source presentations. This interface alone does not select a next task.

For the generically curvilinear sector, the two saturated first-normal
lines either agree identically or have a coincidence divisor of degree at
most twelve. Wherever the actual images span the conormal bundle, Nakayama gives
\(\widetilde{J+\tau J}=\mathcal I_C\) locally. Thus projective deviations
are confined to line-coincidence and nonprimitive loci; their higher jets,
not merely their lengths, enter the source module. Start by testing the
known sign-breaking zero-moment control against this presentation.
The original degree-eight control has coincident generic first-normal
lines, and its degree-sixteen successor is entirely thick. The
[separate angular control](../../arguments/torus/sign_source_controls.md#a-control-with-noncoincident-first-normal-lines)
tests noncoincidence on a zero-moment arrangement; it does not have sole
support. These benchmarks distinguish the sectors without yet obstructing
the unknown source. Declare
a new source sector only when that comparison identifies an informative
condition distinguishing nonzero moment. Stop or redirect if it merely
reproduces a missing low-degree equation or restates UM1. The entirely
thick sector remains separate; normal replacement does not cover it. A
concrete named sector is the [elliptic conjugate-carrier intersection](../../arguments/carriers/elliptic_conjugate_sources.md):
it has generic normal CI type \((2,2)\), marked length four and residual
degree 48. It retains actual equations without assuming a hypothetical
mate, but its residual geometry is larger than the original rank-twelve
inverse algebra. These are competing tests, not a reason to prefer the
new presentation merely because its map is now available.

The actual [family-cohomology and once-link specialization maps](../../arguments/normal-geometry/source_specialization_and_linkage.md)
are a complementary route. They give canonical source and correction
modules, rather than an unknown map. Which classes survive their embedded
corrections is open. In weighted families the parameter character must be
retained. A proof about one of these maps does not identify all defects.

### Concrete alternatives within and beyond Chow

These retained comparisons support the current Chow-geometric investigation;
they do not revive parked lanes. Within UM1, compare a source-fiber calculation
with geometry of the actual realization image under marked forgetful maps,
including weighted collision strata and the distinction between cycle and
embedded limits. The latter offers structural understanding that a further
low-layer calculation may miss. No remaining source calculation is selected
merely because its preceding layer has been computed.

- **Next same-source compatibility.** In type \((6,6)\), fix
  \(\Theta=18\), center \((x^6,y^6)\), and two-jets satisfying the
  established low trace conditions. Determine whether the full
  translated-cycle Jacobian membership lifts through its next class
  \([\Delta]_3\in A_9\otimes k[x_0,x_3]_3\), together with the cubic
  trace vanishings. Degree-six corrections through \(I_C\) can prescribe
  third jets by the existing \(N=4\) center-jet theorem; this does not
  guarantee the coupled membership. Compute the actual response and cokernel,
  allowing changes of source presentation. Stop or redirect if the next class
  is freely repairable. The first nonautomatic \(Q^9\) class is at order
  eight. This is a retained bounded source question, with its priority
  unassessed against the marked forgetful-map and collision questions above.
  The low-layer compatibility theorem does not itself select it.

- **Source fibers: completed probe and remaining incidence.** The
  [actual deformation comparison](../../arguments/torus/actual_ci_chow_deformation_geometry.md)
  has supplied the requested new homogeneous deformation witness on the
  fixed-cycle \((8,8)\) source and proved different full Chow differential
  images. Its trace weight proves that the witness leaves the whole-translated
  incidence, while the first moment remains critical to first order there.
  It is a local control for comparing integrable directions in exact
  translated incidence with unrestricted CI tangents. Higher paired moments
  already recover collision cycles. Integrability and the generic images of
  realization components still depend on the actual source.

- **Endpoint algebras.** Impose the
  [whole section-cohomology profile](../../arguments/torus/boundary_section_cohomology.md),
  extended multiplication, contact correction and the
  [fixed-involution movement bound](../../results/torus_quotient_movement_bounds.md).
  The exact diagonal length-nine \((6,6)\) and length-ten \((5,8)\)
  endpoint algebras are now excluded even after finite endpoint repair.
  The complete diagonal profile proves there are no further exclusions
  from testing more twists there. Parity is automatic for every proposed
  sole-support constant image; it is not a new CI-origin filter. Other
  endpoint algebras still need their actual interpolation and source data. A bounded test should
  produce a new restriction or a genuine compatible source, not another
  total-index comparison.
- **Carrier boundary trace.** An [ordinary source-derived norm already
  exists for every actual pair](../../arguments/torus/spectral_boundary_modulus.md),
  using a base-line-avoiding generator replacement and normalized sections
  of its integral factors. Its aggregate jet is exactly minus twice the
  source residue, so evaluating it again is not independent evidence.
  Seek a geometric condition forcing cancellation of this known trace. Pointwise modulus trivializations are sufficient but
  stronger than needed; ordinary divisor equivalence alone cannot prove it.
- **Exact whole-source incidence.** Single-chain Chow/cofactor/norm incidence
  and the [two-product Jacobian criterion](../../results/jacobian_radical_support.md)
  remain exact alternatives. Opposite coefficient-chain membership is
  equivalent on coordinate-saturated ideals, so adding it is not an
  independent gate. Parameter recovery on distinct spectral support does
  not replace full-chain membership or the norm test. The full Jacobian
  grows with the sources and lies outside the fixed-depth no-go result.
  The [marked residual-complex comparison](../../arguments/torus/marked_residual_complex_comparison.md)
  now constructs the natural support homotopy and identifies its central
  Tor defect. Its central multiplier kills the target socle automatically.
  The next algebraic input would have to constrain the explicit marked
  cofactor correction using the full coupled source equations, rather
  than repeat residual exactness. A different marked construction is not
  excluded by this calculation.

- **Full plane-family realization (provisional geometry).** The
  [minimal generator bundle comparison](../../arguments/torus/plane_pencil_equation_bundles.md)
  separates extending the moving transverse neighborhoods to a fixed-type
  plane-CI family from trivializing its degree-labeled minimal generators.
  Ordinary generator triviality is not the framed cofactor condition, and
  balanced spectra do not suffice for arbitrary relative completions.
  A bounded alternative is to compare the endpoint-supported evaluation
  factors on a known non-invariant quartic realization and the balanced
  nonrealizable paired configuration in the
  [cycle-first synthesis](../../arguments/torus/transverse_coefficient_realization_synthesis.md).
  The expected gain is a source-sensitive distinction between genuine
  completions and compatible cycle data; do not treat triviality for an
  already given global pair as a new obstruction. The marked log-surface
  extension over collisions remains a different, geometric question.
  These are alternatives to the sign-source probe, not a revised ranking.

- **Literature-transferred geometric tests.** The [Chow literature comparison](../../literature/chow_realization_connections.md) gives the character-incidence wonderful compactification; the unresolved question is the relative family and additional rank strata, not existence of that ambient model. Benoist's CI parameter spaces and complete punctual-CI curves give a source-space comparison for the full plane-family problem. The [equal-degree Chow morphism](../../arguments/torus/chow_source_parameter_geometry.md#source-parameter-space-and-equal-degree-chow-fibers) is affine on the proper-pencil locus, so a nonconstant complete fixed-Chow curve must leave that locus. The general fixed-point question in proper Chow fibers and the universal smoothing question within the translated-cycle locus remain open. A distinct bounded probe is to compare the first nonzero limiting Hurwitz coefficient of a known repeated-cycle CI under two explicit smoothings, using the same global pair and tracking projection corrections. Stop if the retained information is only the support and known endpoint index or only the arbitrary smoothing choice. This comparison is retained as a possible resource for the active UM1 investigation.

Parked KG05 retains a constructive, genuinely different whole-family question:
can the full rank-twelve inverse algebra be supported and its pure power
descend? The [elliptic contact/spectral comparison](../../arguments/carriers/elliptic_contact_and_spectral_comparison.md)
shows why the family survives the sign theorem: every birational image in
this fixed marked family is sign-breaking. All contact strata \(g=1,2,3,4\)
remain relevant. The four spectral arithmetic rows apply only when the
actual degree-two relation kernel is already saturated; the nonsaturated
sector is not excluded. For singular horizontal roots, torsion on the
elliptic normalization still omits conductor gluing.

Its expected gain can be assessed in two concrete ways: compute full
nilpotence across all Jordan/contact strata, or determine whether local
normal cancellations globalize through the actual vertical symbol divisor.
Formal multiples of the octic are not automatically permitted homogeneous
row operations. Neither successful generic cancellation nor normalization
Picard torsion supplies actual descent. A new restriction, verified survivor
or exact source-denominator obstruction would be consequential. Restricting
to the smooth root just because its torsion is easier would lose coverage.

The [relative Koszul comparison](../../literature/cuspidal_periods_relative_classes.md#transferable-argument-2-relative-koszul-classes)
reduces the supported relative class to the finite plane-section class.
Its pushforward determinant is the known framed norm. An exact weighted
plane section can have nonzero relative class. The independent
effective-divisor construction needs the original global equations.
For the intrinsic limit, the [actual two-sided pure-hull controls](../../arguments/torus/intrinsic_limits_linked_rao_defects.md)
likewise give a test for marked multiplication and attachment from the
same equations, beyond the ACM status of a hull.

Another independent alternative is the actual normal-cone/marked-Quot comparison on
a named absorption control. The filtered flag supplies canonical maps;
flatness and liftability of the specified deformation remain the problem.
The normal-flat generic-initial-CI punctual comparison is now closed and
should not be investigated as an unresolved case. Existing marked graph,
nonprimitive and carrier/APic questions retain independent force; UM1 is
not a prerequisite to progress on them.

### Arithmetic and synthesis limits

The [integral first-jet product](../../results/integral_first_jet_lifting.md)
closes the specified non-eigen \((16,p)\) unramified lifting test for
\(p\ge43\). Ramified traits and powered sources remain separate questions.
The fixed cuspidal carrier's unit quotient explains its exact Frobenius
height, while other polarized carriers retain additional frame conditions;
no universal conductor-group explanation of all lifting is asserted.

The bounded \((4,5)\) partition improvements and numerical residual bounds
are controls. They do not by themselves justify replacing the actual-source
probe or whole elliptic question. Reassess the active moduli and forgetful-map investigation from the new mathematical understanding, including counterexamples and changed formulations. No quantity of matching defect lengths or repeated
failure to prove UM1 establishes stability of the mathematical perspective.
