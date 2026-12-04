# Mathematical records and retrieval

[Research model index](../MODEL.md)

## Progressive mathematical retrieval

When selecting an approach, start at the [central problem and research selection](../MAP.md#central-problem-and-research-selection) or
`python3 scripts/research.py frameworks`. Read the relevant Framework's
orientation section (for Chow realization, [current question and coordinate hierarchy](../frameworks/chow-realization/index.md#current-question-and-coordinate-hierarchy)), then retrieve only
coherent topic sections or companion documents pertinent to the question.
Use compact routes and exact topic headings in preference to loading a whole
map or index. Existing broad section addresses remain available for synthesis.
Follow exact Results, Arguments, literature, computations, and proof
dependencies as needed, including connections to other Frameworks. Use
`show ID`, `route LANE --compact`, and `section ADDRESS` (with line ranges
when helpful) instead of loading an entire Framework by default.

Minimize irrelevant context, never essential hypotheses or proof support.
Framework indexes should explain the approach and its mathematical interfaces;
topic documents should be independently retrievable where practical.
The research index provides stable entry routes, not a running list of new
results. The framework map owns cross-framework relationships, not duplicate
within-framework inventories. Keep detailed statements, scope and topical links
in the appropriate mathematical owner; use generated catalog records for exact
locators. Update the index or map when a route or substantive relationship
changes, not merely because a result was added. Existing current-state and
claim-propagation requirements still apply. Create
relationship documents only when substantive synthesis needs them. Existing
links, catalog records, and retrieval commands suffice unless a concrete
limitation requires additional infrastructure.

## Exact proof support and retention

Keep the smallest adequate exact support for a proof, including a reusable
script, necessary data, or a commit-pinned archived source. Explain the
mathematical domain, invariant assertion, coverage, and replay command at
the point of use. Record whether the supporting output was inspected or
replayed. A successful rank check does not identify its source space or
prove that it covers the relevant cases.

Retire duplicate accounts, output dumps, and execution records only after
checking for unique hypotheses, proof steps, correction or evidence and
their consumers. Replace essential certificates only with reviewed support
covering the same claim. Cite removed evidence by full Git commit and path.
Preserve useful counterexamples and genuinely different arguments.

Retain review-derived mathematics for its content: a distinct proof, corrected
hypothesis, counterexample, coverage argument, or necessary computational
evidence. Place it with the mathematical owner and describe the mathematics,
not the reviewing agent. Do not duplicate evidence locations as independent
verification references or add procedural attestations, review chronology, or
PASS notices to the mathematical exposition when they add no mathematical
information. Git history and PR review retain those administrative details.
Keep required structured proof-review metadata and material qualifications of
scope and evidence; a review label alone does not establish a proof.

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
