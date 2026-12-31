# STCI: opposed review of the formal-neighborhood program

30 December 2026 · Independent review before finalizing the priorities

## 2. Existing mathematics: stronger gates from this review

Both opposed agents independently identified established results stronger than the previous plan's G3 baseline. These substantially change the scope of F1 and F3.

### 2.1 Global formal sections versus finite jets

Hironaka–Matsumura, *Formal Functions and Formal Embeddings* (1968), Theorem 3.3, gives G3 for the connected positive-dimensional closed subschemes in projective space under its field hypotheses. For C in M, every ambient hypersurface meets C. Speiser, *Formal meromorphic functions and cohomology on an algebraic variety* (1980), Thm. 3.1, assumes a projective Gorenstein variety smooth along the closed subscheme and gives equivalence of G3 plus meeting all divisors with bijectivity of formal restriction on global sections of all locally free coherent sheaves. Both conditions hold in M here. In particular, for each fixed d,

$$
H^0(M,\mathcal O_M(d))\;\cong\;
H^0(\widehat M_C,\widehat{\mathcal O_M(d)}).
$$

The line bundle on the formal side is the restricted actual ambient polarization. This is stronger than simply saying the global formal meromorphic function field agrees with the ambient function field.

Thus every **globally defined, all-order compatible section of that fixed line bundle** is the completion of a unique polynomial section of the same degree. The hard part is not algebraizing such a fully supplied section. It is deciding whether the actual finite, local or generic data admits those globally compatible extensions, preserving the degrees and simultaneous requirements of the problem. No arbitrary coherent formal ideal algebraization is asserted.

Bădescu, *Projective Geometry and Formal Geometry*, Thm. 10.7, supplies the Lefschetz condition for a projective irreducible locally S₂ variety and a G3 subvariety meeting every hypersurface. Cor. 9.26 gives G3 for the support of an effective ample Cartier divisor on a projective integral variety of dimension at least two. In a hypothetical STCI on an integral carrier S, the restriction of a proper mate cuts precisely such an ample effective Cartier divisor supported on C; the carrier is S₂ since it is a hypersurface. These results apply in that conditional situation even when S is singular along C. G3 of C in M does **not** imply G3 of C in an arbitrary carrier or apply indiscriminately to reducible carriers. A conditional consequence of the existence of a mate is not an independent obstruction.

The classical formal principle (Gieseker, as presented by Bădescu, Cor. 10.6, for G3 pairs) also limits claims of unrestricted all-order global formal equivalence. In particular a global formal ambient automorphism preserving the actual polarization induces an automorphism of its global section ring; the polarized projective ambient space is recovered from this ring. Do not regard arbitrary generic/local or finite-order coordinate changes as new all-order global symmetries.

