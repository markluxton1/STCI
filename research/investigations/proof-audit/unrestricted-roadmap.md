# How can two surfaces meet only along the fixed quartic?

**Historical decision record.** Following the December 31 mathematical integration, the [unresolved interfaces](open-items.md#unresolved-mathematical-interfaces) and [cross-framework map](../../MAP.md#eleven-perspectives-on-the-same-equations) give the mathematical account. The prior strategic choices below have not been reassessed; no new priorities are implied. The mathematical proof references retain their respective scopes.

The unrestricted characteristic-zero STCI question for
\(C=[s^4:s^3t:st^3:t^4]\) remains open. This is a synthesis of the
December 24 investigations and December 28 source recovery, not a new
proof route or a replacement for the [research priorities](knowledge-gain-priorities.md).
The [review](unrestricted-review.md) records the scope of the mathematical checks.
The [original roadmap](https://github.com/markluxton1/STCI/blob/ac65fc60cf4539848b33c87fa29f608392802efb/research/investigations/proof-audit/unrestricted-roadmap.md)
preserves the longer exploration and its original strategic recommendation.

## Start with a pair that still has a residual

For a proper cut \(W=V(F_a,G_b)\), link its full \(C\)-primary part
\(Y\) to the residual \(D\). If \(r\) is the generic primary length,
then \(\Delta=\deg D=ab-4r\). Keep both \(C\cap D\) and \(Y\cap D\);
the cycle alone loses the distinction. On an integral carrier of degree
\(a\), [R-0211](../../results/residual_attachment_and_socle.md) gives
\(A=\operatorname{length}(C\cap D)\ge4\Delta/a\), with equality exactly
when \(Y\) can be cut out on the carrier by one homogeneous mate.
The excess is a socle-degree discrepancy, not another independent
obstruction. Multiplying the cut by a form generically nonzero on \(C\)
can increase the residual degree and attachment without changing the excess.

## What the two merged investigations change

* [R-0201](../../results/shared_singularity.md) excludes an everywhere
  primitive CI even with varying smooth local surface charts. It closes
  the common-singularity question, not the unrestricted question.
* [Carrier replacement](../../arguments/carriers/general_surfaces_and_deep_jets.md)
  \(V(PF+G^N)\) retains a mate if one exists, and supplies suitable
  carriers for a numerical formulation. General high-degree variation
  through a fixed base scheme can instead destroy every mate, even with
  deep agreement of jets.
* [R-0209](../../results/least_surface_socle_bound.md) is the principal
  intrinsic recognition result: for a pure length-\(m\) thickening with
  least equation degree \(a\), the largest socle degree satisfies
  \(s\ge14-4a-16m/a\), with equality precisely for a homogeneous CI.
  It applies to arbitrary generic socle rank, even when the least
  surface is reducible or nonreduced. The proof decomposes the excess
  into actual multiplier, length, and normalized intersection losses.
  This is the point to compare with the existing normal multiplication,
  endpoint, and missing-coordinate geometry. Equality recognition alone
  is not a strictness theorem.

## First project — moving the shared singularities

Retain the original construction proposal as a subsidiary test, not the
organizing priority. Raising powers of hypothetical equations already
makes both surfaces singular along the entire curve; moving singularities
in large degree is not intrinsically a decrease in residual degree.

### What the two intersections remember

For generically Gorenstein \(Y\), [R-0223](../../results/canonical_degree_and_attachment.md)
identifies the classical canonical degree divisor as \(B_p=rA_p-H_p\),
where \(H_p=\operatorname{length}_p(Y\cap D)\). In a flat family on the
fixed curve of rank \(r\) with generically Gorenstein fibers,
\(B(Y_0)=\lim B(Y_\eta)+rJ\), where \(J\) measures failed socle base
change. This pointwise specialization constraint is the distinctive
addition to existing [attachment-layer duality](../../arguments/residuals/layerwise_attachment_and_triples.md).
It does not cover arbitrary generic socle rank.

### One module for division and motion

[R-0218](../../results/factoring_on_the_full_attachment.md) expresses
division as a test in \(\mathcal I_W/(\mathcal I_Y\mathcal I_D)\).
For Cartier parts it reduces to interpolation on the full attachment
and the first-neighborhood line-bundle lifting obstruction. Non-Cartier
parts can already fail locally. The same quotient controls
[motion of a smooth residual](../../arguments/residuals/moving_quartic_tangent.md).
[Trace subtraction](../../results/trace_and_residual_motion.md)
is the rank-one residual application of the existing Chow/trace
dictionary; the extension across the attachment is the useful
geometric step.

### The first calculation

[R-0225](../../results/normal_order_and_first_trace.md) supplies
first-order lower-normal-symbol motions on high-degree actual pairs
with fixed trace. [R-0226](../../results/rescaling_and_descent_of_normal_forms.md)
shows why tangent directions alone do not suffice: for general equal
normal orders over \(k(C)\), one lower homogeneous degree cannot descend.
For order two there is no second available lower degree, so these
order-lowering first-order directions cannot integrate with the same
generic support and length. This is a negative control, not a source
of arbitrarily iterated absorption.

### What I would do next

Before developing further transverse deformation theory, compare
[Granger's 1983 punctual Hilbert-scheme theorem](https://doi.org/10.24033/msmf.293):
over the complex plane an ideal of order \(\nu\ge2\) admits a flat
deformation of constant colength to order \(\nu-1\).
What remains is descent over \(k(C)\), bounded-degree actual equation
lifts and compatibility across the curve. Local existence, or a
first-order trace count, does not solve any of those three conditions.
See the existing [marked deformation and Artin-step framework](../../arguments/residuals/marked_deformation_and_absorption.md).

## What the final step would have to do

For a fixed bidegree \((a,b)\) and \(m=ab/4\), a one-unit transition
has a smooth rational residual quartic specializing to \(C\).
The [fixed predecessor result](../../results/penultimate_coordinate_sections.md)
already excludes reusing the unchanged primary embedding.
[R-0217](../../results/moving_predecessor_and_attachment.md) is the
relative extension: in \(M_Y=\mathcal I_Y/\mathcal I_C\mathcal I_Y\)
the once-linked quotient changes from a finite attachment to
\(T=\omega_C(4-a-b)\). The minimum splitting degree drops from
at least \(-4b\) to \(14-4(a+b)\), with the stated common-factor
condition. The first nonzero normal displacement bounds the limiting
reduced attachment; [R-0221](../../results/limiting_attachment_and_top_multiplication.md)
adds full attachment information under its own hypotheses.
Existence of an incoming family is not implied by these recognition
tests, nor is every hypothetical defining pair known to admit one.

## Where the restored sources help

Use the [predecessor residue comparison](../../arguments/equations/predecessor_residue_comparison.md),
the [last equation bundle](../../arguments/normal-geometry/penultimate_equation_bundle.md)
and [R-0209](../../results/least_surface_socle_bound.md) together.
The full moving moments with multiplication and regular sections
recover splitting minima. An actual quotient with the required
generic socle, common global plane lift, and least equation spaces
remain essential. Independently chosen endpoint lifts do not suffice.
The missing quartic \(s^2t^2\) belongs to the existing coordinate
and boundary obstruction, not to an additional invariant.

## The companion project — change the carrier where it matters

For numerical pullbacks \(M_i\) of the inverse curves of degrees \(f_i\),
the matrix \(L_{ij}=16f_if_j/a-M_i\cdot M_j\) is precisely the negative
of the [existing normalized Hodge matrix](../../arguments/carriers/numerical_surface_pullback.md#exact-decomposition-of-the-first-graph-gap).
[R-0200](../../results/branch_leading_coefficients.md),
[R-0204](../../results/unrestricted_pencil_test.md) and
[R-0212](../../results/optimizing_the_socle.md) supply asymptotic
section, pencil and attachment tests for the same relation, under
their stated normalization/descent hypotheses. They are alternative
measurements, not independent exclusions. The carrier-replacement
reduction makes the universal pencil test equivalent to unrestricted
existence, but provides no uniform separation over carriers or bound
on witness degree. The [fixed-carrier criterion](../../results/fixed_carrier_conductor_criterion.md)
remains the general descent reference.
The detailed contact changes at new and old fibers are housed in
the [carrier framework](../../frameworks/carrier-normalization/index.md#varying-the-carrier-and-the-cut).
They are useful when a particular comparison can force strictness,
not grounds for a second independent project.

## What I would keep in reserve

The [arrangement inquiry](knowledge-gain-priorities.md#current-choice-and-reassessment)
retains its own aims. Arithmetic and local cohomology retain independent
all-degree questions. For the single quartic, prioritize an actual
strictness argument in R-0209 that uses existing geometry of the embedded
algebra, without assuming generic curvilinearity or classifying carrier
singularities. The priority is a genuinely stronger inequality or
realization obstruction, not another equivalent characterization.
