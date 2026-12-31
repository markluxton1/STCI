# Git sources at the December 31 cutoff

The target is `markluxton1/STCI`, `main` at
`9aae3453b66baee2fcf25b3a172071c17afa7037`, through December 31, 2026,
11:09 AM EST (16:09 UTC). The [object manifest](git-objects.tsv) records
the full resolved source and comparison IDs. [Source differences and gaps](git-passages.md)
preserve provisional arguments and corrections. No mathematical status changes.

## Local access

Seven pre-existing STCI checkouts in the accessible scratch workspace were
readable. All were shallow, six on local `main` and one detached. Each
reported just its own worktree. With `GIT_OPTIONAL_LOCKS=0`, the full status,
index flags, all refs, stashes, ignored files and object stores were checked.
No staged, unstaged or untracked files or stashes surfaced. The only ignored
files were 48 generated Python caches. Six heads are ancestors of the target.
The seventh, `cbbb9ac7`, has the exact tree of `cbe9e180` on main.

Across 4,098 distinct local objects, including unreachable objects, 46 commits
and 69 blobs were absent from the histories of the advertised remote refs.
Of the commits, 39 have exact tree matches on main. The other seven are drafts
of the punctual defect, exceptional traces and December source integrations.
Comparing all 69 distinct blobs found 35 formatting variants and 34 revisions,
including earlier scope, corrections, generated records and incomplete
manifests. For each local blob the table gives both SHA-256 values, the comparison
path and the exact comparison commit at the start of the disposition.
For Git refs the tree ID fingerprints all paths and Git blobs at that revision.
Local-only IDs are provenance, not remote retrieval promises. No evidence
from an inaccessible desktop checkout or archive is assumed here.

## GitHub

A full mirror of the advertised refs supplied 5,296 commits, 4,950 in main's
history. Compare `git rev-parse '<source>^{tree}'` against the comparison
commit for exact-tree matches. For changed tips compare against their merge
base, then use historical blob IDs across paths. A second remote enumeration at 11:31 AM EST matched all original refs.
The two live branches were
`main` and `codex/unrestricted-stci-roadmap`. The latter equals PR 257's
head and has the entire tree of `ef71e448`. Main adds 98 lines to
`research/results/least_surface_socle_bound.md` in two later commits,
including the limit on using complementary residuals for the original CI.

GitHub returned 256 closed PRs (1–257 except issue 145), including 38
closed without a recorded merge. Of their heads, 207 are ancestors of main
and 46 more have identical trees on main. The latter group has no dropped
intermediate file paths in its divergent histories. Earlier revisions
remain at the original commits. The three other heads require separate treatment.

| PR | Disposition |
| --- | --- |
| [134](https://github.com/markluxton1/STCI/pull/134) | Two inserted preambles in `research/frameworks/torus-supported-boundaries/` scope the transverse determinant and balanced conormal split to characteristic zero. See `torus_actions_and_endpoint_frames.md` lines 43–52 on main. Apply the same restriction to the companion `weight_symbols_and_normal_filtrations.md` when reading the old proposal. No assertion in characteristic two. |
| [146](https://github.com/markluxton1/STCI/pull/146) | Unmerged recovery ledger. Its final withdrawal and an intermediate deleted correction matter. See the [source differences](git-passages.md). |
| [202](https://github.com/markluxton1/STCI/pull/202) | The five-file `research/investigations/translated-cycle-frontier/` packet at `5709f6a6e7d8ac1661ddff16b124b95905780d27` remains the source for drafts and deferred alternatives. The sixth changed file is navigation. Main's `research/investigations/proof-audit/open-items.md` lines 89–98 links the packet and [PR 214](https://github.com/markluxton1/STCI/pull/214), including the narrower genus-three double-plane treatment. |

The seven tags include one ancestral checkpoint and six October 31 source
trees. Preserve the six trees as historical inputs, including scripts,
outputs, abandoned paths and conflicting variants. The selective integration
records `9eb97a059ba9e06520520fce33e4ec5c092010d7`,
`fd50fb66a8457628b5d9de2f9e4835cdb8656a46` and
`f9ffcf7a2b0ebae20007765bf76ad6d864de6d9d` specify the source ranges,
corrections and retained scope. They do not certify equivalence of all drafts.
Use `git diff --name-status <merge-base> <source>` to expand any tagged set.

## Subsequent source retrieval

After the initial pin, direct Git fetches by full commit ID recovered
`393c26bb`, `24a844f9` and `1fd85da1` outside the original advertised
histories. The [November supplement](nov17/README.md) adds their changes
selectively. The original remote counts above are unchanged. The three
archived Issue 145 IDs are different. The Git inventory uses historical
branch names as source labels, with the original commit, tree and parent.
The review branch does not merge these histories.

## Local reconciliation

The [retirement comparison](nov15/README.md) adds a separate 13-commit
history rooted at `267affa7`, an ancestor of the starting tree. A subsequent
offline inventory reports three additional clean worktrees with heads
already ancestral to main. The 13 archive refs and the corresponding
bundle heads match. Ten of those tips were already compared. Of 27
commits reported unreachable with reflogs excluded, seven were previously
available, 13 supplied this retirement history and seven required local review.
This is a report of a local scan. Its cached remote refs may be stale.
No private archive, raw inventory or local checkout paths are included.

The December 31 local review closed **all ten recovery questions**.

| Group | What the comparison established |
| --- | --- |
| Seven unreachable commits | Local diffs showed that subsequent commits in the baseline account for all substantive work. |
| October 14 checkpoints `0ffeb5e9` and `8b2558eb` | Their file inventories match each other. All 597 relevant paths occur in [458b3358](https://github.com/markluxton1/STCI/commit/458b33580b0d2627016596cd4e2d711fffffbcfd). |
| November 9 policy cleanup `7ae4c53d` | The corresponding cleanup [af116e79](https://github.com/markluxton1/STCI/commit/af116e79e7dfee77d92e00d429faa304f411fad9) includes all 601 relevant paths. |

The three archive comparisons establish path coverage only. Exact content
equivalence remains unverified. No further ZIP collection is needed.
Comparison of the remaining Antigravity ledger copies is out of scope.

## Reused IDs and coverage limits

Both December 24 investigations originally used STCI-I-0009.
Under `research/investigations/` the 62 files of `mathematical-simplification/`
at `33144f07f2f8fe1fd03837c5a890d3700d2b70a0` match exactly.
Of the 158 in `contact-and-singular-carriers/` at
`13f7ceb8b962563b3742e2341a15ae3d15c9865c`, only `index.md` changed,
at the two ID references now using STCI-I-0010. Its SHA-256 changed from
`77ca31b0ccd36b67ad93e53cfe6b20372778f3f2494c57712f60ce8368a66f28`
to `ded85b83e06d888fd6da275cdd9987d28eddfb455f251f1d96bf8fa9e0ac23c3`.

The scan resolved 793 distinct commit, tree or blob targets in the baseline's
same-repository GitHub URLs in Markdown, TeX, text, Python and TSV files.
It checked Git objects and paths, excluding fragments. PR bodies and the
332 returned discussion, inline review and review entries were screened,
with targeted comparison of corrections and further proposals. This is
not a line-by-line equivalence audit of every review, historical revision
or execution log. No CAS replay was part of this Git comparison.
