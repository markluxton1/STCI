---
id: STCI-R-0163
type: result
title: Exact minimal-extra-ramification sheet descent and residual degree bound
scope: "#scope"
statement: "#statement"
proofs:
  - name: free remainder basis and fixed-factor removal
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Minimal-extra-ramification sheet descent

## Scope

Characteristic zero, algebraically closed field, actual proper pair of
degrees \(a\le b\) supported solely on the fixed rational quartic, \(ab=4m\).
In a fixed normalized transverse chart consider the proposed minimal
extra cover \(t=H(X)=X^{n-1}(X-1)\), \(X=r^d\), \(n\ge2\),
with scaling stabilizer \(\mu_d\); the cover degree is \(nd\). In the reverse-base orientation take \(X=r^{-d}\) after rescaling.
Use eigenvector generators with their scalar weights stripped. The
forward chart is \([1:r:r^3U:r^4V]\) with a polynomial cover in \(r\).

## Statement

The embedded ideals factor through the proposed cover exactly when the
ideal of all coefficients of both row remainders modulo
\(S^n-S^{n-1}-t\) has generic colength \(m\).
In the descent case this also holds at all finite target values.
The recurrence fiber and stationary fiber alone are insufficient.

Assume this factorization holds. Remove the greatest common factor from all sheet transforms of a degree
\(a\) generator. If the residual homogeneous factor has degree
\(c>0\) and order \(j\) on the tangent line \(V(z,x)\), then
\[
 cb/4\le(c-j)^2 .
\]
This inequality is independent of cover orientation. In the forward
polynomial orientation every nonconstant scalar-descending homogeneous
factor contains that tangent line. In particular if \(b>4a\) the smaller
generator descends projectively and must contain the line.

## Proof

The [remainder test](../arguments/torus/longitudinal_recurrence_and_sheet_descent.md#2-an-exact-test-with-both-rows)
uses the separable Vandermonde change of basis and continuation through
the proper punctual Hilbert scheme. At the special targets the free
basis records the nonreduced fibers. The
[fixed-factor argument](../arguments/torus/longitudinal_recurrence_and_sheet_descent.md#4-what-must-move-and-how-much-degree-it-costs)
lifts the invariant gcd to a homogeneous factor, uses the common colon
ideal and plane Bézout. The trace on the disjoint line excludes a
projectively descending factor avoiding the tangent line.

## Review

Independent reconstruction checked the generic and special remainder
test, eigenvector lifts, gcd descent, colon length, orientation
restriction and critical residue argument. The [exact local controls](../computations/verify_recurrence_remainders.py)
check the coincidence identity and show why both special fibers cannot
replace generic descent. They do not realize a homogeneous singleton.

## Limitations

No existence assertion or converse to the residual inequality. Reversing
the base in a fixed chart is not switching physical endpoint charts.
The residue proof is not asserted for the reverse polynomial orientation.
