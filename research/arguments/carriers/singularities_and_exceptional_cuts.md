# Shared singularities, local indices and strict carriers

Work over an algebraically closed field of characteristic zero. Take a
proper pair \((F_a,G_b)\), \(a\le b\), with sole reduced support the
[fixed quartic](../curve/fixed_quartic_geometry.md#from-the-embedding-to-an-actual-pair)
and \(m=ab/4\). The [degree exclusions](../../frameworks/carrier-normalization/degree_exclusions.md)
give \(a\ge5\) independently of the quintic preprint.
[R-0201](../../results/shared_singularity.md) forces **some** shared singular
point. This still allows one carrier to be regular at the generic mark.
Beyond the numbered results below, the
[contact investigation](../../investigations/contact-and-singular-carriers/verification.md)
has scoped independent reconstructions. Its extensions remain provisional.

The [sextic slice test](sextic_incidence.md#two-divisors-and-the-cost-of-moving-singularities)
illustrates how a shared point constrains the pencil of quadratic parts.

## Order one and the role of a lower equation

If a generator were smooth at each point, possibly a different generator
at different points, the local ideal would be \((u,v^m)\). A first line
\(\mathcal O(-\ell)\) then gives \((m-1)\ell=4(a+b)-14\). For
\(d=a-1\) the Jacobian section of \(F\) would require length
\(b(a^2-7a/2+4)\). The [polar proof](../../results/shared_singularity.md#proof)
bounds it by \(b(d^2-L)+L^2/d\), with \(L\) the degree of the
polar residual. The finite correction matters, including in the last
\((13,16,L=18)\) case. This excludes the earlier
[primitive candidates](../../investigations/proof-audit/dec28-source-reconciliation/equations/STCI-partition-exclusions-and-primitive-pairs.md)
on this embedding. For an order-one \(F\), the proposed
[shared-point correction](../../investigations/contact-and-singular-carriers/polars/shared-polar-correction.md)
subtracts \(\sum\lambda_P\) from the required length, with positive
loss exactly at shared singularities. If both orders are at least two
the Jacobian cut contains the curve.

For an integral degree-\(a\) carrier regular at the generic mark with
an actual mate, let \(r_P\) be the least positive principal symbolic
order **downstairs**. A lower irreducible equation of degree \(d<a\)
through the mark, with order \(v\) on the carrier, is itself a mate or
the proposed [symbolic contact bound](../../investigations/contact-and-singular-carriers/indices/03-contact-index.md)
gives
\[
 (a-d)v/d\le\max_{r_P\nmid v}\{r_P-(v\bmod r_P)\}.
\]
The genus comparison on the whole symbolic multiple and the leading
coefficient estimate both use the same positive remainder \(ad-4v\).
With **no mate of degree below \(a\)**, the
[cumulative restriction count](../../investigations/contact-and-singular-carriers/review/indices/cumulative-bound.md)
and its [second reconstruction](../../investigations/contact-and-singular-carriers/review/further/cumulative.md)
give \(\max r_P>a^2/24\) for every \(a\ge5\), allowing multiple zeros.
The general degree-\(n\) smooth support version \(a^2/(6n)\) is asymptotic
at fixed \(n\). This is a bound on one local index, stronger in that
respect than a bound on the lcm.

Keep the no-smaller-mate hypothesis. With reduced zeros of the smaller
equation's **own** nonzero first symbol, put \(U=\sum r_P\) over those
zeros and \(L=1+U/a^2\). The [variance argument](../../investigations/contact-and-singular-carriers/indices/04-index-concentration.md)
gives \(U\gg a^{7/3}\) at fixed rational degree ratio. For \(a\to\infty\)
and \(L=o(a)\), all but \(O(L)\) periods coincide at \(r\), and a form
\(H\) of degree \(D=O(L)\) has order at least \(r\) with
\[
 H^{m/r}=JG+KF,\qquad 0<aD-4r=O(DL).
\]
A residual can still carry positive degree. The [multiple-zero extension](../../investigations/contact-and-singular-carriers/indices/arbitrary-variance.md)
lacks complete independent coverage.

Two other proposed controls work without generic regularity. For an
[actual line ruling](../../investigations/contact-and-singular-carriers/scrolls/all-scrolls.md)
the [two-mark case](../../investigations/contact-and-singular-carriers/scrolls/ruled.md)
conflicts with the trisecant degrees. One mark of parameter degree \(r\)
forces pure powers on lines, in conflict with the residual tangency
count \(6r\) and nearby sheets. Abstract rulings of larger embedded
fiber degree are outside this claim. On an integral carrier a rational
degree-\(t\) section regular at every other prime curve, with its products
by \(I_C^k\) regular at the generic mark, has a vanishing
[lifting obstruction](../../investigations/contact-and-singular-carriers/scrolls/root-descent.md)
when \(4(a-t)>7(k+1)\). For an actual mate the
[maximum ambient order](../../investigations/contact-and-singular-carriers/carriers/ambient_normal_order.md)
of \(G+AF\) is within \(K_a\) below
\(\lfloor\min(q_{\rm val},b/3)\rfloor\), using **all** divisor ratios
of the mate to the marked ideal on a common principalization.
The constant depends on the carrier degree.

## Two hypotheses for the strict rank argument

On the blowup let \(E\) be exceptional, with local equation \(t\).
There are two separate routes to the setup of the
[negative-index comparison](../../investigations/contact-and-singular-carriers/exceptional/strict_rank.md)
and its [local independent review](../../investigations/contact-and-singular-carriers/review/strict/review.md#strict-transforms).

1. Assume both orders are at least two. Let \(W\) be the intersection
   of the **individual strict transforms** and suppose the **whole scheme**
   \(D=W\cap E\) is integral of type \((d,e)\), possibly singular.
   [R-0153](../../results/integral_exceptional_cut.md#statement) gives equal
   orders \(e\), \([W]=n[D]\) for \(n=ab/(4e)-e\), and local ideal
   \((h,t^n)\), with \(h\bmod t\) defining \(D\).
2. [Alternatively](../../investigations/contact-and-singular-carriers/exceptional/strict_rank.md#a-broader-application-to-saturated-first-relations),
   assume the **full generic ordinary initial ideal** is generated by
   coprime binary **forms** of degrees \(2\le e<s\) and the actual
   degree-\(e\) kernel in \(\operatorname{Sym}^e N_C^*\) is a line
   subbundle. Coprimality refers to the forms. Here \(es=ab/4\).
   [R-0093](../../results/local_exact_order_normal_flatness.md) gives
   fiberwise coprimality. Lift the initial generators locally and divide
   both pullbacks by \(t^e\). Initial reduction and Krull intersection
   give generation, and the higher form divided by \(t^s\) is a unit
   at every first root. Thus the ideal is \((h,t^{s-e})\) there.
   Both multipliers have positive degree by the cycle calculation and
   jointly generate, so both displayed orders must be \(e\). At positive
   movement the [Picard criterion](../../results/spectral_root_picard_criterion.md),
   [moving-root obstruction](../../results/moving_nonreduced_spectral_root_obstruction.md)
   and [doubled-component test](../../results/doubled_divisor_picard_injectivity.md)
   give a reduced, possibly reducible full root. At movement zero
   \(s-e\ge5e/4\) leaves only linear multiples at the next order, contrary
   to the [constant-relation obstruction](../../results/constant_first_relation_lifting.md).

In both setups \(n>1\). Moving the larger member by \(G+JF\) gives
simple multiplier zeros away from branch and singular values. Each
point over one contributes an \(A_{n-1}\) germ \(uw+t^n\).
On the fixed smaller member isolated multiplier singularities can be
perturbed locally, counting the full colength on the reduced root.
The rank budget on a smoothing is \(h^{1,1}-2\) after reserving the
ambient classes. The proposed [strict inequalities](../../investigations/contact-and-singular-carriers/exceptional/strict_rank.md#the-strict-numerical-contradiction)
force **\(a<b\)** and a positive-dimensional singular locus through
a multiplier zero on the smaller strict carrier. The [compact neighborhood argument](../../investigations/contact-and-singular-carriers/exceptional/strict_rank.md#where-a-nonisolated-singularity-must-go)
charges entire contracted connected components, not fibers separately
when attached to a nonvertical singular curve. Some singular curve of
the smaller carrier downstairs must differ from \(C\). The
[symbolic check](../../investigations/contact-and-singular-carriers/review/strict/check.py)
replays with `python3 -B check.py` in that directory using SymPy 1.14.
It checks arithmetic, leaving local topology to the proof.

## What the rank argument does not combine

* For the **integral** case the [signature comparison](../../investigations/contact-and-singular-carriers/exceptional/collar-signature.md)
  and [smooth-cut argument](../../investigations/contact-and-singular-carriers/exceptional/smooth-cut.md)
  additionally propose \(3e\le a<19e\), a repeated smaller multiplier
  zero and singular \(D\). These conclusions do not automatically transfer
  to the second route. The \(12e\) sharpening and symbolic Milnor variant
  lack full independent coverage.
* For \(a=b\le4e\), minimum order \(e\ge2\), a coprime full generic
  ordinary binary CI of degrees \((e,e+n)\), \(e(e+n)=a^2/4\), the
  [derivative dichotomy](../../investigations/contact-and-singular-carriers/review/strict/horizontal_derivatives.md)
  uses common-order division. Either a repeated horizontal component is
  generically singular on every member, or over a repeated common multiplier
  zero both next coefficients vanish at least twice at one attachment,
  allowing identically zero coefficients. This is a distinct test.
* For minimum order \(q\), the [partition proposal](../../investigations/proof-audit/dec28-source-reconciliation/equations/STCI-partition-exclusions-and-primitive-pairs.md)
  bounds the occurrences of height \(q\) in the generic local Hilbert
  function by two when \(0\le7m+7q^2-4q(a+b)\le1\). A local partition
  alone does not give homogeneous equations.

For \(a=b=4e\) an integral full cut forces depth \(3e\) and
\(\mathcal O_D(-4e,4e)\simeq\mathcal O_D\) by R-0153. Here strict
rank would require \(8e^2(3e-1)\) negative squares, exceeding even
\(h^{1,1}=20e^3-15e^2+15e\) for \(e\ge2\). This is a **provisional**
obstruction to an actual terminal pair. It leaves bare Cartier towers
and general nonintegral cuts undecided.

The [finite realization deduction](../equations/exceptional_tower_degree.md#realizing-a-given-finite-tower)
instead starts with a **given** compatible effective Cartier tower on
\(nE\), \(e=3v+2,\ v\ge2,\ 1\le n\le v+1\), smooth integral
\((e,e)\) root transverse to the diagonal. Both proper forms may be
chosen afresh in degree \(4e\), order \(e\). It constructs neither the
tower nor a coherent family or prescribed residual. In the middle
range of [R-0152](../../results/marked_tower_interpolation.md#statement)
the codimension \(6i-1\) requires an extendible fixed earlier lift and
trivial \(\mathcal O_D(e,-e)\), stronger than fourth-power triviality.
How the offset varies over earlier extendible lifts remains open.
