# How can two surfaces meet only along the fixed quartic?

**I would start with the points where both surfaces are singular.
Can two equations of fixed degrees change the thickening there
while moving the rest of their intersection onto the quartic?**

Three facts make this a useful question now. Every defining pair
has a shared singularity. Before all the degree is on the quartic,
we can measure what a shared singularity does to the thickening.
And we can move such points in actual high-degree families. The
open issue is which changes survive as the residual degree shrinks.
I would begin with [a family of infinitesimal motions](#the-first-calculation)
that change the order to which the equations vanish along the curve.
The [first question](#what-i-would-do-next) is whether different
normal orders can work together in a family over the whole curve.

I would run [a second project](#the-companion-project--change-the-carrier-where-it-matters)
alongside this one. Vary the first surface and ask whether it
admits a second equation cutting out
only the quartic. This covers unrestricted existence. The first
project has a more concrete starting point for construction, but
a solution could be inaccessible by any of the proposed motions.

The question is whether the fixed
\(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\) is a set-theoretic
complete intersection (STCI) over an algebraically closed field of
characteristic zero. **It remains open.** The [review](unrestricted-review.md)
distinguishes the two merged investigations, the restored sources
and the deductions used here. The priorities below concern this
single curve.

## Start with a pair that still has a residual

Let \(W=V(F_a,G_b)\) be the proper intersection of two surfaces of
degrees \(a,b\) through \(C\), with no common surface component.
Keep the entire part \(Y\) along
\(C\), including the multiple structure the equations give it. Let
\(D=W:Y\) be the residual, obtained by taking the ideal quotient.
The generic length \(r\) measures the multiplicity along \(C\).
One can compute it by intersecting in the two normal variables
at the generic point of \(C\). Counting degrees gives
\[
             [W]=r[C]+[D],\qquad \Delta=\deg D=ab-4r .
\]
For a defining pair \(\Delta=0\). Given the first
surface, or *carrier*, call a second equation that achieves this a
*mate*. Before reaching that goal we have three pieces of information.

| What we keep | What it tells us |
| --- | --- |
| The cycle | How much degree remains. |
| \(C\cap D\), the attachment to the reduced quartic | How the residual meets the curve and, on an integral carrier, when we can divide it out. |
| \(Y\cap D\), the full attachment, with the classes of both equations | Which divisibility conditions the same two polynomials must satisfy at every contact. |

In fact on an **integral** carrier of degree \(a\),
[the attachment bound](../../results/residual_attachment_and_socle.md) is
\[
               A=\operatorname{length}(C\cap D)\ \ge\ 4\Delta/a.
\]
**At equality \(Y\) has its own equation on the carrier.** We
obtain a mate of degree \(4r/a\) by factoring \(G\) modulo \(F\).
The excess \(A-4\Delta/a\) is also the excess degree of the socle
of \(Y\), the elements killed by the ideal of \(C\), over the value
predicted by complete-intersection adjunction. This puts a number
on what is missing from the last layer. Multiplying \(G\) by a form
nonzero generically on \(C\) can change both counts without changing
their difference. Small relative residual degree is a poor guide.

## What the two merged investigations change

**[Mathematical simplification](../mathematical-simplification/index.md)
gives considerable freedom to choose the carrier.** From any solution
take an irreducible factor \(F\) of the first equation. Its intersection
with the second still has sole support \(C\). For large \(N\) and
general \(P\) of the required degree replace the carrier by
\[
                             V(PF+G^N).
\]
The mate is now \(F\), since imposing \(F=0\) leaves \(G^N=0\). This changes the thickening and gives an
integral surface smooth off \(C\) with \(H^1(\mathcal O)=0\) on
a resolution of its normalization. Here a positive numerical divisor
relation suffices for a mate after taking a multiple. A general
surface of sufficiently high degree through the **unchanged**
complete intersection loses every mate. The [two linear systems](../../arguments/carriers/general_surfaces_and_deep_jets.md)
can agree to high order on the curve. The choice of which equations
are allowed to move has geometric consequences.

**[Contact and singular carriers](../contact-and-singular-carriers/index.md)
identifies a feature every solution must have.** At some point of
\(C\) both surfaces are singular. Otherwise a local smooth equation
at each point would make the successive layers powers of a single
normal parameter. The Jacobian intersection required by these
layers is too long, even including the finite part of the
[polar cut](../../results/shared_singularity.md). If a first normal
term is nonzero generically, the common singularities form a finite
nonempty set. If both vanish identically, the whole curve is singular
on both surfaces. The latter possibility is one reason to keep track
of all branches over the curve.

**Both investigations also clarify what one global equation can do.**
An exact dimension of a space of annihilating polynomials recognizes
a pair. Excess dimension can signal a common surface factor. A
trace-free function of a plane and one marked point represents the
dualizing section being annihilated. Multiplication by a polynomial
becomes differentiation in the plane coordinates. The
[comparison with compatible jets](../../arguments/equations/branch_jet_comparison.md)
explains when normal expansions come from a single polynomial.
Knowing every allowed ambient expansion can still leave a prescribed
value on a branch without a lift. This distinction enters both
projects below.

## First project — moving the shared singularities

### What the two intersections remember

Put \(A_p=\operatorname{length}_p(C\cap D)\) and
\(H_p=\operatorname{length}_p(Y\cap D)\). Usually one studies
their sums. The more informative quantity is **pointwise**,
\[
                         B_p(Y)=rA_p-H_p .
\]
This is the [canonical degree of the primary curve](../../results/canonical_degree_and_attachment.md).
It measures how far the local dualizing module of \(Y\) is from
being generated by one element. It depends only on \(Y\).
For a smooth residual, it is positive at an attachment **exactly
when both surfaces are singular there**. In particular, if the
total full attachment length is less than \(r\), every attachment
is such a point.

Why should the difference remember the thickening? The ideal of
the residual on \(Y\) is its dualizing module up to a twist. One
of its elements attaining order \(A_p\) on the reduced curve cuts
length \(rA_p\) on \(Y\). Using the whole ideal leaves length
\(H_p\). The difference is the cost of using a single generator.

In a flat one-parameter family of pure thickenings on the fixed
quartic of the same generic length,
with one-dimensional generic socle on both fibers, we can say
more. Write \(B(Y)\) for the divisor with coefficients \(B_p(Y)\).
Then
\[
                      B(Y_0)=\lim B(Y_\eta)+rJ .
\]
Here \(J\) records the failure of the socle to specialize onto
the whole new socle. It is effective and can be read from the
equations along \(C\). Points can merge. **At a given point,
any new contribution comes in multiples of the entire thickness.**
This is a rule for embedded families. The open question is which
changes two global equations can realize.

[Prescribing surface singularities](../../results/moving_prescribed_singularities.md)
provides an actual starting family. In sufficiently high degree,
we can place several shared singular points independently along
\(C\) and move both \(Y\) and a smooth residual. Some singularities
of the first surface can change its intersection numbers while
the residual misses them. Others force an attachment with a
prescribed positive \(B_p\). Moving the latter around is already
possible. It costs a large residual and by itself creates no new
canonical degree.

### One module for division and motion

For the actual pair keep the classes of the equations in
\[
               \mathcal Q=\mathcal I_W/
                           (\mathcal I_Y\mathcal I_D).
\]
These are ambient ideal sheaves. By the [product criterion](../../results/factoring_on_the_full_attachment.md)
both parts have their own equations on \(V(F)\) precisely when
some polynomial \(P\) of degree \(b-a\) makes \([G+PF]=0\)
as a global section of \(\mathcal Q(b)\). Use zero if the degree is negative.
This works on any hypersurface. If both parts are locally cut
out there by single equations, it asks for interpolation on
\(Y\cap D\). The obstruction is a linear functional on forms
of degree \(2a-4\). This space of test forms is independent of \(b\).

For smooth integral \(D\) the same module, twisted by \(a+b\),
is the cokernel of
\[
       (dF,dG):N_{D/\mathbf P^3}\longrightarrow
                         \mathcal O_D(a)\oplus\mathcal O_D(b).
\]
To move \(D\) with \(F+\epsilon P_a,G+\epsilon Q_b\), the
normal field of its motion must map to \(-(P_a,Q_b)|_D\).
This can impose two independent divisibilities at the same
point. The [full module](../../arguments/residuals/moving_quartic_tangent.md)
remembers both.

An important simplification changes what to compute. A genuine
family retaining the \(r\) copies of \(C\) has **fixed trace**
on its generic primary algebra. Multiplication by any function
\(f\) has trace \(r f|_C\). In a local projection using a
parameter on both curves, subtract this from the total trace.
The answer is the value of \(f\) on the single residual point.
It is regular even where both gradients vanish. Thus
[the trace condition already extends the residual motion](../../results/trace_and_residual_motion.md).
Merely asking the \(r\)-th power of the normal ideal to vanish
can admit spurious motions when the generic algebra needs two
nilpotent generators.

### The first calculation

**Can a pair trade vanishing order for higher contact?** Take a
transverse slice at generic \(C\). The first nonzero homogeneous
part of an equation in the two normal variables gives its tangent
cone. If both parts have degree \(e\) and have no common direction,
the intersection has length \(e^2\). If an actual family lowers one of the orders and keeps
this length, the two new curves in a transverse slice must have
extra contact after blowing up the point. This would connect two
quite different ways of putting a large multiplicity on the curve.

There is now a [supply of first-order directions](../../results/normal_order_and_first_trace.md)
for **every** \(e\ge2\). Start with general equations of sufficiently
large degrees vanishing to order \(e\) along \(C\). The residual
is smooth. The curves of normal directions on the blowup meet in
simple points over the attachments. Let \(U,V\) be the two leading
binary forms and \(p,q\) the terms of order \(e-1\) in a proposed
change. At each common root impose
\[
                              p V'-q U'=0 ,
\]
where the derivative is in the direction along that projective
normal line. The first variations of the traces of the two
normal coordinates then give a normal vector field along \(C\).
Set this field to zero. At least \(16(e-1)\) independent pairs
of lower terms survive. They move both \(Y\) and \(D\)
infinitesimally while \(C\) stays fixed. Changes of generators or projective
symmetries preserving \(C\) cannot produce them.

There is a catch. With just one lower homogeneous part, a
choice that works separately in each transverse plane can fail
to vary rationally with the point of the curve. The
[rescaling argument](../../results/rescaling_and_descent_of_normal_forms.md)
shows exactly where the extra freedom has to enter.

### What I would do next

1. **Solve the transverse problem over the curve.** Use the field
   \(K=k(C)\) of rational functions on \(C\). Zoom in at the first
   scale of a family where a lower term competes with \(U,V\).
   This gives two polynomials in the two normal variables over \(K\),
   \[
                  U+\sum_{1\le i<e}p_i,\qquad V+\sum_{1\le i<e}q_i .
   \]
   Their only common geometric zero must be the origin. For
   general leading forms of equal order, changing the normal
   order this way requires **at least two
   distinct lower degrees** across the two sums. Can they cooperate?
   On each direction write the polynomials in the radius. The
   [radial resultant](../../results/rescaling_and_descent_of_normal_forms.md#the-question-with-several-lower-degrees)
   measures how much common vanishing must concentrate where the
   lowest coefficients disappear. Check those directions for
   genuine extra points. Compare with a pencil having a repeated-root
   member defined over \(K\), where the construction works already
   with one lower degree.
2. **Return to the two actual equations.** For a surviving
   first-order direction compute its trace error at order
   \(\epsilon^2\) modulo the image of the linear trace map on
   all next homogeneous coefficients through \(C\). This class
   must vanish to lift one more order. Compare which choices
   work over \(K\) with which extend through the attachments in
   the prescribed degrees. Use the [section-lifting classes](../../arguments/residuals/marked_deformation_and_absorption.md#43-artin-steps-and-the-distinct-fixed-source-problem)
   for a prescribed change of \(Y\). The transverse model alone
   omits the higher terms of the original equations. A tangent
   vector can fail at higher order and a ramified family can
   start with zero derivative.
3. **Use the answer to choose a boundary.** These initial
   attachments have \(B_p=(e-1)^2<r=e^2\). Any actual incoming
   family as above must have \(J=0\) there. At a later boundary
   where a smooth residual stays distinct, [a positive \(J\)](../../results/canonical_degree_and_attachment.md)
   requires extra contact with the reduced curve beyond the limit
   of the old contacts. Try to realize that change by bringing
   the residual tangent to \(C\) at a shared singularity. The
   high-degree families moving only the positions are a comparison.

**What would change the priority?** A family trading order for
contact while keeping the same length would give us a way to
change the primary algebra between [actual increases in length](../../arguments/residuals/marked_deformation_and_absorption.md#21-general-cartier-interpolation).
The next challenge would be to combine these operations without
increasing the degree left over. If descent fails even with
several lower terms, concentrate on special pencils where the
local change works. If those consistently fail at the same
global lifting step, use that information to put the
carrier comparison below first. With a large residual there is
no reason to expect a direct passage to the last step.

## What the final step would have to do

Consider an increase by one unit to the full length \(m=ab/4\),
with \(5\le a\le b\). Exactly four degrees remain before this step,
regardless of the pair of degrees. In any such proper family the
[residual must be a smooth geometrically rational quartic](../../arguments/residuals/residual_liaison.md#specializing-the-last-residual-quartic)
specializing to \(C\). The old primary part must **move**. Its
[fixed embedding cannot serve at the endpoint](../../results/penultimate_coordinate_sections.md).
Even removing just the residual as a factor on the old carrier is
impossible since its degree is four and the carrier degree is larger.

A predecessor is the embedded curve left after deleting the socle
of a proposed complete intersection. For an embedded curve \(Y\)
one unit short, put
\[
        M_Y=\mathcal I_Y/\mathcal I_C\mathcal I_Y,\qquad
        T=\omega_C(4-a-b).
\]
The first module records local generators along \(C\). Remove its
torsion and take the least degree among its line summands on
\(C\simeq\mathbf P^1\). Ambient twisting by one adds four to those
degrees.

**There is an exact target for an incoming family.** Start with a
flat family of pure embedded primary parts of length \(m-1\) on \(C\).
Assume the generic member comes from a proper pair with a smooth
rational residual quartic. Leave the limit of that residual open.
If the degree-\(b\) equations through the special member have no
common surface factor, the generic complete-intersection ideal
extends to a defining pair with this predecessor precisely when
the minimum falls from at least \(-4b\) to \(14-4(a+b)\).
An integral degree-\(a\) surface through the special member already
ensures the factor condition. The generic pair supplies a degree-\(b\)
equation beyond the multiples of the first one, and the dimension
bound persists on specialization. At a successful transition all
equation spaces through degree \(b\) keep the same dimensions. [Proof and alternative
without the integral surface](../../results/moving_predecessor_and_attachment.md#starting-with-a-family-of-primary-parts)

Here is the geometric reason. Restrict the equations of \(Y\) to
the fixed \(C\) and divide by the classes of \(F,G\). Before the
collision the quotient is a line on the small scheme \(C\cap D\).
At the collision it becomes \(T\) on **all of \(C\)**. The
[relative calculation](../../results/moving_predecessor_and_attachment.md)
also detects the first nonzero normal displacement of \(D\).
Its zeros contain the
limiting attachment to \(C\). Extra zeros must be shared singularities.
On the other side, [top multiplication](../../results/limiting_attachment_and_top_multiplication.md)
can determine the limiting **full** attachment and the first motion
up to scalar. For example this happens when the special transverse
algebra is generated by one nilpotent and \(m-1>4(a+b)-14\).

Whenever the special algebra at generic \(C\) is generated by
one nilpotent, even without that degree inequality,
\(J\) is exactly the zero divisor of the displacement minus the
limiting attachment to \(C\). The predecessor's canonical degree
is the zero divisor of the top multiplication. This distinguishes
which singularities arrive with the primary curve and which come
from failure of the socle to specialize. When the generic special
socle of the predecessor has higher rank we still have the
equation-module test, with no such canonical-degree assertion.

The [trace subtraction](../../results/trace_and_residual_motion.md#subtraction-at-the-collision)
also makes sense at a proposed endpoint. Subtract the \(m-1\)
fixed copies of \(C\) from the total trace. To recover one
moving point the resulting linear map must preserve products,
with the sections on the two actual charts agreeing. This tests
an infinitesimal direction out of the endpoint. Finding a proper
family with the required incoming quartic remains open. High
degree interpolation alone does not put us one unit from the goal.

## Where the restored sources help

They let us start from an embedded predecessor **without first
choosing generators**. The [full moving moments](../../arguments/equations/predecessor_residue_comparison.md)
of its actual algebra, with multiplication and the regular sections
on both charts, recover the minimum. If the minimum is simple at
the expected value, it specifies a quotient \(q:M_Y\to T\).
Form \(Z\) by taking the kernel in \(\mathcal I_Y\). When the
resulting algebra has a one-dimensional socle generically, two
tests recognize the pair even without a global residue.

* No surface of degree \(a-1\) contains \(Y\).
* At least one surface of degree \(b\) contains \(Y\).

The [socle bound at the least surface degree](../../results/least_surface_socle_bound.md)
proves this even with repeated least factors. With a normalized
global residue pairing nontrivially with the added line, the
[general-line rank](../../arguments/equations/predecessor_residue_comparison.md#what-the-normalized-residue-changes)
is the least surface degree. A drop below \(a\) identifies a
common factor of the low equations. Only the first test remains.
On an integral degree-\(a\) carrier both degree tests are automatic.
The missing construction there is the last quotient with the required generic socle. Without a chosen
quotient, use the [product of the two relative ideals on the carrier](../../results/carrier_predecessor.md)
or the [partial normalization](../../results/partial_normalization_predecessor.md)
under its local generation hypothesis.

The [common plane lift](../../arguments/equations/predecessor_residue_comparison.md#one-lift-over-the-space-of-planes)
is useful earlier if one has only plane data. It asks for one
section on \(Y\) whose four coordinate products lift simultaneously
and whose boundary detects the missing quartic \(s^2t^2\). Separate
endpoint choices can pass local tests and fail this compatibility
or even generic cyclicity. I would use the common lift to diagnose
how a proposed family fails to globalize. These tests become
decisive once we have an embedded candidate to feed into them.

## The companion project — change the carrier where it matters

This is the stronger approach for a **general exclusion**. On a
carrier as in the replacement above, separate all inverse curves
over \(C\) on the normalization. On a resolution correct each
curve by exceptional terms so that it has intersection zero with
every contracted curve. Write \(M_i\) for these corrected curves,
\(f_i\) for their degrees over \(C\), and \(a\) for the carrier degree.
Then
\[
                   L_{ij}=16f_if_j/a-M_i\cdot M_j .
\]
By Hodge index \(L\) is positive semidefinite. A mate supplies
positive vanishing orders \(n_i\) with \(Ln=0\). Under the stated
vanishing of \(H^1\) on the resolution, a positive null vector
also gives a mate after scaling and descending through the conductor.
[Leading coefficients and recovery](../../results/branch_leading_coefficients.md)

There are two ways to estimate how close we are. Construct actual
cuts and minimize excess attachment, or vary auxiliary equations
in a pencil and measure the degrees of their leading ratios on
the branches. The [best bounds agree on a fixed surface](../../results/optimizing_the_socle.md)
after scaling and fixing the allowed proportions. Replacement gives
[a choice of proportions covering unrestricted existence](../../results/unrestricted_pencil_test.md).
The theorem gives no degree bound for a witnessing pencil.
A sequence of positive optima tending to zero across different
surfaces would leave existence unresolved.

**I would vary a coefficient at an existing singular point and
at a new attachment, and account for both changes.** Start with
\(F\) fixed and change the surface to \(V(PF+K)\), with \(K\)
vanishing to high order along \(C\).

* For [general \(P\)](../../results/high_order_surface_intersections.md)
  and sufficient depth relative to \(F\), the old branch orders
  of \(K\) determine the corrected matrix. A positive residual
  of \(F,K\) prevents every mate on the new surface. Separating
  [previously coincident branches](../../arguments/carriers/common_zeros_and_branch_fields.md)
  can improve visibility without improving the optimum.
* When \(P\) has [simple zeros at good attachments](../../results/special_multipliers_and_residual_contact.md),
  extra contact can change the matrix. [Repeated components](../../results/repeated_residual_and_normal_derivative.md)
  have a derivative that limits their contribution. At smooth
  transverse attachments on a normal carrier the first range of
  contact is exactly [interpolation on the full intersection](../../results/contact_and_the_first_neighborhood.md).
  Test the [one polynomial on all residual arcs](../../arguments/carriers/critical_values_and_global_lifts.md)
  before pursuing higher terms. Give the arcs reaching the end of
  the linear range every possible further gain in the necessary
  matrix inequality. If even that fails, stop on this input.
* For the remaining arcs, identify the **moving curve** on which
  the extra intersection occurs. [Two successive replacements](../../results/two_successive_surface_replacements.md)
  realize very large contact simultaneously and still preserve
  the original residual obstruction. A [second comparison](../../arguments/carriers/changes_at_old_fibers.md)
  shows conditionally how a solution could change the old singular
  fibers even where \(P\) is a unit. Seek a formula for which of
  those changes one polynomial can realize when the old and new
  fibers are coupled. A bound confined to new zeros would miss
  this possibility.

## What I would keep in reserve

* **Weighted arrangements and their limits.** The
  [arrangement question](knowledge-gain-priorities.md#current-choice-and-reassessment)
  remains valuable. Universal first-moment vanishing is
  [false](../../results/quartic_quintic_nonzero_first_moment.md).
  Even the [full cycle](../../results/quartic_quintic_ideal_fiber.md)
  can admit different ideals. For the singleton, prioritize a
  collision when its [two endpoint descriptions](../../frameworks/embedded-torus-quotients/index.md),
  [full ideal limit](../../frameworks/torus-supported-boundaries/index.md)
  or [root sections](../../frameworks/spectral-roots/index.md)
  control the attachment or the last quotient of the same pair.
* **Independent routes.** [Local cohomology](../../frameworks/local-cohomology/index.md)
  could bypass the carrier by controlling whether two necessary
  classes come from one ancestor under multiplication, uniformly
  over the ancestor and degrees. [Hartshorne–Polini](https://arxiv.org/pdf/1907.05472)
  give the underlying necessity. [Arithmetic](../../frameworks/arithmetic-supported-lifts/index.md)
  starts with [solutions in every positive characteristic](../../arguments/arithmetic/positive_characteristic_constructions.md).
  Characteristic-zero nonexistence is equivalent to divergence,
  as the prime grows, of the minimum possible larger degree of
  a defining pair. Known estimates for prescribed presentations
  do not bound that minimum. Control over all presentations in
  either approach would change the order.

The first deliverable I would value is a geometric explanation
of **which local changes at shared singular points lift together
at the prescribed degrees**. It should identify what is already
forced by the embedded curve, what one polynomial can interpolate,
and what limits the transfer of residual degree. That would guide
both the construction and the unrestricted surface search.
