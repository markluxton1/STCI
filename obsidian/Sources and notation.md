# Sources and notation

## Provenance

The December 10 extraction checkpoint records the archive's arguments, source references, corrections and alternatives. Archive paths in the notes are relative to its `Mathematical Research Notes` directory, unless they include that prefix. The extracts named Math Automation supply the P-numbered claims. The December symmetry, Pages and recovery notes supply the endpoint, degeneration and formal-neighborhood discussions. The archive retains the original chronology and duplicate versions. math-research-extraction-checkpoint-dec10.zip

The current `markluxton1/STCI` snapshot is commit `e35c79833eae0bc40fcfb452c5f44910fec4ccc8`. Historical computational verifiers are linked at the commits that recorded them. The vault brings in selected later proofs and counterexamples where they correct, extend, or connect the extracted material. R-numbers are the repository's result identifiers. The review records give the proof status and exact hypotheses of individual entries. Published results are cited in the notes where they enter an argument. [Repository index](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/INDEX.md) · [Open mathematics](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/investigations/proof-audit/open-items.md)

In [Claim and source map](Claim%20and%20source%20map.md), a proved archive claim retains its stated scope. A hypothetical numerical type can remain a valid implication even when a later theorem excludes the underlying pair. A control example has only the support, field, and realization asserted in its source. A conjectural transfer or reported endpoint calculation retains that status. [Open questions and proof boundaries](Open%20questions%20and%20proof%20boundaries.md) is the place to check the scope left after a correction.

## Curve and carrier conventions

- $C$ denotes a smooth integral support when a result is general. $C_0$ is the fixed monomial quartic. Each statement gives its own characteristic hypotheses. A carrier is one actual homogeneous hypersurface. Its mate is a second equation meeting it properly with the specified support cycle.
- $(x_0,x_1,x_2,x_3)=(z,x,y,w)$, with endpoints $p_0=[1:0:0:0]$ and $p_\infty=[0:0:0:1]$. In these coordinates the quadric equation is $q_0=zw-xy$, written $q$ in many carrier and local-cohomology sources. We also keep each source's signs for cubic generators, stating a change of convention where needed. See [The monomial quartic and its normal bundle](The%20monomial%20quartic%20and%20its%20normal%20bundle.md) and [Local cohomology and quasi-cyclicity](Local%20cohomology%20and%20quasi-cyclicity.md).
- $H$ often denotes a hyperplane class, and $E$ the exceptional divisor. $I_C$ is the ambient ideal of $C$. The two normal orders $r,s$ are generic vanishing orders in that ideal, while $m$ is the generic length of the entire thickening along $C$. In a proper pair with sole support $C_0$, $m=ab/4$. The Loewy index of the full transverse algebra is a further invariant. See [Socle Layers and Euler Characteristic](Socle%20Layers%20and%20Euler%20Characteristic.md).
- For a diagonal translate $C_{U,V}=[1:t:Ut^3:Vt^4]$ on the dense torus, the quadric is $zw-\kappa xy=0$ with $\kappa=V/U$. The reciprocal spectral mark is $q=U/V=xy/(zw)$. The homogeneous mark keeps both $U,V$ after choosing its affine chart. The pushforward under $q$ groups weights of translates on the same quadric. See [Translated Quadric Arrangements and Torus Incidence](Translated%20Quadric%20Arrangements%20and%20Torus%20Incidence.md).

## Sources

- Checkpoint · `Extraction continuation/Math Automation - Research record - Problem and claim ledger.md`.
- Checkpoint · `STCI-context/Pages - STCI crossover source passages.md`.
- Checkpoint · `STCI-context/STCI context in projective symmetry.md`.
- Fixed quartic geometry and the current translated-cycle setup. [Fixed quartic](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/curve/fixed_quartic_geometry.md) · [Pair and Chow cycle](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/actual_pair_to_chow_transfers.md)
