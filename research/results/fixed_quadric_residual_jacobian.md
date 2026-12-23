---
id: STCI-R-0169
type: result
title: "General fixed quadric residual excludes all normal lifts"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "finite index tuples and weighted Jacobian collision"
    at: "research/arguments/carriers/fixed_quadric_residual_jacobian.md#finite-weighted-divisor-class-test"
    using: [STCI-R-0113, STCI-R-0121, STCI-R-0168]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# General fixed quadric residual excludes all normal lifts

## Scope

Over C, fix the rational quartic C on its unique smooth quadric Q
and a>=5. Vary R in the complete system |O_Q(a-1,a-3)|.

## Statement

There is a nonempty Zariski open of smooth R with reduced R|_C
such that **every** normal integral degree-a surface S cutting exactly
C+R on Q lacks a sole-support mate for C in every degree.

Over the smooth transverse residual locus, any actual mate has
indices k_i at the distinct contacts p_i (including index one at
smooth points). Set m=lcm k_i, d=4m/a. Then d is integral,
sum (1/k_i)=8-16/a, at least one k_i=1, and
\[
 \mathcal O_R\big(\sum_i (m/k_i)p_i\big)\simeq\mathcal O_R(d).
\]
The index tuples belong to a finite set for each a by R-0121; each
unequal weighting of the required degree is exceptional on the
irreducible ordered contact cover.

## Proof

[Weighted Jacobian collision and finite index tuples](../arguments/carriers/fixed_quadric_residual_jacobian.md).
The class test is forced by an actual mate, not an extra obstruction
after Hodge equality for a specified actual carrier. Special residuals,
nonnormal lifts, and multiple-C quadric restrictions remain outside
this dense-open conclusion. The earlier weighted theorem for a
general lift of every fixed effective residual is retained.

## Limitations

The nonempty open is in the residual linear system at fixed degree. No conclusion is asserted for special residuals, nonnormal carriers or quadric cuts containing multiple copies of C. The test on an actual normal lift is not a second condition beyond Hodge equality.

## Review

The December 23, 2026 Batch 7 fresh correctness reconstruction checked
the marked axis A-type indices from R-0168, R-0121 for isolated
singularities even with other non-ADE points, R-0113 for the minimum
Cartier mate, the actual Cartier cut on R, closedness of the degree-zero
line-bundle condition on an irreducible finite ordering cover,
smooth tangency degeneration (including a=5), finite etale Jacobian
torsion and the positive-genus contradiction. Primary literature checks
confirmed the classical marked index and Hodge inputs; Huh's weaker
polar-degree bound also suffices. This is a bounded proof audit,
not an exhaustive priority determination.
