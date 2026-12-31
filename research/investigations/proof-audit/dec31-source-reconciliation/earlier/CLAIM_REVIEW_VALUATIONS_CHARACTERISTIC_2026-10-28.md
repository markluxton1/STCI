# Claim-level review: valuations, weighted initials, and characteristic comparison

**Status:** preliminary source-to-source scope reconciliation, not independent proof verification. No new theorem promoted.

The five interfaces below were checked against the named surviving documents. They are not a complete audit of the 532 notes.

## 1. Valuation coordinates and domain

- Sources: `research/notes/2026-10-23-intrinsic-coefficient-valuations.md` (`notes/2026-10-23-intrinsic-coefficient-valuations.md`), `research/notes/2026-10-26-weighted-initials-normal-boundary.md` (`notes/2026-10-26-weighted-initials-normal-boundary.md`)
- **Relationship:** The valuation construction depends on a chosen rational normal frame; for arbitrary formal series, unbounded coefficient valuations can make a naive weighted minimum undefined. The later note explicitly inherits these restrictions.
- **Disposition:** Keep both: the earlier note provides the intrinsic/contact framework; the later develops full initial ideals and chamber calculations.
- **Boundary:** PROVISIONAL; neither is a global obstruction.

## 2. Full initial ideal versus generator initials

- Sources: `research/notes/2026-10-26-weighted-initials-normal-boundary.md` (`notes/2026-10-26-weighted-initials-normal-boundary.md`), `research/notes/2026-10-23-quartic-characteristic-conormal.md` (`notes/2026-10-23-quartic-characteristic-conormal.md`)
- **Relationship:** Both emphasize that cancellations can add higher-order generators absent from the two displayed initial forms. The weighted note gives a separate local algebra example; the characteristic note gives the prescribed quartic pair.
- **Disposition:** Keep both as distinct worked examples; cross-link instead of merging.
- **Boundary:** Do not infer STCI from a monomial-free tropical locus.

## 3. Characteristic jump of prescribed (4,4) pair

- Sources: `research/notes/2026-10-23-quartic-characteristic-conormal.md` (`notes/2026-10-23-quartic-characteristic-conormal.md`), `research/results/quartic_mu4_degeneration.md` (`results/quartic_mu4_degeneration.md`)
- **Relationship:** The note describes four characteristic-zero components indexed by fourth roots of unity, coalescing into length-four transverse structure in characteristic two; the result record is the canonical authority for the prescribed pair.
- **Disposition:** Retain explanatory note, refer to result for exact accepted scope.
- **Boundary:** The prescribed-pair calculation does not establish unrestricted characteristic-zero STCI nonexistence.

## 4. Conormal characteristic dependence

- Sources: `research/notes/2026-10-23-quartic-characteristic-conormal.md` (`notes/2026-10-23-quartic-characteristic-conormal.md`), `research/results/quartic_conormal_characteristic_jump.md` (`results/quartic_conormal_characteristic_jump.md`)
- **Relationship:** The explanatory note uses the characteristic-dependent splitting; the result record is authoritative for the exact splitting statement.
- **Disposition:** Avoid duplicating a new proof in navigation; retain note as explanatory evidence.
- **Boundary:** Do not infer impossibility in all characteristics from nonsplitting: positive-characteristic STCI examples exist.

## 5. Filtration and boundary torsion

- Sources: `research/notes/2026-10-26-weighted-initials-normal-boundary.md` (`notes/2026-10-26-weighted-initials-normal-boundary.md`), `research/results/local_filtration_comparison_defect.md` (`results/local_filtration_comparison_defect.md`)
- **Relationship:** The weighted example records integral coefficient torsion and additional initial generators. The result addresses a scoped local comparison defect, not a global vanishing theorem.
- **Disposition:** Keep as separate scope; flag any attempted bridge to global surface equations for future audit.
- **Boundary:** No promotion beyond exact hypotheses of result record.

## Outstanding independent checks

1. Rerun the local weighted-initial-ideal example and verify its claimed chamber decomposition and lifted syzygies.
2. Check exact hypotheses of the promoted conormal and mu4 results before incorporating any general characteristic claims.
3. Trace whether any archived failed computation supplies a counterexample to a provisional global extrapolation.
4. Build claim-level references for the remaining notes; do not collapse distinct notes solely by shared terminology.
