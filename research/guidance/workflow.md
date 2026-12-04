# Contribution and repository workflow

[Research model index](../MODEL.md)

## Contribution workflow

1. **Open:** Use [bounded-work judgment](judgment.md#choosing-bounded-work).
   Specify curve, characteristic, question, inputs, unknowns, expected
   understanding, initial inquiry and reassessment. For persistent exploration
   use an isolated branch and `investigations/<activity>/` for provisional work;
   small questions need no Investigation.
2. **Investigate:** Apply [delegation](delegation.md#research-roles-and-delegation)
   and [literature first](judgment.md#literature-as-mathematical-discovery).
   Reassess the actual mathematics, not task completion; continue, reframe or
   stop.
3. **Review:** Apply [independent review](review.md#evidence-and-review),
   including six perspectives where required, and
   [iterative full-suite synthesis](synthesis.md#extract-implications-and-track-approach-gaps).
4. **Integrate:** Place reviewed statements, proofs, negative findings,
   counterexamples, evidence and gaps with their canonical owners. Preserve
   identifiers and proof routes; link rather than duplicate. Retire redundant
   investigation narrative after transferring unique content.
5. **Propagate:** Reconcile affected owners, frameworks, navigation, questions
   and priorities, including conceptual connections. If a new deduction or
   assumption change arises, return to synthesis and proof review.
6. **Finish:** Apply [current-state acceptance](synthesis.md#claim-propagation-at-integration)
   and [retrieval review](repository.md#compact-files-and-agent-retrieval).
   Resolve material inconsistencies, run relevant checks and complete authorized
   closeout. Maintenance needs no unrelated synthesis; investigations may end
   with unresolved questions.

One PR may cover all stages. Preserve mathematical evidence and review scope
when moving content. No scoring, promotion queues, certificates or additional
administrative records. Frameworks follow mathematics, not agent hierarchy.

### Branch and worktree closeout

The task lead owns hygiene. Inspect existing work before creating branches
or worktrees; reuse suitable isolated checkouts. Retain only those with a
current purpose and next action.

Before retirement, refresh remote refs and actual target head. Inspect
staged, unstaged, untracked and needed ignored files, branch history and
owning PR. Verify all needed mathematics, qualifications, proofs and evidence
are accepted in the target or have an explicit recoverable disposition;
account for squash merges and incorporation elsewhere, not ancestry alone.
Unreviewed integration is not acceptance; never merge merely to clean up.

After authorized merge or supported retirement, remove idle worktrees using
managed cleanup where available, delete obsolete local and remote branches,
close accounted-for superseded PRs and prune stale refs. Preserve unique work
and active tasks; do not force-delete them. An idle checkout can be removed
while its review branch remains.

Reconcile local edits, including published guidance. Stashes and archives
are not integration; when needed, record contents, reason and next action
in existing PR/handoff. Prefer Git history over precautionary backup branches
or tracking registers. Safely fast-forward local main and return primary
checkout to it when active work permits. Verify final branches, worktrees,
main alignment and remaining edits. Briefly report removal and retained
work with purpose and next action. Routine cleanup is the lead's responsibility;
escalate only unresolved content, ownership or authority.
