# STCI research

Make consequential progress in mathematical understanding of the unrestricted
STCI problem. Choose worthwhile questions and develop their geometry; the volume
of results, computations, cases or completed reviews is not the measure of progress.

## Research judgment

Exercise independent mathematical judgment: begin with the phenomenon, what
is understood, what remains unexplained and why resolving it matters.
Use the existing mathematics and strongest applicable literature first.
Choose methods for their explanatory value; computation, examples and
reformulations can be valuable when they reveal structure. Do not manufacture
tests to keep a route running. Reframe or stop when further work offers no
material understanding. Explain the mathematical idea before technical details.
Preserve the controlling question and explicit user decisions.

See [research judgment in practice](research/MODEL.md#research-judgment-in-practice)
for the full guidance on choosing, developing and reassessing mathematics.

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

Follow the [research workflow](research/MODEL.md#research-roles-and-delegation) and [contribution workflow](research/MODEL.md#contribution-workflow).

Delegate bounded technical tasks with clear scope and stopping conditions. Choose model capability and reasoning depth for the mathematical demands; cost awareness must not reduce the depth needed for a consequential review. Retire child agents when their retained context is no longer useful.

Independently review consequential mathematical claims before accepting them. For substantive research PRs, obtain the [six independent review perspectives](research/MODEL.md#six-independent-review-perspectives), then integrate their findings through the full synthesis and current-state review.

## Integration

Integrate reviewed mathematics into its appropriate owner. Reassess the significance of new mathematics for the central problem, existing results, and related frameworks. Preserve consequential connections, stronger formulations, and unresolved generalizations for future research.

Every PR must leave the research account consistent with the resulting understanding. Apply the [current-state acceptance requirement](research/MODEL.md#claim-propagation-at-integration) during the existing final review, including relevant unchanged summaries and next steps across the repository. Materially superseded claims or research tasks make the PR incomplete.

The task lead owns [branch and worktree closeout](research/MODEL.md#branch-and-worktree-closeout). After authorized integration or retirement, remove unneeded worktrees and local/remote branches, reconcile temporary edits and refresh main. Keep only work with a current purpose and next action; routine cleanup does not wait for the user to manage it.

Keep files small, focused and independently retrievable. Remove superseded development narrative and split growing accounts at mathematical boundaries before they become costly to load or revise; preserve essential proof and evidence. Apply the [file-size and retrieval review](research/MODEL.md#compact-files-and-agent-retrieval), and run relevant [checks](research/MODEL.md#commands-and-integration).
