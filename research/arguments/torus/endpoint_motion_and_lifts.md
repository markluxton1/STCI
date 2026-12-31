# From opposite Hilbert limits to equations of the moving scheme

## Opposite limits and two physical endpoints

In the closed bounded incidence \(I_C^N\subset I_Z\subset I_C\) on
the Hilbert scheme, prescribe components of the fixed locus as targets
of the intrinsic action at \(0,\infty\). In the equivariant Plücker
embedding over an algebraically closed field, each connected attracting
stratum is locally closed. Apply [Drinfeld, Theorems 1.4.2 and
B.0.3(iii)](https://arxiv.org/pdf/1308.2604) to this separated,
equivariantly embedded scheme and to the inverse action. Intersect the
corresponding strata to impose both directions. Local closedness gives
neither smoothness nor nonemptiness. See the [bounded incidence](../../frameworks/torus-supported-boundaries/index.md#directional-loci)
and [hypotheses of the comparison](https://github.com/markluxton1/STCI/blob/646f41ff9af9ca408aa710eaff3a64c74e193280/research/investigations/proof-audit/dec31-source-reconciliation/reviews/STCI-priority-reassessment.md).

For a pure sole-supported scheme write \(\mathcal B=\bigoplus\mathcal
O(\beta_j)\) for its separated algebra on the longitudinal line,
\(h=\sum\beta_j\), and \(\delta_i\) for the physical endpoint image
defects. For **each** full limit [R-0070](../../results/intrinsic_limits_endpoint_fibers.md)
identifies the pure hull as the image of an embedded fiber \(B_i\).
If \(D_j(B_i)\) is the constant-image defect at end \(j\), the two
finite corrections in this limit are
\(D_i(B_i)-\delta_i,\ D_j(B_i)-\delta_j+h\) for \(j\ne i\).
The same [non-ACM hull](intrinsic_limits_linked_rao_defects.md) can have
different corrections. [R-0154](../../results/pure_fixed_sextic_exclusion.md)
forces positive embedded length in **both** directions of a putative
sole \((6,6)\) CI. Its pure candidates fail section cohomology in twist
eight. The impure incidence remains undecided.

In contrast [R-0073](../../results/endpoint_equation_torsion.md) uses
the two geometric ends of **one** degeneration. Completion at both
detects raw equation torsion. A class modulo the parameter can become
divisible by that parameter in both local modules.
[R-0178](../../results/tangent_attachment_reconstruction.md) retains
the whole vertical primary attachments before reduction to recover a
generically curvilinear tangent. The [two quartic pencils](chow_matched_equation_layers.md#opposite-limits-do-not-recover-actual-contact)
even have identical opposite full initial ideals and zero raw torsion
with actual generic lengths one and two. They have residuals and do
not give such a comparison inside a matched Chow fiber.

For \(a<b\) keep \(F S_{b-a}\subset J_b\) in the actual middle source
when comparing its two associated gradeds. In a flat embedded DVR family
\(\mathcal X\), limiting degree-\(d\) equations, all equations of
\(X_0\), and equations of its pure hull form three nested spaces.
The first quotient is \(H^1(I_{\mathcal X}(d))[\pi]\) by reduction
modulo the uniformizer. The second is the image of the hull equations
in the finite torsion sections of \(\mathcal O_{X_0}(d)\). Both vanish
for the whole family of fixed-type proper CIs. For a primary part one
must separately track the [equation module and attachment](../../results/canonical_degree_and_attachment.md)
and [specialization hypotheses](../residuals/primary_specialization.md).
See the [comparison of equation spaces](../normal-geometry/source_specialization_and_linkage.md#three-spaces-of-equations).

## What a marked contraction forgets

The [minimal constant envelope](../../results/minimal_constant_envelope.md)
and the common subscheme bound the moving fiber from opposite sides.
Their lengths in the quartic–quintic example, in increasing order with
the fiber, are \(2,5,9\). In the
[joint contraction](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-joint-geometry.tex)
the two endpoint surfaces intersect in the largest constant subscheme,
cut by **all** binary coefficients. The following reconstructions and
controls are provisional.

* For a pure translated scheme the [marked contraction](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-contraction-fibers.tex)
  (TeX lines 108–133, 243–286, 357–361) uses \(\Lambda=H^0(\mathcal B)\), its transverse
  marking and \(I_x=\ker(\Lambda\to\mathcal B|_x)\). One needs
  \(\tau:I_\infty\to I_0,\ f\mapsto rf\) for \(r=t/s\).
  The quotient of \(\Lambda\otimes\mathcal O\) by the image of
  \(t\,\mathrm{incl}-s\tau\) on \(I_\infty\otimes\mathcal O(-1)\)
  recovers the moving algebra. Jets through \(j_0,j_\infty\) **with
  evaluation maps** suffice if \(j_0+j_\infty\ge\max\beta_i\).
  Division at infinity costs one jet, leaving total evaluation length
  \(j_0+j_\infty+1\). Local Sylvester rank strata alone can miss
  the weights, even when all ranks are recorded
  ([relative resultant](../../investigations/proof-audit/source-recovery/dec07-17/notes/STCI-relative-resultant-endpoint-incidence-2026-12-16.md)).
* For an actual fixed invariant half \(Y\), \(ab=2\deg Y\),
  \(\ell=a+b-4\), the same paper tests a conormal quotient to
  \(\omega_Y(-\ell)\). For self-linkage one needs \(M_\ell=0\)
  for its Rao module, surjectivity on sections from \(I_Y\) to that
  quotient in every twist and perfect induced pairings
  \(M_n\times M_{\ell-n}\to k\). Combining independent nonempty rank
  opens in the projective space of maps precedes imposing the entire
  marking. If the generic algebra is curvilinear of even length \(m\) and the fixed quotient has length at least \(m/2\), the proposed half is the length-\(m/2\) truncation. This test requires an
  actual half, unlike the [sign interpolation test](orbit_positive_summand_bound.md#the-provisional-sign-comparison).
* In the [moving triple families](../../investigations/proof-audit/dec31-source-reconciliation/pages/valuations-and-adjunction.md)
  of type \((12k,12)\), \(12k\) marks of multiplicity three have the
  same coefficient ideals and endpoint fibers but least positive degree
  \(k\) or \(3k\). Pure length-four predecessors have orbit splitting
  \((0,1,3,4)\) but physical minima \((-13,-13)\) or \((-14,-12)\).
  With flag degrees \((0,1,4,8,14)\) and \(c=1/10\), changing \(H=0\)
  to \(1\) changes the fifth Euler characteristic from \(-33\) to
  \(-31\) in the [endpoint lifts](../../investigations/proof-audit/dec28-source-reconciliation/moments/STCI-moving-moments-and-endpoint-lifts.md).
  None reinstates the [withdrawn shear tables](pooled_equation_gap_certificates.md).

## Actual local tests and the global rank requirement

These are separate tests with different hypotheses; the conductor bound is independently reconstructed, while the one-mark comparison and subsequent working tests retain their stated provisional scope.

* For \(A=R[rY,rW]\subset B'=R[Y,W]\), both free of rank \(m\)
  over \(R=k[[r]]\), with \(A\) Gorenstein, the
  [endpoint conductor calculation](paired_endpoint_conductor_duality.md#2-the-exact-local-calculation)
  proves by DVR duality, including nilpotents, \(2\ell(B'/A)\le md\) for reduction number \(d\).
  The marked rank-six vector \((1,2,3)\) would give \(16>12\).
  This is the first point blowup, not the full separated transverse algebra.
  The [quartic–quintic control](paired_endpoint_conductor_duality.md#5-quarticquintic-control)
  has joint cubic rank 18, with rank 10 at either end separately.
  In the provisional [one-mark comparison](../../investigations/proof-audit/source-recovery/dec18-24/notes/STCI-223-review.md)
  assume \(4\le a\le b,\ k(r)[e]/e^n,\ n\ge2\), a nonconstant tangent
  in the fixed frame and \(7n\ge4(a+b)-7\). Every nonzero single
  weight of degree \(c\le b\) passes \(7\rho(P)\ge4(a+b-c)-7\)
  for its surviving image length. [Pooling actual combinations](pooled_equation_gap_certificates.md)
  changes the test.
* For a generically curvilinear actual sole CI of length \(m\ge2\),
  the [punctual calculation, (12)–(13)](../../investigations/proof-audit/dec31-source-reconciliation/support/marks/punctual-proof.md)
  sets \(M=\binom m2\) and chooses end weight \(w_i=3\) if the
  weight-three coordinate survives in the first layer, 4 otherwise,
  reversing the chart as needed. Comparing powers gives
  \(\delta_i=Mw_i+\lambda_i-\mu_i\) for the toric and physical
  monogenic indices \(\lambda_i,\mu_i\). For a primitive generator
  \(Y\) of the first saturated physical layer and a perfect pairing
  functional \(\theta\), put \(l_p=\mathrm{ord}\,\theta(Y^{m-1})\).
  The Gram determinant gives \(2\mu_p=ml_p\) and, for tangent degree
  \(d\),
  \[
  (m-1)d+\sum_p l_p=(m-1)(w_0+w_\infty)-4(a+b)+14.
  \]
  Gorenstein slices of the actual CI matter. Arbitrary boundaries need
  not supply them. The characteristic-three chart is separate.
* The [paired centered moments](../../investigations/proof-audit/source-recovery/dec28-new/notes/STCI-predecessor-moment-pairs.md)
  reconstruct a predecessor equation bundle. Even separate lifts of
  critical dualizing classes still require [agreement of the equations](../../investigations/proof-audit/dec28-source-reconciliation/equations/STCI-two-end-residual-gluing.md)
  on the overlap up to legal changes. On the simple-minimum locus with
  generic cyclicity and nonzero normalized residue, the proposed
  [general-line rank](../../investigations/proof-audit/source-recovery/dec28-new/notes/STCI-residue-rank-and-least-surface.md)
  equals the least degree \(h\le a\). If deficient, the rank on a
  disjoint line \(\ell\) not contained in the residual \(D\) is
  \(h-\ell_{\rm length}(D\cap\ell)\). On a
  [smooth cubic](../../investigations/proof-audit/source-recovery/dec28-new/notes/STCI-homogeneous-realization-from-one-pair.md)
  the predecessor \(53C\) and candidate \(54C\) pass the minimum and
  duality tests but all forms of degrees 12 and 18 through \(53C\)
  contain the cubic. The [tangent-double separator](../../investigations/proof-audit/dec31-source-reconciliation/pages/valuations-and-adjunction.md)
  excludes the proposed opposite \((6,6)\) marks of masses \(5,4\)
  and second degrees \(4,1\) by \(32>30\). Neither example proves
  strict rank loss throughout the remaining singleton incidence.

The [individual lifting map](../../investigations/proof-audit/dec31-source-reconciliation/early-notes.md)
from sections of \(\operatorname{Sym}^n E(d)\) to \(H^1(I_C^{n+1}(d))\)
does not define the claimed \(A_F,A_G\) or joint \(\delta\).
The [partial records](../../investigations/proof-audit/dec31-source-reconciliation/chat-coverage.md)
leave the extra weighted inequality's \(\ell\) and ranges undefined,
the joint matrix and residue/contact comparison truncated, the common
endpoint estimate unproved and the \(X=1\) slopes conflicting.
Valuations cannot distinguish constant torus points. The
[computational record](../../investigations/proof-audit/dec31-source-reconciliation/support/README.md#moments)
lacks `tail5.py`, `curv5obs.py`, `curv5fast.py` and associated inputs.
`out51.txt` includes a rational coercion failure and the generating
version of `out5116.txt` is uncertain. Neighboring scripts supply no
verification of these claims.
