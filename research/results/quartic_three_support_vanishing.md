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
one-support case is excluded by R-0001. This does not assert existence of
an uncovered actual source. The \((4,5)\) partitions \((4,1)\) and
\((3,2)\) remain the recorded small-degree possibilities.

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
Neither two-support \((4,5)\) profile is excluded or constructed.

## Limitations

The theorem does not cover arbitrary two-support quartic sources or
generators of degree at least five. It proves the marked moment relation,
not cyclicity of the entire Rao-socle module or nullity of every available
jet pairing. UM1 and unrestricted characteristic-zero STCI remain open.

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
