---
id: STCI-R-0157
type: result
title: Extreme longitudinal weights strengthen the singleton Loewy bound
scope: "#scope"
statement: "#statement"
proofs:
  - name: two endpoint triangles, extreme ranks and binary Gram complement
    at: "#proof"
    using: [STCI-R-0155, STCI-R-0042, STCI-R-0084]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Extreme longitudinal weights strengthen the singleton Loewy bound

## Scope

Algebraically closed field of characteristic zero, actual proper degree-\((a,b)\) CI with sole reduced support the fixed quartic, \(5\le a\le b\), \(m=ab/4\). Write \(r\) for the last nonzero power of the generic transverse maximal ideal.

## Statement

\[
3r\ge 2(a+b-4)+2,\qquad 17r>10a+12b-44.
\]
The actual inverse system uses at least \(\lfloor b/a\rfloor+1\) longitudinal weights. Its two extreme weights have generic cyclic ranks at most \(m\), even when individual interior weights do not. The [full inequalities](../arguments/torus/singleton_extremal_rank_bounds.md) include an additional quadratic refinement and mixed-derivative rank bounds. In particular \((6,6)\) requires \(r\ge6\) and \((6,8)\) requires \(r\ge8\), not merely the older strict conormal bound \(r\ge7\) in the latter case.

## Proof

Use the [exact interpolation](../arguments/torus/singleton_weight_availability.md#1-exact-two-endpoint-triangles) of the singleton specialization of R-0155. Coupled forced rows constrain the weight interval, while actual equation powers force a minimum number of occupied weights. Specialization gives the cyclic rank bound for extreme functionals. Their first nonzero binary row has an apolar length lower bound. The last narrow band would give an extreme-weight quotient whose homogeneous Gram rectangle has orthogonal complement of dimension at most two; multiplication and characters force that quotient to be free, contradicting R-0084. See the [complete argument](../arguments/torus/singleton_extremal_rank_bounds.md#1-coupled-forced-rows-at-low-order).

## Review

Fresh-context reconstruction checked the endpoint congruences, all-order interpolation induction, coupled rows, apolar rank inequalities and small-complement freeness argument. The finite required nullities and representative availability checks were replayed by exact integer and independent fraction elimination.

## Limitations

Necessary conditions on actual pairs, not classification of the nonlinear rank locus, nor a CI assumption on a full limit.
