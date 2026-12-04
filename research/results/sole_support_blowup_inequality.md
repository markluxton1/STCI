---
id: STCI-R-0094
type: result
title: Nef exceptional-divisor inequality for a sole-support intersection
scope: "#scope"
statement: "#statement"
proofs:
  - name: effective strict intersection and nef exceptional class
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/results/connected_normal_directions.md#review"
---

# Nef exceptional-divisor inequality for a sole-support intersection

## Scope

Let B be a smooth projective threefold and let two effective Cartier divisors \(D_1,D_2\) have no common surface and intersect with sole reduced support a smooth curve T, with cycle \(c[T]\). Put r,s for their exact orders along T and \(A_i=\deg(\mathcal O_B(D_i)|_T)\). 
## Statement

If a line bundle M of degree \(\lambda\) makes \(N_{T/B}^{\vee}\otimes M\) nef, then
\[
 A_1s+A_2r\le\lambda c+(\deg N_{T/B}-\lambda)rs.\tag{2}
\]
The orders are generic orders, and the statement permits a zero horizontal degree after blowup.

## Proof

Blow up T by \(\beta:B_2\to B\), with exceptional divisor \(E_2\), and put \(D_1'=\beta^*D_1-rE_2\), \(D_2'=\beta^*D_2-sE_2\). Neither strict divisor contains \(E_2\). Any common surface outside \(E_2\) would descend to a common surface downstairs. Thus their intersection cycle Z is proper and effective, possibly zero. Off \(E_2\) it maps to the intersection outside T, which is empty by sole support; hence all its components lie in \(E_2\).

Use the convention \(E_2=\mathbf P_{\rm lines}(N_{T/B})=\mathbf P_{\rm quot}(N_{T/B}^{\vee})\) and \(\xi=c_1(\mathcal O_{E_2}(1))=-E_2|_{E_2}\). The blowup intersection identities are
\[
 \beta_*E_2^2=-[T],\qquad\deg E_2^3=-\deg N_{T/B}.
\]
Expansion of the strict divisor product therefore gives
\[
 \beta_*Z=(c-rs)[T],\qquad
 E_2\cdot Z=A_1s+A_2r-rs\deg N_{T/B}.
\]
In particular the degree over T is \(c-rs\), including all scheme multiplicities, and vertical fibers have pushforward zero. The tautological class \(\xi+\pi_{E_2}^*M\) is nef under the stated vector-bundle hypothesis. Pairing with the entire effective Z yields
\[
 0\le -A_1s-A_2r+rs\deg N_{T/B}+\lambda(c-rs),
\]
which is (2). A vertical fiber has \(\xi\)-degree one and pulled-back M-degree zero, so its positive contribution is retained even if \(c-rs=0\).
[Exceptional bundle convention](https://stacks.math.columbia.edu/tag/0FUT).

## Applications and limitations

The [constant-section application in R-0077](connected_normal_directions.md#application-to-the-marked-constant-section)
uses the actual normal bundle of the surviving section to obtain its
next-order and deep-contact bounds. This inequality concerns a proper
intersection with sole smooth reduced support; residual curves outside the
center would require a different accounting. Vertical exceptional fibers
are included in the effective cycle, not discarded by pushforward.
