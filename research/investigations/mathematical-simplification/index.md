---
id: STCI-I-0009
type: investigation
title: Starting again with the rational quartic
status: complete
scope: "#scope"
question: "#question"
findings: "#findings"
relations:
  - kind: motivates
    from: [STCI-F-0001, STCI-F-0002, STCI-F-0003, STCI-F-0005, STCI-F-0006, STCI-F-0009, STCI-F-0010]
    to: [STCI-I-0009]
    at: "#purpose"
---
# Starting again with the rational quartic

**Provisional investigation, December 2026.** The investigation is concluded. The new proofs remain proposals for independent review. The unrestricted problem is open. Existing Results, their acceptance records and the strategic queue are unchanged.

Start with [what I chose and why](selection.md), then the [mathematical synthesis](quartic.tex). For a particular claim see the [proof guide](#proof-guide) and [computational evidence](checks/README.md).

## Scope

The main question is whether two positive-degree homogeneous equations cut out
\(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\) set-theoretically over an algebraically closed field of characteristic zero. The degrees \(a\le b\) are arbitrary and a single component is allowed throughout. An integral surface containing \(C\) is called a carrier. A mate is a second equation on it with zeros supported exactly on \(C\). Other curves, configurations of distinct translates, nonreduced bases and changes of characteristic are used with explicit hypotheses.

This is an independent reading of the [mathematical snapshot at 4c716e40](https://github.com/markluxton1/STCI/tree/4c716e40dc4444c7b5915ee64d47951aeb58fce7/research). The branch starts with the subsequent governance update at 1132587e. The mathematical files agree. The selection does not depend on conclusions of a parallel strategic reassessment.

## Question

Knowing what the corpus teaches, how little mathematics would we develop to recover the actual equations or a rigorous obstruction? Which apparently different tests are the same calculation, and which distinctions can change the answer?

## Purpose

The [global equations](../../frameworks/global-equation-realization/index.md) and [local cohomology](../../frameworks/local-cohomology/index.md) approaches both seek simultaneous annihilators. [Formal geometry](../../frameworks/formal-normal-geometry/index.md) controls when the available input is genuinely homogeneous. [Carrier normalization](../../frameworks/carrier-normalization/index.md) asks the asymmetric question with one equation specified. [Full boundaries](../../frameworks/torus-supported-boundaries/index.md), [embedded quotients](../../frameworks/embedded-torus-quotients/index.md) and [Chow realization](../../frameworks/chow-realization/index.md) test which restrictions on the original pair survive loss of some of its data. Bringing these questions together makes it possible to compare them by what they recover.

## Method

Read the [research index](../../INDEX.md), framework orientations and relevant statement and proof owners. Compare each simplification with the strongest applicable statement, including the range of degrees and allowed singularities. The [selection note](selection.md) gives the reasons for stopping at particular boundaries. Primary references and pinned Result links appear at their uses in the synthesis. The [quintic comparison](../../literature/quintic_preprint_comparison.md) is a literature assessment. The reported full quintic exclusion is not a premise.

To typeset locally, change to this directory and use a TeX distribution with pdfLaTeX, newpx, Source Sans, microtype and the packages listed in the preamble. The following keeps the generated files outside the research tree.

```sh
out=$(mktemp -d)
for pass in 1 2 3
do
  pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$out" quartic.tex || exit 1
done
printf '%s\n' "$out/quartic.pdf"
```

## Findings

1. With \(m=ab/4\) integral and \(g=a+b\), the proposed [one-rank theorem](proofs/rank.tex) recognizes the whole ideal on the fixed thickening \(W_m=V(\mathcal I_C^m)\). A line in \(H^1(\mathcal O_{W_m}(g-4))^\vee\) works exactly when its degree-\(b\) homogeneous kernel has dimension \(\binom{b-a+3}3+1\). The proof also explains every excess kernel by a smaller equation. After allowing powers, existence is equivalent to the value two in some even equal degree.
2. For an integral carrier a [generic pencil of quadrics](proofs/curve.tex) retains the mate problem in every prescribed degree. The local ring at the marked point and the off-mark conductor survive. Allowing changes of degree gives a positive relation in a partly normalized Picard group. A [general replacement](proofs/surface.tex) makes the unrestricted question numerical, while the choice of a realizable surface remains essential.
3. All compatible degree-\(d\) jets of order \(r\) on the fixed curve come from unique forms exactly when \(4r\ge3d\) in characteristic zero. The [polar proof](proofs/jets.tex) and [applications](proofs/jetuses.tex) explain the sextic and octic cutoffs.
4. [Sign interpolation](proofs/motion.tex) gives \(2c<m\) for a curvilinear singleton, where \(c\) is the generic colength of the ideal sum with its sign conjugate. A noncurvilinear counterexample explains the stronger pairing hypothesis. A separate [orthogonal argument](proofs/rigidity.tex) works with arbitrary generic algebras and gives a smaller exact search and a genus parity.
5. A [flat torus-fixed limit](proofs/biliaison.tex) of type \((6,6)\) with reduction \(C\) has finite correction of length in \(\{13,20,52\}\), with no assumption on nearby support. The lower bound thirteen needs no determinant. Existence of a limit with any listed length is undecided.
6. The [quartic proof](proofs/quartics.tex) proposes a shorter way to the exclusion in every mate degree. In the separate [singleton sextic analysis](proofs/sextic.tex), the full reduction to three numerical possibilities is **conditional on the supplementary proofs**, particularly the degree-four gluing and degree-one trace coverage arguments. The [two-target calculation](checks/ancestor/proof.md) concerns only the specified ordered targets and quartic multipliers.

## Proof guide

| Question | Main proof | Further argument or test |
| --- | --- | --- |
| Which data determine a pair? | [Opening controls](proofs/opening.tex), [rank and colon](proofs/rank.tex) | [Families and fixed Chow](proofs/families.tex), [smaller spaces](proofs/spaces.md) |
| Which data determine a mate? | [Marked pencil](proofs/curve.tex), [general surfaces](proofs/surface.tex) | [Torsion and actual conductor examples](proofs/torsion.md), [quartic exclusion](proofs/quartics.tex) |
| Which jets lift? | [Sharp order](proofs/jets.tex), [applications](proofs/jetuses.tex) | [Saturated flag](proofs/rigidity.tex), [local cuts](proofs/cuts.md) |
| What forces movement? | [Pairing and first moment](proofs/motion.tex) | [Small cofactors](proofs/cofactor.md), [first difference](proofs/first-difference.md), [common residual](proofs/residue-interpolation.md), [branches of the sign pencil](proofs/branch-and-contact.md) |
| What do the ends remember? | [Residual degree and correction lengths](proofs/biliaison.tex) | [First failure to lift](proofs/firstlift.md), [isolated conductor calculation](proofs/conductor.md), [actual extreme weights](proofs/weights.md), [matched corrections](proofs/corrections.md) |
| What remains after these reductions? | [Synthesis](proofs/outlook.tex), [bounded sextic argument](proofs/sextic.tex) | [Exact checks and dependencies](checks/README.md), [scope and verification](proofs/review.tex) |

## Review boundary

Separate reconstructions covered the one-rank and family arguments, the pencil and general replacement, polar lifting, sign interpolation, the biliaison estimate, sextic flags, individual extreme labels and the chart calculation for the two targets. The quartic cases were examined separately. A final independent reading of the unified quartic text, including the shortened ribbon projection step, was interrupted. Further independent review is required for the combined account, the half-length and parity deductions, the supplementary arguments and the universal coverage of the indicated sextic calculations. In particular a successful replay of a module test proves the stated algebraic membership. Establishing that every actual pair enters that test is a different assertion.

No conclusion about existence follows from the size reductions alone. For a fresh attempt with arbitrary degrees the unresolved step is to construct a critical line of exactly the indicated rank or prove that all such ranks are missed, equivalently to construct or rule out a realizable carrier with the required positive relation.
