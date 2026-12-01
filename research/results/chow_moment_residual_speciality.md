---
id: STCI-R-0083
type: result
title: Residual-cohomology vanishing forces first-moment vanishing on repeated arrangements
scope: "#scope"
statement: "#statement"
proofs:
  - name: low-degree linkage symmetry and conormal filtration
    at: "research/arguments/torus/chow_moment_residual_speciality.md#1-a-low-degree-symmetry-criterion-from-linkage"
    using: [STCI-R-0020, STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: paired endpoints for mixed residual multiplicities
    at: "research/arguments/torus/paired_residual_endpoint_bound.md#the-residual-conductor-estimate"
    using: [STCI-R-0020, STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: paired conormal separation of residual pieces
    at: "research/arguments/torus/paired_conormal_endpoint_separation.md#the-uniform-estimate"
    using: [STCI-R-0020, STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: coupled conormal jet evaluation at the endpoints
    at: "research/arguments/torus/tilted_endpoint_conormal_jets.md#two-degree-eight-consequences"
    using: [STCI-R-0020, STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Residual speciality and first-moment vanishing

## Scope

Over an algebraically closed field, let \(J=(F_a,G_b)\), \(a\le b\),
be a homogeneous proper complete intersection whose reduced support \(Y\)
is preserved by a diagonal torus action. Let \(R\) be residual to \(Y\) in
\(V(J)\). The translated-quartic consequences require characteristic
different from two, with all positive cycle multiplicities interpreted in
the field. The unrestricted target remains characteristic zero.

## Statement

If \(H^1(\mathcal O_R(b-4))=0\), linkage gives \((I_Y)_a=J_a\).
More precisely its dimension is \(\dim(I_Y)_a-\dim J_a\), so the
criterion is exactly exhaustion of the lowest equation space of the
reduced support.
Consequently the smaller generator is an eigenform if \(a<b\), and
the ideal is invariant if \(a=b\). This symmetry criterion is valid in
every characteristic.

For the entire translated-cycle hypothesis in characteristic different
from two, put \(r=\dim J_a\), equal to one for \(a<b\) and two for
\(a=b\). A nonzero moment requires
\[
 J_a\cap(I_Y)_a^\pm=0,\qquad
 \dim(I_Y)_a^\pm\ge r,\qquad
 h^1(\mathcal O_R(b-4))\ge r.
\]
Indeed a sign-eigen member of \(J_a\) is an actual generator and the
one-equation norm criterion forces moment zero. The two parity projections
of \(J_a\) must therefore be injective. In equal degrees the required
residual speciality is at least two; for unequal degrees the smaller
equation must have both parities. This refines the same source-postulation
identity, rather than introducing a second cohomological budget.

For an entire translated-quartic cycle, the criterion implies
\(M_1=\sum_i n_i u_i/v_i=0\). If exactly one component has multiplicity
\(n\ge2\) and all other components are simple, the sufficient bound is
\(4b\ge7n+1\). In particular, exactly one double component and any
number of simple components satisfy the moment relation in every degree;
one triple component and simple companions satisfy it for \(b\ge6\).
In characteristic zero the one-triple class is covered in every degree:
the remaining \((4,5)\) case follows from residual genus, endpoint ranks
and an irreducible extreme component of the actual quartic generator.

If every multiplicity is at most two, the residual is the reduced union
\(D\) of doubled components. Explicit endpoint conductor orders
\(\alpha_i,\beta_i\) give the sufficient condition
\(4(b-4)\ge\max_i(\alpha_i+\beta_i)-1\). For two doubled components,
\[
 h^1(\mathcal O_D(1))
 =[u_1=u_2]+[v_1^2/u_1^3=v_2^2/u_2^3]
              +[u_1^2/v_1=u_2^2/v_2].
\]
The proof states the configuration-sensitive orders and uniform degree
consequences; this is a sufficient source criterion, not a converse.

In characteristic zero, allow arbitrary mixed residual multiplicities
and write \(d_i\) for the generic nilpotence index on each nonempty
residual primary piece. The multiplicity bound \(d_i\le n_i-1\) permits
using \(n_i-1\) in place of \(d_i\) throughout. Put
\[
 \alpha_i=\sum_{j\ne i}d_j(3+\mathbf1_{u_i=u_j}),\qquad
 \beta_i=\sum_{j\ne i}d_j(3+\mathbf1_{v_i^2/u_i^3=v_j^2/u_j^3}).
\]
Then \(4(b-4)\ge\max_i\{\alpha_i+\beta_i+7(d_i-1)\}-1\)
implies the residual-cohomology vanishing and forces symmetry of the
original smallest-degree equation space. In particular it suffices that
\(b\ge8\) and the spectral collision excess is at most three.
See [the paired endpoint bound](../arguments/torus/paired_residual_endpoint_bound.md).

The [paired conormal separation](../arguments/torus/paired_conormal_endpoint_separation.md)
also gives a uniform sufficient condition using \(d=\sum_i d_i\):
\(4(b-4)\ge7(d-1)-1\) for nonempty residual. It absorbs the
extra cost of opposite partners by using the two conormal directions
of their shared cubic. For spectral collision excess at most \(e\),
it suffices that \(4b\ge7e+8\), in particular \(b\ge9\) for \(e=4\).
The same proof gives a stage-dependent bound for matching cubic
groups, and weighted separators lower the bound further on the
stated noncollinear mixed-multiplicity loci.

For \(b=8\), two repeated supports of multiplicities \((4,2)\)
or \((3,3)\), with simple companions and distinct cubic
parameters at both ends, have residual speciality at most one.
It vanishes off the paired jet-rank divisor stated in the proof.
Thus the moment vanishes off the divisor and throughout the
distinct-cubic locus if \(a=b=8\), by the source-parity criterion.
The same jet proof gives a separate higher-index range with
one reduced neighboring residual piece.
See [the tilted endpoint calculation](../arguments/torus/tilted_endpoint_conormal_jets.md).

[Proof and precise boundaries](../arguments/torus/chow_moment_residual_speciality.md).

## Limitations

Nonzero residual cohomology does not imply a nonzero moment or a realizable
counterexample. Higher residual structures cannot be replaced by their
reduction. The sufficient single-component bound gives no new sole-support
exclusion in smaller-generator degree at least three. UM1 and unrestricted
characteristic-zero STCI remain open.

## Review

A repeated-structure researcher derived the linkage and conormal-filtration
criteria. A distinct Sol/max correctness reviewer independently reconstructed
the residual identification, ideal-sheaf duality, saturation, all-characteristic
torus representation argument, and filtration including possible torsion
layers on November 23, 2026. The source-algebra lead supplied the conductor
bound and exact two-component cohomology formula; the same distinct reviewer
reconstructed those proofs and their written formulations. The existing moment theorem and R-0020 are
inherited inputs. That reviewer also checked the written argument and its
characteristic qualifications. The final six-perspective review and
cross-framework synthesis accepted the resulting coverage and explicit gaps;
the affected current accounts were reconciled in the same contribution.
The characteristic-zero one-triple closure and the exact source-space
dimension identity were independently reconstructed by the separate
algebraic-geometry reviewer; the latter also received a generalizations
check. The proof retains inherited low-degree and regular-initial inputs.
The source-parity dimension consequence was independently reconstructed
in the current contribution, including the one- and two-dimensional
actual generator spaces and the use of the inherited source identity.
Independent review of the mixed-multiplicity extension reconstructed
the pure primary closures, the thick endpoint separators and the
conormal filtration after its Cartier twists. The same reconstruction
checked the nilpotence-index version and the uniform small-excess range.
Separate independent reviews reconstructed the complementary conormal
frames, the twisted monomial maps into the actual kernel layers, and
the reduced remainder argument. The weighted polynomial separators
and the two mixed-multiplicity applications were checked separately.
The tilted jet proof received independent reconstruction of its
actual source-lattice comparison, common degree-eight blocks, zero
tilts and higher-index simple-neighbor sufficiency.
