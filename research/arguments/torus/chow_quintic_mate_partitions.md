# Small multiplicity partitions for a quartic–quintic pair

**Review.** The \((2,2,1)\) and invariant-pair exclusions were independently
reconstructed by the correctness and algebraic-geometry reviewers during
the November 23 first-moment synthesis. This is bounded degree coverage,
not a proof of UM1 in arbitrary degree. In fact
[R-0089](../../results/quartic_quintic_nonzero_first_moment.md) realizes
partition \((3,2)\) in characteristic zero with \(M_1=1\),
refuting UM1 while leaving the sole-support problem open.

Over an algebraically closed field, let \(Z=V(F_4,G_5)\) be a proper
homogeneous CI whose entire cycle consists of translated quartics with
nonzero parameters. Group equal components, so distinct components have
pairwise distinct parameter pairs. The total multiplicity is five.

## 1. There is no invariant pair, in any characteristic

Invariant ideals have eigenform generators of degrees four and five.
The missing middle vertices force pure powers of \(x_1\) and \(x_2\)
in different generators. The weight pairs are consequently \((4,15)\)
or \((12,5)\), for weights \((0,1,3,4)\).
Every degree-five weight-fifteen monomial is one of
\[
                x_2^5,\quad x_1x_2^2x_3^2,\quad x_0x_2x_3^3.
\]
Thus that quintic is divisible by \(x_2\). In the reversed case it is
divisible by \(x_1\). Properness makes the intersection of this plane
factor with the quartic a nonempty plane curve. No translated quartic
lies in a plane, contradicting the entire-cycle hypothesis.

## 2. Partition \((2,2,1)\) is empty, in any characteristic

