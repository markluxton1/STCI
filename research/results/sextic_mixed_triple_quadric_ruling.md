---
id: STCI-R-0141
type: result
title: Marked ruling and singular point for the mixed sextic triple
scope: "#scope"
statement: "#statement"
proofs:
  - name: normal coefficient and restriction to the ruling
    at: "research/arguments/carriers/sextic_exceptional_order_histories.md#3-a-repeated-ruling-and-a-forced-singular-point-in-the-surviving-mixed-case"
    using: [STCI-R-0094]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Marked ruling and singular point for the mixed sextic triple

## Scope

An actual proper sole-support characteristic-zero \((6,6)\) pair with exact normal orders \((1,2)\). Use the mixed constant direction \(u+v=0\) after torus normalization, where \(v=y-t^3,\ u=w-t^4-\tfrac32tv\), and the degree-three or degree-four triple defects of the cited proof.

## Statement

The residual ruling of the order-two sextic on the smooth supporting quadric passes through the direction-agreement point \(t=2,\ y=8\), and the order-one sextic is singular there. In degree three the ruling occurs with multiplicity two or three, and the space of possible order-two sextics satisfying the stated triple jet equations has dimension five; its ruling image is the three-dimensional space \((y-8)^2k[y]_{\le2}\). In degree four the ruling can be simple only if the quadratic correction is regular at \(2\) and has value \(1/24\).

## Proof and replay

See the [marked ruling calculation](../arguments/carriers/sextic_exceptional_order_histories.md#3-a-repeated-ruling-and-a-forced-singular-point-in-the-surviving-mixed-case) and the [actual sextic screen](../arguments/carriers/sextic_exceptional_order_histories.md#4-bounded-actual-equation-screen-and-what-remains). The geometry does not depend on the rank computation. Run `python3 research/computations/verify_sextic_exceptional_triple.py` for exact ranks \(79,82\).

## Limitations

This does not exclude the remaining double/triple ruling patterns, the degree-four mixed row, or the genuinely two-order-one sextics.

## Review

Independent correctness, editorial and literature reviews reconstructed the double ruling and the constraint at its marked point. The direct restriction to the smooth residual arc proves singularity even for the tuned simple-ruling case. A separate independent calculation reproduced the pole orders and the defect-budget contradiction for a quadruple ruling. Independent integer elimination reproduced both ranks. Neither carrier is assumed normal; the statement is not an exclusion of the remaining mixed cases.
