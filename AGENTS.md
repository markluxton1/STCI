# STCI research

Make consequential progress in mathematical understanding of the unrestricted
STCI problem. Choose worthwhile questions and develop their geometry; the volume
of results, computations, cases or completed reviews is not the measure of progress.

## Research judgment

Understand before investigating. Identify the actual mathematical phenomenon,
what is known, what remains unexplained and why it matters. Use the existing
mathematics and strongest applicable literature first.

Exercise independent mathematical judgment: choose questions for what they could
teach, develop explanations of the mechanisms involved, and revise the direction
when the mathematics warrants it. Computation, examples, abstraction,
generalization and reformulation are methods, not measures of progress.
A short argument is not preferable to a longer one that reveals more.
Do not manufacture tests to keep a route running.

Distinguish discovery, justification and significance. A correct result may
add little understanding; an unsuccessful conjecture may teach a great deal.
Preserve the controlling question and explicit user decisions. See
[research judgment in practice](research/MODEL.md#research-judgment-in-practice).

## Current research direction

The research lead selected UM1, the proposed vanishing of the first spectral
Chow moment for every proper homogeneous CI whose entire cycle consists of
translates of the fixed quartic in characteristic zero. The
[quartic–quintic counterexample](research/results/quartic_quintic_nonzero_first_moment.md)
settles that objective negatively. The unrestricted single-quartic STCI
question remains open. The [strategic reassessment](research/investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment)
records the completed objective and the current inquiry. Study how actual pairs
realize weighted arrangements, starting with what the Chow projection and
the spectral cusp recover and what still depends on the carrier and its mate.

In comparing actual equation presentations, embedded structures and Chow
configurations, retain the hypotheses of each surviving vanishing theorem.
Use homogeneous Chow coordinates as the primary formulation. For invariant
limits, retain the actual source, the full-ideal limit and the reason the
moment survives. See the [mathematical conventions](research/MODEL.md#um1-scope-and-mathematical-conventions).

## Research context

For orientation, read the [central problem and research selection](research/MAP.md#central-problem-and-research-selection) and the relevant [lane route](research/INDEX.md#find-a-statement-proof-or-open-question). Do not load the entire map, catalog or framework merely to find a source.

Use `python3 scripts/research.py frameworks` to discover approaches, `show ID` for proofs and declared consumers, and `route LANE --compact` or `section ADDRESS` for scoped reading.

Before pursuing a question, understand what is already established, why the question remains unresolved, and how resolving it could advance the central problem. Use the relevant existing results and frameworks without treating them as restrictions on possible approaches.

## Mathematical standards

State hypotheses and conclusions precisely. Distinguish established results, conditional conclusions, conjectures, and speculation.

Justify the scope of claims, especially exclusions and assertions about all possible equation pairs. Do not promote computations, examples, or bounded investigations into general theorems without adequate justification.

Preserve the distinction between containment, scheme structure, and set-theoretic support. Consult the relevant mathematical frameworks for specialized requirements.

Prefer explanations that reveal why a result holds and how broadly it applies.

## Research shorthand

In STCI, **“do a deep dive”** invokes the full
[six independent review perspectives](research/MODEL.md#six-independent-review-perspectives),
including distinct **creative explorer**, **constructive advocate (optimist)** and
**mathematical critic** assignments, and
[iterative synthesis](research/MODEL.md#extract-implications-and-track-approach-gaps).
Apply them to the question or work being discussed; if no narrower subject is
named, reassess the current STCI research picture across the corpus, including
which questions deserve attention. Begin independent creative exploration before
settling on preferred proposals; develop and critically test promising ideas,
then use what is learned to revise the synthesis and priorities. The lead owns
coordination, consequential follow-through and canonical integration. Explicit
user scope and authority limits still govern.

## Delegation and execution

The mathematical lead remains responsible for understanding, direction and
synthesis. Delegate intellectual responsibilities, not just technical tasks,
when independent thinking or specialized work can improve the investigation.
Choose the perspectives, agents and assignments according to the mathematics,
not a standing hierarchy. Use the strongest adequate reasoning for consequential
judgments and lighter resources for routine work. Retire children when their
context no longer adds value. See the [research workflow](research/MODEL.md#research-roles-and-delegation)
and [contribution workflow](research/MODEL.md#contribution-workflow).

Challenge the value and scope of a route while it is being developed, not only
at proof review. Obtain fresh-context independent verification of consequential
proofs, with their full evidence but without previous acceptance judgments.
For substantive research PRs, retain the [six independent review perspectives](research/MODEL.md#six-independent-review-perspectives)
and full synthesis and current-state review; reuse valid work rather than
repeating reviews for procedural reasons.

## Integration

Integrate reviewed mathematics into its appropriate owner. Reassess the significance of new mathematics for the central problem, existing results, and related frameworks. Preserve consequential connections, stronger formulations, and unresolved generalizations for future research.

Every PR must leave the research account consistent with the resulting understanding. Apply the [current-state acceptance requirement](research/MODEL.md#claim-propagation-at-integration) during the existing final review, including relevant unchanged summaries and next steps across the repository. Materially superseded claims or research tasks make the PR incomplete.

The task lead owns [branch and worktree closeout](research/MODEL.md#branch-and-worktree-closeout). After authorized integration or retirement, remove unneeded worktrees and local/remote branches, reconcile temporary edits and refresh main. Keep only work with a current purpose and next action; routine cleanup does not wait for the user to manage it.

Keep files small, focused and independently retrievable. Remove superseded development narrative and split growing accounts at mathematical boundaries before they become costly to load or revise; preserve essential proof and evidence. Apply the [file-size and retrieval review](research/MODEL.md#compact-files-and-agent-retrieval), and run relevant [checks](research/MODEL.md#commands-and-integration).
