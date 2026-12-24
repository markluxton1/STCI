---
id: STCI-R-0173
type: result
title: Middle-cubic directional bounds and detection of balanced embedded groups
scope: "#scope"
statement: "#statement"
proofs:
  - name: "middle-cubic directional bound and equality structure"
    at: "research/arguments/torus/middle_cubic_bound_and_full_fibers.md#fixed-middle-cubic-cuts-and-the-directional-bound"
    using: [STCI-R-0172]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "complete two-level fibers and prime-component criterion"
    at: "research/arguments/torus/middle_cubic_bound_and_full_fibers.md#two-full-levels-a-sufficient-test-away-from-the-equality-bound"
    using: [STCI-R-0172]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "unbounded equality and nonzero-moment wrong-map controls"
    at: "research/arguments/torus/middle_cubic_bound_and_full_fibers.md#sharpness-and-a-limitation-of-pure-power-selection"
    using: [STCI-R-0089]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "grouped residue classes and additive-compound detection"
    at: "research/arguments/torus/grouped_residue_balanced_factors.md#the-actual-branch-contributions"
    using: [STCI-R-0171, STCI-R-0089]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Middle-cubic directional bounds and detection of balanced embedded groups

## Scope

Over an algebraically closed field of characteristic zero, a proper
homogeneous CI of degrees \(a\le b\) whose entire cycle consists of
translated quartics with interior marks. Retain its actual finite
slice over the longitudinal parameter, of length \(m=ab/4\), with
coordinates \(q=U/V,\eta=U^2/V\). Do not assume reduced or
curvilinear structure.

## Statement

Let \(\ell\) be the degree of the minimal polynomial of \(\eta\)
on the actual slice. At each distinct level h let \(e_h\) be its
nilpotence index and \(s_h\) the colength of the cut \(\eta=h\).
Then
\[
 s_h\le\lfloor a/2\rfloor,\qquad
 m\le\sum_h e_hs_h,\qquad 2\ell\ge b .
\]
One level gives the stronger \(2\ell\ge a+b-2\). Equality
\(2\ell=b\) forces \(4\mid a\) and a balanced whole cycle:
either the smaller generator is an eigenform, or its two
opposite weights cut an invariant sub-CI with cycle scaled by
\(b/a\) (an integer). The equality has unbounded-degree thick
examples, not a singleton.
[Proof](../arguments/torus/middle_cubic_bound_and_full_fibers.md#the-equality-structure).

For specified opposite normalized mark rows \(P(U,V),Q(U',V')\)
with constant terms one, both vanishing on every constant cut,
and monomials satisfying \(j+2k\le n\), call a level full when
its constant cut has length n. Two distinct full
levels with nonzero linear coefficient are opposite and their
union is a trace-zero complete fiber; one suffices when that
coefficient is zero. The layer budget detects when at least two
full levels occur. Independently, if a generator has exactly two
noncoordinate prime weight components of equal degree a,
then \(a\mid b\) and the mate satisfies \(G\equiv cJ^{b/a}\pmod F\)
for \(c\in k^\times\) (equivalently a scalar times the same power of H). This gives an actual
embedded invariant sub-CI, not just spectral balance.
[Proofs](../arguments/torus/middle_cubic_bound_and_full_fibers.md#two-full-levels-a-sufficient-test-away-from-the-equality-bound).

There are actual CIs with nonzero total moment and arbitrarily
large degrees where the pure-power row selection, including its
specified changes of generators, fails to furnish an embedded
full fiber, even after removing repetitions in the first row.
The largest constant subscheme in the example is the reduced pair.
[Control](../arguments/torus/middle_cubic_bound_and_full_fibers.md#sharpness-and-a-limitation-of-pure-power-selection).

For each admissible vector of subcycle lengths \(d_i\), the two
marked multiplication operators recover the individual residue
functionals on their spanned subspace. On a grouped lift with a
separate fifth coordinate for each block G, the degree-one dual
class is exactly \(\sum_G(\sum_{i\in G}d_iq_i)h_G^*\).
At the first loss of the shared fifth section between nested pure
intermediates containing the reduced support, it splits the
unweighted and weighted alternating products. If the adjacent
kernel is killed by the ideal of the reduced support, its Serre
pairing is \(\sum_i d_iq_i\).
For a specified actual slice of length m, the additive compound
of q-multiplication on the jth exterior power has zero eigenvalue
if and only if a balanced subcycle of size j exists. Its algebraic
multiplicity counts weighted slot choices; the kernel need not
consist of decomposable vectors. A successful vector gives an
embedded pure linked subcurve, not necessarily its own CI.
[Grouped classes and exact detection](../arguments/torus/grouped_residue_balanced_factors.md).

## Limitations

Directional degree and finite-fiber mechanisms are distinct from
a general existence theorem for nonempty balanced subcycles.
No new bidegree exclusion or assertion of a canonical finite map
for unrestricted mixed equations follows. The general singleton
problem remains open.

## Review

Version-0 sources `STCI-middle-cubic-residues.tex` and
`STCI-balanced-factors.tex`. The classical
binary CI socle, finite flat monic algebra, weight decomposition
and normal-domain divisor tools are used at their stated scope.
Fresh independent reviewers reconstructed the plane-pencil bound,
parity and invariant equality, cyclic normalization and divisor
rigidity, both actual family controls, grouped free dual modules,
partial-weight alternating/Serre pairing and compound test. The
wrong-map weight arithmetic and compound example elimination and
nullities were independently replayed. Literature, exploratory,
constructive and editorial comparisons retained the scope of
R-0172 and R-0171; the critic checked the actual integration.