Sources:
- [Hironaka–Matsumura, JMSJ 20 (1968), 52–82](https://doi.org/10.2969/jmsj/02010052), Thm. 3.3.
- [Speiser, Nagoya Math. J. 77 (1980), 125–135](https://doi.org/10.1017/S0027763000018717), Thm. 3.1.
- [Bădescu, *Projective Geometry and Formal Geometry*](https://cjhb.site/Files.php/Books/Geometry/badescu_l_projective_geometry_and_formal_geometry.pdf), Cor. 9.26, Thm. 10.7 and Cor. 10.6.

### 2.2 First-order ambient retraction is not an open problem

For the smooth C in M, first-neighborhood retraction would split the tangent exact sequence. Van de Ven's classical splitting theorem over the complex numbers forces a positive-dimensional smooth projective subvariety with split tangent sequence in projective space to be linear. Here the elementary Euler sequence gives the same non-splitting directly, since T_M|_C is a quotient of O_{P¹}(4)^4 and Hom(T_M|_C,O_{P¹}(2)) = 0. A tangent retraction onto T_C = O(2) is impossible. This argument applies in the project's setting. The retraction C ⊂ Q afforded by a ruling projection is a different map; neither its existence nor non-splitting of the normal sequence for C ⊂ Q ⊂ M should be confused with the ambient first-neighborhood retraction class.

Recover the historical distinction and any actual higher compatibility it led to, but do not assign another proof of ambient non-retraction.

Source: [Bădescu, §§6.1–6.2](https://cjhb.site/Files.php/Books/Geometry/badescu_l_projective_geometry_and_formal_geometry.pdf), tangent splitting and first infinitesimal neighborhood; usual Euler sequence.

### 2.3 Full surface-adic neighborhoods: much of the reconstruction is already settled

For a fixed hypersurface S = V(F), set S_r = V(F^r). The basic sequence

$$
0\to\mathcal O_M(d-ra)\to\mathcal O_M(d)\to\mathcal O_{S_r}(d)\to0
$$

and vanishing of intermediate cohomology of line bundles on P³ give surjectivity on global sections for all r,d; it is an isomorphism for ra > d. Thus fixed-degree global sections on the entire polarized formal surface neighborhood are recovered at a finite order. For W_{r,s} = V(F^r,G^s), the Koszul resolution gives surjectivity as well, and injectivity when min(ra,sb)>d. This is a known structural baseline, not a new theorem on residuals or a reason to enumerate powers.

There is a genuinely different strength of formal geometry along a whole integral surface versus along the curve. Faltings' effective Grothendieck–Lefschetz theorem for an irreducible closed subvariety of Pⁿ of dimension greater than one (Bădescu Thm. 10.3) says formal vector bundles come from algebraic vector bundles on some actual neighborhood. In P³ of an integral surface, the complement of such a neighborhood is at most a finite set. Rank-one formal bundles are accounted for by Pic(P³) (see Bădescu's argument for Cor. 10.12). An algebraized vector bundle extends uniquely as a coherent reflexive sheaf across this complement in smooth M, not necessarily as a vector bundle. This is **not** effective algebraization of arbitrary coherent formal ideals, arbitrary prescribed presentations or arbitrary reflexive formal sheaves. Nor does it eliminate the issue of comparing two truncated carrier neighborhoods in a common frame.

The full marked polarized completion retains global homogeneous equations of the surfaces. A formal germ of the residual along C alone, in contrast, does not retain components disjoint from C. If the complete marked equations have been retained, W and its global linkage data can be recovered, so one must not assert that all global formal information loses those components.

Sources: Faltings as in [Bădescu, Thm. 10.3 and Cor. 10.12](https://cjhb.site/Files.php/Books/Geometry/badescu_l_projective_geometry_and_formal_geometry.pdf); [Stacks Project, Tag 0AVT](https://stacks.math.columbia.edu/tag/0AVT) for reflexive extension across codimension at least two.

### 2.4 Fixed-predecessor residual towers: exact standard formula

Let I = (F,G), P = (F^r,G^s), J = I_{Z₀} with J ⊇ I, and Δ = F^{r-1}G^{s-1}. Here F,G is a regular sequence in the relevant ambient ring, r,s ≥ 1; equivalently work locally with the proper CI. The determinant–colon theorem of Northcott/Wiebe applied to the diagonal change of sequence gives

$$
P:I=P+(\Delta),\qquad P:\Delta=I.
$$

Every element of P:J belongs to P:I, and after reducing modulo P it is represented by Δ times an element of I:J. Hence

$$
\boxed{(F^r,G^s):J
 =
 (F^r,G^s)+F^{r-1}G^{s-1}\big((F,G):J\big).}
$$

The degree shift is (r−1)a+(s−1)b. The ideal identity does not require the fixed J itself to be CM; interpreting it as a geometric direct link requires the usual purity/liaison hypotheses. The identity also does not imply that this powered residual is supported off C.

**Consequence:** the entire rectangular fixed-predecessor residual system is determined by the base pair, initial colon and the two powers. It is not an independent research assignment. Record the specialization in the results catalog with these hypotheses, and use it as a calibration when analyzing the varying primary parts.

This identity does **not** describe the residual of the varying isolated C-primary part Z_{r,s} of W_{r,s}. For that different choice of J, unmixedness of the proper complete intersection does identify the isolated primary ideals by localization and contraction at their generic primes; the corresponding colon is the intersection of the other isolated primary parts. Generic intersection lengths scale by rs. Support, component identification and degree scaling are standard, whereas the detailed embedded primary ideal, its multiplication and the way it meets the other components may vary interestingly. For a fixed fully specified pair the components are determined; the research question must concern structural descriptions, variation, or what is not determined by *partial* input, not undetermined geometry given every equation.

Sources:
- [Simon–Strooker, *Complete intersections of dimension zero: variations on a theme of Wiebe*](https://arxiv.org/abs/math/0703880), Prop. 1.2 (general Koszul-regular determinant–colon statement).
- Bruns–Herzog, *Cohen–Macaulay Rings*, revised ed., Cor. 2.3.10(a), with [authors' published correction](https://www.home.uni-osnabrueck.de/wbruns/brunsw/cmcorr.pdf).
- [Migliore–Nagel, liaison](https://arxiv.org/abs/math/0205161), for geometric linkage hypotheses.

## 3. Independently opposed reviews

### F1 — Formal neighborhoods of C and Z

**Advocate.** The fixed graded normal bundle does not supply the entire higher embedding diagram, including the distinction between ambient retraction and projection on Q, marked ideal filtrations, opposite endpoint frames and the induced compatibility of lower-degree lifts. Recover the original DR01–04 and DR16 questions. The surviving useful direction is to determine where finite local or endpoint data fails to extend globally and to compare the induced higher transition information with the intrinsic multiplication studied in A2. The aim is not another obstruction to a first retraction or a purported new all-order formal freedom.

**Skeptic.** The ambient C-adic completion is fixed and the Z-adic completion is cofinal with it. All-order section algebraization and first-order non-retraction are known. Much of what one could label "higher formal neighborhoods" may already be part of the A2 embedded CM predecessor extension problem or A1 actual global lifting. The primitive length-four historical argument is not a new campaign if it just rederives an established smooth-carrier exclusion. Unless the recovered notions produce an extra embedding or transition invariant beyond existing A2 information, treat F1 as a bounded calibration, not independent indefinite research.

**Actual agreement:** review the old geometric insights, but require a distinct finite-order question and a specified comparison map before giving it a long research slot. F1 must mark both ideals, not treat C and Z as unrelated formal ambient spaces.

### F2 — Simultaneous actual carrier neighborhoods along C/Z

**Advocate.** This is the most promising independent formal direction. The actual carriers may both be generically singular along C, and share a low-order neighborhood without sharing the same higher joint embedding. Their relative position, endpoint transitions, missing sections and mixed terms influence the joint restriction data, which is neither an intrinsic A2 extension alone nor the function-field recognition problem K1. Recover DR03–04/16 and pursue a concrete higher relative compatibility comparison, using actual homogeneous pairs and their common intersection.

**Skeptic.** Fully marked embedded ideals in one known ambient completion determine their sum and intersection tautologically. An assertion that the pair knows more than the two ideals is empty unless a precise forgetful map is specified. A comparison of individual *abstract* or separately framed truncated data, or of partial axial/endpoint images, versus the next degree-labelled joint mixed image can be real mathematics. Check that the first claimed discrepancy is not already the A1 source-map variation or K1 generic cut information in different notation. A mere abstract-germ counterexample or finite local coordinate change need not have a degree-limited realization.

**Actual agreement:** F2 merits a distinct bounded assignment now. Start with a concrete partial observation, not the complete pair. Full simultaneous compatibility and its effect on actual homogeneous lifts is the goal, not automatically an obstruction or a new kernel rank computation.

### F3 — Full surface neighborhoods and residuals

**Advocate.** The spectrum of objects is different from F1/F2: the entire support of S and T, formal vector bundles and coherent data along them, and all residuals even away from C. Preserve a separate surface-side audit (effective Lefschetz/algebraization, global degree labels and comparison of the two full neighborhood diagrams) and a residual-side task for varying primary components and attachments. The fixed-predecessor powers are governed by the determinant–colon theorem; archive that computation. Escalate the surface-side audit if an actual issue of reflexive extension, algebraization of coherent data, or compatibility across the surfaces remains, not just another Picard-group calculation.

**Skeptic.** Marked whole hypersurface and proper CI towers are especially rigid, and full degree-labelled sections recover the equations. Standard powers and fixed predecessor linkage give no new open problem. The varying C-primary part is genuinely different but still canonical for each fixed pair. A useful separate assignment would have to yield a comparison of primary-ideal structures and attachment or restriction images across specified partial information or actual variation, coordinated with A3 and B1. Otherwise the effort should become part of the existing residual work. Keep the whole-surface perspective in the formal diagram even if it does not merit a freestanding discovery task.

**Actual agreement:** preserve both whole-surface and component-side data; close the fixed-predecessor branch as a known baseline; do not scale power depth to look for novelty. Disagreement is whether the full-surface algebraization audit has plausible separate research value and how readily to promote the residual-attachment question. Neither reviewer advocates dropping the formal neighborhood of the surfaces from the program.

## 4. Third-party adjudication

### Independent preliminary assessment (before receiving the opposed reports)

The adjudicator independently identified F2 as the strongest candidate for a separate mathematical task, F1 as a conditional recovery/audit, and the two-sided full surface and residual geometry as deserving explicit ownership. It also identified the full formal-section algebraization result, finite-degree recovery along a surface, and determinant–colon identity before considering the opposed agents' conclusions. The preliminary verdict rejected tautological comparisons of fully marked embedded ideals, emphasized the difference between a fixed predecessor and a varying isolated primary structure, and proposed a small initial rectangular-power calibration rather than an all-order computation.

### Final decision after weighing both positions

The two sides have substantially converged. The remaining difference is one of activation and resource allocation, not disagreement about the governing mathematics.

- **F1:** bounded foundational deliverable. Recover the correct marked embedding diagram and audit historical higher transition claims. No stand-alone classification of the fixed ambient completion. Escalate only if a higher transition class changes actual compatibility beyond A2.
- **F2:** first substantive formal-neighborhood task. Specify precisely what is forgotten when comparing individual finite-order carrier data; investigate the simultaneous common-frame comparison and its effect on a degree-labelled lift or restriction. Use A1/A2 examples and K1 inputs, rather than reproducing those lanes.
- **F3a:** distinct bounded deliverable on the **full surface-adic geometry and its algebraization**. Adopt the advocate's separation at the deliverable level, and the skeptic's caution about the discovery agenda. Apply section recovery, effective Lefschetz, and explicit sheaf hypotheses. Do not open a new reflexive-extension campaign unless an actual relevant sheaf and unresolved compatibility or depth issue is identified. For any use of the ample-divisor algebraization theorem in SGA 2, Exposé XII, check its precise regularity and depth hypotheses for the sheaf in question. Do not transfer a vector-bundle conclusion to an arbitrary residual ideal sheaf.
- **F3b:** distinct conditional residual/attachment pilot. It should include both C-attached residual components and those disjoint from C, the entire pair of surface neighborhoods, the C-primary part and the residual ideals. Known colon, support and multiplicity statements are calibration. Test actual ideal/attachment structures and their relative variation against the baseline. Promote only if the output is genuinely different from standard CI algebra or A3/B1/K1 work. Otherwise incorporate the scoped conclusion in the residual workstream without discarding the global surface-adic model.

This preserves the geometry the user specifically asked to restore. A residual R has its own marked ideal and, where useful, its own ambient or carrier-adic neighborhoods. The same principle applies: retaining R and its embeddings is essential; the full marked completion along R is not automatically a new research question. For a residual meeting C, retain the completed attachment diagram and the global R, not merely a length at the meeting point. For a residual disjoint from C, retain its whole scheme and marked surface-side embeddings; it has no attachment along C to detect. No requirement is imposed that all residuals be connected, reduced or supported away from C.

Neither opposed report nor the adjudicator found grounds to displace the established principal tasks or R1, the strongest original dormant restart. This does not mean F is of lesser mathematical interest; its presently concrete open questions have narrower evidence and need a first distinguishing result.

## 5. Revised assignments and gates for the consolidated plan

The original F1/F2/F3 labels can be retained, splitting F3 into F3a (whole-surface geometry/algebraization) and F3b (primary and residual structure). Four deliverables, but not four parallel open-ended research campaigns.

| Assignment | Concrete first product | Recommended status |
|---|---|---|
| **F1 — C/Z embedding and transition audit** | Recover exactly the transition conventions, marked ideals, the Q retraction/ambient obstruction distinction and one higher comparison, if available. State what is not already given by A2. | Foundational bounded; merge with A2/F2 if no extra question. |
| **F2 — Joint finite-order carrier compatibility** | For actual algebraic pairs, specify the observation data being retained and the first joint extension/mixed map being tested; determine its image or a genuine distinguishing example. | **First substantive F task; bounded active pilot.** |
| **F3a — Full surface-adic neighborhoods** | One shared theorem/hypothesis and reconstruction map for the actual S, T and W system (line bundles, sections, relevant sheaves and global markings); explicitly mark what is algebraized and at what finite degree. | Independent bounded reference/audit deliverable, not independent exploratory research by default. |
| **F3b — Varying primary parts, residuals and attachments** | In a shared actual proper pair with nonempty R, compare the actual C-primary and complementary residual structures through the first rectangular steps. Then decide what comparison across varying genuine pairs is justified. | **Second substantive F candidate; conditional pilot.** |

### F1: recovery ticket

- DR01: establish the distinction between first retraction, the normal-sequence extension and the ruling projection on Q. Audit the reported bundles and maps, not merely their degrees.
- DR02: recover the tangent-plane linear series and omitted monomial argument with its assumptions. Do not reopen the known quartic-carrier exclusion.
- DR03–04/16: recover the definitions of the higher missing-section and endpoint-transition maps needed by F2; treat reported numerical and obstruction claims as provisional.
- Stop once the shared formal diagrams and known-theorem baseline are correct. Promote only if one identified higher embedding comparison changes actual lift/transition information not already represented by A2.

### F2: independent task ticket

Input: an existing actual comparison with both equations of higher normal order, if available, and an explicit common frame. Prefer a recorded A1 family or a compatible historical DR16 pair; otherwise use the simplest actual algebraic pair with appropriate singular and residual features. This is not a demand for a new low-degree exclusion.

1. Specify the retained data: e.g. separate finite-order marked equivalences, truncations, or individual axial/endpoint restrictions with their degree labels. Do not retain both complete embedded ideals as purportedly insufficient information.
2. Specify the missing target: one next-order joint mixed map or common-frame lifting condition, including the maps to W and a chosen Z if applicable. State which coordinate changes are allowed.
3. Determine whether the partial observation determines the target on that actual family. Either exact determination, a new relative compatibility condition, or two actual realizations with identical retained observations and differing target is a useful result.
4. Explain how it relates to a homogeneous source image (A1), intrinsic extension data (A2) and the generic pointed carrier (K1). It must not be a reformulation of one of their existing results.

Escalation gate: a genuine common-frame relative phenomenon, with actual homogeneous realizability and a precise missing/attained compatibility. If none, record exact redundancy and merge the work. A successful pilot need not produce a necessary condition for STCI or an exclusion.

### F3a: full-surface audit ticket

Input: actual surfaces S,T, preferably integral for applying Faltings, with hypotheses explicit for any exceptional reducible or nonreduced carrier. Retain their whole supports, the two ordered tower maps and full W. For each relevant marked line bundle, section, vector bundle or other coherent sheaf, identify which of the standard results applies. Include full W recovery and the reconstruction from fixed-degree data, not automatically a new general coherent algebraization claim.

Output: compact reference and common object diagram that is usable in F2/F3b and in the result catalog; list any exact remaining sheaf/extension or simultaneous compatibility question tied to the project. Only that concrete gap could justify promotion.

### F3b: global residual pilot ticket

Input: a proper actual pair with a known C-primary part and nonempty residual. Share A3's geometric example if its base pair and attachment are suitable; B1 can supply a translated-cycle comparison when useful. Preserve full primary ideals and residuals on M, not just the generic local algebra. Mark where applicable the embeddings along C, along residual support and inside each carrier.

First compare r,s in {(1,1),(2,1),(1,2),(2,2)} as a calibration, not an obligation to do four large computations. For each relevant comparison:

- Write the fixed-predecessor residual directly via the determinant formula (no repeated colon search).
- Distinguish the actual varying isolated C-primary ideal and complementary residual ideal.
- Identify their multiplication/restriction maps and attachment scheme if nonempty; retain the residual away from C. Record forced degree/length growth only as baseline.
- Ask whether chosen lower-order or individual observations control the higher attachment structure. Vary the actual pair if needed and only if it supplies a meaningful geometric comparison. Distinguish powering a fixed pair from moving actual equations of fixed degrees.

Output: a structural description or actual difference in embedded/attachment data not already accounted for by standard identities; otherwise record the reduction to standard theory. The first audit need not depend on F2, though F2 may give the right finite-order common-frame data for a later comparison. No inference that a hypothetical singleton arises by a particular global absorption arc.

## 6. Ordering and dependencies

First in execution, not first in research priority: F1 and F3a short audits in parallel, reconcile the known results with the unified catalog, and select a shared actual comparison. Then assign F2 as a scoped research investigation. F3b is separately assignable after its example is chosen; do not require a general F2 or F1 theorem before starting its null-model check. Scale either investigation only after finding a new geometric issue.

| Interface | What is exchanged; what is not a prerequisite |
|---|---|
| F1 ↔ A2 | Marked transition classes, coordinate conventions, and actual embedded higher algebra. No general formal-neighborhood classification. |
| F2 ↔ A1 | Actual homogeneous degree-source maps, shared comparison family and joint mixed restrictions. Do not recalculate known rank maps. |
| F2 ↔ K1 | Generic marked carrier curves over k(C), with full endpoint and transition data retained on the formal side. Neither alone solves the other. |
| F3a ↔ F2/F3b | Algebraization and finite-degree recovery baseline, whole-surface marked diagram, exact sheaf hypotheses. Not a separate generalized algebraization theorem. |
| F3b ↔ A3/B1 | Full primary and residual ideals, actual attached and disjoint residual pieces, movement/attachment examples. Varying surface powers are not actual deformation arcs. |

**Portfolio recommendation before finalization:** preserve active A1/A2/B1/B2/K1a and K1b when a usable family is available. Retain A3 as a bounded actual relative task. F2 is the first substantive formal assignment, F3b the next conditional candidate; F1/F3a are foundational deliverables, not four new long-running workstreams. R1 remains the priority original dormant restart. Use rotation rather than assuming all assignments must run concurrently. The remaining lanes are unaffected.

## 7. What to add to the result catalog

Use exactly the same result-catalog standards as for our own mathematics: statement, hypotheses, reference, proof or specialization, dependencies and scope. Do not create duplicates if already present.

1. Ambient G3 and fixed-polarization global section recovery along C (Speiser; Bădescu's Lefschetz formulation).
2. Conditional carrier-side G3/Lefschetz for an ample Cartier divisor supported on C on an integral carrier.
3. First ambient neighborhood non-retraction (standard splitting/Euler argument), carefully distinguished from C ⊂ Q.
4. Bounded-degree section recovery along an ambient hypersurface tower and rectangular CI tower (standard divisor/Koszul sequences).
5. Effective Lefschetz for integral surface formal completions; distinguish vector bundles, reflexive extension and other coherent ideals.
6. Determinant–colon formula for the fixed predecessor through a rectangular power tower, with its degree shift; reference the ordinary unmixedness/primary and liaison facts for varying components separately.

Historical evidence: [December 4–9 recovery supplement, DR01–04/DR16]; [Symmetry of Geometry Roadmap], §§10,12; [prior independent second review].

**Limitation:** the archived higher-order ribbon, missing-section, mixed-term and endpoint claims remain incompletely recovered and proof-checked. No claim is made that a proposed finite-order relative invariant or residual-attachment phenomenon has been proved to exist. The independent task boundaries are provisional and have explicit promotion/merge gates. The targeted literature check substantially strengthens the previous formal-program baseline but is not an exhaustive search of specialized literature for every surviving gap. No priority amendments or repository/catalog edits have been made; these are recommendations for the next consolidation.
