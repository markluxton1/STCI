# Working on the mathematics

| Home | What belongs there |
| --- | --- |
| [Results](results/INDEX.md) | Reusable statements, constructions, exclusions, counterexamples and reductions, with exact scope and proof routes |
| [Arguments](arguments/) | Complete proofs and coherent developments; Results can point to a section and retain distinct proof routes |
| [Literature](literature/README.md) | External statements, source references, checked hypotheses and applicability, and outstanding source checks |
| [Frameworks](MAP.md) | Current mathematical accounts of approaches: ideas, applicable results and literature, coverage, connections, and missing implications |
| [Investigations](MAP.md#questions-and-active-work) | Bounded activities: the current question, actual inputs, method, supported findings, and remaining work or completion |
| [Strategic queue](investigations/proof-audit/knowledge-gain-priorities.md) | Which question or phenomenon to investigate next, the expected understanding and reassessment point; link the mathematical account |

[Computations](computations/README.md) and figures support this mathematics.
Keep small evidence with its proof when practical; share reusable code by
linking one copy. An open implication can live in a Framework until there is
bounded work to undertake.

## Research judgment in practice

The purpose of research is consequential mathematical understanding, not the
production of results or the completion of a workflow. Exercise mathematical
judgment independently within the user's objective and authority.

- **Understanding:** Start with the actual objects and phenomena. Explain what
  is happening and why, rather than merely establish a property.
- **Judgment:** Choose among worthwhile questions and approaches by what they
  could teach. Use the existing mathematics and strongest applicable literature
  before investing in new work. Recognize when an inherited direction is no
  longer promising.
- **Explanatory power:** Seek the mechanism responsible for a conclusion, the
  role of its hypotheses and its connections to other mathematics. Methods are
  subordinate to this purpose.
- **Independence:** Reconsider premises, methods and formulations when warranted;
  do not mistake a suggested technique or an earlier research ranking for a
  mathematical requirement.
- **Consequence:** Judge findings by the change they make to our understanding,
  including precise limits, informative failures, useful constructions and
  stronger interpretations, not their number or technical difficulty.

Distinguish discovery (what might be worth understanding), justification (what
is established and under which hypotheses), and significance (what it teaches).
A computation may reveal a phenomenon without proving its explanation. A
correct proof may settle a minor question without advancing the larger inquiry.
A failed route may expose a valuable mechanism. State these distinctions when
they matter; do not conflate a new representation with an independent
condition. Explain the mathematical idea before its technical realization.
Economy serves understanding: a longer illuminating proof can be better than
a short opaque calculation.

No technique is privileged in advance. Examples, computation, symmetry,
abstraction, generalization, formalization and sophisticated machinery earn
their place through the mathematics they reveal or justify. Exploration need
not begin with a known proof bridge. Develop promising ideas far enough to
assess them, and reassess rather than accumulate cases by momentum. Do not
frame the inquiry as a hunt for obstructions or routinely disclaim that an
insight does not solve STCI. Develop the geometry on its own terms while
preserving its actual relation to the central question.

Use [literature as mathematical discovery](#literature-as-mathematical-discovery),
[choose bounded work](#choosing-bounded-work), and [preserve the controlling question](#preserve-the-question-through-continuations).
Review new mathematics for justified generality, implications, connections and
gaps, then [iterate the synthesis](#extract-implications-and-track-approach-gaps).
Evaluate the actual mathematical progress, not merely whether the instructions
were followed.

## Research roles and delegation

The repository owns durable mathematics; agents are temporary workers, not
nodes in the mathematical file hierarchy. The mathematical lead is an active
researcher responsible for question selection, understanding, judgment and
synthesis, not merely a coordinator. Use the strongest adequate lead model
and reasoning effort (Ultra where supported and appropriate, subject to the
user's explicit route). Delegate selectively when independence, complementary
insight, specialized capability or a separable task justifies the cost.
There is no standing hierarchy or prescribed topology for ordinary discovery.
Delegation can recur when authorized by the parent; the parent remains
responsible for the mathematical assessment.

Use intellectual perspectives throughout research, not only at the review
stage. The [six perspectives](#six-independent-review-perspectives) describe
valuable forms of thinking. Independent exploration may discover questions
that the lead has overlooked; constructive development may expose a mechanism;
strategic criticism may challenge an approach before investment grows;
literature may supply another geometry; correctness review and exposition
may clarify what has actually been established. Invoke the perspectives that
the mathematical situation needs. Combine ordinary responsibilities when
appropriate; retain the distinct independent assignments required for a
substantive research PR or a deep dive.

Delegate mathematical responsibility when the question is not already
settled. Give the investigator the phenomenon or question, why it matters,
actual objects and hypotheses, established inputs, what is unexplained, and
the authority to reconsider the approach within scope. Bound the initial
commitment and specify a useful reassessment point, not a predetermined
answer or technique. For a genuinely technical task, give precise inputs,
the needed output and stopping condition instead.

Select context by intellectual responsibility. Independent explorers need
the central question, constraints, relevant corpus access and current
authoritative mathematics, but not the lead's preferred new proposal or
earlier verdict before forming an assessment. Developers need the motivating
geometry and dependencies; critics need the controlling question, actual
proposals, alternatives and evidence; technical workers need their precise
inputs. A proof verifier needs the complete statement, argument and required
premises without prior acceptance judgments. Do not withhold mathematical
evidence in the name of independence or load unrelated history in the name
of completeness. Refresh the authoritative repository state when relying
on an inherited research conclusion.

Choose model capability and reasoning effort by the intellectual demand and
available platform controls. Strong reasoning belongs in difficult discovery,
strategic judgment and consequential proof assessment. Routine retrieval,
mechanical edits and deterministic checks need not consume the same resources;
literature synthesis and computational interpretation may demand deep
mathematical reasoning. Escalate when a task exceeds the assigned capability.
Do not assume a newer model, higher effort or more parallel workers is
automatically better. Preserve enough capacity to assess and integrate work;
avoid delegating work merely for concurrency. User-specified routes govern.

Reports return mathematical findings, supporting evidence, limitations and
potential consequences to the parent. The lead decides whether to develop,
challenge, redirect or stop. Reuse relevant work and retire agents when
retained context no longer serves the inquiry. For consequential verification
use the [fresh-context review standard](#evidence-and-review). No additional
administrative lead, reporting framework or fixed retirement threshold is required.

## Progressive mathematical retrieval

When selecting an approach, start at the [central problem and research selection](MAP.md#central-problem-and-research-selection) or
`python3 scripts/research.py frameworks`. Read the relevant Framework's
orientation section (for Chow realization, [current question and coordinate hierarchy](frameworks/chow-realization/index.md#current-question-and-coordinate-hierarchy)), then retrieve only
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
3. **Review.** Apply [evidence and review](#evidence-and-review) to exact
   statements, hypotheses, proof routes, coverage, and consequential
   interpretations. An agent report is not a verified proof. Independent
   review is required for consequential new or modified mathematical claims;
   substantive research PRs use the [six perspectives](#six-independent-review-perspectives).
   Review depth follows mathematical significance. Review every new result for
   generality, implications, connections and gaps, and [iterate the synthesis](#extract-implications-and-track-approach-gaps)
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
   unchanged consumers, under the [current-state acceptance requirement](#claim-propagation-at-integration).
   Resolve material inconsistencies before declaring the PR ready. Run relevant
   structural and mathematical checks and [review file size and retrieval](#compact-files-and-agent-retrieval).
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

## Choosing bounded work

Use the [research judgment principles](#research-judgment-in-practice) to
choose the mathematical question before the available calculation. Start
from the active direction in [AGENTS.md](../AGENTS.md#current-research-direction),
canonical mathematics and strongest applicable literature. Recover
unexplained phenomena and neglected constructions; revisit parked approaches
only when new mathematics could change the reason for stopping.

Bound the initial commitment, not the outcome. Identify the actual question,
objects and hypotheses, known inputs, what remains unexplained, the expected
understanding and an informative initial inquiry. Compare with the strongest
relevant alternative when selecting a consequential direction. A promising
connection deserves enough development to exhibit an actual construction,
map, comparison or informative failure; merely listing analogies is not enough.
An unresolved neighboring case alone does not justify classification or
automatic follow-up.

At a natural mathematical reassessment, ask what changed: did we uncover a
mechanism, narrow a genuine uncertainty, discover a useful relationship, or
just restate the original difficulty? Check the original question and exact
objects before pursuing a surrogate. Repeated repairs that strengthen
hypotheses, relocate the difficulty or multiply cases without explanation
are reasons to reconsider the route, not automatic reasons to abandon it.
When needed, seek an independent strategic assessment before committing
further resources. Choose a better question, develop the current one, or stop
with the precise remaining gap. Neither failure to prove a theorem nor lack
of an immediate STCI bridge alone establishes diminishing returns.

Keep intended implications and all restrictions explicit when making coverage
claims. Use the existing task brief and ordinary review; no new checklist,
approval stage or artificial output target is required.

### UM1 scope and mathematical conventions

UM1 proposed that every proper homogeneous CI whose entire cycle consists of translates has \(M_1=0\) in characteristic zero. The [explicit \((4,5)\) intersection](results/quartic_quintic_nonzero_first_moment.md) gives \(M_1=1\). In the [proof-boundary notation](arguments/torus/universal_first_moment_proof_boundary.md#target-and-proved-coverage), \(R_{4,5}\) meets the complement of \(V(M_1)\). A CI supported solely on the fixed quartic would give \(M_1=m\) on a cycle \(m[C]\). Its existence is still open.

For a scoped necessary condition, identify the actual source locus on which it holds. Distinguish that implication from classifying all realizable cycles, reconstructing a presentation or smoothing a repeated CI. Spell out what passes between the embedded source, the full Chow cycle and its spectral projection when using one to reason about another.

#### Invariant limits

For an invariant-limit argument, start with an actual CI in the stated scope, pass to a full-ideal equivariant flat limit and justify preservation of the distinguished moment. The limit may cease to be a CI. Any resulting vanishing theorem needs a hypothesis sufficient to exclude the nonzero source in R-0089. Retain the source and degeneration data on which the argument depends.

Preservation is part of that argument, not a consequence of flatness alone. The intrinsic torus fixes the translated cycle; other actions may require a resolved spectral divisor or retained framing. Track the homogeneous coefficient's vanishing, or the ratio \(M_1=-h_1/h_0\) where defined, rather than equating arbitrary projective representatives. Distinguish the full flat limit from the pair of initial generators, and actual-source limits from arbitrary invariant schemes with matching Hilbert data. See the [degeneration controls](arguments/torus/chow_spectral_directional_filtration.md#degeneration-controls-trace-zero-is-a-larger-cycle-locus) and [moment-preserving block action](arguments/torus/relative_tropical_spectral_limits.md#4-the-toric-limit-that-preserves-the-moment).

#### Chow coordinates

**Use Chow polynomials as coordinates.** Represent a cycle by its homogeneous Chow form (the product of component Chow forms, with multiplicities), with the full paired Chow coefficient polynomial as a convenient cycle-coordinate presentation and the binary spectral polynomial as a projection. Do not maintain transverse torus coordinates as a second coordinate language: the relevant arrangement information is already encoded by the Chow polynomial. Retain the torus action as genuine geometric structure, studying its induced action on Chow forms (including weights, characters and equivariant degenerations). Translate existing results into Chow-coordinate statements where natural, preserving their proofs and hypotheses. Introduce another coordinate description only when a specific mathematical need not met by the Chow formulation has been demonstrated. Do not assume a spectral projection retains all cycle or scheme data.

**Retain homogeneous coordinates in all primary formulations.** Use \([w_i:u_i:v_i]\) for residual Chow factors, \([u_i:v_i]\) for spectral marks, and all six homogeneous dual Plücker coordinates for lines in \(\operatorname{Gr}(2,4)\). Express the binary spectral polynomial as \(\prod_i(v_iA-u_iB)^{n_i}\); its first coefficient \(h_1\) is the homogeneous version of the vanishing condition \(M_1=0\). Track projective scaling, multidegrees and torus weights rather than fixing a representative globally. Keep simultaneous ambient symmetries in configuration and incidence constructions; distinguish quotienting them from independently changing components. Affine coordinates are appropriate for explicitly local jets, residues, local rings, or established affine-model comparisons, not as a replacement global coordinate language. See [the homogeneous Chow formulation](arguments/torus/chow_section_spectral_geometry.md#homogeneous-intrinsic-invariants-and-the-classical-chow-factor).

### Preserve the question through continuations

Before proposing or delegating follow-up work, recover the controlling question,
given objects and hypotheses from the user's request and current mathematical
owner. Check the direction and scope of the intended implication against the
proposed task. Distinguish an equivalent reformulation, a sufficient method with
extra hypotheses, and an auxiliary geometric question; explain that distinction
when it changes what success or failure would establish. In particular, do not
silently substitute full reconstruction, classification, vanishing of a larger
object, or preservation of an unnecessary hypothesis as the required target
in place of the necessary scalar conclusion.

The agent owns the quality of its proposed continuation. A brief acceptance such
as "yes," "continue," or a selected suggested reply authorizes the proposed step
within the established objective; it does not validate hidden premises or adopt
an unannounced replacement objective. Explicit user redirection remains binding.
If a mismatch becomes apparent, explain it briefly and correct the task within
the existing mandate. Ask for a decision only when changing the substantive
objective or scope requires authority the agent does not already have.

At the existing bounded reassessment, identify what the work actually taught and
whether the next step addresses a new uncertainty or merely renames the same
missing implication. Compare with the existing proof owners and parked routes
before recommending more cases or another formulation. A new map, example or
geometric explanation can justify continuation without a theorem or known proof
bridge; another expression for the target alone does not justify an automatic
follow-up. Reviewers must check proposed next work against the controlling
question, rather than accept the producer's restatement as the premise. Use the
ordinary task brief and review; no additional checklist, ledger or approval stage
is required.

### Extract implications and track approach gaps

For every new or materially changed result, review the following as part of
mathematical acceptance, not only when choosing a new investigation:

- **Generality and hypotheses.** Explain what each hypothesis does and where
  it enters. Seek the weakest sufficient conditions the argument supports and
  the widest justified applicability to our problem. Test whether existing
  results remove a restriction or give a stronger conclusion. Distinguish a
  necessary hypothesis, a limitation of this proof, and an untested extension;
  do not claim minimality without evidence. State what prevents a stronger
  result and what would need to change to obtain it.
- **Implications and interpretation.** Determine what follows alone and in
  combination with existing results, what the result explains, and what other
  formulations reveal about the problem. Give exact deductions and hypotheses,
  including consequences that close or redirect an existing question.
- **Connections with previous work.** Reconsider the full body of results,
  including older work and approaches outside the originating Framework.
  Identify actual maps, common mechanisms, obstructions or comparisons. Explain
  what structure survives and what is lost; similar terminology or numerical
  bounds alone do not establish a connection.
- **Remaining gaps.** State the revised coverage and what still prevents
  further progress: a missing proof, source or realization condition, comparison,
  or bridge beyond the covered class. Identify what resolving it would change
  and a bounded informative test when one is known. Preserve genuine unknowns
  rather than inventing a next task or requiring a solution of unrestricted STCI.

This is an iterative synthesis. Begin with the new result and existing accepted
mathematics. Use the changed understanding to reassess that whole body of work;
feed further implications, stronger formulations, connections and revised gaps
back into the next pass. Independently review consequential new or modified
claims before treating them as established inputs. A correctness check of the
original result or a single pass through its direct dependencies is insufficient.

Cover the full suite conceptually using the map, catalog and Framework accounts;
follow authoritative statements and proofs wherever a comparison depends on
their exact scope. These aids locate mathematics and are not proof authority.
Use bounded workers for coherent clusters when useful. Reuse valid review and
carry forward unaffected conclusions, but reopen them when a new insight changes
their interpretation. Full-suite coverage does not require loading every proof
at once or reproving every theorem on each pass.

Start the research-picture assignment from the central question and canonical
mathematical account, then use the new contributions to test what changes in older
claims, interpretations, controls and proposed missing bridges. Reconstruct the
resulting understanding independently of the producer's repair list. Repeating
consistent accounts or unchanged gap labels is insufficient. Compare a proposed
construction with existing ones when that comparison determines what it adds;
resolve the comparison when feasible, or keep its unknown value explicit instead
of endorsing a new mechanism by assumption. Explain the substantive comparisons
and what they teach, including negative conclusions and useful reformulations.
Judge stopping against that understanding. No new deduction in every pass, fixed
quota or additional report is required.

Continue while another pass yields material mathematical understanding. Stop the
synthesis loop after a full pass finds no material change to justified generality,
implications, connections, remaining gaps or research decisions. This is a stable
assessment of the available evidence, not proof that no further insight exists. Do not use a
fixed round count, cosmetic rewriting or reviewer agreement as the stopping
test. If progress needs unavailable evidence or genuinely new research, preserve
the precise gap and consequence for use; do not claim it resolved or stable by
repetition. Report the scope and reason for stopping in the existing review,
without a pass-by-pass ledger.

Meeting that stopping condition does not complete the PR or waive repository
maintenance. Finish all resulting integration, propagation, consolidation,
navigation/catalog updates and required verification before declaring completion.
The final repository must consistently reflect the resulting understanding;
do not defer these updates as low-value cleanup or leave known stale accounts
for a later PR. Lack of further mathematical insight does not excuse unfinished
maintenance. Apply the [current-state acceptance requirement](#claim-propagation-at-integration)
to the actual updated files.

Keep current gaps with their canonical Framework or Investigation. Place
proved deductions with their proof owners and link across frameworks rather
than duplicating them. Update the existing ranked list only when a decision
changes. Replace superseded gaps; do not create another queue or require a
per-result checklist or historical ledger.

For a repository-wide sweep, use the framework map to cover each
mechanism, then commit reviewed batches as they are ready. Each batch
updates the canonical approach gap and any existing open question it
materially changes, including negative controls and the precise limits
of a bridge. Keep the current ranked list as the only queue; postpone
reranking until the sweep has compared mechanisms across the repository.

At that decision point, use the creative, constructive and critical contributions
to compare actual next questions by expected understanding, transfer to other
approaches, or a credible way across a realization or coverage barrier. Explain
the choice against the strongest relevant alternative. A recommendation of a
promising proof route needs a mathematical mechanism and an early stress test of
its vulnerable assumption against available results, examples and failure models.
A correct special-case theorem does not by itself justify widening its hypotheses.
Reassess repeated repairs that relocate the difficulty or accumulate cases
without yielding a mechanism; compare their actual contribution with alternatives.
Exploratory value can justify an inquiry without a known proof bridge; distinguish
that rationale from evidence for a proof strategy. Momentum, an existing rank and
reviewer agreement are not comparative evidence. Preserve uncertainty when the
order is unsupported, and reassess the chosen inquiry when findings change its
promise or scope.

### Claim propagation at integration

Every PR must leave its affected research account describing the current
mathematical state. The task lead owns this reconciliation in the same PR;
it is part of completion, including for deductions established during review.
Maintenance-only changes need no unrelated mathematical edits.

When a finding changes the research state, give its **exact hypotheses and
characteristic**, the **owning proof or reproducible calculation**, its
**verification status** (proved, independently checked computation, or
conditional interpretation), and the **precise question it resolves**.
Identify the existing Result or Argument rather than creating a duplicate
account. When carrying it into Frameworks, Investigations or navigation,
retain its scope: a linear rank is not a nonempty incidence locus, a
weight-module match is not a canonical geometric isomorphism, and a
necessary boundary condition is not a sole-support realization.

Trace the affected claims through their proof owners, Frameworks, active
Investigations, navigation and strategic queue. Use claim identifiers,
terminology, links and the actual mathematical implications to find consumers;
declared dependencies and changed lines alone do not establish coverage.
Rewrite superseded conclusions, limitations and next steps in place. Retain
useful intermediate lemmas, counterexamples, distinct proof routes and essential
evidence, with their precise scope; retire the obsolete tasks and chronological
checkpoints around them. Keep the current mechanism and gap in the Framework,
and the next research decision and its rationale in the existing queue.

The existing final reviewer must check this integrated account as well as the
new proof, including the [synthesis coverage and stopping judgment](#extract-implications-and-track-approach-gaps).
Proof acceptance, synthesis completion and endorsement of next work are distinct
judgments. To endorse a proposed or retained priority, review its comparison of
actual tasks and current coverage. If that comparison was outside review scope,
report the priority as unassessed rather than validated by the proof review.
On the final integrated head, reconstruct the reader's account from the central
question, canonical synthesis, relevant Framework and strategic queue. Read their
current-statement and conclusion sections in full before narrowing retrieval by
search, then follow consequential claims to the linked proof owners' statements
and conclusions, including unchanged ones. For UM1 this includes the
[corpus synthesis](arguments/torus/universal_first_moment_corpus_review.md) and its
[spectral-collision coverage and remaining source incidence](arguments/torus/universal_first_moment_corpus_review.md#spectral-collision-coverage-and-remaining-source-incidence).
Resolve which earlier questions are answered or misconceived and why any proposed
next inquiry is worth pursuing. Search hits, tails, diff slices and a repair list
locate evidence; they do not establish that those conclusions were reconciled.
A materially false scope summary, superseded active task or missing propagation
that misdirects subsequent research blocks completion even when proof and structural
checks pass. Recheck affected conclusions after revisions; earlier-state review
does not cover changed implications.

In the existing PR description, state the resulting mathematical understanding
and link the affected owners, or state that mathematical scope and priorities
are unchanged. The review explains the resulting research picture and identifies the current-state
sections and linked owner conclusions it reconciled, its stopping judgment and
material retrieval limits. If a consequential conclusion was not read or its
changed implications remain unresolved, qualify or withhold the broad consistency
claim rather than converting a limited check into acceptance. Use those existing surfaces and the assigned reviewers; no separate
reviewer for each synthesis pass, per-result checklist, approval registry or
historical ledger is required.
Structural checks validate records and links; they do not establish semantic
agreement between a theorem, its summaries and the next research task.

## Evidence and review

Assess the literal statement, proof, jointly required premises, and scope of
review. Keep the distinctions among characteristic restrictions, necessary
conditions, fixed family conclusions, actual constructions and conjectures.
In the fixed quartic problem a formal thickening, projected model, generic
length or Chow cycle does not alone realize a proper pair with sole support.

A consequential new or changed proof route needs independent mathematical
review. Before final acceptance, have a fresh-context independent verifier
reconstruct the exact statement, controlling question, complete proof and
jointly required premises, including cited results and computations as
needed. Withhold previous acceptance judgments and producer assurances, not
evidence or relevant counterexamples. Check that the proof establishes the
intended claim, rather than a weaker or different question. A persistent
reviewer's acceptance is not a substitute for this assessment. Reuse a
qualifying independent review for unchanged mathematics; reopen changed
claims or dependencies as warranted. This is a standard for the existing
correctness responsibility, not an additional required reviewer or report.
Record what was read, checked or reproduced and its limitations on that
route. Results have no overall authority classification. Separate independent
arguments stay separately addressable.

### Six independent review perspectives

For a substantive research PR or **“do a deep dive”**, assign a distinct independent
reviewer to each perspective below. The creative explorer, constructive advocate
and mathematical critic are explicit assignments within these six perspectives.
Reviewers challenge the actual mathematics and its meaning; prior acceptance prose
and the producer's preferred strategy are not premises.

| Perspective / role | Required contribution |
| --- | --- |
| Correctness | Independently reconstruct consequential statements and proofs under the fresh-context standard, including the controlling question, quantifiers, jointly required hypotheses, computations and scope. |
| Journal editorial review | Judge contribution, explanatory power, notation and proof organization; economy serves understanding, not brevity for its own sake. |
| Creative explorer / seasoned algebraic geometer | Independently identify worthwhile questions from unexplained phenomena, neglected constructions and geometric connections across the corpus. Develop promising possibilities into actual maps, constructions, comparisons or informative failures. Examine intrinsic geometry, conceptual mechanisms, hidden assumptions and stronger interpretations. |
| Constructive advocate (optimist) / generalizations, implications and connections | Develop the strongest plausible version of promising proposals using actual mathematics. Seek weaker hypotheses, wider applicability, ways around difficulties and deductions across approaches. Explain the mechanism and what could still be learned if the hoped-for result fails; distinguish proofs, conditional arguments and speculation. |
| Relevant literature | Independently discover transferable mathematics and consequential questions, including alternatives to current proposals. Verify primary-source hypotheses and limits, compare existing proofs, and pursue open preprints or related work if access fails. Develop useful connections and feed them into creative exploration and synthesis; citation checking alone is insufficient. |
| Mathematical critic / general research picture | Independently reconstruct the research picture from the central question and canonical account, including on the final integrated head. Challenge proposal selection, vulnerable assumptions and prematurely dismissed alternatives against the strongest existing evidence. Identify superseded questions and compare next inquiries, including reframing or stopping. Use contributions as evidence, not as the review boundary. |

Begin creative exploration before the lead settles preferred proposals. Give the
creative explorer the central question, accepted constraints, canonical mathematics
and access to the corpus; obtain its initial assessment before supplying the lead's
new proposal list or ranking. Treat the existing queue as provisional research
judgment. The advocate and critic then examine the same substantive proposals and actual
source state, with coherent follow-up as ideas develop. Their exchange should
improve a construction, question or assessment; opposing verdicts alone add little.
These responsibilities operate through ordinary research and synthesis, without
requiring a fixed number of proposals, novelty in every pass or separate reports.
A focused request keeps its subject; a broad reassessment reconsiders the agenda.

The advocate supplies mathematical development rather than endorsement. The critic
distinguishes a false step, a limitation of the proposed method and a genuinely
open question, assessing each proposal against its learning purpose. Lack of an
immediate STCI proof bridge does not disqualify exploration. An endorsement based
on supplied descriptions cannot cover unavailable proofs or justify a research
ranking beyond the evidence examined; obtain the actual source state or preserve
the affected limitation.

Choose each reviewer's model and reasoning depth for the depth of judgment
required, using the strongest supported route when warranted. Mathematical
understanding is the objective. Cost awareness should reduce irrelevant context,
duplicated work and unnecessary artifacts; it must not justify shallow review,
an insufficient route or premature stopping. Explicit user routes remain binding.

The lead adjudicates the creative, constructive and critical contributions against
the mathematics, obtains independent review of consequential new deductions, and
feeds the resulting understanding through the
[full-suite synthesis](#extract-implications-and-track-approach-gaps).
Account separately for proof correctness, explanatory value and support for a
research priority. Reuse independent work done during discovery when it satisfies the same
perspective and scope; reuse reviewers for coherent follow-up and final
integration, subject to the fresh-context proof standard. Do not rerun six
unchanged reviews merely to count another pass. Cover changed
conclusions and dependencies, and preserve material unknowns. Agreement is not
the stopping criterion, and proof acceptance does not endorse the research ranking.

Report the six perspectives' substantive dispositions and limits in the existing
PR/review surfaces, including what the creative, advocate and critic contributions
changed or left unresolved. No six new reports or review ledger is required.
The final review must verify compact proof ownership and
[current-state consistency](#claim-propagation-at-integration), including relevant
unchanged consumers. Reaching the synthesis stopping condition still requires all
resulting propagation, consolidation, navigation, catalog and verification work.
Maintenance-only PRs need the affected checks, not an artificial six-perspective
mathematical review.

### Literature as mathematical discovery

The purpose of the literature perspective is to improve understanding and
research choices, not simply check attribution. Begin with the exact question
and known results; search adjacent geometries and generalizations, references
and later work. Follow promising sources far enough to identify the mechanism,
not merely the theorem's title. Prefer accessible primary texts, including
arXiv preprints and author copies. If one is inaccessible, seek related papers,
earlier results or a stronger generalization; state the remaining access gap.

For each consequential connection, explain what the external result supplies,
which actual objects and maps in our problem match its hypotheses, what it
changes relative to existing repository work, and where the transfer stops.
A useful finding may be a reusable construction, a new interpretation, an
exact negative control, a simplification, or a concrete unexplored question.
Develop a bounded application or test when the connection supports one; do
not generate speculative research directions merely to fill a list. Give
the mathematical findings to the lead for the full synthesis, revise proof
owners and existing questions when warranted, and preserve the distinction
between proved external inputs, independently reviewed deductions and
provisional transfers. Do not assume that matching hypotheses of a related
theorem settle a different realization problem. Citation and novelty checks
remain necessary safeguards, but are not the principal deliverable.

### Corrections and conflicting claims

Compare the exact hypotheses and proof steps. State any unresolved difference
and preserve the counterexample or correction. Explain the mathematical scope
bridge before replacing a result or reusing it in another setting.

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

[Templates](../scripts/templates/) give the supported typed fields. Use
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
IDs and legacy locators in [results/INDEX.md](results/INDEX.md).

## Commands and integration

Install the [pinned requirements](../scripts/requirements-research.txt) in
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
Regenerate [CATALOG.md](CATALOG.md) after changing records or their addresses.
Run [the exact replays](computations/README.md) that support changed proofs or
moved scripts. Structural checks establish that links, records and declared
dependencies are usable; mathematical correctness and coverage still require
reading the proofs and checking their inputs.