Let \(Y\) be the union of the three distinct reduced components and
\(D\) the union of the two doubled ones. Linkage makes \(D\) residual
to \(Y\), and gives \(p_a(Y)=p_a(D)+10\).
Write \(e=[u_1=u_2]\), \(f=[h_1=h_2]\), \(g=[\eta_1=\eta_2]\),
where \(h_i=v_i^2/u_i^3\) and \(\eta_i=u_i^2/v_i\).
The [two-component calculation](chow_moment_residual_speciality.md#4-the-exact-two-double-residual-in-degree-one)
gives
\[
 p_a(D)=5+e+f,\qquad h^1(\mathcal O_D(1))=e+f+g.
\]
For three distinct translates each endpoint delta invariant is in
\(\{7,9,12\}\), by the
[three-branch evaluation calculation](chow_moment_residual_speciality.md#5-one-tripled-component-in-every-degree-in-characteristic-zero).
These ranks use only the basis lists \((1,u,v)\), \((1,u,u^2)\),
and \((1,v,v^2)\), so remain valid in every characteristic.
Thus \(p_a(Y)=\delta_0+\delta_\infty-2\).

If \(e+f=0\), the required genus fifteen is impossible. If \(e+f=1\),
genus sixteen forces endpoint deltas \((9,9)\); both the \(u_i\)'s
and the \(h_i\)'s are then pairwise distinct, a contradiction.
If \(e=f=1\), distinctness is impossible in characteristic two. Otherwise
\(v_2=-v_1\), so \(g=0\). Genus seventeen forces deltas \((12,7)\)
or \((7,12)\), hence all three components lie on a common eigen-cubic.
Its linear multiples give \(\dim(I_Y)_4\ge4\). But the
[exact linkage source identity](chow_moment_residual_speciality.md#1-a-low-degree-symmetry-criterion-from-linkage)
gives \(\dim(I_Y)_4=1+h^1(\mathcal O_D(1))=3\), again a contradiction.

### Single double and triple partitions in every characteristic

The partitions \((2,1,1,1)\) and \((3,1,1)\) are also empty in every
characteristic. The extension concerns this bidegree, not the all-degree
one-triple theorem.

First, every actual \(F_4\) is irreducible: a factor \(P\) gives a proper
subpair \((P,G_5)\) with an entire translated cycle, hence
\(4\mid5\deg P\) and \(\deg P=4\). For one double the residual is the
smooth quartic itself. Its \(H^1(\mathcal O_C(1))\) vanishes, so the
all-characteristic linkage criterion makes \(F_4\) an eigenform.
The regular-initial-sequence construction then gives a proper invariant
pair with the same cycle, contradicting Section 1. That construction is
characteristic-free; its usual characteristic-zero qualification concerns
the subsequent moment consequence.

For one triple, let \(\mathcal O_{\mathbf P^1}(\ell)\) be the nilideal
of the residual double. The [conormal splitting](../../results/quartic_conormal_characteristic_jump.md)
gives \(\ell\ge-7\) outside characteristic two and \(\ell\ge-8\)
in characteristic two. If \(\ell\ge-5\), the same cohomology argument
applies. If \(\ell=-6\), linkage requires reduced-support genus fifteen,
excluded by the endpoint table above. If \(\ell=-7\), the
[irreducible-extreme argument](chow_moment_residual_speciality.md#5-one-tripled-component-in-every-degree-in-characteristic-zero)
is characteristic-free: genus sixteen forces the two affine parameter
relations; their nonzero intercepts give the irreducible extreme quartics
\(E_4,E_{12}\). Their proper invariant initial pair contradicts Section 1.

The additional case \(\ell=-8\) requires genus seventeen, hence endpoint
deltas \((7,12)\) or \((12,7)\). The three curves lie on a common
eigen-cubic \(H\). Thus \(HS_1\subseteq(I_Y)_4\) has dimension four.
The nilideal sequence twisted by one gives
\[
h^1(\mathcal O_R(1))\le h^1(\mathcal O_{\mathbf P^1}(-4))=3.
\]
The exact linkage identity gives \(\dim(I_Y)_4\le4\), so
\((I_Y)_4=HS_1\), contradicting irreducibility of \(F_4\).

This bounded extension was independently reconstructed by the correctness
and generalizations reviewers during the renewed November 23 reassessment.

## 3. The characteristic-zero frontier

Every actual \(F_4\) is irreducible: any factor \(P\) gives the proper
subpair \((P,G_5)\) with only translated components, so
\(4\mid5\deg P\), and necessarily \(\deg P=4\).
A reduced fundamental cycle (partition \((1,1,1,1,1)\)) forces the
unmixed CI ideal to be reduced and invariant, impossible by Section 1.
The single-double and single-triple exclusions above apply in every
characteristic.
Sole partition \((5)\) is excluded by the
[quartic-carrier theorem](../../results/quartic_carrier_exclusion.md).

The preceding exclusions leave only \((4,1)\) and \((3,2)\).
Partition \((3,2)\) is nonempty by R-0089, whose two supported
curves have opposite marks and unequal weights. Partition \((4,1)\)
is not settled by the arguments in this file. The [complete cycle-image classification](quartic_quintic_cycle_classification.md) combines liaison, balanced conormal rigidity and the local Cartier parity at an \(A_7\) point to exclude it. No sole-supported
realization follows from the \((3,2)\) example.

The later [quartic three-support theorem](quartic_three_support_vanishing.md)
gives a proper invariant limit of the same degree type for every actual
quartic source with at least three supports in characteristic zero.
In type \((4,5)\), Section 1 then excludes those sources directly.
The [quartic carrier reduction](two_support_quartic_source_reduction.md)
gives the possible two-support carrier forms. Restricting the quintic
to the residual conics excludes the entire exact one-character case.
The surviving pair of supports has common \(U,h\) and opposite spectral
marks. On a used quadric of a two-character carrier, the residual
quartic must meet an endpoint or have singular carrier contact on the
heavier component. Every realizing \((4,5)\) quartic has five singular
torus contacts on its heavier curve. Its entire translated mates have
degrees \(5j\) and weights \((3j,2j)\). The retained exceptional quartic
pencils through the same two curves have degrees \(4j\) for their mates
and weights \((2j,2j)\), with \(j\ge1\) in each family.
[Residual sections](two_support_residual_conics.md) · [Realizing quartics and their contacts](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber) · [The two mate systems](two_support_overlap_quadric_residual.md#all-mate-degrees-on-the-explicit-fixed-quartic)

## 4. Recovering the paired arrangement from the spectrum

The established characteristic-zero reduction leaves two candidate profiles
\((r,s)=(3,2),(4,1)\), with the heavier component listed first. [R-0118](../../results/quartic_quintic_cycle_image.md) eliminates
\((4,1)\), leaving precisely the realized \((3,2)\) orbit. The two-profile
formulas below retain the previously established necessary bound and
distinguish it from the stronger exact image. The common
\(U,h\) conditions give homogeneous paired factors \([w:u:v]\) and
\([w:u:-v]\), with \(wuv\ne0\). Thus the arrangement Chow form and the
binary spectrum are
\[
 \mathcal C(X,Y,Z)=(wX+uY+vZ)^r(wX+uY-vZ)^s,\qquad
 H(A,B)=(vA-uB)^r(vA+uB)^s
\]
up to their respective nonzero scalars. The distinct multiplicities
identify the heavier spectral mark \([u:v]\) from \(H\). For that mark,
the paired arrangements are parametrized by the single free nonzero
coordinate \(w/v\). Equivalently, on the chart \(w=1\), prescribing the
heavier slope \(c=u/v\) leaves the common \(U=u/w\in k^\times\) free
and fixes \(V=v/w=U/c\). The free scale is the common ambient diagonal
action that preserves the quadric pencil parameters. These formulas
recover cycle multiplicities and the paired support. The [scheme fiber](full_chow_scheme_fibers.md#exact-classification-by-generic-ideals-and-finite-quotients)
depends on the generic transverse ideals as well.

All paired arrangements of profile \((3,2)\) occur. The simultaneous
ambient diagonal action on the example of R-0089 takes its pair of
factors \([1:1:1],[1:1:-1]\) to any prescribed interior pair of the
displayed form, carrying both equations and their multiplicities along.
R-0118 excludes the \((4,1)\) orbit. [Explicit pair and cycle
calculation](../../results/quartic_quintic_nonzero_first_moment.md#proof)

Within the realized \((3,2)\) arrangement, the intrinsic torus action
\((z,x,y,w)\mapsto(z,\rho x,\rho^3y,\rho^4w)\) preserves both supported
curves and carries the pair of R-0089 to other embedded ideals with the
same weighted cycle. The three terms in the quartic have weights
\(3,8,13\), and the quintic has weights \(5,10,15\). Equality of two
such ideals forces the one-dimensional quartic-generator spaces to
agree, so the ratio of their parameters has fifth power one. For such
a ratio both generators agree up to scalar. This orbit exhausts the
fixed arrangement's proper-CI ideal fiber. Linking out the reduced
support recovers the quartic and then the quintic modulo that quartic.
In characteristic zero the fiber is a smooth \(\mathbf G_m\), and the
pullback over the reduced two-dimensional Chow orbit is its product
with that orbit. [Fixed-cycle fiber and both forgetful maps](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)

For the fixed quintic in R-0089, the Picard group of a residual plane
cubic gives the weight ratio \(3:2\) and determines the mate system in
every degree. The same ratio holds on every quintic generator \(G+LF\)
of that ideal in characteristic different from two by contact at the
shared endpoints. [Plane cubic proof](quintic_mate_plane_cubic.md)
· [Endpoint contact proof](quintic_endpoint_contact.md)

### Projective closures and the spectral diagonal

In the ternary Chow coefficient space, the closure of each candidate
orbit is a degree-five Veronese surface up to a diagonal projective
change of coordinates. To see this, put \(J=wX+uY\) and expand
\((J+vZ)^r(J-vZ)^s\). The coefficients of \(J^{5-j}(vZ)^j\), in
order \(j=0,\ldots,5\), are
\[
 \begin{array}{c|rrrrrr}
 (r,s)&0&1&2&3&4&5\\\hline
 (3,2)&1&1&-2&-2&1&1\\
 (4,1)&1&3&2&-2&-3&-1.
 \end{array}
\]
After expanding \(J^{5-j}\), each coefficient is a nonzero scalar
multiple of the corresponding degree-five monomial in \(w,u,v\).
Hence the map extends from the open parameter torus to the full
projective plane as the stated embedding. Setting \(X=0\) gives the
analogous rational normal quintic parametrized by \([u:v]\) in the
binary coefficient space. Its only boundary points outside the spectral
orbit are \([A^5]\) and \([B^5]\). In particular the characteristic-zero
spectral closure of the actual \((4,5)\) locus misses the entire
interior one-mark diagonal \([(A-qB)^5]\), \(q\ne0\).

The exclusion can also be read from two homogeneous coefficients. Write
\(H=h_0A^5+h_1A^4B+h_2A^3B^2+\cdots\). The first two power sums on
the finite chart satisfy \(M_1=(r-s)c\) and \(M_2=5c^2\), where
\(c=u/v\). Since \(M_1=-h_1/h_0\) and
\(M_2=M_1^2-2h_2/h_0\), the two profiles lie respectively on
\[
 2h_1^2+h_0h_2=0,\qquad -2h_1^2+9h_0h_2=0.
\]
The product of these equations vanishes on the closure of the actual
spectral image by the earlier accepted reduction. By R-0118, the first equation alone, \(2h_1^2+h_0h_2=0\), holds throughout
that closure, since only the \((3,2)\) orbit is realized. At \((A-qB)^5\) the factors are \(60q^2\) and
\(40q^2\), respectively, in the monic frame.

### The two spectral divisors on the marked cusp

Let \(P(c)\) denote the smooth point of the spectral cusp with additive
coordinate \(c\), and let \(O=P(0)\). The reduced spectral pair has
\([P(c)+P(-c)-2O]=0\) in the additive Picard group. Equivalently the
line through the opposite pair also passes through \(O\) in the plane
cubic model. The weighted divisor of either profile has class
\[
 [rP(c)+sP(-c)-5O]=(r-s)c,
\]
with the additive coordinate chosen so that \([P(c)-O]\) maps to \(c\).
On the formal \((4,1)\) profile this would give \(3c\). On the actual
characteristic-zero locus only \((3,2)\) occurs, so \(M_1=-h_1/h_0=c\)
recovers the heavier mark and the full spectrum \(3[c]+2[-c]\).
The full Chow cycle still depends on the common scale \(w/v\), and its
proper CI ideals on a further parameter \(\lambda\in k^\times\).
[Spectral Abel class](spectral_cusp_pole_and_addition.md#the-marked-slope-line-and-its-divisor-class)
· [The two forgetful maps](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)
