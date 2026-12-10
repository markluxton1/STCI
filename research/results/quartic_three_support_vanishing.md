---
id: STCI-R-0087
type: result
title: Quartic support equations give all-mate vanishing and a two-support carrier reduction
scope: "#scope"
statement: "#statement"
proofs:
  - name: quartic weight spaces and irreducible extreme components
    at: "research/arguments/torus/quartic_three_support_vanishing.md#quartic-weight-spaces"
    using: [STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: two-support common-cubic reduction and marked carrier forms
    at: "research/arguments/torus/two_support_quartic_source_reduction.md#setup-and-the-all-degree-reduction"
    using: [STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: residual conics and quartics on two-support carriers
    at: "research/arguments/torus/two_support_residual_conics.md#the-mate-on-each-conic"
    using: [STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Quartic support equations in every mate degree

## Scope

Algebraically closed fields of characteristic zero. A proper homogeneous
CI \((F_4,G_b)\), \(b\ge4\), whose entire fundamental cycle is
\(\sum_i n_i[C_i]\), where the \(C_i\) are distinct translates of the
fixed quartic and \(n_i>0\). The theorem imposes no upper bound on the
mate degree or the component multiplicities.

## Statement

If the reduced support has at least three components, one of the full
intrinsic torus limits is a proper CI of the same degree type with the
same entire cycle. Thus
\[
                         M_1=\sum_i n_i u_i/v_i=0.
\]
Equivalently the first coefficient of the homogeneous spectral polynomial
\(\prod_i(v_iA-u_iB)^{n_i}\) vanishes.

Every actual quartic generator is irreducible, and any two distinct
supports have distinct spectral marks. For a chosen triple, its quartic
equation space forces an irreducible extreme intrinsic-weight component.
When the triple has no common eigen cubic, both extremes are irreducible.
The [proof owner](../arguments/torus/quartic_three_support_vanishing.md)
includes the complete weight table and all special containment strata.

Consequently **every quartic-generator source with all multiplicities at
most two satisfies UM1**. Indeed \(\sum n_i=b\); for \(b\ge5\) there
are at least three supports, while \(b=4\) has the inherited full
\((4,4)\) coverage. In particular the \((4,6)\) three-double profile is
covered without a separate higher-degree Rao calculation.

For arbitrary multiplicities, the remaining quartic-generator candidates
have exactly two distinct supports and distinct spectral marks: the
one-support case is excluded by R-0001. The \((4,5)\) profile \((3,2)\)
is realized by [R-0089](quartic_quintic_nonzero_first_moment.md).
The [cycle classification](quartic_quintic_cycle_image.md) excludes
\((4,1)\) on every carrier in characteristic zero.

### Two-support reduction

Write the homogeneous paired marks as \([w_i:u_i:v_i]\), and on their
interior put \(U_i=u_i/w_i\), \(V_i=v_i/w_i\),
\(\eta_i=U_i^2/V_i\), \(h_i=V_i^2/U_i^3\), \(q_i=U_i/V_i\).
For every mate degree, a possible nonzero-moment source must have common
\(U\), common \(h\), or common \(\eta\). Outside these loci the same
irreducible-extreme argument proves vanishing.

On an exact one-character locus, every candidate not already covered has
\(F=HL+\lambda Q_1Q_2\), with \(Q_i=xy-q_i zw\), \(L\in S_1\),
\(\lambda\ne0\), and the common eigen-cubic \(H\) specified in the
[two-support proof](../arguments/torus/two_support_quartic_source_reduction.md).
The sole overlap has common \(U,h\), \(q_2=-q_1\), and
\(F=H_UL+H_hM+\lambda Q_1Q_2\), where \(\lambda\) may vanish.
For \((4,5)\) these forms contain every actual source, since all outer
irreducible extremes would give an impossible invariant pair.

Every actual quartic carrier is regular at each marked generic point,
so its generic CI algebras are curvilinear. This uses the inherited
first-symbol calculation, not smoothness at the endpoints. The proof
retains the exact global mate-order system and cofactor-jet conditions
for the [annihilator transfer](chow_moment_residual_speciality.md).

### Entire quartic–quintic intersections

In bidegree \((4,5)\) the three exact one-character loci are empty.
The same quintic cuts the two residual conics on \(F=HL+\lambda Q_1Q_2\).
Their degrees, their common tangent directions and the proper plane cuts
of the CI exhaust the possible positions of \(L\).
Every remaining source has common \(U,h\) and opposite spectral marks.
After one diagonal change of coordinates its support is \(C_{1,1}\cup C_{1,-1}\).
This reduction leaves multiplicities \((4,1)\) or \((3,2)\), up to
interchange. Both candidates give \(M_1=(n_1-n_2)q_1\ne0\).
Only \((3,2)\) occurs, with the [entire ideal fiber](quartic_quintic_ideal_fiber.md)
obtained by transporting R-0089.

On the two-character carrier each used quadric cuts the known translate
and a residual curve of class \((3,1)\). At the heavier translate,
the residual must meet a shared endpoint or a singular point of the
carrier on the translate. If all ten contacts are simple and away from
the endpoints, the \((3,2)\) carrier is determined up to the stated
coordinate changes. It has five singular contacts on the heavier
translate. The \((4,1)\) profile is excluded on this open locus.
[Residual conic comparison](../arguments/torus/two_support_residual_conics.md)
and [two-character contact proof](../arguments/torus/two_support_overlap_quadric_residual.md)

This preservation of the full cycle also gives the [exact spectral and
paired images](quartic_spectral_inverse.md) for mate degrees at least six
with three or more distinct marks. In degree five the [spectral closure
of the realized orbit](../arguments/torus/chow_quintic_mate_partitions.md#projective-closures-and-the-spectral-diagonal)
misses the interior one-mark diagonal.

## Limitations

The all-mate vanishing theorem here applies to quartic carriers with at
least three supports. The two-support result is a reduction, with the
quartic–quintic conclusions above. The unrestricted characteristic-zero
single-quartic STCI question remains open.

## Review

On November 30, 2026 a distinct extension reviewer independently
reconstructed the full proposed proof: the actual-factor and quadric
reductions, complete quartic evaluation table, special common-cubic
strata, determinant relations, irreducibility, reversal and application
of the existing extreme-component lemma. The statement preserves that
lemma's inherited review scope. On December 1, the correctness and
editorial reviewers independently verified the shorter proof using
irreducible weight components and the full-limit consequence. R-0001 is
an inherited input only to the separate sole-support exclusion. The
larger-degree and arbitrary-multiplicity conclusions use the same proof,
not extrapolation from the three-double example.
A separate endpoint reviewer reconstructed the two-support weight kernels,
irreducibility tests, common-cubic normal forms, reciprocal coefficient,
overlap and all-mate scope, then checked the written account. The extension
reviewer independently checked the cofactor-jet transfer, row reparametrization
and zero-Tor-class deduction. The generic-symbol and fixed-carrier
Hodge/APic results retain their inherited review scopes.
The joint review of PRs #198 and #199 independently reconstructed the
residual conic degree and endpoint arguments, the coordinate-line
exclusion, and the residual bidegree and smooth-contact bound on the
two-character locus. These give necessary conditions on an actual mate.
