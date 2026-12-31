# Exploration Before Solving

## 6. Test case: the rational quartic

Source: [STCI Obstruction Framework](obstruction-framework.md), dated 23 November. Let C = [s⁴:s³t:st³:t⁴] in projective three-space over an algebraically closed field of characteristic zero. The objective is to understand whether two homogeneous equations can have sole support C, without imposing a degree cutoff or special carrier. For a proper CI of degrees a,b with sole support, ab=4m and its fundamental cycle is m[C].

The source records three descriptions: radical recovery through a finite-projection Jacobian colon; cycle recovery through determinants and spectral moments; and infinitesimal structure through duality and attachment. These descriptions are not three independent obstructions. Their compatibility is a possible research target, but the source explicitly does not establish a new incompatibility.

### Established baseline and verification boundary

Under finite projection and characteristic zero, the Jacobian socle/trace identity yields J:D = √J for a homogeneous proper CI J=(F,G). The full generic Hermite trace pairing detects reduced support. The source cites [Eisenbud–Ulrich, Duality and socle generators for residual intersections, Theorem 7.1 and Appendix A](https://www.math.purdue.edu/~bulrich/papers/published%20version%20of%20Duality%20for%20Residual%20Intersections.pdf), building on Scheja–Storch. These identities recover support but do not by themselves exclude it. Four minimal ideal generators do not imply arithmetical rank greater than two.

The positive-characteristic quartic provides an essential control: [Hartshorne, Complete intersections in characteristic p>0](https://doi.org/10.2307/2373984). The affine theorem of [Cowsik–Nori](https://doi.org/10.1007/BF01390268) does not establish the corresponding homogeneous projective assertion. The source records the characteristic-zero problem as open in its literature check. These references and status statements are inherited from the source Page; the current repository and newer literature have not been independently audited for this methodology document.

### An instructive exploratory program

| Investigation | What it should teach us |
| --- | --- |
| Compare actual CI arrangements of translates with the diagonal cycle m[C]. | Identify which restrictions come from realizability rather than the definition of spectral coordinates. |
| Compare total trace with component trace in examples with residual support. | Determine whether a purported constraint is sensitive to sole support or merely to a weighted cycle. |
| Compare reduced arrangements, collisions and genuinely nonreduced CIs. | Identify which identities extend to the boundary and which require a separate lifting argument. |
| Compare the recorded triple attachment identities with the quadruple countermodel in the source. | Isolate the hypothesis behind the triple mechanism rather than extrapolating by multiplicity. |
| Compare characteristic zero with known positive-characteristic STCIs. | Locate where trace, separability and Frobenius enter the mechanism. |

### The moment example: a diagnostic, not a commitment

The source uses spectral coordinates qᵢ and weights nᵢ on the entire translated-cycle locus, with M₁=Σnᵢqᵢ. On m[C], M₁=m. A universal vanishing relation would exclude that diagonal in characteristic zero. But the trace formula is an identity, not a vanishing theorem. The source records universal vanishing as conjectural at its date. Before any further attempt, check current repository results for counterexamples or scope corrections; do not assume the conjecture remains viable.

Suppose an actual translated-cycle CI has nonzero M₁. This would refute the universal relation but would not resolve sole-support realizability. The consequential question becomes what distinguishes that realization from the diagonal, if anything. Conversely, another vanishing example is useful only if it identifies a new mechanism or discriminates between explanations. Do not move automatically to M₂ or the next degree.

### A consequential question

Does the passage from actual defining equations to the weighted Chow cycle forget precisely the information needed to distinguish the diagonal? Begin by understanding the fibers of this passage in already-known realizations and the behavior of the relevant data under collision. If a proposed cycle invariant cannot distinguish realizability, identify what information was lost before adding more invariants. This is an exploratory question, not a claim that a new obstruction exists.

An alternative is the source's colon-to-jet comparison. First determine which compatibilities are automatic for every finite CI by duality. Only pursue a new lemma if a nonautomatic restriction can be identified. The desired payoff is a structural restriction valid across degrees, not another restatement of the support condition.
