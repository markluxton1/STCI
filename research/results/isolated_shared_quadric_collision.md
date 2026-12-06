---
id: STCI-R-0140
type: result
title: A sharp reduced translated CI with a collision of quadric labels
scope: "#scope"
statement: "#statement"
proofs:
  - name: explicit sextic-octic family and invariant lower bound
    at: "research/arguments/torus/translated_quadric_collision_controls.md#3-two-exact-sexticoctic-controls"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# A sharp reduced CI quadric-label collision

## Scope

Reduced proper homogeneous complete intersections over an algebraically closed field of characteristic zero whose entire support consists of the fixed rational quartic's translates.

## Statement

The first degree product allowing distinct reduced branches on a common supporting quadric is \(48\). There is a proper reduced \((6,8)\) family in which precisely one pair of quadric labels coalesces while its two curves remain distinct and reduced.

## Proof

The [exact family and sharpness argument](../arguments/torus/translated_quadric_collision_controls.md#3-two-exact-sexticoctic-controls) checks all roots and accounts for the whole degree. Its second family is a separate comparison, in which the two branches themselves collide.

## Limitations

The degree bound is for reduced all-translated CIs with two distinct supports on one quadric, not arbitrary CI schemes or nonreduced cycles.

## Review

Independent correctness and editorial reconstructions checked the two opposite signs, all root multiplicities, properness, coincidence of exactly one pair, and exclusion below degree product \(48\). The result is a control on reduced arrangements; it does not connect the singleton cycle to the reduced CI closure.
