---
id: STCI-R-0133
type: result
title: "Normalized sectional genus and marked adjunction correction"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "finite duality and numerical adjunction"
    at: "research/arguments/carriers/normalization_sectional_genus_adjunction.md#sectional-genus-of-a-nonnormal-member-an-adjunction-test-on-its-normalization"
    using: []
    review:
      state: pending
      at: "#review"
---
# Normalized sectional genus and marked adjunction correction

## Scope

Over an algebraically closed field of characteristic zero, let an integral degree-\(a\) carrier \(S\subset\mathbf P^3\) be generically regular along its sole smooth support \(C\), with an actual mate. Let \(d,g_C\) be the degree and genus of \(C\), let \(X\to S\) be the normalization, \(g\) the genus of a general section of the pulled-back hyperplane class \(H\), and \(\pi:Y\to X\) the minimal resolution. Write \(C'\) for the strict mark, \(\Delta=C^2-(C')^2\), and \(K_{\rm rel}=K_Y-\pi^*K_X\) numerically.

## Statement

The reduced inverse mark is isomorphic to \(C\). With \(B\) the divisorial conductor, \(B\cdot H=a(a-3)+2-2g\) and
\[
\Delta-K_{\rm rel}\cdot C'=\frac{d(d-2+2g)}a-d-2g_C+2\ge0.
\]
For the fixed rational quartic this is \(8(g+1)/a-2\), so \(g\ge a/4-1\), strictly if the mark meets the singular locus of the normalization.

## Proof

See the [proof owner](../../research/arguments/carriers/normalization_sectional_genus_adjunction.md#sectional-genus-of-a-nonnormal-member-an-adjunction-test-on-its-normalization) and its mathematical premises.

## Limitations

The minimal-resolution sign does not require a Q-Gorenstein normalization. The actual mate and generically regular support are essential; the inequality alone does not produce a mate.

## Review

Pending fresh-context independent verification. The original frontier proof has been transferred and its mathematical scope reviewed by the lead; no independent acceptance is asserted.
