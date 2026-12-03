# An elliptic line section specializing to three translated quartics

Three collinear points on a smooth plane cubic sum to its flex origin. In
the following family the same line cuts a product-one triple on a nodal
cubic and a sum-zero triple on the project's spectral cusp. The points lift
to translated quartics on one fixed surface in \(\mathbf P^3\). At the cusp
their union is an actual \((3,4)\) complete intersection. Keeping the
equations in a flat family also keeps a boundary line with multiplicity eight.
Following the three quartics alone gives the same central Chow cycle along
two paths and different embedded structure at one endpoint.
Work over an algebraically closed field of characteristic zero.

## One flex and two colliding fixed points

Use the plane cubics and marked flex
\[
 E_{\delta,\lambda}:\quad Y^2Z-\delta XYZ=X^3+\lambda XZ^2,
 \qquad O=[0:1:0].
\]
The line \(Z=0\) cuts \(3O\) on every fiber. The discriminant is
\(\lambda^2(\delta^4-64\lambda)\). On the branch \(\lambda=0\) the
normalization in the marked coordinate \(q=X/Y\) is
\[
 P_\delta(q)=[q(1-\delta q):1-\delta q:q^3].
\]
The preimages of the node are \(\infty,1/\delta\). They coalesce at the
cusp when \(\delta=0\), and \(O=P_\delta(0)\) stays smooth. On the nodal
smooth locus \(\chi(q)=1-\delta q\) identifies the group with \(\mathbf G_m\).
Multiplication by \(\chi(c)\) and inversion act on the normalization by
\[
 q\longmapsto (1-\delta c)q+c,\qquad
 q\longmapsto -q/(1-\delta q).
\]
In the coordinate \(\chi\) the pair becomes \(\{0,\infty\}\). Its projective
symmetries are precisely rescalings and their composites with reciprocation.
The first displayed map fixes the two points and the second exchanges them.
Their limits are translation and negation. In \(t=1/q\), translation sends
\(t\) to \(t/(1+ct)\), so it fixes the doubled point \(2\infty\) pointwise.
Requiring the identity on this first infinitesimal neighborhood singles out
translations inside the affine group fixing infinity.
[The pinching construction and its invariant differential](spectral_cusp_pole_and_addition.md#the-rank-two-modulus)
 · [Silverman, III.2, Proposition 2.5](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=74)

For an integral genus-one cubic the smooth point \(P\) represents the class
\([P-O]\) in \(\operatorname{Pic}^0\). Thus one degree-zero divisor class
has an elliptic sum, a nodal product, or a cuspidal sum according to the
fiber. For an effective divisor \(D=\sum_i n_iP_\delta(q_i)\) at finite
smooth marks, with \(m=\sum_i n_i\), the nodal product for \(D-mO\) is
\(\prod_i(1-\delta q_i)^{n_i}\). Subtract one and divide by \(\delta\)
before specializing. The result at the cusp is \(-\sum_i n_iq_i=-M_1\).
Regularly moving marks give the same formula with their special values.
Equivalently \(h_1=-h_0M_1\) for the marked homogeneous spectral form
\(\prod_i(v_i A-u_i B)^{n_i}\), where \(q_i=u_i/v_i\).
[Relative group law, Jin, §1.1](https://arxiv.org/pdf/1303.4327)
 · [Weighted divisor and ordinary carrier norm](../../literature/cuspidal_periods_relative_classes.md#the-spectral-cusp-and-its-boundary-class)

## One line and one quartic surface

Fix the line \(Z=X+Y\). With \(r=Z/Y\), its equation is \(r=q+1\).
Since \(Z=0\) cuts \(3O\), the line divisor \(D\) satisfies \(D\sim3O\)
on each fiber. Its homogeneous polynomial in the spectral pencil is
\[
 \mathcal H(A,B)=(1+\lambda)A^3+(\delta+2\lambda)A^2B
                  +(\delta+\lambda-1)AB^2-B^3 .
\]
This comes from \(r(1-\delta q)=q^3+\lambda q r^2\). Work on
\(1+\lambda\ne0\), where each root of \(\mathcal H(q,1)\) is finite and
both \(q\) and \(r\) are nonzero. On the smooth fibers the elliptic sum is
\(O\), even when the sum of the displayed \(q\)-values is nonzero. In
fact \(q=X/Y\) is a degree-two pencil there. Lines through \([0:0:1]\)
cut a residual pair. On the nodal branch \(\prod_i(1-\delta q_i)=1\)
and \(\sum_iq_i=-\delta\),
including intersection multiplicities. At the cusp the three roots of
\(q^3-q-1\) sum to zero. Only here in this nodal-to-cuspidal specialization
does \(q\) itself become the additive group coordinate. On the other
singular branch \(\delta^4=64\lambda\ne0\) the line still cuts a Cartier
divisor. Its interpretation as a sum of smooth points requires it to miss
the node.

In space coordinates \([z:x:y:w]\), take \(q=xy/(zw)\) and
\(r=y^4/(zw^3)\). On the ambient torus the inverse coordinates are
\[
 [1:s:(r/q^3)s^3:(r/q^4)s^4],\qquad s=x/z .
\]
The closure of each torus fiber is the translated quartic with
\(u=r/q^3,\ v=r/q^4\). The fixed line therefore gives the fixed surface
\(G=y^4-xyw^2-zw^3=0\). The original quartic has \((q,r)=(1,1)\).
This particular line selects its translates. Modulo \(G\), clearing the
Weierstrass equation on the torus gives the quintic
\[
 F_{\delta,\lambda}
 =w^2(z^2y-x^3)-(\delta+\lambda)zxy^2w-\lambda x^2y^3 .
\]
Indeed \(y^4=w^2(xy+zw)\) replaces the \(y^6\) term after clearing
denominators. The torus intersection is the product of the line divisor
with \(\mathbf G_m\), so the root lengths give the cycle multiplicities.
Explicitly, dividing the quintic by \(w^2x^3\) on \(G\) gives
\((r(1-\delta q)-q^3-\lambda qr^2)/q^3\).

The only boundary curve of \(V(G,F_{\delta,\lambda})\) is \(L=V(y,w)\).
At \(w=0\), \(G\) gives \(y=0\). At \(w\ne0\), setting \(x=0\) or
\(y=0\) in both equations leaves only the point \([0:0:0:1]\).
If \(z=0\) and \(yw\ne0\), then \(y^3=xw^2\) and the quintic restricts
to \(-(1+\lambda)x^3w^2\). This proves properness on the stated open.
The fibers are complete intersections of the same degrees, hence form a
flat family (the two equations are a regular sequence on each fiber).
Bézout leaves \(20-3\cdot4=8\) as the coefficient of \(L\). At the origin
\(F_{0,0}=w^2(z^2y-x^3)\) and \(G|_{w=0}=y^4\). Removing the factor
\(w^2\) gives the residual intersection with the cubic, the entire
translated \((3,4)\) curve.
[The original mate-to-line construction](../../literature/cuspidal_periods_relative_classes.md#an-actual-mate-gives-a-line-including-at-a-collision)

## What the residual line tells us

Along the nodal branch \(\lambda=0,\ \delta\ne0\), the residual cycle is
always \(8L\), while the first moment of the **translated part** is
\(-\delta\). The [framed third-order transverse jet](elliptic_line_carrier_restriction.md#the-full-quintic-weight-space-and-the-residual-jet)
of the generic embedded thickening on \(L\) recovers this variation.
On the carrier section, the [residual Cartier correction](elliptic_line_carrier_restriction.md#the-cartier-correction-at-the-cusp)
contributes the opposite of the moment at the spectral cusp.
Following the three quartics alone reveals a separate distinction at their common
endpoint: two paths with the same limiting Chow cycle leave embedded
lengths five and three. [Endpoint calculation](elliptic_line_endpoint_limits.md#the-flat-limit-on-the-nodal-arc)

At the cusp the quartic mate itself gives the line section after the
cubic carrier equation is used. On the fixed quartic \(G\) and its
reversed quartic family, a [finite map from the marked cusp to a plane section](elliptic_line_carrier_restriction.md#restricting-an-actual-mate-to-the-spectral-cusp)
gives the principal spectral divisor for every actual mate with entire
translated support. For a general proper CI whose entire cycle consists
of translated quartics, the equations still give the fourth power of the
normalized spectral polynomial as an ordinary norm.
Descent through the marked cusp holds for the reversed carrier family
above. The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md)
has a nonzero linear norm coefficient on an entire translated cycle,
so the ordinary norm persists beyond the descent class.
[All-pair norm](spectral_boundary_modulus.md#every-actual-pair-has-such-a-product-of-norms)

## What happens to the older elliptic marking

The axis \(\delta=0,\lambda\ne0\) is the
[earlier elliptic comparison](../../investigations/dec01-cuspidal-family/realization-and-periods.md#1-spectral-cusp-and-elliptic-comparison).
After \(\lambda=-s^4\), the change \((X/Z,Y/Z)=(s^2 x_0,s^3 y_0)\)
identifies its generic fiber with the fixed smooth \(y_0^2=x_0^3-x_0\)
used for the [elliptic double cover](../carriers/elliptic_double_inverse_construction.md).
Every fixed affine point of that curve, including its marked point of order
four, specializes to the cusp \([0:0:1]\) in the plane model. The section
\(O\) stays smooth. In the constant smooth model the old torsion persists
and the moving line becomes \(Z'=s^2X'+s^3Y'\), with limit the flex tangent.
Thus this arc has good reduction after the displayed change of model. The
old torsion and the new spectral triple have different specializations.
In the older construction the original octic also had residual inverse
support off the elliptic curve. Full inverse support and descent of a mate
on the surviving parameter locus remain open.
[Support criterion](../../results/elliptic_inverse_support.md)
 · [Weighted scaling on complex Weierstrass level covers, Bernstein–Tuffley, §2](https://arxiv.org/pdf/math/0512117)

There is also an earlier instance where the change of group law decides a
source question. For a putative \((6,16)\) pair supported solely on the fixed
quartic, with full coprime generic ordinary initial CI \((2,12)\) and
saturated movement-two first relation, its \((2,2)\) curve of normal
directions must have \(\mathcal O(1,-1)^{12}\simeq\mathcal O\). The two
rulings give a nontrivial degree-zero class. On a smooth or nodal root that
class can have finite order. A cuspidal root is excluded because
\(\mathbf G_a\) has no nonzero torsion in characteristic zero. The equations
there impose torsion on the ruling class of the root. For the spectral
cubic the desired class is instead \([D-mO]\) of the translated cycle.
[Full-root hypotheses and cuspidal exclusion](../spectral/singular_root_actual_pair_bridge.md#4-cuspidal-and-tangent-component-strata-are-empty)
