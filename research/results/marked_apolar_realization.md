---
id: STCI-R-0155
type: result
title: Marked dualizing-section rank criterion for a prescribed complete-intersection cycle
scope: "#scope"
statement: "#statement"
proofs:
  - name: binary apolarity and transverse rank equality
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Marked dualizing-section rank criterion for a prescribed complete-intersection cycle

## Scope

Characteristic zero; distinct marked translated quartics \(C_i\), positive degrees \(a\le b\) with \(ab=4m\), and positive multiplicities \(n_i\) summing to \(m\).
Let \(W\) be the thickened union with ideal sheaf \(\bigcap_i\mathcal I_{C_i}^{n_i}\) and \(d=a+b-4\).

## Statement

The geometric points of the bidegree-\((a,b)\) CI fiber over this cycle are in bijection with projective dualizing sections
\( [\theta]\in\mathbf P H^0(W,\omega_W(-d))\)
having central binary catalecticant of rank \(a\), with the cyclic transverse lengths bounded by the prescribed caps. The precise matrix is defined in the [proof](../arguments/torus/marked_apolar_realization.md#1-statement-and-proof). At every such point the caps are equalities, and the annihilator of \(\theta\) defines the actual homogeneous CI.

## Proof

In the [complete rank proof](../arguments/torus/marked_apolar_realization.md#1-statement-and-proof),
the central binary apolar algebra gives a lower bound of \(ab\) for the rank of the Gram pairing, and the transverse lengths give the same upper bound. The invertible central Gram minor splits off the entire rank over the longitudinal polynomial ring. The resulting free quotient has the central binary CI; lifting its two generators and applying graded Nakayama proves the required homogeneous CI. Conversely the CI dualizing generator yields the rank and the prescribed lengths.

## Review

The rank-to-freeness implication, Čech duality, converse and opposite-pair control were independently reconstructed and the finite exact verifier replayed. This identifies geometric points, not a scheme-theoretic isomorphism or a uniform existence theorem. The full proof and comparison to existing CI recognition remain in the linked argument.

## Limitations

The existence of rank-admissible sections on arbitrary prescribed cycles is not proved.
