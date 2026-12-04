---
id: STCI-R-0018
title: "Regular formal surfaces cannot lift reduced movement-two singular roots"
kind: theorem
scope:
  characteristic: "algebraically closed field of characteristic zero"
  curve: "fixed C0 and exceptional surface of its blowup"
  hypotheses:
    - "Full reduced finite-flat effective Cartier root Z of class (2,r), r>=2"
    - "Compatible all-orders embedded Cartier lifts define a formal surface regular at every point of the full Z"
statement: "No such all-orders formal Cartier lift exists. In particular, any surviving all-orders Cartier lift of a reduced singular movement-two root must have a singular formal surface at some point of that root."
dependencies:
  - STCI-R-0005
evidence:
  - "research/arguments/spectral/saturated_duality_and_moving_powers.md#smoothing-a-singular-movement-two-root-on-a-regular-formal-surface"
  - "research/arguments/spectral/saturated_duality_and_moving_powers.md#regular-formal-surfaces-and-the-equal-split-root"
independent_audits: []

proofs:
  - name: regular formal surface smoothing and opposing degree bounds
    at: "research/arguments/spectral/saturated_duality_and_moving_powers.md#smoothing-a-singular-movement-two-root-on-a-regular-formal-surface"
    using: 
      - STCI-R-0005
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/spectral/saturated_duality_and_moving_powers.md#regularity-boundary"
legacy_ids: []
supersedes: []
superseded_by: []
limitations:
  - "Regularity of the entire formal lifted surface is essential, not automatic from Cartier lifting."
  - "No exclusion of singular formal surfaces, finite lifts, or arbitrary actual STCI equations is obtained."
  - "The suggested degree-e generalization is not included in this result."
---

# Regular formal surfaces cannot lift reduced movement-two singular roots

## Statement and hypotheses

No such all-orders formal Cartier lift exists. In particular, any surviving all-orders Cartier lift of a reduced singular movement-two root must have a singular formal surface at some point of that root.

- Full reduced finite-flat effective Cartier root Z of class (2,r), r>=2
- Compatible all-orders embedded Cartier lifts define a formal surface regular at every point of the full Z

## Proof, verification, and acceptance

The [regular-surface smoothing proof](../arguments/spectral/saturated_duality_and_moving_powers.md#smoothing-a-singular-movement-two-root-on-a-regular-formal-surface) uses p_*O_Z(7,-1)=O_P1(5)^r, generation and H1 vanishing, algebraization of the lci center, and smoothing on a fixed smooth projective surface. The degree comparison reuses the mechanism of R-0005, without assuming the singular root smooth in the exceptional surface. The [equal-split-root argument](../arguments/spectral/saturated_duality_and_moving_powers.md#regular-formal-surfaces-and-the-equal-split-root) gives a separate Hodge-index proof for that restricted class.


## Limitations

- Regularity of the entire formal lifted surface is essential, not automatic from Cartier lifting.
- No exclusion of singular formal surfaces, finite lifts, or arbitrary actual STCI equations is obtained.
- The suggested degree-e generalization is not included in this result.
