# December 24–28 STCI source reconciliation

Scope: the fixed rational quartic over an algebraically closed field of
characteristic zero. Pinned to [main at 1132587e](https://github.com/markluxton1/STCI/tree/1132587e7c8522d30556664d9b88dfd2c5e3aec1)
after the December 24 [prior source reconciliation](../README.md#december-24-final-chat-coverage-review).

This is a **source-preservation and comparison pass**, not a mathematical
acceptance of the new claims. It makes the complete recovered saved work
available on GitHub for the next review, with one location per note and
links to the established mathematical owners. No previously reviewed Result
or strategic priority is superseded merely by being contradicted in a source.

## Where to start

- [Actual equations, predecessor conics, partition and contact tests](equations/README.md):
  15 notes; from the last multiplication layer and low-degree carriers to
  common-factor boundary graphs, simultaneous endpoint jets and primitive
  pairs. The actual homogeneous pair—not independent formal local equations—
  is the test. The prior [penultimate theorem](../../../results/penultimate_coordinate_sections.md)
  and [adjugate sequence](../../../arguments/normal-geometry/penultimate_equation_bundle.md)
  remain the accepted starting point.
- [Marked moduli, forgetful maps and flat limits](moduli/README.md):
  14 notes, the paper, source package, and diagram. The
  [working agreement](moduli/STCI-moduli-working-agreement.md) defines the
  design objectives. In particular distinguish relative position
  compactification, embedded Hilbert-graph closure, and pure primary scheme;
  the later flatness counterexample must be read with the earlier candidate
  models. The source package is unpacked for reproducible review.
- [Pure structures and moment minima](moments/README.md): nine notes and
  three exact Python programs. Keep the Chow cycle, the full inverse
  system, the longitudinally separated algebra, and the physical
  predecessor generator bundle distinct. The source's low-m tables are
  controls for the mechanism, not a proposed arbitrary-m case split.

## Coverage and provenance

A recursive recent Library inventory from December 22 returned 91 items;
64 STCI-named notes, artifacts and associated verification programs were
materialized. Twenty were byte-identical to supplied inputs of the
December 18–24 reconciliation (including the quintic comparison).
The remaining 44 artifacts (38 Markdown notes, three Python scripts,
one figure, one PDF and one source ZIP) are retained here, including a
few before the last main commit that were not part of the prior supplied
source set. The source archive has sixteen members, also unpacked in
the paper directory for inspection. Unrelated research and personal files
were not imported.

The [manifest](source-manifest.tsv) records dates, original content hashes,
disposition and precise repository paths. Two mathematical coefficient
notations were given TeX thin spaces to avoid false Markdown links; there
is no mathematical change, and both source and repository hashes are
recorded. The other 42 new artifacts are byte-identical source copies.
The 20 repeats remain represented by the preceding audit, rather than
being reimported. A check of accessible conversation excerpts is recorded
[separately](chat-coverage.md); full transcripts are not claimed recovered.

## Evidence and review boundary

Under Python 3.12.16 and SymPy 1.14.0 the three new standalone exact
verification programs and the ten checks listed in the moduli paper
package completed with exit code zero. The topic indexes give commands
and coverage. Replays confirm the asserted finite program checks, not
the completeness of the associated classifications, external theorem
hypotheses, or the global incidence bridges. The proofs and comparisons
still require fresh independent review before any consequential claim
is promoted into the canonical Results. In particular, the primitive-pair
exclusions and the proposed moment-minima recovery for arbitrary
predecessors are not endorsed by this preservation pass.

The [independent December 24 branch review](../dec24-independent-branches.md)
compares those separate investigations with these imported notes and pins
their original source and verification trees.
