# First-moment vanishing for quartic generators with three supports

**Independent reconstruction (November 30, 2026).** A distinct reviewer
reconstructed the full quartic weight table, factor and quadric reductions,
all three-support equation-space cases and coordinate reversal. This covers
the statement for every \(b\ge4\) and arbitrary positive multiplicities.
Two independent checks on December 1 verified the shorter
extreme-component argument below. The regular-initial-sequence and
quadric-carrier inputs retain their existing review scopes.

## Statement and homogeneous setup

Work over an algebraically closed field of characteristic zero, with ambient
coordinates \([z:x:y:w]\). Let \((F_4,G_b)\), \(b\ge4\), be a proper
homogeneous complete intersection whose entire fundamental cycle is
\[
 [V(F_4,G_b)]=\sum_i n_i[C_i],\qquad
 C_i=[w_i s^4:w_i s^3t:u_i st^3:v_i t^4],\qquad w_iu_iv_i\ne0.
\]
The residual homogeneous Chow marks are \([w_i:u_i:v_i]\). If at least
three are distinct, at least one full intrinsic torus limit is a proper CI
of the same degree type with the same entire cycle. In particular the
first spectral coefficient \(h_1\) of \(\prod_i(v_iA-u_iB)^{n_i}\) vanishes.

For the proof use the interior ratios \(U_i=u_i/w_i\), \(V_i=v_i/w_i\),
without choosing homogeneous representatives globally. Then
\(C_i=[s^4:s^3t:U_i st^3:V_i t^4]\), and the assertion is
\(M_1=\sum_i n_iU_i/V_i=0\). Only three reduced supports are used in the
equation-space calculation; the conclusion concerns the entire original cycle.

## Actual factors and spectral separation

