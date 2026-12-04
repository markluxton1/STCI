---
id: STCI-R-0102
type: result
title: Differential obstruction to descent along a prescribed Cartier ray
scope: "#scope"
statement: "#statement"
proofs:
  - name: uniqueness of the pulled-back divisor and tangent-kernel test
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/carriers/conductor_descent_algebra.md#7-what-is-reusable-and-what-remains-to-compute"
---

# Differential obstruction to descent along a prescribed Cartier ray

## Scope

Let `nu:S->X` be a finite birational normalization of an integral projective surface over an algebraically closed characteristic-zero field, `L` invertible on X, and `H=nu*L`. Suppose the full reduced inverse support of an integral curve C is a nonzero smooth ample Cartier curve c mapping isomorphically to C. Suppose a section Q of H has divisor m c. Let p be a smooth point of S outside c, h a local frame of L at nu(p), and q=Q/(nu*h).

## Statement

If some v in ker(dnu_p) satisfies dq_p(v)!=0, no positive power of L has a section with zero support exactly C.

## Proof

Indeed, a hypothetical section of L^b pulls back to a divisor r c. Since `(r-mb)c~0`, intersection with an ample divisor gives r=mb. The ratio to Q^b has divisor zero on normal projective integral S, so is a nonzero scalar. Its local expression is lambda q^b. Every pulled-back function annihilates ker(dnu_p), whereas

    d(lambda q^b)_p(v)=lambda b q(p)^(b-1)dq_p(v)!=0.

This contradiction uses q(p)!=0 and characteristic zero. A different downstairs frame multiplies q by a pulled-back unit, whose derivative kills ker(dnu_p), so the test is frame independent. The target X may be singular: its Zariski tangent space suffices. [Plane projection examples](../arguments/carriers/projection_support_differential_obstructions.md) realize this obstruction even when full inverse support and the upstairs divisor class both pass.

## Limitations

The hypothesis that Q is a section of the pullback of an actual downstairs line bundle is essential for this comparison. The unit-power lemma applies to the full nilpotent structure, while this differential test can already detect a nonzero first defect. In characteristic p, the derivative of a p-th power is zero; the all-power conclusion is unavailable. The proof is separated from the [conductor account](../arguments/carriers/conductor_descent_algebra.md#6-differential-obstruction-on-a-prescribed-cartier-ray); the [plane family (R-0017)](singleton_plane_conductor_descent.md) exhibits this geometric test for an explicit member. It does not classify all inverse supports or assert that vanishing of the differential is sufficient for descent.
