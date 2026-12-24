# A general fixed quadric residual excludes every normal lift

Over C, fix the rational quartic C on its unique smooth quadric Q, and
a>=5. In the complete system |O_Q(a-1,a-3)| there is a nonempty Zariski
open of smooth residual curves R with reduced attachment D=R|_C such
that **no normal integral degree-a lift of C+R has a sole-support mate
for C**. Unlike exclusion on a general lift of each fixed R, this
excludes even exceptional normal lifts over a general R.

## Finite weighted divisor-class test

Restrict to smooth R transverse to C; D consists of N=4a-6 distinct
points. The [exact reduced-attachment calculation](fixed_quadric_symbolic_growth.md#visible-smooth-contacts-and-reduced-attachment)
identifies the local marked singularity with XY=q^{k_i}. Every k_i is
finite by normality, and is the local Cartier index of C, including
k_i=1 at smooth points. C is Q-Cartier globally (there are no other
singularities along C). The negative Milnor index at such a point is
k_i-1. By the [projective negative Milnor-index budget R-0121](../../results/projective_milnor_negative_index_budget.md),
which allows arbitrary isolated singularities elsewhere,
\[
 \sum_i(k_i-1)\le (2a^3-6a^2+7a-3)/3.
\]
Alternatively the weaker [Huh polar degree bound](https://arxiv.org/pdf/1210.2690)
on the total Milnor number gives (a-1)^3. Either suffices for
finiteness of the possible ordered index tuples for each fixed degree.

If a mate exists, [R-0113](../../results/normal_carrier_hodge_and_exact_index.md)
gives the minimum multiplicity m=lcm(k_i), d=4m/a integral, and
mC~dH_S. Restrict its Cartier cut to R using the symbolic period.
With weights w_i=m/k_i,
\[
 \mathcal O_R\big(\sum_i w_i p_i\big)\simeq \mathcal O_R(d).
\]
The degree equality is necessary (sum 1/k_i=8-16/a). At least one
k_i=1 because the two first-derivative sections have degree N-1
and cannot both vanish on all of D. They cannot all equal one
by the degree equality. Thus some two weights differ. This is
a finite list of weighted divisor-class conditions on the residual
curve; no realization of all local singularities is presumed.

## Why every unequal weighting is exceptional

The restriction map
H^0(Q,O_Q(a-1,a-3)) -> H^0(C,O_C(N)) is onto because
H^1(Q,O_Q(a-2,a-6))=0.
Order all distinct contacts on the smooth transverse residual open.
Before requiring smoothness, the resulting incidence is an affine
bundle over the ordered configuration of N distinct points on C:
the linear projection on the nonzero binary-form lines has affine
fibers. It is irreducible; its nonempty smooth-curve open is
irreducible and finite over the unordered residual open.

For a fixed tuple satisfying degree equality, the displayed
line-bundle relation is closed in this ordered cover: the degree-zero
difference line bundle has a section exactly when it is trivial,
and h^0 is upper semicontinuous in the smooth proper family.
If the closed locus were everything, transpose labels with
w_i!=w_j and divide the two identities. It would give
\[
 (w_i-w_j)[p_i-p_j]=0.
\]
in every corresponding Jacobian.

Choose a smooth R tangent to C at a single point with intersection
multiplicity two, with the other contacts transverse. The restriction
map just proved permits the desired binary form. More explicitly,
the system imposing the double contact is free off that point
(use the square of a (1,1) section vanishing there but not at a given
other point, multiplied by a section of (a-3,a-5)). It admits a
nonzero derivative normal to C at the contact because O_Q(a-1,a-3)
separates second jets. Bertini and restriction surjectivity give the
required smooth member. This construction varies the residual
and its contact divisor, not just lifts of a single fixed section.
Split the double root in a small smooth family, ordering the two
points after finite base change. The section [p_i-p_j] of the
relative Jacobian tends to zero. Fixed positive order torsion in
a smooth complex Jacobian family is finite etale, so a torsion
section specializing to zero must be zero on the connected
nearby family. But R has genus (a-2)(a-4)>0 and two distinct
points cannot be linearly equivalent (a degree-one map to P1
would force genus zero). Contradiction.

Each unequal tuple therefore cuts a proper closed subset of the
irreducible ordered cover. Its image is closed and proper since
the cover is finite and dominant. The finite union of such images
is still proper. Its complement is the asserted nonempty open,
on which every normal lift is excluded for every mate degree.

## Consequence and boundary

The restriction on R is geometric (a weighted Jacobian relation),
not merely the numerical Hodge equality. It restricts the possible
sections of a hypothetical normal carrier; for any specified carrier
the R-0113 equality remains sufficient, and the divisor-class test
is a consequence rather than a second independent lifting gate.
For special residuals one must still ask which index tuples can
actually occur and whether the slope hits the target. Singular or
nonreduced R, tangencies, multiple-C sections, and nonnormal lifts
are outside this dense-open theorem. The earlier [weighted open
theorem](../curve/normalization_residual_capacity.md#weighted-fixed-quadric-residuals-arbitrary-effective-fixed-divisors)
covers general lifts for every fixed effective residual under its
different hypotheses, and is not superseded. This is a restriction
on one normal-carrier sector, not an unrestricted STCI exclusion.
Source: December 18, 2026 STCI-fixed-residual-growth.tex, final section;
no priority claim.

## Punctured ruling torsion and balanced correspondences (source comparison)

**December 23 chat, source fragments recovered in the December 24
follow-up review.** These are retrieval leads, not additional exclusions.
Write \(A\) for the smooth integral residual of class \((a-1,a-3)\),
\(U,V\) for its two restricted ruling classes (degrees \(a-3,a-1\)),
\(H=U+V\), and \(S=U+3V=C|_A\). In additive Picard notation the reported
degree-zero class is
\[
 \eta=(a-1)U-(a-3)V=(2a-3)H-(a-2)S.
\]
On \(A^\circ=A\setminus\operatorname{Supp}(S)\), the attachment class
\(S\) vanishes, and a sole-support degree-\(b\) mate trivializes \(bH\).
The reported order bound on \(A^\circ\) is therefore a divisor of
\(b/\gcd(b,2a-3)\). This is not a bound on the torsion order in
\(\operatorname{Pic}^0(A)\): the kernel of restriction to the punctured
curve consists of classes of divisors supported on the deleted points.
Even a degree-zero multiple of \(\eta\) in that kernel need not vanish
on \(A\). The weighted complete-curve relation above uses actual local
indices and the specific attachment divisor; it is not a consequence
of the punctured order bound alone. In particular the collision proof
above for fixed torsion sections cannot be applied to this punctured
class without an extension argument. No such argument or general lift
to \(\operatorname{Aut}(\mathbf P^1)\) was recovered.

A separate balanced comparison in the chat concerns a smooth integral
curve \(Y\subset\mathbf P^1\times\mathbf P^1\) of type \((r,r)\), \(r\ge2\),
with ruling bundles \(P,Q\). At the asserted torsion order \(r\), the
source route was \(P^r\simeq Q^r=L\), \(h^0(Y,L)=2r\), and comparison of
the two \((r+1)\)-dimensional pullbacks of ruling polynomial sections
inside \(H^0(Y,L)\). It reports a common degree-\(r\) composite of the
projections, unique up to an automorphism of its target: the
intersection of the spaces is to supply its pencil. To use this route,
one must establish that the intersection is exactly a base-point-free
pencil, with degree exactly \(r\) on each ruling. A common divisor of
the sections on a ruling could otherwise lower the degree. The
fragment did not retain the full proof of existence, uniqueness,
minimum possible torsion order, or the higher-order case. The
unbalanced actual residual \(A\) is not a balanced correspondence.

**Literature comparison.** Pakovich, *On intersections of function
fields*, [arXiv:2603.29609v2](https://arxiv.org/abs/2603.29609),
[author PDF](https://pakovich.github.io/oi.pdf), §2.2, Lemmas 2.1–2.2,
studies exactly the common-function-field problem for maps of compact
Riemann surfaces. Under the hypotheses that the two pullback fields
generate the whole function field and their intersection has index
equal to the product of the two map degrees, Lemma 2.2 identifies the
configuration as a good fiber-product solution. The individual
degrees in that product are the projection degrees here. The
generation hypothesis holds for an embedded smooth \((r,r)\) curve;
the index hypothesis is the minimal common-composite degree condition,
not a consequence of the torsion premise in the cited lemma.
Theorem 2.7 gives further classification when one covering is Galois
of degree at least two; no such hypothesis follows for arbitrary
ruling projections. Pakovich's introduction also points to Accola,
*On Castelnuovo–Severi inequality*, Kodai Math. J. 29 (2006),
299–317, and commuting correspondences. Thus the common-composite
part should be treated using the existing field-intersection theory
once its degree hypothesis is established, not as new theory.
The unresolved step in the recovered route is the passage from
ruling torsion to that hypothesis, especially for higher torsion
orders and punctured residuals. The
[residual inverse geometry](anticanonical_residual_inverse_geometry.md)
and [quadric ruling argument](quadric_rulings_and_nodal_carriers.md)
have different hypotheses and do not supply that step.
