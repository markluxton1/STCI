# STCI research

The objective is to make consequential progress toward understanding or settling the unrestricted STCI problem. Prioritize mathematical insight and progress on the central question over the production of isolated results, computations, or investigations.

## Current research direction

The active research objective is the universal first-moment conjecture (UM1): for every proper homogeneous complete intersection whose entire cycle is a sum of translates of the fixed quartic, the distinguished first spectral Chow coefficient \(M_1\) vanishes in characteristic zero. **Concentrate current research on UM1, especially the birational geometry of the relevant moduli spaces and their forgetful maps.** Other research lanes remain available as mathematical resources, not parallel active objectives, unless the research lead changes direction. See the [current strategic choice](research/investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment).

**Keep the direction of implication explicit: actual CI with entire translated cycle \(\Longrightarrow M_1=0\).** UM1 asks for a necessary condition. It does **not** assert the converse \(M_1=0\Longrightarrow\) CI realizability. In the [proof-boundary notation](research/arguments/torus/universal_first_moment_proof_boundary.md#target-and-proved-coverage), the target is \(R_{a,b}\subseteq V(M_1)\), not equality. A hypothetical CI supported solely on the fixed \(C\) would have cycle \(m[C]\) and \(M_1=m\ne0\), so this one necessary condition would exclude it. Balanced cycles that fail to be realizable do not weaken that argument.

Classifying all realizable cycles, reconstructing every CI presentation, proving sufficiency of cycle conditions, or smoothing every repeated CI into a known family are separate tasks beyond what UM1 requires. Do not silently make them prerequisites or substitutes for UM1. Explore such geometry when a bounded question promises useful understanding, while stating its relation to the necessary implication. Failure of an auxiliary classification, reconstruction or smoothing route limits that route; it does not refute UM1.

**Keep the purpose of invariant limits explicit.** When using this method, start with an arbitrary actual CI in the stated scope, pass to a full-ideal equivariant flat limit, justify preservation of the distinguished moment, and seek a simpler vanishing argument on the resulting limit. The limit need not itself be a CI. The question is what the original CI forces on its invariant limit, not whether the original scheme was invariant or whether every invariant scheme is realizable. A non-CI limit, extra initial generators, or failure of a particular flatness or ACM hypothesis limits the theorem using that hypothesis; it does not by itself defeat this strategy. Retain the source and degeneration data needed for the proposed vanishing argument.

Preservation is part of that argument, not a consequence of flatness alone. The intrinsic torus fixes the translated cycle; other actions may require a resolved spectral divisor or retained framing. Track the homogeneous coefficient's vanishing, or the ratio \(M_1=-h_1/h_0\) where defined, rather than equating arbitrary projective representatives. Distinguish the full flat limit from the pair of initial generators, and actual-source limits from arbitrary invariant schemes with matching Hilbert data. See the [degeneration controls](research/arguments/torus/chow_spectral_directional_filtration.md#degeneration-controls-trace-zero-is-a-larger-cycle-locus) and [moment-preserving block action](research/arguments/torus/relative_tropical_spectral_limits.md#4-the-toric-limit-that-preserves-the-moment).

**Use Chow polynomials as coordinates.** Represent a cycle by its homogeneous Chow form (the product of component Chow forms, with multiplicities), with the full paired Chow coefficient polynomial as a convenient cycle-coordinate presentation and the binary spectral polynomial as a projection. Do not maintain transverse torus coordinates as a second coordinate language: the relevant arrangement information is already encoded by the Chow polynomial. Retain the torus action as genuine geometric structure, studying its induced action on Chow forms (including weights, characters and equivariant degenerations). Translate existing results into Chow-coordinate statements where natural, preserving their proofs and hypotheses. Introduce another coordinate description only when a specific mathematical need not met by the Chow formulation has been demonstrated. Do not assume a spectral projection retains all cycle or scheme data.

**Retain homogeneous coordinates in all primary formulations.** Use \([w_i:u_i:v_i]\) for residual Chow factors, \([u_i:v_i]\) for spectral marks, and all six homogeneous dual Plücker coordinates for lines in \(\operatorname{Gr}(2,4)\). Express the binary spectral polynomial as \(\prod_i(v_iA-u_iB)^{n_i}\); its first coefficient \(h_1\) is the homogeneous version of the vanishing condition \(M_1=0\). Track projective scaling, multidegrees and torus weights rather than fixing a representative globally. Keep simultaneous ambient symmetries in configuration and incidence constructions; distinguish quotienting them from independently changing components. Affine coordinates are appropriate for explicitly local jets, residues, local rings, or established affine-model comparisons, not as a replacement global coordinate language. See [the homogeneous Chow formulation](research/arguments/torus/chow_section_spectral_geometry.md#homogeneous-intrinsic-invariants-and-the-classical-chow-factor).

Understand the spaces and the maps between them: marked and unmarked Chow configurations, factor multiplication and forgetful maps, their images and fibers, birational models and boundaries, and how actual homogeneous CI presentations and embedded structures relate to them. Distinguish recovery of a configuration from recovery of its realization conditions. Develop the geometry on its own terms rather than requiring every intermediate result to supply a direct proof of UM1.

**Do not frame research as a hunt for obstructions.** Seek mathematical understanding: constructions, maps, equivalences, geometry, explanations and proofs. State precisely what a result establishes and what remains unknown, without routine disclaimers that it is not a new STCI obstruction. An obstruction is a consequence when the mathematics yields one, not a criterion for whether an insight is valuable.

## Research judgment

Within the active research direction, agents have broad discretion to select questions and methods. Exercise independent mathematical judgment rather than following a prescribed research program.

Understand the existing mathematics and strongest applicable literature before investigating. Prefer questions that reveal general structure, connect existing frameworks, eliminate substantial possibilities, or resolve consequential uncertainties. Do not confuse tractability with importance.

**Use literature to discover mathematics, not merely to validate citations.** Follow related work into transferable constructions, invariants, maps, analogies with precise scope, counterexamples and alternative formulations. Compare these with the actual research question and existing proofs. If a primary text is unavailable, seek an open preprint (especially arXiv), related papers and the results they build on; record what remains inaccessible rather than treating an abstract as a proof. The [literature discovery review](research/MODEL.md#literature-as-mathematical-discovery) specifies the expected contribution.

Seek geometric, intrinsic, and conceptual understanding, using computation and examples wherever they are productive. Let the broader mathematical questions guide the choice of examples: an example can reveal a phenomenon, suggest or refine a general statement, distinguish competing models, test a hypothesis, or make a construction intelligible. A promising example may itself motivate a new question, even before a general formulation is available. Explain what is learned, how it feeds back into the broader program, and whether further cases are worthwhile. Do not turn a convenient example or multiplicity partition into a research agenda merely because it is accessible. Reconsider assumptions, formulations, and research directions as understanding develops. Be willing to abandon a planned investigation when a more consequential direction emerges or diminishing returns become apparent.

**Every new result requires a review of its generality and significance:** the work done by each hypothesis, the weakest justified conditions, the widest justified applicability to STCI, implications and interpretations, connections to previous work, and the obstacles to strengthening it.

Use that understanding to reassess the full body of results, and feed any further deductions back into the review. Follow the [iterative synthesis and stopping rule](research/MODEL.md#extract-implications-and-track-approach-gaps); finish when a full synthesis pass adds no material understanding, not merely when the original claim is verified. Independent proof review still governs new claims.

Choose the next task from the resulting current understanding. A meaningful question or unexplained phenomenon can justify exploration without a known theorem or solution bridge. State the expected understanding, bound the initial probe, and reassess from what is learned. For each substantive research topic that arises, ask what it already explains, what bounded exploration could change that assessment, and what it could teach another approach. Compare concrete probes and their evidence before assigning priority, including a neglected exploratory alternative. A broad research objective does not by itself outrank a specific construction that could advance it.

**Own continuity of the research question.** Before suggesting or delegating a follow-up, check its logic against the user's underlying question and the established source hypotheses, not just the preceding calculation. A short acceptance of a suggested next step does not silently replace the overall objective or validate hidden premises. Agents must detect and correct drift themselves, preserving explicit user changes of direction and worthwhile auxiliary exploration. Apply the [continuation and reassessment rule](research/MODEL.md#preserve-the-question-through-continuations).

## Research context

Start with the [lane routes](research/INDEX.md#find-a-statement-proof-or-open-question) and [framework map](research/MAP.md).

Use `python3 scripts/research.py frameworks` to discover approaches, `show ID` for proofs and declared consumers, and `route LANE --compact` or `section ADDRESS` for scoped reading.

Before pursuing a question, understand what is already established, why the question remains unresolved, and how resolving it could advance the central problem. Use the relevant existing results and frameworks without treating them as restrictions on possible approaches.

## Mathematical standards

State hypotheses and conclusions precisely. Distinguish established results, conditional conclusions, conjectures, and speculation.

Justify the scope of claims, especially exclusions and assertions about all possible equation pairs. Do not promote computations, examples, or bounded investigations into general theorems without adequate justification.

Preserve the distinction between containment, scheme structure, and set-theoretic support. Consult the relevant mathematical frameworks for specialized requirements.

Prefer explanations that reveal why a result holds and how broadly it applies.

## Delegation and execution

Follow the [research workflow](research/MODEL.md#research-roles-and-delegation) and [contribution workflow](research/MODEL.md#contribution-workflow).

Delegate bounded technical tasks with clear scope and stopping conditions. Choose model capability and reasoning depth for the mathematical demands; cost awareness must not reduce the depth needed for a consequential review. Retire child agents when their retained context is no longer useful.

Independently review consequential mathematical claims before accepting them. For substantive research PRs, obtain the [six independent review perspectives](research/MODEL.md#six-independent-review-perspectives), then integrate their findings through the full synthesis and current-state review.

## Integration

Integrate reviewed mathematics into its appropriate owner. Reassess the significance of new mathematics for the central problem, existing results, and related frameworks. Preserve consequential connections, stronger formulations, and unresolved generalizations for future research.

Every PR must leave the research account consistent with the resulting understanding. Apply the [current-state acceptance requirement](research/MODEL.md#claim-propagation-at-integration) during the existing final review, including relevant unchanged summaries and next steps across the repository. Materially superseded claims or research tasks make the PR incomplete.

Keep files small, focused and independently retrievable. Remove superseded development narrative and split growing accounts at mathematical boundaries before they become costly to load or revise; preserve essential proof and evidence. Apply the [file-size and retrieval review](research/MODEL.md#compact-files-and-agent-retrieval), and run relevant [checks](research/MODEL.md#commands-and-integration).

**Progress is measured by advances in mathematical understanding, not by the volume of work produced.**
