# What transfers from the actual pair to Chow space

This synthesis compares the older proof mechanisms with the current
Chow realization question in characteristic zero. The
[proof boundary](universal_first_moment_proof_boundary.md#target-and-proved-coverage)
records exact coverage; the [framework audit](universal_first_moment_corpus_review.md)
retains the evidence and literature behind the comparisons.

The [quartic–quintic pair R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
has entire cycle \(3[C_{1,1}]+2[C_{1,-1}]\) and \(M_1=1\).
Thus the universal vanishing assertion UM1 is false. The comparisons
below retain exact identities and sufficient vanishing hypotheses;
they cannot supply a uniform vanishing transfer for every actual
translated-cycle source. The original sole-support problem remains open.

## The generic plane through the two endpoints

A plane in the pencil \(y=\tau x\) reads both coordinates of a
translate. Write its homogeneous Chow mark as \([w_i:u_i:v_i]\) and,
on the interior, put \(U_i=u_i/w_i,\ V_i=v_i/w_i\). In the generic
plane over \(k(\tau)\), the two points of the translate away from the
fixed line \(L=V(x,y)\) form the divisor
\[
 \Delta_i:\qquad x^2=(\tau/U_i)z^2,\qquad
 w=(V_i/U_i^2)\tau^2z .
\]
Indeed \(y/x=U_i(t/s)^2\) on its parametrization. The spectral mark
alone would give only the ratio \(U_i/V_i\).

Let an integral degree-\(a\) carrier contain the distinct marked
curves and be regular at their generic points. Remove the fixed line
with its full multiplicity \(e\) from its generic plane section.
Assume the residual curve is geometrically integral and reduced. On
its normalization \(B\) over \(\overline{k(\tau)}\), write \(H\) for
the pullback of the plane hyperplane class. A degree-\(b\) mate with
entire cycle \(\sum n_i[C_i]\) restricts to an effective divisor
\[
             bH\ \sim\ \sum_i n_i\Delta_i+\sum_P\alpha_P P,
             \qquad \alpha_P\ge0 ,
\]
where the last sum runs over points of \(B\) mapping to the physical
endpoints. Away from \(L\), the plane is the generic fiber of \(y/x\).
The carrier is smooth along the generic part of each marked curve,
and \(y/x\) is separable of degree two there. Thus the section cuts
each of the two points transversely to the reduced curve, with the
mate order \(n_i\). All further zeros must lie over the endpoints
because the mate has the stated entire support. Since
\(\deg H=a-e\) and \(ab=4\sum n_i\), the endpoint orders total
\(b(a/2-e)\). In particular, modulo the classes of points over the
endpoints one obtains the necessary relation
\[
                  \sum_i n_i\bigl(a[\Delta_i]-4[H]\bigr)=0 .
\]

The coefficient of \(H\) is fixed by the ambient degree. On the
[explicit quintic](quintic_mate_plane_cubic.md), the residual section
is a smooth cubic. Its marked divisor classes, including the endpoints,
force the unique weight ratio in every mate degree. The
[moving-carrier comparison](quintic_mate_family.md) gives opposite
weights at \(\kappa=\pm1\) and excludes entire translated mates at all
other parameters of that pencil in characteristic different from two. Within the
family \(G+LF\) of the original ideal, a [direct contact bound at the
shared endpoints](quintic_endpoint_contact.md) forces the original ratio
on every generator in characteristic different from two. In general
a relation on the generic plane leaves open effectivity with the actual
endpoint orders, vertical divisors on the surface, and extension to a
global mate section. Reducible generic sections and carriers singular
along the generic marked curves need their own branch data.

## Follow the same pair through the forgetful maps

Start with the actual \((a,b)\) ideal, not a choice of abstract generic
Artin algebra or its cycle. There are two maps out of this source:
the homogeneous Chow form records its **weighted** cycle; the finite
projection retains its quotient algebra with the original coordinate
multiplications. Specializing the full ideal, passing to the normalization
of a fixed carrier, cutting a residual, and taking an endpoint graph
are different operations on the second side. Some have the same
effect on the first side, but their scheme errors do not agree.

The organizing comparison is
\[
  (F,G)\quad\longmapsto\quad
  \text{embedded CI ideal}\quad\longmapsto\quad
  \text{full paired Chow cycle}\quad\longmapsto\quad
  \mathcal H(A,B)\quad\longmapsto\quad h_1 .
\]
The first arrow forgets changes of generators (including higher
equation shears), the second forgets embedded transverse structure,
and the third forgets positions within each smooth spectral quadric.
The fiber of each arrow is a different object. The last coefficient
can also be read *before* forgetting: the binary CI residue is
\(\Theta=2M_1=-2h_1/h_0\), the Hilbert pullback is
\(\Theta\,dz\wedge dw\), and the trace of \(y\) on the longitudinal cusp
graph is \(sM_1\). On the cycle side, the degree-one boundary class of
the normalized norm and effective Cartier descent on \(X^\dagger\)
give the same test. These are equivalent readouts, not independent
equations on the image. See the [first-jet theorem](residue_cycle_and_scheme.md),
[Hilbert projection](chow_hilbert_symplectic_form.md), [actual order](marked_cusp_trace_modules.md),
and [Cartier test](quadric_residual_cartier_geometry.md).

| Operation on the source | What the older work transfers | Where the transfer stops |
|---|---|---|
| **Restrict a mate to its carrier** (carrier normalization, spectral roots, global equations) | For an actual fixed carrier, a mate gives one polarized Cartier equation with its full inverse support. The [toric quartic](fixed_carrier_chow_arrangements.md#exact-realization-by-a-mate-on-x) forces the three gaps \(1,2,5\). The [intermediate carrier](quadric_residual_cartier_geometry.md#a-surface-that-retains-exactly-the-first-gap) retains precisely gap \(1\); unlike the original quartic's conductor, it tests exactly \(h_1=0\) for any spectrum. The [elliptic root comparison](../carriers/elliptic_contact_and_spectral_comparison.md) shows where a full Picard class, actual kernel saturation and ambient source lift are separate. | An actual mate on its own carrier does not uniformly transfer to a section cutting the weighted representative on \(X^\dagger\): R-0089 has a non-Cartier spectral representative. A factorization after normalization or torsion of an unrelated class does not furnish this section. |
| **Take the full intrinsic limit at fixed Chow cycle** (torus limits, embedded quotients, normal geometry) | The moment is constant. An invariant ACM pure hull, or an operator-stable free filtration satisfying the parity criterion, then suffices. The [full-ideal comparison](../normal-geometry/source_specialization_and_linkage.md) identifies the section-defect head with actual-family torsion under its hypotheses; the [flat transform](chow_hilbert_source_geometry.md#5-a-flat-transform-retaining-the-actual-degeneration) retains the original multiplication operators. | Both opposite pure hulls of an actual balanced CI can be non-ACM. A normal initial ideal along \(C\), graded section hull, and finite endpoint quotient retain different filtrations; neither the known Rao head nor flatness of a modified base cancels the marked pairing. |
| **Remove a layer or link to a proper residual** (residual construction, local cohomology, normal geometry) | The [actual attachment identity](../local-cohomology/actual_pair_coregularity.md#actual-attachment-equation-modules-are-the-dual-annihilator-layers) identifies attachment equation modules with linked dual-annihilator layers. The [square-zero two-link calculation](marked_pairing_rao_socle.md) identifies the marked Rao classes by *the same divisor cut by both planes* in the covered range. It is an example of getting the section comparison before taking a trace. | Every split has [an actual link inside a specified CI](spectral_subcycle_linkage.md#deletion-inside-a-specified-actual-complete-intersection) after choosing pure generic ideals. Chow factors alone give neither those ideals nor the second auxiliary CI and its marked pairing. At higher nilpotent order the [actual annihilator/cofactor comparison](higher_nilpotent_marked_pairing.md) needs ambient interpolation and the actual marked lifts. |
| **Cross the carriers by an involution** (embedded quotients, carrier geometry, residues) | Product and link identities are additive on weighted cycles whenever the cuts are proper. A single sign-eigen equation makes the norm cut invariant without importing a new component. In general the [sign-cross residue](crossed_endpoint_residue_geometry.md) counts all branches over the relevant plane, including nontranslated ones. The one-quadric [ruling calculation](../carriers/quadric_rulings_and_nodal_carriers.md) independently excludes smooth/nodal actual carriers along that support. | Simple moving singularities can change the ruling correction without a crossed residue. The [inversion trace](inversion_twisted_crosses.md) can change even under an allowed generator shear of a fixed ideal. The raw trace therefore cannot be a function on the source-ideal space; seeking an invariant comparison must precede averaging. |
| **Specialize a family through the balanced locus** (Chow forgetful geometry, conductor, arithmetic) | The [relative spectral image](spectral_carrier_genus_and_limits.md#the-relative-image-and-its-exact-base-change-defect) computes the precise Tor term behind its one embedded cusp point. The formula includes root collisions without choosing their labels. On actual integral characteristic-zero source bases the jumping parameter is the marked residue. [Integral first jets](../../results/integral_first_jet_lifting.md) separately control that source scalar on mixed-characteristic traits. | The weighted image and the actual graph are different: the ring generated by the actual endpoint operator sees a minimal polynomial, while the weighted representative sees the characteristic polynomial. Even when they agree generically, the [cyclic order comparison](strict_cusp_graph_gap.md#comparing-the-actual-and-canonical-orders-when-the-spectrum-is-cyclic) shows their integral indices can vary at fixed cycle and fixed strict cusp gap length. In positive characteristic a multiplicity divisible by \(p\) kills the first coefficient while deeper fixed-carrier gaps can remain; neither this cancellation nor the Tor calculation lifts the equations. |

### What to use together

For a proposed boundary or factor-deletion argument, name the
**actual embedded family**, which limit or colon is taken, and which
map carries the residue frame or the polarized section across it.
Test that map against the
[fixed-cycle sources with different liftable translated arcs](actual_ci_chow_deformation_geometry.md#the-fixed-chow-point-does-not-determine-liftable-translated-splittings),
the [both-non-ACM limit control](intrinsic_limits_linked_rao_defects.md),
and the [generator-change control](inversion_twisted_crosses.md).
Together these distinguish losing the embedded ideal, losing flat
sections, and failing to descend through generator changes. None can be
repaired by just retaining more coefficients of the same cycle.

The first positive model to reuse is the proper two-link comparison: it
produces a common divisor before reading either endpoint residue. [Pure strict graph formation
preserves the first link's colons](spectral_subcycle_linkage.md#what-the-actual-strict-graph-preserves).
It identifies the exact submodule of a linked dualizing module that
comes from the graph: intersect its actual residual ideal with the
conductor. This does not transport the second link's two plane sections.
Also, [flat special fibers can change the colon](spectral_subcycle_linkage.md#the-embedded-cusp-point-changes-the-special-residual),
on the canonical spectral surface. This happens [even in a family
of proper actual CIs whose original linked pieces specialize purely](spectral_subcycle_linkage.md#the-discrepancy-can-occur-over-a-family-of-actual-proper-pairs):
the error is the embedded cusp point of the relative *image* of each
factor. Recomputing pure representatives hides that discrepancy.

Two actual restrictions give further comparisons. On the
[reversed quartic family](elliptic_line_carrier_restriction.md)
a plane section receives a map from the marked cusp. It yields the
divisor relation for any entire mate; the Weierstrass quintics with
residual \(8L\) instead have a measurable Cartier correction there.
The two [flat actual links](elliptic_line_residual_specialization.md)
can carry different punctual modules at a common defect length.
For an entire quartic–quintic pair the same global mate must also cut
the prescribed divisors on each [residual quadric section](two_support_residual_conics.md).
Their degrees and endpoint contact exclude the one-character carrier.
On the two-character overlap those conditions are compatible with
the actual nonzero-moment source R-0089; they do not exclude that locus.

The conductor criterion tells whether a specified section transfers;
it does not produce a new section from the equations. Keep it as a
resource if a relation on actual sources calls for that transfer. The
[strategic owner](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
selects further work in light of the failed universal vanishing claim.
These transfer criteria remain resources for specified balanced classes
and for the original sole-support question, rather than a general
mechanism forcing every translated cycle to be balanced.
