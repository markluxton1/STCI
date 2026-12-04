---
id: STCI-R-0100
type: result
title: Multiplication determinant on a saturated curvilinear flag
scope: "#scope"
statement: "#statement"
proofs:
  - name: adapted DVR basis and telescoping of valuations
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/residuals/quasiprimitive_residual_cycles.md#a-uniform-first-normal-bound"
---

# Multiplication determinant on a saturated curvilinear flag

## Scope

Let R be a complete DVR, K its fraction field, and B a finite flat
R-algebra whose reduced quotient is R and whose generic fiber is
K[y]/(y^m). Let B_i be the saturated order flag

    B_i = B intersect (y^i) B_K,  B_0=B, B_m=0.

Suppose its successive quotients are invertible R-modules, globally denoted
E_i=L^i(D_i), with D_0=D_1=0. These are the hypotheses used by the
repository's quasiprimitive BF filtration; an unsaturated I-adic flag is
insufficient. Take q in B_1 whose class in E_1 is nonzero over K. Write its
first-class vanishing order as t_q.

## Statement

For q as above, the cokernel B/qB has a free part of rank one and finite torsion satisfying

    length_R tors(B/qB) = (m-1)t_q + ord(D_(m-1)).       (RC)

The formula uses the full saturated flag, including nonprimitive special fibers; no choice of a generator at the closed point is required.

## Proof

Choose an R-basis b_0=1,b_1,...,b_(m-1) adapted to the saturated flag.
This is possible because every quotient is free over the DVR. Multiplication
by q has zero row indexed by b_0 and zero column indexed by b_(m-1).
The remaining square block, rows 1,...,m-1 and columns 0,...,m-2, is
triangular with nonzero diagonal. Its i-th diagonal entry is the leading
map E_i -> E_(i+1), and therefore has valuation

    t_q + ord(D_(i+1)) - ord(D_i).

All other maximal minors vanish. Thus the cokernel is one free copy of R
plus a finite torsion module whose length is the valuation of this
determinant. Summing proves

    length_R tors(B/qB) = (m-1)t_q + ord(D_(m-1)).       (RC)

Higher coefficients of q affect off-diagonal entries but do not affect
this determinant. No assumption that q itself generates the quotient
direction at the closed point is needed.

## Limitations

This is the local algebra mechanism in [R-0019](quasiprimitive_residual_cycles.md). The [residual-cycle application](../arguments/residuals/quasiprimitive_residual_cycles.md#residual-intersection-statement) also needs a proper auxiliary intersection, while the [first-normal bound](../arguments/residuals/quasiprimitive_residual_cycles.md#a-uniform-first-normal-bound) uses a primitive horizontal kernel. The local formula itself has no characteristic restriction and does not imply a scheme decomposition. The unsaturated ordinary filtration is not a substitute.
