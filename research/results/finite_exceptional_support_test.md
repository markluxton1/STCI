---
id: STCI-R-0139
type: result
title: A finite exceptional-thickening test for sole support
scope: "#scope"
statement: "#statement"
proofs:
  - name: degree exhaustion and Artinian nilpotence
    at: "research/arguments/normal-geometry/exceptional_jet_and_flag_comparison.md#finite-exceptional-support-test"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# A finite exceptional-thickening test for sole support

## Scope

A proper pair of degrees \(a,b\) in \(\mathbf P^3\) contains a smooth integral degree-\(c\) curve \(C\), with exact normal orders \(p,q\). On the blow-up of \(C\), let \(W\) be the strict equation intersection and \(E\) the exceptional divisor. No normality hypothesis on either carrier.

## Statement

Set \(n=\lfloor ab/c\rfloor-pq\). For \(n\ge1\), the generic length of \(W\cap nE\) over \(C\), weighted by degrees of horizontal components, is \(m_C-pq\). Thus it determines the degree of the remaining cycle downstairs. If \(c\mid ab\), sole support is equivalent to that generic length equaling \(n\). At zero budget the residual degree is already \(ab-cpq\).

## Proof

See the [finite exceptional test](../arguments/normal-geometry/exceptional_jet_and_flag_comparison.md#finite-exceptional-support-test). For smaller thickenings the measured length only gives an upper bound for residual degree. The test is for actual pairs, not existence of lifts of freely specified jets.

## Limitations

This tests actual proper pairs. It does not assert that arbitrary exceptional jets lift or that exceptional fibers are absent.

## Review

The independent correctness and literature passes reconstructed the pushforward degree, the field-degree weighting and the uniform Artinian truncation bound. In particular vertical fibers consume no horizontal degree. Neither the result nor its review asserts surjectivity of the equation restriction maps.
