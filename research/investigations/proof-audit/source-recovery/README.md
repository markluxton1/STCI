# December source coverage and mathematical-content recovery

This follow-up to [the December 18–24 proof-owner audit](../README.md#december-1823-pilot-remaining-source-proof-comparisons),
the [December 24–28 import](../dec28-source-reconciliation/README.md), and the
[two independent branch dispositions](../dec24-independent-branches.md)
preserves mathematical content, **not every rendering or every historical
version**. The canonical Results and Arguments remain the place to read
reviewed mathematics. Neither a saved source nor a branch-local proof check
is a new acceptance review.

## How to use these sources

- [Independent mathematical simplification](../../mathematical-simplification/index.md)
  and [contact and singular carriers](../../contact-and-singular-carriers/index.md):
  both complete research trees are again in the working corpus, under distinct
  investigation IDs. Their comparative disposition explains why the one-rank
  criterion, marked-plane potential, sharp source jet cutoff and contact
  corrections are worth comparing. Do not adopt conditional sextic exclusions
  without checking their scope.
- **Earlier (December 7–17)**: [editable papers and PDF-only research accounts](dec07-17/papers)
  and [notes](dec07-17/notes) retain the earlier moduli, Chow, quotient,
  discriminant, residual and endpoint developments when no sufficiently
  specific prior content disposition was found. In particular the
  [invariant-half source](dec07-17/papers/STCI-invariant-half.tex) was missing in
  the earlier pilot's comparison of strict sign bounds; it is now available
  for review. Its appearance does not validate the stronger inequality.
  The [complementary trace duality](dec07-17/notes/STCI-complementary-trace-duality-2026-12-16.md),
  [relative resultants and endpoint incidence](dec07-17/notes/STCI-relative-resultant-endpoint-incidence-2026-12-16.md)
  and [quartic–quintic descent](dec07-17/notes/Quartic-quintic-descent.md) are
  additional sources against the existing proof owners; consult the
  [recovered checks](dec07-17/checks) for exact examples.
- **December 18–24**: the earlier audit consolidated many distinct mathematical
  sources with their proof owners. Do not copy those accounts again solely to
  preserve formatting or original exposition. The
  [remaining notes](dec18-24/notes), [mixed-weight paper](dec18-24/papers/STCI-mixed-weights.tex)
  and [original verification programs](dec18-24/checks) retain additional
  material. In particular the full
  [endpoint conductor source](dec18-24/notes/STCI-endpoint-conductors.md)
  contains a broader proposed rank-six classification whose status is
  deliberately limited in the canonical
  [conductor proof](../../../arguments/torus/paired_endpoint_conductor_duality.md).
  The [review of PR 223](dec18-24/notes/STCI-223-review.md) preserves the
  distinction between individual and pooled weight tests.
- **New December 28 work**: [predecessor moment pairs](dec28-new/notes/STCI-predecessor-moment-pairs.md),
  [homogeneous realization of a minimum compatible pair](dec28-new/notes/STCI-homogeneous-realization-from-one-pair.md),
  [residue rank and least surface](dec28-new/notes/STCI-residue-rank-and-least-surface.md),
  [singleton endpoint relation](dec28-new/notes/STCI-singleton-endpoint-relation.md),
  [minimum quotient and endpoint multiplication](dec28-new/notes/STCI-minimum-quotient-and-endpoint-multiplication.md)
  and [moving plane filtrations](dec28-new/notes/STCI-moving-plane-filtrations.md)
  continue the existing [moment-minima work](../dec28-source-reconciliation/moments/README.md).
  In particular distinguish a minimum compatible pair at one end, the joint
  family of image filtrations, and a common global homogeneous lift. The
  [exact moment-pair program](dec28-new/checks/stci_moment_pairs.py) is included.
  For the subsequent mathematical comparison, see
  [predecessors, least equations and a common lift](../../../arguments/equations/predecessor_residue_comparison.md)
  and the [review of the unrestricted roadmap](../unrestricted-review.md).
- **Earlier standalone sources**: [toric handoff](pre-december/notes/STCI_toric_handoff.md)
  and [three standalone computation files](pre-december/checks) preserve
  the selected pre-December mathematical work; the later exact Smith-rank
  verifier and pinned full-four obstruction log already retain the
  corresponding older computations.

## Selection and coverage

The [source disposition](source-disposition.tsv) records the source name,
date, original SHA-256 when materialized, and the surviving path or reason
for non-import. It covers the December named STCI artifacts (including
relevant non-STCI-named verification programs) returned by the accessible
saved-file inventory, plus a targeted earlier-source comparison. A small
handoff ZIP is treated as its mathematical members instead of duplicating
its packaging. Source filenames with repeated versions or PDF renderings
are separately marked.

The pass retains 105 additional files: 81 from December 7–17, 13 from
December 18–24, seven new December 28 files, and four earlier standalone
sources. It records 62 already-consolidated source accounts with actual
proof owners; 82 byte-identical matches to an existing or selected file
(including repeated bundle members), two previously retained sources with
documented formatting adjustments, one source differing only in literal
newline formatting, and one exact pinned older evidence match. The older
Smith verifier has the same polynomial definitions, quotient and truncation
ranks as the current, stronger [exact verifier](../../../arguments/torus-sextic-controls.support/verify_positive_smith_Q.py).
Paired PDF renderings were not recopied where an editable counterpart
was selected; the PDF-only mathematical accounts were retained. Renderings
were not compared page-by-page. A formatting-equivalence disposition does
not claim that every historical version was compared.

The October full-repository restoration archive, generated dependency
visualizations, and December 10 derivative Obsidian crosswalk stay in the
saved-file archive rather than creating a second repository or a parallel
claim taxonomy. The October restoration manifest records 170 restored
items (164 text calculation outputs, four Markdown notes, two JSON
artifacts) and 99 archive-only paths. This is **not** an exhaustive
claim-by-claim audit of that old restoration snapshot or of all earlier
chats. The [executable-evidence inventory](../executable-evidence.md)
already records older commit-pinned evidence. No source from the
independent intrinsic-geometry program is imported merely because it
mentions the rational quartic.

Selection favors retained mathematical hypotheses, proof mechanisms,
counterexamples (including failed approaches that explain a limitation),
and reproducible support. Replacing an account by its existing owner
requires a specific prior source-proof comparison or demonstrated
equivalence; an unreviewed claim is not a reason to erase its mathematics.
Where the coverage was unclear, the mathematical source was retained,
with provisional status. No claim of having independently verified every
recovered paper or program, of complete conversational coverage, or of
accepting a new Result follows from this recovery pass.
