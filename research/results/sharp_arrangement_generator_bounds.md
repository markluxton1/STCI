---
id: STCI-R-0186
type: result
title: Sharp generator degrees for general translated quartics and specified logarithmic jets
scope: "#scope"
statement: "#statement"
proofs:
  - name: "simultaneous finite open evaluation rank"
    at: "research/arguments/torus/sharp_arrangement_generator_degrees.md#weight-evaluation-existing-theory-and-the-specified-jet-model"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "sharp first degree by lattice counts"
    at: "research/arguments/torus/sharp_arrangement_generator_degrees.md#counting-the-monomials-and-the-first-degree"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "sharp last degree by overlapping multiplication spaces"
    at: "research/arguments/torus/sharp_arrangement_generator_degrees.md#generation-by-overlapping-multiplication-spaces-and-sharpness-at-the-last-degree"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "bounded generic minimal generator ranks"
    at: "research/arguments/torus/sharp_arrangement_generator_degrees.md#exact-bounded-minimal-generator-counts"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "intersection of slope-dependent primary ideals"
    at: "research/arguments/torus/sharp_arrangement_generator_degrees.md#scheme-choice-and-its-slope-independent-envelope"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Sharp generator degrees for general translated quartics and specified logarithmic jets

## Scope

Characteristic zero over an algebraically closed field. A general reduced
arrangement of m interior translated rational quartics, or the specified
pure closure of general distinct marks with prescribed lengths n_i
summing to m and a common logarithmic slope \(\lambda\):
\((U,V)=(u_i(1+\epsilon),v_i(1+\epsilon)^\lambda)\) modulo
\(\epsilon^{n_i}\). Generality is a nonempty open condition for each
partition. No hypothesis of CI realization, and no assertion for all
moving or curvilinear jets.

## Statement

For the homogeneous ideal I in either specified general case the first
nonzero degree and the largest degree of a minimal generator are,
respectively,
\[
 \alpha=\left\lceil\sqrt{12m+4}\right\rceil-2,\qquad
 D=\left\lceil\sqrt{24m+16}\right\rceil-4.
\]
For degree d, weight \(\ell\) (ambient weights 0,1,3,4), let
\(N_{d,\ell}\) be the number of admissible lattice columns. Every
block evaluates with maximal possible rank, and
\(\dim I_{d,\ell}=\max(0,N_{d,\ell}-m)\), with
\(\max_\ell N_{d,\ell}=\lfloor((d+2)^2+8)/12\rfloor\).
For prescribed jets the evaluation entries are
\(u_i^av_i^b\binom{a+\lambda b}{h}\), \(0\le h<n_i\).
For degrees through D, independence of every subset of at most m
columns follows by a single rational specialization to distinct
positive points and powers with distinct exponents. For higher degrees,
maximal rank and generation by smaller-degree kernels propagate via
surjectivity on the overlap of coordinate multiples. The pure-power
column \(x^D\) forces a minimal generator at D. This sharp bound replaces
the weaker generic degree bound \(3m-2\) in the earlier source.

The generic minimal-generator counts in individual blocks attain the
lower bound from the dimensions of preceding coordinate multiples for
m at most nine. The original finite verifier checks all 96 multiplicity
partitions in that range, with nonvanishing modular minors justifying
characteristic-zero generic rank. This sharper table is **not** proved
beyond nine. For example five general marks give one sextic of weight
12, eleven septics (weights 9 through 19), and two octics (weights
8 and 24) from the opposite quartic nets.

For fixed distinct support and lengths, intersection of all the
specified common-slope jet ideals equals the symbolic-power envelope
\(\bigcap I(C_i)^{(n_i)}\). The envelope length is \(\binom{n_i+1}{2}\)
at each component, not n_i except at length one. An explicit triple demonstrates that
other thickenings with the same cycle and tangent can have different
containing equations.

[Full proof and bounded exact replay](../arguments/torus/sharp_arrangement_generator_degrees.md).

## Limitations

The all-m degree formulas concern general marks and the specified
jet scheme. Special incidence and arbitrary prescribed primary algebras
can change the generator counts. The bounded table is not a universal
multiplication theorem or a CI-realizability statement.

## Review

Source `STCI-arrangement-generators.tex` and
`verify_arrangement_generators.py`. Creative comparison identified this
sharp bound and generation procedure beyond known weight evaluation.
Constructive and fresh correctness reconstruction checked the finite
open all-subset condition, lattice recurrences, three-step central
counts, small-degree overlap and pure-power sharpness, prescribed
logarithmic jets and symbolic envelope. Literature verified toric
point evaluation and character bases, which do not by themselves
cover the jets or last generator degree. The original verifier passed
all 96 partitions and independent finite enumerations checked the
lattice counts and overlap conditions; the arbitrary-degree deductions
are the written proofs, not those bounded enumerations.

Editorial and final integrated criticism checked the all-subset rank
condition, small overlap cases, symbolic envelope and the distinction
between the all-m theorem and bounded exact counts. No general
complete-intersection claim or research-priority change follows.
