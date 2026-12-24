---
id: STCI-R-0188
type: result
title: Five-mark carrier divisibility, opposite conics and saturated ideal recovery
scope: "#scope"
statement: "#statement"
proofs:
  - name: "quartic weight table as four exact conic spaces"
    at: "research/arguments/torus/five_mark_graph_ideals.md#the-two-quartic-nets-and-four-exact-conic-spaces"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "common graph divisibility and repeated spectral partitions"
    at: "research/arguments/torus/five_mark_graph_ideals.md#a-common-graph-forces-all-low-degree-equations"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "residual sixth point for the two tangency cases"
    at: "research/arguments/torus/five_mark_graph_ideals.md#the-residual-sixth-point-of-the-two-conics"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "saturated graph and two-pencil generators"
    at: "research/arguments/torus/five_mark_graph_ideals.md#exact-saturated-ideals-on-the-graph-and-for-general-marks"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Five-mark carrier divisibility, opposite conics and saturated ideal recovery

## Scope

Characteristic zero over an algebraically closed field. Five distinct
interior translated quartics, reduced union X and homogeneous ideal I.
Additional multiplicities may be imposed as Cartier divisors on a fixed
graph only. Write \(S=k[z,x,y,w]\), spectral coordinates \(q=xy/(zw)\),
\(\eta=zy^2/(x^2w)\), and \(B=\mathbf P^1_q\times\mathbf P^1_\eta\).

## Statement

The existing quartic weight table is the condition that a nonzero conic
through the five marks in either quartic-net plane belong to one of the
four explicit linear spaces in the proof. The same shifted degree-weight
rectangle \(\mathcal O_B(2,1)\) bounds both quartic and quintic blocks.
If all five spectra are distinct and \(I_4\ne0\), choose a smallest-degree
weight equation F of degree e at most four. It is irreducible and its
quotient is a graph \(\Gamma\) of degree h at most two over q. Then
\[
 I_4=FS_{4-e},\qquad I_5=FS_{5-e}=S_1I_4.
\]
More generally, more than \(\lfloor d/2\rfloor+h\lfloor d/3\rfloor\)
distinct marks on this graph force divisibility of every degree-d
containing form by F. When a spectrum repeats any degree-at-most-five
form containing two of its curves is divisible by that quadric. With
at least three spectral values and a repetition, \(I_4=0\). For the
all-one-quadric and 3+2 partitions, \(I_5=S_1I_4\). For 4+1,
\(I_4=kQ_1Q_2\) and \(I_5=Q_1I(C_{\rm single})_3\), with three
additional classes modulo \(S_1I_4\). This is a common-carrier argument
for the known exclusion of a proper reduced five-support (4,5) CI.

When a smooth tangency conic supplies a quartic and no common cubic
or quadric exists, the opposite plane image is a cuspidal or nodal
cubic. The conic section has residual sixth value respectively
\[
 q_*=-2b/a-\sum_{i=1}^5q_i,\qquad
 (1-q_*/r_0)\prod_{i=1}^5(1-q_i/r_0)=1,\quad r_0=-b/a,
\]
with the displayed normalization in the proof. A general opposite
conic gives six distinct interior points, and any five recover the
same two conics; the original chosen divisor must be retained.
The formulas count the residual root with multiplicity even at a
boundary value, not necessarily another translated quartic.

For an irreducible graph carrier F with five distinct spectra, put
\(T=zxyw\). The exact homogeneous ideal is
\[
 (F,\prod Q_i):T^\infty,\quad Q_i=xy-q_i zw.
\]
In the tangency cases it is alternatively
\(((F,K_-(\phi_-)):Q_*):T^\infty\), removing one residual copy on the
graph torus. More generally five general marks on B determine a
unique \((2,1)\) and \((1,2)\) equation up to scalar, whose proper
intersection has length five there. Substitution of quadric and
cubic pencil coordinates and saturation recovers the same ideal from
a septic and an octic. These are saturated presentations, not a claim
of minimal unsaturated generation or an actual projective CI.

[Full proof, conic table and explicit formulas](../arguments/torus/five_mark_graph_ideals.md).

## Limitations

Special marks and embedded thickenings off a graph require their own
analysis; in particular the reduced five-mark statement says nothing
about a general length-five singleton. No general assertion about
\(I_5=S_1I_4\) is made where a repeated spectrum and at least three
spectra give \(I_4=0\).

## Review

Source `STCI-five-marks.tex`. Creative and constructive comparison
retains the existing weight-table ownership while reconstructing
product-graph restriction, repeated-spectra factors, residual-sixth
point and saturated ideals. Literature verified the product-surface
intersection formula and additive/multiplicative singular cubic
group laws; the specific graph coordinates and degree-six coefficients
are checked directly. The reduced (4,5) exclusion is an alternative
common-carrier proof, not a new arbitrary-scheme exclusion.

Independent correctness checked the four conic spaces, distinct and
repeated spectral cases, degree-six coefficients and saturated ideals.
Editorial review corrected the weight-four middle-coefficient omission
case using the existing table; final integrated criticism checked that
the graph bound persists and distinguished generic, special and
weighted graph recovery. No strategic priority change was warranted.
