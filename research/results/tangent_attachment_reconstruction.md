---
id: STCI-R-0178
type: result
title: Tangent reconstruction and negative section from full vertical attachments
scope: "#scope"
statement: "#statement"
proofs:
  - name: "exact tangent-double contact by residual linkage"
    at: "research/arguments/torus/orbit_tangent_attachment_reconstruction.md#relation-bundle-and-exact-contact-of-the-tangent-double"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "negative section and full two-end linear reconstruction"
    at: "research/arguments/torus/orbit_tangent_attachment_reconstruction.md#the-unique-negative-section"
    using: [STCI-R-0042]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "elementary divisor direction jets and necessary agreement"
    at: "research/arguments/torus/orbit_tangent_attachment_reconstruction.md#directional-jets-and-required-agreement"
    using: [STCI-R-0042]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "one-end fifteen-coefficient tangent recovery and degree-seven incidences"
    at: "research/arguments/torus/orbit_tangent_attachment_reconstruction.md#at-most-fifteen-directional-jet-coefficients"
    using: [STCI-R-0001, STCI-R-0042, STCI-R-0177]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Tangent reconstruction and negative section from full vertical attachments

## Scope

An actual characteristic-zero singleton pair in the scope of
[R-0177](positive_summand_upper_bound.md) with generically curvilinear
transverse algebra of length \(m>1\). Use its full vertical primary
components \(W_0,W_\infty\) of the stripped orbit pair, formed before
first-order reduction, not the separated special fibers. D is the sum
of stripped row widths; \(w_*<D\) is the least width with nonzero first
transverse row. The true tangent morphism tau has degree delta.

## Statement

The first-order relation bundle is
\[
 \mathcal K=\ker(\mathcal O^2\to
       \pi_*(\mathfrak n\mathcal O_W/\mathfrak n^2\mathcal O_W)).
\]
For a direction map psi of degree e with primitive binary pair, let
\(K(\psi)\) be the summed excess contact length of its square-zero
double with W over the reduced-section contact. Evaluation gives the
line quotient of K of degree \(e-K(\psi)\). For the actual tau,
residual linkage and the saturated generic power filtration of the
horizontal algebra give
\[
 K(\tau)=D+\delta+\deg L_{m-2}\ge D+(m-1)\delta.
\]
Here \(L_j\) denotes the j-th saturated power quotient line.
The quotient for tau has degree \(-\nu\), kernel degree \(-\mu\),
\(0\le\mu\le w_*<D\le\nu\), and the ruled surface is
\(\mathbb F_{\nu-\mu}\). Tau is the unique negative section: all other
directions satisfy \(K(\psi)-\deg\psi\le w_*\).
Thus solving for any nonzero degree-\((D-1)\) first-order relation
row on both full W schemes, then taking its primitive kernel, recovers
the true tangent; without widths use the first nonzero degree.

Locally write the elementary divisors as alpha, beta at each end,
\(\ell_i=\beta_i-\alpha_i\) the intrinsic direction-jet length, and
\(h_i\) the agreement length of tau with this jet. Then
\[
 \sum_i(2h_i-\ell_i)\ge m\delta+D-w_* .
\]
For a nonconstant tangent put
\(d_{\rm tan}=\lfloor 8-(4(a+b)-14)/(m-1)\rfloor\le7\).
At the longer jet, \(h_L>d_{\rm tan}+\delta\) and
\(\min(\ell_L,2d_{\rm tan}+1)>d_{\rm tan}+\delta\).
Its first at most fifteen directional-jet coefficients suffice: a
homogeneous Padé linear system with unknown primitive pair of degree
at most \(d_{\rm tan}\) recovers the map after cancellation. The
one-end uniqueness follows from the joint contact bound; merely
solving the truncated system would not suffice.

Degree seven additionally requires both first-layer endpoint losses
to be four in the projective double; equivalently in the fixed orbit
frame tau=[P:Q] has \(P(0)=0\) and \(2Q(\infty)=3P(\infty)\).

[Proof and explicit two-mark control](../arguments/torus/orbit_tangent_attachment_reconstruction.md).

## Limitations

The negative-section reconstruction uses only first-order reductions; it
does not thereby recover higher scheme structure or the homogeneous ideal.
The [full interpolation theorem](../arguments/torus/orbit_endpoint_interpolation.md#the-interpolation-formula)
uses the untruncated attachments and D to recover the entire homogeneous ideal.
It needs the full primary attachments of one actual pair and its
generically curvilinear hypothesis. The fifteen-coefficient bound
further assumes movement. The explicit quartic–quintic check is an
entire arrangement on two marks, not a singleton.

## Review

Source `STCI-tangent-map-from-endpoints.tex`. Fresh independent
correctness reconstructed the evaluation quotient, linkage and
saturation inside the linkage ideal, exact contact, negative section,
elementary-divisor and interpolation inequalities, projective double
losses, and degree bound. Literature checked residual duality,
rank-two splitting on the parameter line and the applicable
characteristic-zero degree exclusion (Djaljapayan, Thm. 1.1).
Creative and constructive comparison retained the independent
lower-contact mechanism and gave the explicit quartic–quintic
determinant check; editorial review clarified the transverse frame,
individual jet counts and retrieval locators.

The final integrated critic checked the conditional hypotheses, dependence on
positive widths and the separate retrieval of the full interpolation theorem.
