# Contribution and repository workflow

[Research model index](../MODEL.md)

## Contribution workflow

**Exploration.** Start with the [question and what it could teach](judgment.md#choosing-bounded-work).
For persistent exploration, use an isolated branch and
`research/investigations/<activity>/` for provisional work. Small questions
need no Investigation. Several lines of work can contribute to one account.
An investigation can end with a clearer question or an informative failure.

**Research contributions.** Apply [independent review](review.md#evidence-and-review)
and [iterative synthesis](synthesis.md#extract-implications-and-track-approach-gaps)
to the contribution as a whole. Verify consequential deductions before
treating them as established. Integrate findings, including negative
results, with their owners. Preserve identifiers, distinct proof routes,
evidence and review scope.
Transfer unique material before retiring overlapping notes. Complete
[reconciliation](synthesis.md#claim-propagation-at-integration) and
[retrieval review](repository.md#compact-files-and-agent-retrieval).
One PR can cover the work.

**Maintenance.** Check the affected material. Reuse prior mathematical
review unless the claims, evidence or interpretation change.

Run the [relevant checks](repository.md#commands-and-integration) and
complete authorized closeout. Use existing records and PRs.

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
work with purpose and next action. Do not append an unchecked mathematical-status
summary. If one is needed, recover it from the integrated canonical owner,
not a retired branch or PR body. Routine cleanup is the lead's responsibility;
escalate only unresolved content, ownership or authority.
