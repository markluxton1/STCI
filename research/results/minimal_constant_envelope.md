---
id: STCI-R-0190
type: result
title: Minimal constant transverse envelope and its necessary source extension
scope: "#scope"
statement: "#statement"
proofs:
  - name: "minimal constant envelope and common subscheme"
    at: "research/arguments/torus/minimal_constant_envelope.md#the-minimal-envelope-and-the-common-subscheme"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "exact homogeneous eigenform cost"
    at: "research/arguments/torus/minimal_constant_envelope.md#least-ambient-eigenform-degree"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "quartic-quintic envelope from moving directions"
    at: "research/arguments/torus/minimal_constant_envelope.md#the-quartic-quintic-minimal-envelope"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "actual Koszul extension and syzygy degree"
    at: "research/arguments/torus/minimal_constant_envelope.md#the-source-koszul-extension"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Minimal constant transverse envelope and its necessary source extension

## Scope

An actual proper homogeneous pair of degrees \(a\le b\) in characteristic
zero with entire translated-quartic support. Use the normalized
orbit family and interpolation pencil on the longitudinal parameter
line, not an arbitrarily prescribed moving algebra or only its Chow
cycle.

## Statement

For \(R=k[U^{\pm1},V^{\pm1}]\), let \(B\) be the finite flat transverse
algebra bundle and \(E_{D-2}\) the first intrinsic endpoint interpolation
module. The smallest constant scheme containing the entire moving
family has ideal
\[
 K=\operatorname{Ann}_R E_{D-2}
 =\ker(R\to H^0(B))=I_{\mathrm{gen}}\cap R
 =\bigcap_\lambda I_\lambda .
\]
The coefficient ideal \(J_{\mathrm{coeff}}\) of the original two
normalized rows is the sum of punctured fiber ideals and defines the
largest constant subscheme in every fiber, including the endpoint
fibers by closure. Thus the common subscheme, actual fiber, minimal
envelope and canonical cycle fat-point envelope form a containment
hierarchy. The homogeneous contraction \(\widehat K\) is the largest
longitudinally invariant homogeneous ideal contained in the actual CI
ideal. Its projective image is pure CM.

For a nonzero Laurent coefficient with exponent support \(\Sigma\),
the least degree of a homogeneous eigenform lifting it after monomial
stripping is
\[
 c(f)=\max_\Sigma(3i+4j)-\min_\Sigma(2i+3j)-\min_\Sigma i-\min_\Sigma j.
\]
The existing small-eigenform exclusion when \(M_1\ne0\) requires
\(c(f)>b\) for every nonzero \(f\in K\). For the actual quartic–quintic
example the minimal constant envelope is exactly
\(\mathfrak m_+^3\cap\mathfrak m_-^2\), proved from the dense moving
tangent directions and generic lengths three and two. The common
subscheme has two reduced marks. The respective total lengths of
common subscheme, fiber and envelope are \(2,5,9\).
For a singleton of maximal-ideal nilpotence index \(\rho\) one has
\(\mathfrak m^\rho\subset K\); embedding dimension two forces
\(\rho\) strictly less than the length, so the canonical fat-point
envelope is not always minimal.

For an actual homogeneous inclusion \(\widehat K\subset(F,G)\), choose
homogeneous lifts of the generators \(P_i=A_iF+B_iG\). Any syzygy
\(\sum L_iP_i=0\) of degree \(T\) has cofactor sums
\(H(-G,F)\) with \(\deg H=T-a-b\). At least one minimal first syzygy
has nonzero cofactor sums, so the maximum degree of a minimal first
syzygy is at least \(a+b\). More intrinsically the pullback of
the actual Koszul extension to \(\mathcal I_{Y_{\rm env}}\) is nonsplit,
and its nonzero class belongs to
\[
 \operatorname{Ext}^1(\mathcal I_{Y_{\rm env}},\mathcal O(-a-b))
 \simeq H^0(\omega_{Y_{\rm env}}(4-a-b)).
\]
This uses the height-two ideal inclusion, actual homogeneous lifts
and pure CM envelope, not an ACM or Gorenstein envelope hypothesis.
By naturality of the connecting Ext isomorphism and closed-immersion
duality, the actual class corresponds to the image of the CI adjunction
generator; its annihilator is exactly the ideal of \(Z\) in
\(Y_{m env}\). The cohomology comparison holds in every twist
by containment, independently of equal-degree flat specialization.

[Full proofs](../arguments/torus/minimal_constant_envelope.md).

## Limitations

The minimal invariant envelope by itself need not determine the moving
transverse scheme. The original full pencil encodes the actual
embedded algebra; the established quadric block and small-eigenform
bounds remain independent prior inputs, not new obstructions from this
rephrasing. Neither the nonsplit extension nor its syzygy consequence
is proved impossible for every singleton.

## Review

Source `STCI-223-envelopes-pencil-syzygies-2026-12-18.md`. Creative
intake separated the minimum envelope from the cycle envelope and
existing interpolation theorem. The constructive and fresh correctness
reviews independently recovered the scheme-image identities, exponent
cost, exact dense moving-tangent example, nonzero actual extension and
minimal-syzygy argument. Primary literature review verified scheme
image, diagonal evaluation, duality and Koszul inputs; in particular
the induced cohomology surjection gives the same inequality as the
existing flat-specialization comparison by actual containment and the minimum envelope need not have the degree of
the CI. Editorial review centralized the algebra-bundle evaluation
resolution in the interpolation owner. The final integrated critic independently checked the natural
connecting Ext and duality identification, the exact annihilator,
and corrected the distinction from the flat-specialization comparison.
No general singleton exclusion or strategic reranking follows.
