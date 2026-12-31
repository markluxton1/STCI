# Which primary curve specializes?

Use a proper homogeneous pair \(W\) in \(\mathbf P^3\). The full
primary part on a smooth integral curve \(C\), a flat closure of
a previously selected part, and the [once-link](residual_liaison.md#21-the-once-linked-curve-is-flat-through-multiplicity-jumps)
can give three different special schemes. Use \(A\) for attachment to
**reduced** \(C\) and \(H\) for the length divisor on the **full**
primary part throughout.

## Constant length and generic Gorensteinness

For a pure generically Gorenstein \(Y\) of cycle \(n[C]\), the
canonical degree divisor \(B(Y)\) records the local minimum colength
of a generically generating section in \(\omega_Y\).
[R-0223](../../results/canonical_degree_and_attachment.md#statement)
gives two comparisons over an algebraically closed field.

* For \(Y\) the full primary part of \(W\) with linked residual \(D\)
  having no common component, take \(A=C\cap D\) and \(H\) from
  \(Y\cap D\). Then \(B(Y)=nA-H\), also for singular \(D\).
  Smoothness of \(D\) at an attachment makes strict positivity there
  equivalent to a shared singularity.
* For a flat embedded family \(\mathcal Y\) over \(V=k[[\pi]]\)
  with both fibers pure and generically Gorenstein of **constant**
  cycle \(n[C]\), put \(M=\mathcal I_{\mathcal Y}/
  \mathcal I_{C_V}\mathcal I_{\mathcal Y}\) and
  \(J=\operatorname{div}_{\rm length}(M[\pi])\).
  Then \(B(Y_0)=\lim B(Y_\eta)+nJ\), even without a pair.
  The separate formulas \(H_{\rm special}=\lim H_\eta\),
  \(A_{\rm special}=\lim A_\eta+J\) require the proper pair family
  with residual smooth and distinct from \(C\) on both fibers.

For the fixed rational quartic in characteristic zero, actual
high-degree families illustrate the distinction.
[Prescribed marked singularities](../../results/moving_prescribed_singularities.md)
allow independent motion on a normal carrier in the indicated
\(tx=y^{d_i}\) models. For [general forms of orders \(e,f\ge2\)](../../results/normal_order_and_first_trace.md)
in sufficiently high degrees the residual is smooth integral with
attachment lengths \(1,e+f-1\) and canonical cost \((e-1)(f-1)\)
at each common root. When \(e=f\) at least \(16(e-1)\) dimensions of
lower symbols pass the first-order test. [Trace lifting over Artin bases](../../results/trace_and_residual_motion.md)
and [rescaling an actual motion](../equations/polarized_sections.md#lower-terms-and-a-common-homogeneous-source)
impose different conditions. First-order lifting gives no general
integration theorem.

## The incoming family and its converse

Now fix \(C=[s^4:s^3t:st^3:t^4]\) in characteristic zero. Let
\(5\le a\le b,\ ab=4m,\ n=m-1,\ T=\omega_C(4-a-b)\), and write
\(t=\deg T=14-4(a+b)\) on the parameter line.

**Input for the converse.** Supply a flat embedded family
\(\mathcal Y/V\) of pure curves of cycle \(n[C]\) and a proper
generic \((a,b)\) pair with **full** primary part \(Y_\eta\) and
smooth geometrically rational quartic residual. By
[R-0217](../../results/moving_predecessor_and_attachment.md#starting-with-a-family-of-primary-parts),
the generic ideal extends to a fiberwise proper pair through \(C_V\)
with sole special support and this prescribed predecessor family
if and only if either of the following equivalent tests holds.
Generators of the generic ideal may change.

1. The degree-\(b\) space through \(Y_0\) has no common surface
   factor **and** the minimum splitting degree of \(M_{0,\rm tf}\)
   is at most \(t\). An integral degree-\(a\) surface through \(Y_0\)
   makes the minimum sufficient.
2. No degree-\((a-1)\) form contains \(Y_0\) and there is a nonzero
   \(M_0\to T\) whose kernel upstairs in \(\mathcal I_{Y_0}\)
   defines a generically Gorenstein enlargement.

The minimum is then exactly \(t\), simple. Linkage to the generic
quartic and to \(C\) at the special end has negative dualizing
twist through degree \(b\). Both fibers therefore have the same
equation dimensions there. Flatness gives injectivity of reduction
on the module of equations modulo \(\pi\), hence surjectivity by
dimension. The special generators lift and recover the given generic
ideal by properness and degree. Compare the [static tests](../equations/predecessor_residue_comparison.md#the-two-degree-tests)
and the [three spaces without these assumptions](../normal-geometry/source_specialization_and_linkage.md#three-spaces-of-equations).

**Input for the forward implication.** Given the actual transition
from length \(n\) to sole special support, the
[last residual quartic](residual_liaison.md#specializing-the-last-residual-quartic)
has smooth closure \(\mathcal D\) ending at \(C\).
Then \(\mathcal Y=W:\mathcal D\), \(Y_0=W_0:C\). The quotient of
\(M\) by the embedded equation source
\(\mathcal O_{C_V}(-a)\oplus\mathcal O_{C_V}(-b)\) is
\(\omega_{\mathcal D/V}(4-a-b)|_{\mathcal D\cap C_V}\).
The minimum drops from at least \(-4b\) to \(t\). Write \(v\) for
the first displacement at order \(h\), \(Z=Z(v)\), and now
\(A_0,H_0\) for the **flat limits** of the two attachments.
Then \(A_0\le Z,\ \deg Z\le7\). Only the torsion on \(C\) of
\(M[\pi]\) measures \(Z-A_0\). If both first symbols vanish
identically, its torsion-free quotient is \(T(-Z)\).

Neither direction proves \(X_m\subseteq
\overline{X_{m-1}\setminus X_m}\) for the loci of proper pairs of
generic length at least \(j\) denoted by \(X_j\). A line from the
length-one stratum does not supply such an incoming arc.

## Ordinary and divided multiplication

Let \(I=\mathcal I_{C_V}\), \(q\) the first zero power on \(Y_\eta\)
and \(r\) the last nonzero power on \(W_0\).
[R-0221](../../results/limiting_attachment_and_top_multiplication.md)
gives \(q\ge r,\ A_0\le H_0\le qA_0,\ \deg H_0=4(a+b)-14\).
For \(q=r\) the top multiplication
\(\sigma:\operatorname{Sym}^r N^\vee\to T\) with image \(T(-S)\)
satisfies \(\delta_0\sigma=v^{\otimes r},\ H_0+S=rZ\), with
\(\operatorname{div}(\delta_0)=H_0\). If \(W_0\) is generically
curvilinear then \(q=r=n\) and \(S=B(Y_0)\).

The [weighted comparison](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-weighted-limiting-attachment.md)
is a **provisional extension for this arc**. Evaluate the link line
\(L=\mathcal I_{\mathcal Y}/\mathcal I_W\) on \(\mathcal D\) by
\(\delta=\pi^e\delta'\), with \(e\) the vertical normal Jacobian
order and \(\delta_0=\delta'|_C\). For \(j\ge q\) the power
\(I^j\mathcal O_W\) lies in the \(\pi\)-saturated \(L\).
Its evaluation has order \(jh\). Dividing in \(L\) by
\(\pi^{d_j}\), \(d_j=jh-e\), **before** reduction gives
\[
 \delta_0\mu_j=v^{\otimes j},\qquad
 \operatorname{im}\mu_j=T(-S_j),\qquad H_0+S_j=jZ .
\]
In the transverse example \(x^2-\pi y,\ y^2-\pi xy\) the residual
graph is \((\pi^2,\pi^3)\), \(xy\) evaluates to \(\pi^5\), and
\((q,r,h,e,d_q)=(3,2,2,5,1)\). Only \(x^3=\pi xy\) survives
the divided cubic test. This is local, with no horizontal divisor
before adding a parameter along \(C\).

The determinant of the multiplication pairing on the moving
predecessor in §5 of that calculation has vertical order \(nh-e\)
and divided horizontal divisor \(nZ-H_0\). For \(q>r\) the special
predecessor has generic socle rank two. The divided divisor can depend
on the arc. It supplies no intrinsic canonical degree in this case.
For the embedded predecessor modulo \(\pi^{k+1}\), the link quotient
twisted by \(l\le a+b-4\) has layers \(T(l)\) of negative degree.
Thus its degree-\(l\) ideal sections and those of \(W\) coincide
on that base. Koszul recovers the truncated pair ideal in degrees
\(a,b\). The proposed sufficient order for the divided comparison is
\(d_q\) with \(v\) given, or \(\max(h,d_q)\) to recover the graph
to that finite order, hence recover \(v\) and \(H_0\). This requires a **single** lifted pair. The incomplete
[additional formulas](../../investigations/proof-audit/dec31-source-reconciliation/chat-coverage.md)
for a correction \(\beta\) and joint connecting maps do not specify
all inputs or ranges.

## The sextic comparison

A [different provisional family](../../investigations/proof-audit/dec31-source-reconciliation/notes/STCI-sextic-comparison.md)
has **partial** absorption. With \(q\) now the quadric, \(U\) a
general cubic through \(C\), and \(L\) general linear, use
\[
 F=U^2+LUq+q^3,\qquad G_t=2U^2+LUq+(1+t)q^3 .
\]
For the general choices and proper open of §1, two ruling lines of
\(V(q,U)\) persist. The respective quadratic symbols stay fixed,
but the difference \(tq^3\) is visible beyond the
[quadratic projection](../equations/polarized_sections.md#finite-tests-with-different-inputs).
With \(x=U/L^3,\ y=q/L^2\), the branch of \(x^2+xy+y^3=0\)
tangent to \(x=0\) has **corrected expansion**
\(x=-y^2-y^3+O(y^4)\). Substitution fixes the cubic coefficient
at \(-1\), correcting §2 without changing any order. The second
equation reduces to \(x^2+t y^3\), with orders \((3,2)\) becoming
\((4,2)\). At distinct nonzero \(t,s\) the ratio has normalization
residues \((t/s,1)\), obstructing descent as a local unit even when
orders agree.

| Full primary part on \(C\) | General | Special |
| --- | ---: | ---: |
| Generic length | 5 | 6 |
| Residual degree | 16 | 12 |
| Lengths \((A,H)\) | \((32,130)\) | \((30,156)\) |
| Canonical degree | 30 | 24 |
| Largest socle splitting degree | \(-2\) | \(-4\) |
| Least containing degree | 6 | 6 |

The flat old part has special **length five** with transverse ideal
\((x^2,xy+y^3,xy^2)\). The old socle specializes to \(k(C)y^3\)
inside \(\langle y^3,x+y^2\rangle\). In the **length-six** special
top, multiplication by \(y,x\) respectively gives \(y^4,-y^4\).
See the [two directions](https://github.com/markluxton1/STCI/blob/646f41ff9af9ca408aa710eaff3a64c74e193280/research/investigations/proof-audit/dec31-source-reconciliation/reviews/STCI-linked-research-plan.md#gap-2-what-survives-a-change-in-generic-socle-rank).
The full primary length changes, while the flat limit loses generic
Gorensteinness. Neither comparison meets the constant-length theorem.
The relative socle image, its saturation and point torsion, the
products of both directions and actual degree images remain distinct.
Compare [endpoint-avoiding motion](../../results/moving_sextic_residual_limit.md)
and [absorption with a residual line](../../results/sextic_residual_absorption.md),
which concern other families.
