---
id: STCI-R-0026
title: "Flag incidence and conormal geometry of the marked rational quartic"
kind: theorem
scope:
  characteristic: "0, with an explicitly stated characteristic-two fixed-scheme comparison"
  curve: "fixed marked rational quartic C0"
  hypotheses:
    - "The marked missing-middle-coefficient pairing and its incidence flag"
statement: "The marked incidence is a smooth complete flag threefold; degree-two divisor addition is finite flat of degree six; its conormal, contact, and dual geometry have the structures detailed below."
dependencies:
  - STCI-R-0020
evidence:
  - "research/arguments/curve/quartic_dual_flags_and_bitangents.md#divisor-flags-secants-and-bitangent-correspondences"
  - "research/arguments/curve/quartic_conormal_and_contact.md#marked-conormal-normalization-and-higher-contact"
  - "research/arguments/carriers/ruled_surface_degree_criterion.md#2-the-gauss-map-on-the-actual-normalization"
  - "research/arguments/carriers/ruled_surface_degree_criterion.md#3-the-cubic-dual-and-its-normalization"
  - "research/arguments/curve/quartic_dual_flags_and_bitangents.md#characteristic-reach-and-mathematical-status"
  - "research/arguments/curve/quartic_conormal_and_contact.md#7-higher-contact-as-jet-incidence-including-endpoint-schemes"
  - "https://github.com/markluxton1/STCI/blob/6880e35bb6c7ec13c2ba18cc1a0cce328e1d795f/research/computations/quartic_flag_incidence_2026_10_24.json"
independent_audits: []

proofs:
  - name: joint factorization flag conormal contact and ruled Gauss geometry
    at: "#proof-assembly"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "#mathematical-scope-and-complementary-arguments"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "Marked geometry, not an unrestricted quartic classification"
  - "No STCI exclusion follows"
---
# Flag and conormal geometry

## Statement
For the marked pairing b((a,b,c),(A,B,C))=aC+bB+cA, the incidence b=0 is the smooth complete flag F(1,2;3). Addition of effective degree-two divisors is finite flat of degree six, including the nonreduced length-six quadruple-root fiber. The resultant is its ramification divisor, whose pushforward is twice the dual quartic.

In characteristic zero the swap equalizer is the smooth conic b^2+2ac=0; in characteristic two it is a double line, while the flag remains smooth. The conormal normalization is C0 times C0, and the residual map is the symmetric degree-two quotient. The diagonal and the involution graph are distinct sections of square two, meeting at the two marked endpoints.

The third-contact divisor consists of the osculating section and both endpoint fibers. The fourth-contact incidence has length two at each endpoint. The second flag surface is F1, finite birational over the marked dual cubic AC^2+B^2D=0. The Gauss correspondence between the two ruled surfaces is resolved by two endpoint blowups and elementary transformations.

The addition-map boundary fibers have multiplicity partitions: four simple roots give six reduced points; (2,1,1) gives two singles and two doubles; (2,2) gives two singles and a quadruple; (3,1) gives two triples; and (4) gives one length-six point. The swap quotient is a degree-three unordered pair-partition cover, not the conormal normalization; its fixed conic is Legendrian in characteristic zero.

## Hypotheses and quantifiers
These are statements about the specified marked incidence and embeddings. The characteristic-two assertion concerns the swap fixed scheme, not a claim that the flag becomes singular.

## Proof outline
The pairing matrix has determinant minus one, identifying the incidence with the complete flag. Finite divisor addition and local factorization give the degree and fiber lengths. Polar and incidence calculations identify the conormal normalization and contact sections. Local endpoint equations yield the fourth-contact lengths. Ruled-surface Gauss geometry gives the dual normalization and elementary transformations.

## Dependencies
The characteristic-dependent conormal context of R-0020.

## Proof assembly

The nondegenerate marked pairing gives the complete flag, and quadratic divisor addition supplies the finite-flat six-sheeted cover with its scheme-theoretic factorization fibers. Pulling the doubled-point conic back to the flag identifies the conormal incidence; the residual-root product and section calculations determine its contact divisors. The ruled pencil over the osculating-pair line and the actual Gauss formulas give the second scroll and its two endpoint transformations. These constructions must be read together: the unordered pair-partition cover is not the conormal normalization.

- [Marked pairing, factorization fibers and swap](../arguments/curve/quartic_dual_flags_and_bitangents.md#divisor-flags-secants-and-bitangent-correspondences)
- [Conormal product, contact sections and jet schemes](../arguments/curve/quartic_conormal_and_contact.md#marked-conormal-normalization-and-higher-contact)
- [Gauss correspondence and endpoint transformations](../arguments/carriers/ruled_surface_degree_criterion.md#2-the-gauss-map-on-the-actual-normalization)
- [Dual ruled normalization](../arguments/carriers/ruled_surface_degree_criterion.md#3-the-cubic-dual-and-its-normalization)

## Mathematical scope and complementary arguments

The fixed scheme of swap changes in characteristic two while the flag remains smooth. The jet calculation gives length two at each endpoint and distinguishes this from the reduced section intersection. The retained exact factorization certificate concerns the specified marked flag, not an unrestricted dual-variety classification.

- [Characteristic boundaries of the flag](../arguments/curve/quartic_dual_flags_and_bitangents.md#characteristic-reach-and-mathematical-status)
- [Jet schemes and ramification](../arguments/curve/quartic_conormal_and_contact.md#7-higher-contact-as-jet-incidence-including-endpoint-schemes)

## Consequences
A unified geometric model for marked factorization, conormal contacts, and duality.

## Limitations
Do not identify the conormal normalization with C0 inside its containing quadric, or infer an STCI obstruction from these incidence statements.

## Current proof

[Divisor flags, secants and bitangent correspondences](../arguments/curve/quartic_dual_flags_and_bitangents.md), [Marked conormal normalization and higher contact](../arguments/curve/quartic_conormal_and_contact.md).