An irreducible extreme intrinsic-weight component of the smaller
generator gives a [proper invariant initial CI with the same cycle](chow_realization_moment_separation.md#3-cycle-preserving-regular-initial-sequences).
On the smooth quadric \(Q_q=V(xy-qzw)\), the
[divisor-class calculation](fixed_carrier_chow_arrangements.md#comparison-with-the-fixed-smooth-quadric)
excludes an entire translated cycle. All translates have ruling class \((1,3)\),
up to interchanging rulings, while a degree-\(b\) section cuts \((b,b)\).

Every positive-degree factor \(H\) of \(F_4\) gives a proper subpair
\((H,G_b)\) whose positive cycle is a subcycle of the entire translated
cycle. A linear factor is impossible because each translated quartic is
nonplanar. A quadratic factor containing one is its unique smooth containing
quadric \(Q_q\): restriction of quadratic monomials has only one repeated
intrinsic weight, giving \(xy-(U/V)zw\). The quadric input excludes that
factor as well. Every reducible quartic has a factor of degree one or two,
so the actual \(F_4\) is irreducible.

Choose three distinct supports and call their reduced union \(Y\). Their
\(q_i=U_i/V_i\) are pairwise distinct. Otherwise two lie on one \(Q_q\),
with total ruling class \((2,6)\), which a nonzero quartic restriction of
class \((4,4)\) cannot contain. Thus \(Q_q\mid F_4\), already excluded.
This uses actual containment and does not assume a reduced CI.

## Quartic weight spaces

Use intrinsic weights \((0,1,3,4)\). After removing the common longitudinal
monomial from restriction to \(C_{U,V}\), the complete table is:

| Weight | Quartic monomials | Evaluation values |
|---:|---|---|
| 0 | \(z^4\) | \(1\) |
| 1 | \(z^3x\) | \(1\) |
| 2 | \(z^2x^2\) | \(1\) |
| 3 | \(zx^3,z^3y\) | \(1,U\) |
| 4 | \(x^4,z^2xy,z^3w\) | \(1,U,V\) |
| 5 | \(zx^2y,z^2xw\) | \(U,V\) |
| 6 | \(x^3y,zx^2w,z^2y^2\) | \(U,V,U^2\) |
| 7 | \(x^3w,zxy^2,z^2yw\) | \(V,U^2,UV\) |
| 8 | \(x^2y^2,zxyw,z^2w^2\) | \(U^2,UV,V^2\) |
| 9 | \(x^2yw,zy^3,zxw^2\) | \(UV,U^3,V^2\) |
| 10 | \(xy^3,x^2w^2,zy^2w\) | \(U^3,V^2,U^2V\) |
| 11 | \(xy^2w,zyw^2\) | \(U^2V,UV^2\) |
| 12 | \(y^4,xyw^2,zw^3\) | \(U^4,UV^2,V^3\) |
| 13 | \(y^3w,xw^3\) | \(U^3V,V^3\) |
| 14 | \(y^2w^2\) | \(U^2V^2\) |
| 15 | \(yw^3\) | \(UV^3\) |
| 16 | \(w^4\) | \(V^4\) |

The space \((I_Y)_4\) is the direct sum of these evaluation kernels on
the three marked supports. Sign parity is weight parity. Singleton lists
have no kernel. Distinct \(q_i\) exclude kernels at weights 5 and 11,
and the weight-8 kernel is zero by Vandermonde.

Put \(\eta=U^2/V\), \(h=V^2/U^3\). The cubic weight table gives a common
eigen cubic precisely when one of \(U,\eta,h\) is constant, since common
\(q\) is excluded. Two of these three characters cannot both be constant
on three distinct supports. Coordinate reversal
\((z,x,y,w)\mapsto(w,y,x,z)\) sends
\[
 (U,V)\mapsto(h,V^3/U^4),\qquad q\mapsto q,\qquad
 \eta\mapsto\eta^{-1},
\]
and interchanges quartic weights \(k\) and \(16-k\).

## No common eigen cubic

Assume \(U,\eta,h\) are each nonconstant on the triple. The only possible
weights are \(4,6,7\) and their reversals. Every nonzero equation at these
weights is irreducible. In weight 4 the first and last coefficients must
be nonzero, since omitting either forces common \(q\) or common \(U\).
For weights 6 and 7, omitting any coefficient makes the ratio of the
remaining evaluation characters constant. Those ratios, up to inversion,
are \(q,U,\eta\). Thus all three coefficients are nonzero.

In each of these three weights the equation is linear in \(w\), with
coprime coefficient and constant term as polynomials in \(z,x,y\). In
weight 4 the constant term has a nonzero \(x^4\) term and the coefficient
is a multiple of \(z^3\). In weight 6 the coefficient is a multiple of
\(zx^2\) and neither \(z\) nor \(x\) divides the constant term. In weight 7
the constant term is a multiple of \(zxy^2\), and none of \(z,x,y\) divides
the coefficient. Gauss's lemma and coordinate reversal give the assertion
in all six weights. Both extreme components of the actual quartic are
therefore irreducible, and both full limits are proper CIs.

### What an odd weight says about the arrangement

The old comparison of the weight-space kernels also has a geometric
meaning beyond existence of the limit. In the same no-common-cubic
case, a weight-seven equation places the marks on the smooth conic
\(u^2=v(\alpha w+\beta u)\), with \(\alpha\beta\ne0\). On the interior
it is parametrized by \(U\), with \(V=U^2/(\alpha+\beta U)\).
Here at least three marks give distinct \(U\): a repeated \(U\)
on the conic would repeat the whole mark. Writing \(E=\alpha+\beta U\),
the restrictions of the weight-four, six and ten systems become,
after common nonzero row factors, the three bases
\[
 (E,UE,U^2),\qquad (E,U,UE),\qquad (E^2,U,UE)
\]
of the complete quadratic system on that parameter line. Thus those
weights have no equation through three of the marks. For weight nine
the evaluation coordinates on the same marks are
\((1,\eta,V/U)\). Their image is a smooth conic given by
\(\eta(\beta V/U-1)=-\alpha\), so a line cannot contain three of them.
Only weight twelve can accompany weight seven. Reversal gives the
dual conclusion for weight nine. This describes which directions
the quartic carrier itself can move in over fixed supports and gives
an arrangement-level interpretation of the weight test.

## A common eigen cubic

If \(\eta=e\) is constant, the \(U_i\) are distinct and \(V_i=U_i^2/e\).
The table gives exactly \(zH,xH,yH,wH\) at weights 6,7,9,10, where
\(H=zy^2-e x^2w\). Other three-term lists reduce, after nonzero row
scaling, to \((1,U,U^2)\); the remaining lists have full rank. Hence
\((I_Y)_4=HS_1\), incompatible with the irreducible actual quartic.

If \(U=U_0\) is constant, the three \(V_i\) are distinct. The table gives
\(HS_1\), with \(H=z^2y-U_0x^3\), and possibly one weight-12 equation
\[
 E_{12}=a_0y^4+a_1xyw^2+a_2zw^3.
\]
There are no others: weights 8,9,10 give Vandermonde lists in \(V\),
and the remaining weights are already accounted for. If \(E_{12}\)
exists, \(a_2\ne0\), since otherwise a degree-two polynomial would
vanish at three distinct \(V_i\). Also \(a_0\ne0\): the cubic
\(a_2V^3+a_1U_0V^2+a_0U_0^4\) has three nonzero roots. Therefore
\(E_{12}\) is primitive and linear in \(z\), with coefficient \(a_2w^3\)
coprime to \(a_0y^4+a_1xyw^2\), and is irreducible. The actual quartic
must use it, since otherwise it lies in \(HS_1\). Its highest weight is
12, while \(HS_1\) has weights at most 7. The irreducible-extreme input
applies. Constant \(h\) is the reversed argument. This completes the proof.

## Consequences and remaining scope

Every entire translated cycle of a \((4,b)\) pair with multiplicities at
most two satisfies UM1: its total multiplicity is \(b\), so for \(b\ge5\)
it has at least \(\lceil b/2\rceil\ge3\) distinct supports. For \(b=4\)
use the [existing full quartic-pair theorem](chow_realization_moment_separation.md#5-quartic-pencils-with-at-least-two-distinct-supports)
and its inherited diagonal exclusion. In particular the three-double
\((4,6)\) profile is covered without a calculation of its degree-six
marked jet target; no cyclicity assertion about that target is required.

For arbitrary multiplicities, a possible failure among \((4,b)\), \(b\ge5\),
has at most two supports. Sole support is already excluded by
[R-0001](../../results/quartic_carrier_exclusion.md): the actual quartic
is integral by the factor argument, and the theorem excludes every
positive-degree mate for this quartic embedding and its projective
equivalents. Thus a remaining candidate has exactly two distinct paired
supports, with distinct spectral marks. No such source or nonzero moment
is asserted to exist, and the argument makes no higher-degree claim.

The [five-mark conic and graph account](five_mark_graph_ideals.md) interprets this same weight table in the two quartic-net planes, proves the low-degree common-graph divisibility test, and retains the sixth-point ambiguity of the two conics.
