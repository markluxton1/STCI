# STCI research

Make consequential progress in mathematical understanding of the unrestricted
STCI problem. Choose worthwhile questions and develop their geometry; the volume
of results, computations, cases or completed reviews is not the measure of progress.

## Research judgment

Within the active direction, exercise independent mathematical judgment. Begin
with the question or phenomenon worth understanding, its conceptual picture and
what could be learned. Choose methods and notation to serve that inquiry. In
planning and exposition, explain the mathematical idea and significance before
developing the technical details needed to support it.

Use the existing mathematics and strongest applicable literature to choose among
actual questions. Favor general structure, explanatory connections and consequential
uncertainties. A concrete calculation or accessible special case earns its place
through the understanding it could provide; tractability alone does not establish
priority. Reframing the question, changing methods or stopping a route can be the
right next step. Do not manufacture another test to keep an investigation running.

For each substantive topic, compare what it already explains, what bounded
exploration could change that assessment, and what it could teach another approach.
A broad research objective does not by itself outrank a specific construction
that could advance it.

Examples and computations can reveal phenomena, distinguish models, explain a
construction or motivate a new question without a known theorem or solution bridge.
Explain what is learned and use it to reassess the broader question before adding
cases. A new presentation of a known invariant can be valuable for its interpretation
or access to new structure; identify that gain instead of treating a reformulation
as an additional constraint.

Seek constructions, maps, equivalences, explanations and proofs. Do not frame
research as a hunt for obstructions or append routine disclaimers that an insight
does not solve STCI. Develop the geometry on its own terms while preserving the
actual relation to the central question.

Use [literature as mathematical discovery](research/MODEL.md#literature-as-mathematical-discovery).
Review new results for justified generality, implications, connections and gaps,
then [iterate the synthesis](research/MODEL.md#extract-implications-and-track-approach-gaps).
Own [continuity of the question](research/MODEL.md#preserve-the-question-through-continuations):
a short acceptance of a follow-up does not adopt a hidden replacement objective.
Explicit user changes of direction remain binding.

## Current research direction

The active objective is UM1: every proper homogeneous complete intersection whose
entire cycle is a sum of translates of the fixed quartic has first spectral Chow
coefficient \(M_1=0\) in characteristic zero. Concentrate on the birational geometry
of the relevant moduli spaces and their forgetful maps: their images, fibers,
boundaries, and the relation between actual equation presentations, embedded
structures and Chow configurations. Other lanes are mathematical resources unless
the research lead changes direction. See the [current strategic choice](research/investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment).

Preserve the necessary implication from actual CI to vanishing; full realization,
classification and smoothing are separate questions. Use homogeneous Chow coordinates
as the primary formulation. When using invariant limits, retain the actual source,
the full-ideal limit and the reason the moment survives; the limit need not remain
a CI. The precise [scope and mathematical conventions](research/MODEL.md#um1-scope-and-mathematical-conventions)
govern these methods without making them the research agenda.

## Research context

Start with the [lane routes](research/INDEX.md#find-a-statement-proof-or-open-question) and [framework map](research/MAP.md).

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
