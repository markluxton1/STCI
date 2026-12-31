# Sextic incidence, moving directions and limits

The [pair reduction](sextic_pair_reduction.md#which-sextic-question-is-being-tested)
fixes the actual multiplicity-nine problem. The moving-direction tests
below are **investigation deductions** in characteristic zero. The
[carrier comparison](../../frameworks/carrier-normalization/degree_exclusions.md)
distinguishes these from assertions for all mate degrees.

## Two divisors and the cost of moving singularities

In a proper singleton pencil write the restrictions to the smooth
quadric as the marked equation times two residual cuts. On the mark,
write \(E\) for the gcd divisor of their restrictions and \(\alpha\)
for the common zero divisor of the two first normal symbols. Choose
two independent general members, both of order one. The
[cofactor comparison](../../investigations/contact-and-singular-carriers/sextics/more-sextic-exclusions.md)
uses the first quotient \(L=\mathcal O(-\ell)\) on the parametrizing
line. Assume the quadric equation maps nontrivially to
\(L(2)=\mathcal O(8-\ell)\), where the twist by two is ambient.
This is automatic at \(\ell=5\). Write \(\Theta\) for its zero
divisor. Taking the determinant of the quadric subline and the
saturated first relation gives the same divisor on projecting the
relation to the conormal in the quadric. Thus
\[
 E=\Theta+\alpha,\qquad \deg E\ge10,\qquad \deg\alpha\ge\ell+2.
\]
The [bound of ten](../../results/singleton_sextic_residual_gcd_ten.md)
is on \(E\). It strengthens the earlier nine. Applying the cofactor
calculation to an abstract ribbon would require checking the nonzero
projection separately.

The [negative-index budget](milnor_negative_index_budget.md#the-sextic-singleton-the-degree-eight-gcd-is-impossible)
is 85. A moving \(A_8\) costs eight and any non-Du-Val point costs at
least six. The [degree-nine argument](sextic_degree_nine_gcd.md#global-reduction)
also uses the local cubic-cone and double-plane analyses, independently
of the deferred different estimates. At ten, the
[rank-85 ADE case](sextic_pencil_ramification.md#the-degree-ten-row-fixed-ade-types-and-a-ramification-test)
would require a nonnormal special member. The proposed
[special-fiber descent](../../investigations/sextic-special-fiber-descent/conditional-global-reductions.md)
needs actual Cartierness of \(3C\) at the charged contacts. Neither
canonicality on the weighted charts nor an obstruction from finite
monodromy has been established.

At a [shared singularity](singularities_and_exceptional_cuts.md),
let a transverse slice followed by a smooth surface through the mark
have length \(e\), and let the CI multiplicity be \(m\). If
\(e\ge\max(4,m-3)\), [R-0131](sextic_pencil_ramification.md#a-transverse-cut-test-and-a-general-rank-bound)
forces **some** member of the ambient quadratic pencil to have rank
at least two. In fact, for \(e\ge4\), if every member has rank below
two then \(m\ge e+4\).

## Separate reductions on the saturated layers

Use \(A=D_2,B=D_3,T=D_4\) as divisors here. For exact orders
\((1,2)\), the [exceptional-order histories](sextic_exceptional_order_histories.md)
have constant direction. The residual ruling through the distinguished
point \(t=2,y=8\) [forces singularity there](../../results/sextic_mixed_triple_quadric_ruling.md).
The older ranks 79 and 82 leave \(\deg A=3,4\) in that analysis. By a
different argument, a [general ADE carrier](sextic_ade_reduction.md)
forces \(\ell=6,A=0\). Each of the three primitive triple orbits
has a [27-dimensional space of actual sextics](sextic_triple_intrinsic_contact.md)
including 20 quartic-source multiples. Proper pencils realize cubic
contact. With an order-one member and dependent quadric restrictions
the sharp bound is five, still short of nine.

Two investigations narrow the question conditionally.

* The [contact analysis](../../investigations/contact-and-singular-carriers/sextics/more-sextic-exclusions.md)
  uses \(\deg\alpha\ge\ell+2\). At five the vertical capacity is six.
  At six with \(A=0\), the [fifth principal-parts comparison](../../investigations/contact-and-singular-carriers/sextics/sextic-principal-parts.md)
  off the quadric retains \(1,z^5\), forces \(\deg B=5,6\), then
  \(T=B\), incompatible with \(\deg T=7\). On the quadric both equations
  would be divisible by its equation. At seven the
  [fixed direction](../../investigations/contact-and-singular-carriers/sextics/weights/fixed-direction.md),
  [mixed endpoint](../../investigations/contact-and-singular-carriers/sextics/weights/mixed-endpoint.md)
  and [axis](../../investigations/contact-and-singular-carriers/sextics/weights/axis-endpoint.md)
  tests differ. The last uses \(b_5\).
* The [gluing and trace calculations](../../investigations/mathematical-simplification/proofs/sextic.tex)
  would leave \(\ell=6\) and \((\deg A,\deg B)=(2,3),(2,5),(3,4)\).
  This list depends on full coverage of mixed degree-four gluing and
  the defect-one trace test. Independent review of both is incomplete.
  Nonzero minors on open subsets do not settle the other points.

## The moving direction

In the [moving calculation](../../investigations/contact-and-singular-carriers/sextics/moving/continuation.md)
take \(\ell=6,\ d_2=\deg D_2\in\{1,2,3\}\). Here \(A=1+ct,\ B=b+t\)
denote **forms** in the normalized first direction, \(bc\ne1\).
For \(U=i+3j,\ V=3i+j\) and the
[two-triangle functional](../torus/singleton_weight_availability.md),
put \(Q=t^{35}P_t(U,V/t),\ L=AU+BV\). Its homogeneous parts satisfy
\[
 Q_d=L^{2d-8}R_{8-d}\quad(5\le d\le8),\qquad
 \deg_{U,V}R_j=j,\quad \deg_tR_j\le14+3j.
\]
The eighth power of a first generator detects \(2T\). Writing \(q\)
locally for an equation of \(D_2\), the top and the next two pieces obey
\[
 R_0=q^4\tau^2\ne0,\quad \deg q\le d_2,\quad
 \deg\tau\le7-2d_2,\qquad 15R_1(-B,A)^2=56R_0 R_2(-B,A).
\]
The identity eliminates the leading second-order coefficient of the
complementary derivative in the apolar algebra. Zeros at infinity
are counted by homogenization.

The 360 coefficients have 207, 128 and 25 independent leading slots.
Edge substitution at zero and infinity leaves \(15+20+15=50\)
unknowns and **66** linear conditions, including 16 boundary rows.
The [scratch replay](../../investigations/contact-and-singular-carriers/sextics/moving/continuation.md#what-the-computations-say)
uses `weights.py`, `compress.py` and `quick.py` in sequence with
Python and SymPy. At \((c,b)=(0,0)\) rank 50 modulo 65521 supplies a
nonzero integer minor after the indicated clearings, hence generic
injectivity. At the two equal signed half-points the ranks of all
columns and the last 35 are 22 and 19 **in that field only**.
Characteristic-zero rank loss does not follow. A candidate must satisfy
all rows and the nonlinear conditions together, including the nonzero
top. Basepoint limits require separate treatment. Even a potential
needs two actual coprime annihilators. A cone direction does not
supply a cone equation.

## Separate trisecant comparison (provisional)

The [recovered trisecant note](../../investigations/proof-audit/dec31-source-reconciliation/earlier/trisecant.pdf)
(pp. 1–5, 8, 10, 14) treats a conormal quotient \(\mathcal O(-6)\),
compatible cubic overlap, a unique simple interior quadratic pole \(p\),
and cubic poles bounded by \(3p\). Its companion roots
\(x^2+px+p^2\) lie on a common ruling. For a sole pair
\(4\le a\le b\) of generic curvilinear length \(m\ge5\), with
that first line, \(D_2=p,\ D_3\le2p\), the note claims
\(D_3=p\) and \(a\ge8\). The length-four cone sheet admits
non-Gorenstein length-five extensions with the three exact zeros.
This is a provisional comparison distinct from the two sextic branches
and supplies no CI.

## Fixed equations and fixed schemes

For the [specific integral sextic](../../results/ci_fixed_sextic_jet_rigidity.md)
\(F_*\), \(n\le\lfloor b/2\rfloor\) forces residual degree at least
\(6b-8\lfloor b/2\rfloor>0\). For even \(b\) equality singles out
the quadric power modulo \(F_*\), up to scale. The
[auxiliary quadratic cover](../../frameworks/carrier-normalization/degree_exclusions.md)
and the [split first normal cone](split_sextic_conductor_and_contact.md#p-041-torsion-corrected-sharpening-of-the-surviving-split-sextics)
have different branches. In the latter the forced Cartier multiples
\(4k\Gamma_{\rm low}\) or \(10k\Gamma_{\rm low}\) retain the factor
\(k\). The [two ramified roots](split_sextic_two_ramified_roots.md)
in the stated \([2,2],d=1\) stratum leave a line with \(h=-1/2\).
The [torsion-two seed](normalization_conductor_phase2_addendum.md#explicit-torsion-two-seed-failing-the-cubic-lift)
of type \((6,16)\) passes eleven symbol conditions and fails the
cubic lift by a rank change \(39\to40\) even allowing \(q^3\), now
with \(q\) the ambient quadric. Compare the
[actual sextic source](../equations/global_equation_jets.md#exact-sextic-source-image-certificate),
of dimension 23 and quadratic symbol rank 22 with kernel \(kq^3\).

For a pure intrinsic torus-fixed scheme on this curve with polynomial
\(36d-144\), [R-0154](../../results/pure_fixed_sextic_exclusion.md)
gives \(H^1(\mathcal O_X(8))=0\). Both full intrinsic limits of a
hypothetical singleton CI would be impure, with embedded length equal
to the pure hull's total jump sum minus 153. The
[specific full limit with generators of degrees 6,6,10](../../results/sextic_three_generator_full_limit.md)
has residual degree 32. Neither it nor the
[eigenpair calculations](../../results/sextic_eigenpair_residual_controls.md)
exclude arbitrary sextics.
