# Mathematical records and retrieval

[Research model index](../MODEL.md)

## Progressive mathematical retrieval

Start at the [central problem](../MAP.md#central-problem-and-research-selection)
or `python3 scripts/research.py frameworks`. Read the relevant Framework
orientation (e.g. [Chow coordinate hierarchy](../frameworks/chow-realization/index.md#current-question-and-coordinate-hierarchy)).
Use `show ID`, `route LANE --compact` and `section ADDRESS` with line ranges
as needed; follow exact proofs, literature and cross-framework dependencies.
Retrieve coherent sections, not whole maps or indexes by default. Never
omit essential hypotheses or support to save context.

Framework indexes own orientation and interfaces; the research index owns
stable routes; the map owns cross-framework relations. Detailed mathematics
belongs with its owners; generated records locate it. Update navigation when
routes or relationships change, not simply when adding results. Existing links
and retrieval suffice unless a concrete limitation warrants new infrastructure.
Create relationship documents only for substantive synthesis.

## Exact proof support and retention

Keep the smallest adequate reproducible support (script, necessary data or
commit-pinned source). At point of use state mathematical domain, assertion,
coverage, replay command and whether output was inspected or replayed.
A rank check alone establishes neither source space nor coverage.

Retire duplicate accounts, dumps and logs only after checking unique
hypotheses, steps, corrections, evidence and consumers. Replace certificates
only with reviewed support of the same claim; cite removed evidence by full
commit and path. Preserve distinct arguments and counterexamples.

For conversation-source or completed-investigation reconciliation, preserve
mathematical content, not necessarily verbatim notes. Verify each omitted
source against a specific surviving owner, equivalent evidence, or explicitly
scoped redundant/nonmathematical material. Retain an unresolved mathematical
source in the working corpus with provisional status when content coverage is
uncertain; a historical link alone is insufficient when routine retrieval
would otherwise miss useful work. Record gaps in the source comparison,
without treating preservation as proof acceptance.

Integrate review-derived mathematics with its owner, not the reviewing
agent's chronology. Remove verification-only references, attestations and
PASS notices without mathematical content; Git/PR history retains procedure.
Keep required structured proof-review metadata, material limits and evidence.

## Files and fields

### Compact files and agent retrieval

Minimize the context needed to understand and safely revise a mathematical
contribution. Each file should have a coherent mathematical purpose that can be
read and reviewed comfortably. Before expanding a large account, remove repeated
summaries and superseded development narrative; split independent mechanisms,
proofs or source computations into focused owners with a short overview and exact
links. Put bulky executable support in linked support files. A section-address
tool does not excuse an account that keeps accumulating unrelated developments.

Separate reusable lemmas into the existing Result infrastructure when their
independent mathematical significance, applicability beyond the original
proof, broader hypotheses, or explanatory mechanism warrants it. Give the
lemma an exact statement and a proof home; use it as an explicit premise of
its consumers. Where moving the proof makes the enclosing argument clearer,
replace its embedded proof by the precise application and retain useful
section locators. A superseded conclusion may contain lemmas with continuing
mathematical value. Exercise judgment about granularity rather than
extracting every intermediate step. Mathematical clarity for human readers,
reuse and cross-framework connections are the objectives; context efficiency
is secondary. Do not introduce a parallel lemma taxonomy.

Preserve all necessary hypotheses, dependencies, proof steps, distinct arguments
and reproducible evidence. Avoid fragments that force an agent to reconstruct one
argument from many tiny files. Line counts and growth are warning signals, not
substitutes for mathematical judgment or arbitrary acceptance thresholds.

The final review must examine new or substantially expanded files for this cost.
Walk through locating a principal claim, reading its necessary proof and sources,
and making a bounded revision: unrelated material should not dominate the load.
If avoidable size, duplication or fragmentation materially impedes that task,
refactor before completion and verify the moved proof addresses and consumers.
Apply the same standard to guidance and Frameworks; keep one owning account and
short pointers elsewhere.

[Templates](../../scripts/templates/) give the supported typed fields. Use
`STCI-R-####`, `STCI-A-####`, `STCI-F-####` and `STCI-I-####` for
cataloged records. An Argument may also be an ordinary Markdown development
in a topical subdirectory. Use `frameworks/<strategy>/index.md` for typed
Framework entries, with ordinary companion Markdown where helpful, and
`investigations/<activity>/index.md` for Investigation entries. Use ordinary
links for mathematical connections and the existing `relations` fields when
recording declared Result consumers or Investigation motivations. An
Investigation can have several motivating Frameworks. The catalog and
`frameworks` command derive navigation from these records and links.

Record each Result proof route's address, joint premises, and precise review
address. Alternative proof routes are separate entries; legacy evidence and
dependencies remain citations and do not imply a proof review. Metadata
addresses are repository-relative; `#fragment` is local to the current file.
Normal Markdown links are relative to the current file. Use `aliases` to point
a retired identifier to its exact surviving section. Preserve the Result
IDs and legacy locators in [results/INDEX.md](../results/INDEX.md).

## Commands and integration

Install the [pinned requirements](../../scripts/requirements-research.txt) in
Python 3.12 or later. From the repository root:

```sh
python3 scripts/research.py frameworks
python3 scripts/research.py show STCI-R-0022
python3 scripts/research.py route normal-orders --compact
python3 scripts/research.py section research/frameworks/formal-normal-geometry/index.md#fixed-setup
python3 scripts/research.py validate
python3 scripts/research.py catalog
python3 scripts/research.py catalog --check
python3 scripts/check_markdown_links.py --anchors
python3 -m unittest discover -s tests -v
```

Use `section ... --lines FIRST LAST` to inspect part of a large section.
Regenerate [CATALOG.md](../CATALOG.md) after changing records or their addresses.
Run [the exact replays](../computations/README.md) that support changed proofs or
moved scripts. Structural checks establish that links, records and declared
dependencies are usable; mathematical correctness and coverage still require
reading the proofs and checking their inputs.
