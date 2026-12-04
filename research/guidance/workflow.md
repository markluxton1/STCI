# Contribution and repository workflow

[Research model index](../MODEL.md)

## Contribution workflow

1. **Open bounded work.** Specify the curve, characteristic, question or
   phenomenon, known inputs and material unknowns, expected understanding,
   initial probe and reassessment point. A theorem or solution bridge need
   not be known in advance. Use a dedicated branch and
   `investigations/<activity>/` workspace when persistent exploratory work
   is needed; temporary calculations, notes and provisional claims stay
   there. A small question need not create an Investigation.
2. **Investigate.** The lead develops the mathematics and delegates intellectual
   responsibilities or bounded technical work as needed. Retrieve established
   statements and strongest applicable literature first. Use constructive
   development, independent exploration and strategic criticism while useful,
   rather than wait for final review. At reassessment, compare actual findings
   with the controlling question and existing mathematics; decide whether to
   continue, reframe, report upward or stop.
3. **Review.** Apply [evidence and review](review.md#evidence-and-review) to exact
   statements, hypotheses, proof routes, coverage, and consequential
   interpretations. An agent report is not a verified proof. Independent
   review is required for consequential new or modified mathematical claims;
   substantive research PRs use the [six perspectives](review.md#six-independent-review-perspectives).
   Review depth follows mathematical significance. Review every new result for
   generality, implications, connections and gaps, and [iterate the synthesis](synthesis.md#extract-implications-and-track-approach-gaps)
   with the full body of results until another pass adds no material understanding.
4. **Integrate.** Put reviewed statements, proofs, negative findings,
   counterexamples, necessary evidence, and unresolved implications in
   their durable Results, Arguments, Frameworks, literature or computational
   owners. Reuse stable identifiers and proof addresses; link the authoritative
   argument instead of duplicating it. Do not retain the investigation report
   as a second permanent mathematical account.
5. **Propagate.** Reconcile the resulting understanding across proof owners,
   Frameworks, questions, navigation and priorities, including conceptual
   connections beyond declared dependencies. Mark consequences as established,
   conditional or speculative. If integration exposes a further implication or
   changes an assumption, return to synthesis and the required proof review.
   Maintenance-only changes need no artificial mathematical synthesis.
6. **Finish.** Review the integrated mathematical state, including relevant
   unchanged consumers, under the [current-state acceptance requirement](synthesis.md#claim-propagation-at-integration).
   Resolve material inconsistencies before declaring the PR ready. Run relevant
   structural and mathematical checks and [review file size and retrieval](repository.md#compact-files-and-agent-retrieval).
   After an authorized merge or retirement, complete
   [branch and worktree closeout](#branch-and-worktree-closeout). Retire temporary
   branch-local notes with no independent mathematical value. Git history preserves
   the research process. An Investigation may end with its main question unresolved.

One investigation PR may contain investigation, integration and final review.
Do not require scoring, promotion queues, review certificates, or administrative
records. Preserve existing review scope and mathematical evidence when moving
material. Frameworks may be created, combined, split or retired as the
mathematics warrants, independently of the agent hierarchy.

### Branch and worktree closeout

The task lead owns repository hygiene through integration and retirement. Before
creating another branch or worktree, inspect the relevant existing work and reuse
a suitable checkout when this preserves isolation. Each retained branch or worktree
needs a current purpose; a merged or superseded task is not a reason to keep it.

Refresh remote references and establish the actual target head before judging
preservation. Check the worktree's staged, unstaged and untracked changes and any
needed ignored files, along with branch history and the owning PR. Verify that
needed mathematics, qualifications, proofs and supporting evidence have reached
the accepted target or have an explicit recoverable disposition. Account for squash
merges or incorporation through another branch; ancestry alone is not the whole
preservation question. An unreviewed integration branch preserves work but does
not make it accepted. Never merge unaccepted work just to simplify cleanup.

After an authorized merge or supported retirement, remove idle worktrees that are
no longer needed, delete obsolete local and remote branches, close superseded PRs
when their needed content and review disposition are accounted for, and prune stale
references. Use the managed worktree cleanup mechanism when available for the
checkout. Preserve recoverability before removal; do not force-delete unique work
or disturb a running task or a checkout it still needs. An idle checkout can be
removed while a needed branch remains available for review.

Resolve local edits as part of that closeout. Already-published guidance copies
should be reconciled with the integrated version, not left looking like unpublished
research. A stash or archive is a preservation step, not completed integration:
identify its contents, reason and next action in the existing PR or handoff when
retention is necessary. Avoid precautionary backup branches, permanent archives
or a separate tracking register when existing Git history and PR records suffice.

Refresh local main after separate publication when it can safely fast-forward;
return the primary checkout to current main when its active work permits. Verify
the final worktree list, local and remote branches, main alignment and remaining
edits. Report briefly what was removed and which work remains active, with its
reason and next action. Complete routine cleanup within the existing authority;
escalate only genuinely unresolved content, ownership or authority decisions.
