# Deleting positions and varying the equations

These are provisional refinements of [ordered marked geometry](marked_arrangement_forgetful_geometry.md)
in characteristic zero. [Embedded deletion](marked_embedded_deletions.md)
also retains ideals. [Cycle recognition](paired_cycle_recognition.md)
requires the actual equations.

## Flat deletion depends on the open and the target

With \(q=u/v,\eta=u^2/v,\alpha=v^2/u^3,\beta=v^3/u^4\), requiring
two integral-basis characters each to separate the labels gives
\(M_{0,m+2}^2\) modulo simultaneous translation. Stable product deletion
is flat with product fibers. Among \(q,\eta q^j\) for \(-2\le j\le2\)
the [small-label analysis](../../investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-small-m.md)
allows at most four original identity comparisons at the three-label
step. At four labels it gives an infinite-ray obstruction for three
directions with two flat deletions in the stated intrinsic schön setting.
For the rectangle \((q,\eta)=(1,1),(2,1),(1,4),(2,4)\) labeled
\(A,B,C,D\), write \(r_{IJ}\) for the active character on \(p_J/p_I\).
Every triple misses the six-edge relation
\(r_{AB}r_{CD}r_{BC}=r_{AC}^2r_{BD}^2r_{AD}\).

Require distinct values per pair for all of \(q,u,\eta,\alpha\), and
nonzero determinants of the rows \((1,u,v),(1,\alpha,\beta)\).
For [the twice-blown pair target](../../investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-S12-flatness-counterexample.md)
\(\operatorname{Bl}_{e,\delta} S_{12}\), the triples
\(q=(1,1+t,1+rt),\ u=(1,1+Lt^2,1+Mt^2)\) for general \(r,L,M\)
fix the limiting pair directions. A three-dimensional stratum lies
over a point for each deletion, obstructing flatness of any such
extension from an intrinsic schön compactification. Simultaneous
toroidal refinement needs at least 21 additional rays on each pair
surface. Sufficiency remains open. The [fourteen further blowups](../../investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-tropical-fourteen-point-base.md)
and the one-projection construction removing an extra curve concern
different tests. [Changing only the target](../../investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-endpoint-quartics-flatness.md)
also differs from requiring a hübsch source.

For [three distinct points on one limiting quadric](../../investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-three-translates-one-quadric.md)
the Hilbert limit adds two at each end, retaining \(12n-11\) instead
of \(12n-15\). There are six quartics and first position jets can
miss the incoming equation. On the [exceptional line](../../investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-five-points-and-boundary.md)
the three pair coincidences and two quartic branch points recover the
triple with its endpoints. For the [ordered collision spaces](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-Translate-collisions.tex)
the \((4,4)\) surface plus three isolated points has 20 rays and 30
two-cones, with 26 boundary curves after smooth K3 refinement. Actual
pair collisions occur inside the open. Each of two disjoint \((4,6)\)
orientations has 15 lines and 15 triple points in its singular
configuration. Smooth initials for the modified graph with **zero**
original position weights leave degenerating positions untreated.

Over \(\mathbf C\) the [group-law limit](../../investigations/proof-audit/dec31-source-reconciliation/pages/group-laws.md)
\(\Gamma_{\rm add}+2L_2+3L_3\) records image multiplicities. After
\(\delta=\eta^2\) the nodal source has two cube and three fourth-power
tails mapping with degree one. Two pairs of arms coincide in the
chosen valuation coordinates. In the [content equation](../../investigations/proof-audit/dec31-source-reconciliation/earlier/content_scheme_note.tex)
\(V^4/U\) is regular on the torus because \(U\) is invertible.
The equation \(V^4/U=1\) cuts out the same subscheme as \(V^4-U=0\).

## Discriminants of the ordered inputs

Assume trivial valuation. Even for the framed plane–quadric case the
[arrangement and Newton opens](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-12-final.tex)
differ. The latter exhibits \((t-2)^2=0\) on a boundary stratum.
A smooth base can carry [incidence](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-Plane-quadric-moduli.tex)
with limiting vector \((0,1,1,1,1,0)\) giving the double line
\((x_0+x_1)^2\). In the [quadratic chart](../../investigations/proof-audit/source-recovery/dec07-17/notes/STCI-plane-quadric.html)
\(z^2+uz+v\), recording \(v=\tau r,u^2-4v=\tau d\) leaves a
double point. Recording the derivative with weights \(1,2,2\) gives
\(U^2=d+4r\). The [derivative calculation](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-Discriminants-and-first-derivatives.tex)
requires an odd valuation at this center. It reports failure of
schönness beyond \((1,1)\) on both specified full-support opens, even
with mixed face discriminants removed. [Polar rows](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-Polar-arrangement.tex)
distinguish first contacts but [local harmonic cuts](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-Polar-boundary.tex)
leave nonsmooth strata elsewhere.

For a spanning arrangement containing independent \(x,y,z\) with
\(xz-y^2\) removed, the [single-discriminant criterion](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-Boundary-linear-systems.tex)
requires an arrangement form cutting the inverse image of the contact
ray on each flat projecting to a tangent line. Adding missing \(y-tx\)
suffices there. With [simultaneous discriminants](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-Simultaneous-discriminants.tex)
at weight one and corank-one active blocks compare joint evaluation
rank to scheme codimension. Locally \(q-p^2,2q-q^2\) cut \((q,p^2)\)
despite nonzero individual evaluations. Two copies of \(z-x^2\) have
rank and codimension one and smooth intersection. Unequal rates need
the filtration or full Rees relations.

The [double conic](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-double-conic-and-the-polar.pdf)
has reduced torus support with dual-number initial. Inverting a polar
changes the open. In the [order comparison](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-order-of-the-Chow-form.pdf)
raw Chow coordinates cut the improper plane twice and a cubic minor
once, with a nilpotent surviving power \(d-1\) in the degree-\(d\)
spanning-coordinate initial. The [exact contact open](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-transverse-contact.pdf)
at the identity on \(x_1=x_0\) with all coefficients nonzero is
claimed affine but not very affine for \(j\ge2,\ a,b\ge j\), with no
global properness requirement. [Computational fragments](../../investigations/proof-audit/dec31-source-reconciliation/support/README.md#frames-and-translated-intersections)
lack some search arguments and cache ordering. Numerical filters do
not certify global smoothness.
