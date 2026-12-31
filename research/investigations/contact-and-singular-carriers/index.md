---
id: STCI-I-0010
type: investigation
title: Contact, singular carriers and the equation problem for the rational quartic
status: complete
scope: "#scope"
question: "#question"
findings: "#findings"
relations:
  - kind: motivates
    from: [STCI-F-0003, STCI-F-0005, STCI-F-0006, STCI-F-0010]
    to: [STCI-I-0010]
    at: "#question"
---
# Contact, singular carriers and the equation problem for the rational quartic

## Scope

Independent investigation on [main at 1132587e](https://github.com/markluxton1/STCI/tree/1132587e7c8522d30556664d9b88dfd2c5e3aec1), 24 December 2026. Work over an algebraically closed field of characteristic zero. Let \(C=[s^4:s^3t:st^3:t^4]\) in projective three-space. A **mate** of a surface is a positive-degree homogeneous equation whose intersection with that surface has reduced support exactly \(C\). Degrees are arbitrary unless a section gives an additional hypothesis.

**The STCI problem remains open.** This completed investigation preserves proposed results and proof checks for integration review. No result identifier or acceptance status is assigned to a new theorem here. The [verification record and replay guide](verification.md) distinguishes independently checked proofs, exact calculations and unfinished arguments.

## Question

Which conditions imposed by a single pair of global equations survive every change of chart, every singularity along the curve and every change of presentation? Can those conditions force a residual curve, or can one build a surface on which the entire divisor descends to an actual equation?

Read the [mathematical synthesis](synthesis.md) for the answer reached here, then [how the research choices were made](choices.md) for comparison with the strategic queue, alternative constructions, failed explanations and reasons to revisit them. The [literature comparison](sextics/literature.md) separates the external degree claims from the inputs used here.

## Findings

| Mathematical question | Where to read the argument |
| --- | --- |
| Can the two surfaces avoid being singular at the same point? | [No, by a proper cut of the smaller Jacobian scheme](polars/01-polars.md). [The exact correction at shared points](polars/shared-polar-correction.md) identifies what changes. |
| How can one measure contact on a generically regular carrier, even a nonnormal one? | [Symbolic contact](indices/03-contact-index.md) and [the cumulative restriction estimate](review/indices/cumulative-bound.md) force a downstairs index \(>a^2/24\) if \(a\ge5\) and no mate has smaller degree. [Concentration](indices/04-index-concentration.md) uses simple first-symbol zeros of the carrier. |
| Can one construct the carrier from a family of lines? | Read [the single-section reduction and fixed trisecants](scrolls/ruled.md) before [the line-scroll exclusion](scrolls/all-scrolls.md). This covers a single factor swept out by lines in the given embedding. |
| How do the normalization and the actual polynomials constrain one another? | [Marked adjunction and polar contact](carriers/normalized_contacts.md), [ambient normal order](carriers/ambient_normal_order.md), [root descent](scrolls/root-descent.md) and [moving indices](carriers/moving-index.md). |
| What happens when both equations are generically singular along \(C\)? | For an integral **whole** exceptional cut start with [strict rank](exceptional/strict_rank.md), then [meromorphic comparison](exceptional/meromorphic-splitting.md), [signature](exceptional/collar-signature.md) and [smooth cuts](exceptional/smooth-cut.md). For a full generic ordinary binary initial CI of coprime forms of degrees \(2\le e<s\) and an actual first-kernel line subbundle, see the distinct [strict-rank extension](exceptional/strict_rank.md#a-broader-application-to-saturated-first-relations). For the separate equal-degree derivative proposal with its additional hypotheses see [horizontal and vertical alternatives](review/strict/horizontal_derivatives.md). |
| Can existence be tested on a reduced incidence variety? | [The marked-plane potential](projection/hyperplane-potential.md) detects coprime homogeneous annihilators of the right total degree. [Pencil orders](projection/pencil-order.md) and [branch bounds](projection/potential-branches.md) explain the pole condition. |
| What is left in degree \((6,6)\)? | [The small rows](sextics/more-sextic-exclusions.md), [the fifth-row determinant](sextics/sextic-principal-parts.md), [endpoints](sextics/weights/mixed-endpoint.md), [opposite axes](sextics/weights/axis-endpoint.md) and [constant directions](sextics/weights/fixed-direction.md) leave the [moving direction with positive second defect](sextics/moving/continuation.md). |

The [review guide](verification.md) also locates the auxiliary methods, limits of the computations and unverified extensions. All supporting calculations can be run outside a checkout. Scope and notation are local to each paper. In particular \(r\) can denote a symbolic index, the number of sheets of a ruling, or a nilpotence order in different papers.
