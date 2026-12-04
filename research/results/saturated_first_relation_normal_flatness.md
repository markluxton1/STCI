---
id: STCI-R-0010
title: Saturated first relation forces ordinary normal flatness
kind: theorem
scope:
  characteristic: "algebraically closed field of characteristic zero"
  curve: "smooth connected projective curve regularly embedded in a smooth threefold"
  hypotheses:
    - "Actual lci thickening Y with reduced support C"
    - "Full generic ordinary initial algebra is a coprime binary complete intersection of degrees 2 <= r < s"
    - "Actual degree-r first relation kernel is a line subbundle of Sym^r(N_C^*)"
statement: "All ordinary J-adic layers J^i/J^(i+1) are locally free on C and every graded fiber is a binary complete intersection of degrees (r,s)."
dependencies: []
evidence:
  - "research/arguments/spectral/saturated_duality_and_moving_powers.md#projective-normal-flatness-by-duality-and-resultants"
  - "research/arguments/normal-geometry/normal_flatness_and_filtered_ci.md#local-normal-flatness-theorem"
independent_audits: []
proofs:
  - name: local Hilbert envelope and DVR flatness
    at: "research/arguments/normal-geometry/normal_flatness_and_filtered_ci.md#local-normal-flatness-theorem"
    using: [STCI-R-0093]
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/normal-geometry/normal_flatness_and_filtered_ci.md#exact-arithmetic-support-and-boundary-checks"
  - name: saturated duality and degree-zero resultant
    at: "research/arguments/spectral/saturated_duality_and_moving_powers.md#projective-normal-flatness-by-duality-and-resultants"
    using: [STCI-R-0092]
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/spectral/saturated_duality_and_moving_powers.md#7-arbitrary-conormal-the-resultant-upgrade"
legacy_ids: []
supersedes: []
superseded_by: [STCI-R-0093]
limitations:
  - "Does not cover nonsaturated first relations, non-CI generic initial ideals, or residual curve components."
  - "Does not prove unrestricted STCI nonexistence."
  - "Equal degrees require the separate local theorem and its additional hypotheses."
---

# Saturated-first-relation normal flatness

Let C be a smooth connected projective curve in a smooth threefold X, Y an actual lci thickening supported on C, J=I_C O_Y, and E=N^*_(C/X). Suppose the **full** generic ordinary initial algebra is k(C)[u,v]/(f_r,g_s), where 2<=r<s and gcd(f_r,g_s)=1. Assume the actual kernel R=ker(Sym^r E -> J^r/J^(r+1)) is a line subbundle.

Then every J^i/J^(i+1) is locally free and every ordinary graded fiber is a binary complete intersection of degrees (r,s).

The proof saturates the J-filtration, uses perfect Gorenstein pairings to compute the second quotient relation T, and obtains a generically nonzero resultant in (det E)^(rs) tensor R^(-s) tensor T^(-r) of degree zero. Projectivity makes it nowhere zero. A top-socle pairing identifies the saturated graded algebra with the ordinary one. The second generator is a quotient relation; a global polynomial splitting is **not** assumed.

This strengthens the actual-CI bridge beyond smooth roots and balanced conormal bundles but does not supersede the separately scoped STCI-R-0006. The [global proof](../arguments/spectral/saturated_duality_and_moving_powers.md#projective-normal-flatness-by-duality-and-resultants) uses saturated duality and a degree-zero resultant. The [local exact-order theorem R-0093](local_exact_order_normal_flatness.md) instead uses the codimension-two Gorenstein Hilbert function and exact special order. Its actual-first-kernel criterion proves this corollary and also treats equal degrees under its separate hypotheses. The projective proof uses [R-0092](saturated_complementary_pairings.md) to obtain perfect complementary pairings before deriving its determinant identity.

The normal-flatness conclusion is subsumed by the broader [R-0093](local_exact_order_normal_flatness.md#supersession). Keep this projective corollary and both proof routes: the degree-zero resultant argument explains the global geometry in a way that is not replaced by the local Hilbert envelope.

## Combined consequence for C0

For the fixed rational quartic C0, when E=O(-7)^2 and the first root is moving, the uniform graded second quotient relation satisfies the hypotheses of STCI-R-0011. Therefore the **full** moving first root is reduced. This is conditional on the hypotheses above and does not constrain arbitrary STCI presentations.

## Current proof navigation

The [filtration chapter](../frameworks/formal-normal-geometry/from_symbols_to_equations.md) explains how these hypotheses differ from arbitrary STCI equations.
