# Complete-intersection schemes over cubic and quartic spectra

Work over an algebraically closed field of characteristic zero. The entire
cycle must be a sum of the translated quartics
\(C_{[w:u:v]}=[ws^4:ws^3t:ust^3:vt^4]\), with \(wuv\ne0\).
We classify actual embedded homogeneous CI schemes, with fixed ambient
coordinates, for total multiplicity \(m\le4\). The classification is of
geometric points; an additional scheme-level statement is proved only
for the explicitly specified invariant quartic source below.

The spectral form remains homogeneous:
\[
 [\mathcal H(A,B)]=[\prod_i(v_iA-u_iB)^{n_i}],\qquad \sum_i n_i=m.
\]
Its leading and constant coefficients are nonzero. For the coefficient
calculations write \(\mathcal H/h_0=A^m+c_1A^{m-1}B+\cdots+c_mB^m\),
where \(c_j=h_j/h_0\) are well-defined ratios on this open. Residual
marks remain homogeneous throughout. The [general recognition theorem](chow_fiber_ci_recognition.md)
applies to specified lifts in arbitrary degrees.

## Why these are complete low-degree classifications

No plane contains a translated quartic. If a quadratic form contains one,
it is its unique smooth carrier quadric
\(Q_{[u:v]}=V(vx_1x_2-ux_0x_3)\), up to scalar. Thus a CI with a
quadratic generator and entire translated cycle would have every support
quartic on this same quadric. They all have the same unequal ruling class
\((1,3)\), after choosing the rulings consistently. A degree-\(b\) mate
cuts a divisor of class \((b,b)\), which cannot be a positive sum of
these classes. This excludes degree one or two for either generator.

Since \(ab=4m\), it follows that:

| Total translated multiplicity | Possible CI types |
| --- | --- |
| \(m=1,2\) | None |
| \(m=3\) | Only \((3,4)\) |
| \(m=4\) | Only \((4,4)\) |

Consequently the descriptions below classify **every homogeneous CI** in
these full-Chow and spectral fibers, not just CIs of a preferred type.
The argument does not assume that an arbitrary thickening on a quadric
has that quadric as an equation.

## Cubic spectra: two families and unique schemes over each full cycle

Let
\[
 \mathcal H/h_0=A^3+c_1A^2B+c_2AB^2+c_3B^3,\qquad c_3\ne0.
\]
There are no CI schemes if \(c_1\ne0\). If \(c_1=0\), fix its
homogeneous spectral marks \([u_i:v_i]\) with their multiplicities.
All actual schemes are the following two families, with \(\rho\in k^\times\):

**First family.** Full factors and generators are
\[
 [w_i:u_i:v_i]=[\rho u_i:u_i:v_i],
\]
\[
 F=\rho x_0^2x_2-x_1^3,\qquad
 G=x_2^4+\rho^{-1}c_2x_1x_2x_3^2+
                         \rho^{-1}c_3x_0x_3^3.
 \tag{LC1}
\]
**Second family.** They are
\[
 [w_i':u_i':v_i']=[\rho u_i^3:u_iv_i^2:v_i^3],
\]
\[
 F=\rho x_2^3-x_1x_3^2,\qquad
 G=x_1^4+\rho c_2x_0^2x_1x_2+\rho c_3x_0^3x_3.
 \tag{LC2}
\]
The factors in (LC2) are homogeneous of degree three in each chosen
spectral representative and have spectral mark \([u_i:v_i]\).
The two families are related by simultaneous coordinate reversal;
they remain distinct as embedded schemes in fixed coordinates.

Each full cycle appearing in (LC1) or (LC2) has **exactly one actual CI
scheme**; every other full cycle in the same spectral fiber has none.
Thus the geometric schemes over any centered cubic spectrum are
parametrized without repetition by \(\mathbf G_m\sqcup\mathbf G_m\).
Repeated spectral roots of type \((2,1)\) are included.

**Completeness and uniqueness.** The existing
[(3,4) cycle classification](chow_realization_moment_separation.md#4-the-cubicquartic-case)
gives exactly the two constant-character families with \(M_1=0\),
and constructs (LC1); reversal gives (LC2). It proves properness,
boundary exclusion and the specified generic multiplicities. Substituting
(LC1) on a residual factor gives the linear condition \(w=\rho u\)
and the remaining equation \(u(u^3+c_2uv^2+c_3v^3)=0\), which verifies
the displayed coefficient convention.

For completeness at the **scheme** level, the same source decomposes all
containing cubic spaces into torus weights. A centered multiset of three
nonzero spectral values has at least two distinct values and cannot be
contained in \(\{q,-q\}\). Therefore on the first family only the
weight-three cubic survives, and on the second only the weight-nine
cubic survives. The containing cubic is unique and irreducible. The two
families are disjoint by the same \(\{q,-q\}\) argument.

Fix this cubic surface \(S_F\) and two quartic mates giving the same
entire cycle. Its singular locus is in the coordinate boundary: on the
dense torus the binomial cubic is smooth. Pull both Cartier divisors to
the finite projective normalization of \(S_F\). At the generic points of
the translated curves the surface is smooth, so their valuations are the
prescribed equal cycle multiplicities. Neither divisor has a boundary
component, since the entire CI cycle consists of translated quartics.
A divisor on the normalization cannot map to a point under a finite map;
thus there are no other nonzero divisorial valuations. The ratio of the
two sections has divisor zero on a normal projective integral surface,
hence is constant. Their restrictions to \(S_F\) are proportional,
so their difference is a cubic multiple. They give the same homogeneous
ideal. This proves uniqueness even for a repeated cycle, rather than
only uniqueness among invariant presentations.
This applies the existing
[same-carrier multiplicity comparison](fixed_surface_restriction_lifts.md#comparing-multiplicities-on-one-fixed-carrier)
to the uniquely determined cubic; the new conclusion is uniqueness
throughout these \((3,4)\) full-cycle fibers.

## Quartic spectra: invariant branches and an exceptional family

Let
\[
 \mathcal H/h_0=A^4+c_1A^3B+c_2A^2B^2+c_3AB^3+c_4B^4,
 \qquad c_4\ne0.
\]
Again the actual CI fiber is empty if \(c_1\ne0\). Suppose \(c_1=0\).

### Invariant branches

Choose
\[
 c_4\beta^2+c_3\beta+c_2=0,\qquad \rho\in k^\times,
 \qquad \gamma=c_3+c_4\beta.
\]
The full factors are
\[
                  [\rho(v_i-\beta u_i):u_i:v_i], \tag{LC3}
\]
and the actual ideal is generated by
\[
 \begin{aligned}
 F_{\rho,\beta}&=x_1^4+\rho\beta x_0^2x_1x_2-\rho x_0^3x_3,\\
 G_{\rho,\beta}&=x_2^4+\rho^{-1}\gamma x_1x_2x_3^2+
                                      \rho^{-1}c_4x_0x_3^3.
 \end{aligned} \tag{LC4}
\]
The identity
\[
 u^4+(v-\beta u)v^2(\gamma u+c_4v)
                  =u^4+c_2u^2v^2+c_3uv^3+c_4v^4
\]
verifies the spectrum. It also shows \(v_i-\beta u_i\ne0\) at every
root, so all full factors lie in the permitted interior. Completeness,
properness and exact multiplicities follow from the
[invariant line-and-quartic classification](../equations/chow_polytope_rigidity.md#quartics-including-invariant-collision-lifts).

There are no duplicate parameters. The centered spectrum has at least
two distinct roots. Two distinct full factors recover the line
\(w=\rho(v-\beta u)\), hence \(\rho,\beta\); the actual pencil is
then unique. Moreover these cycles have no non-invariant lifts, by the
full [quartic-pencil classification](quartic_chow_pencils.md#classification).
Thus each full cycle in (LC3) has exactly one actual CI scheme.

Writing \(\Delta=c_3^2-4c_4c_2\), the reduced invariant fiber is two
copies of \(\mathbf G_m\) when \(\Delta\ne0\), and one when \(\Delta=0\).

### Exceptional schemes

There are further schemes precisely when
\[
 [\mathcal H]=[(v_0^2A^2-u_0^2B^2)^2],\qquad u_0v_0\ne0.
 \tag{LC5}
\]
Fix a nonzero representative \((u_0,v_0)\). Their full cycles are
\[
       2[C_{[s:u_0:v_0]}]+2[C_{[s:u_0:-v_0]}],\qquad s\in k^\times.
 \tag{LC6}
\]
For each \(s\), set
\(y_0=x_0,y_1=x_1,y_2=(s/u_0)x_2,y_3=(s/v_0)x_3\), and
\[
 \mathsf A=y_1^3-y_0^2y_2,\quad
 \mathsf B=y_2^3-y_1y_3^2,\quad
 \mathsf D=y_1^2y_2^2-y_0^2y_3^2.
\]
Every actual scheme over this full cycle, without repetition, is
\[
 (\lambda y_2\mathsf A+y_1\mathsf B,
   \ \mathsf D+\lambda y_1\mathsf A+
                 \lambda^{-1}y_2\mathsf B),\qquad\lambda\in k^\times.
 \tag{LC7}
\]
This is the accepted exceptional-pencil classification after the
displayed simultaneous diagonal coordinate change. Rescaling the chosen
representative rescales \(s\); changing the choice of opposite mark only
reparametrizes the same set. It does not quotient the individual components.

The geometric schemes in this exceptional spectral fiber consequently
have the disjoint parametrization
\[
              \mathbf G_m\ \sqcup\ \mathbf G_m\ \sqcup\ (\mathbf G_m)^2.
 \tag{LC8}
\]
The first two branches are (LC4): here
\((c_2,c_3,c_4)=(-2q_0^2,0,q_0^4)\), where \(q_0=u_0/v_0\), so
\(\Delta=8q_0^6\ne0\). The last family is (LC7), parametrized by
\((s,\lambda)\); forgetting the scheme retains only \(s\).
The invariant and exceptional full cycles are different: the two points
in (LC6) cannot lie on a line \(w=\rho(v-\beta u)\) with \(\rho\ne0\).
The existing [closure comparison](quartic_hilbert_chow_limits.md#chow-closure-and-full-opposite-limits)
also separates their Chow closures in the translated interior.
Every other full cycle has an empty CI fiber.

## A second source of infinitesimal spectral fibers

There is an exact scheme calculation on the **invariant source space**.
Normalize its two weight-distinct generators as
\[
 F=x_1^4+\rho\beta x_0^2x_1x_2-\rho x_0^3x_3,\qquad
 G=x_2^4+\rho^{-1}\gamma x_1x_2x_3^2+
                         \rho^{-1}\delta x_0x_3^3,
\]
with \(\rho\delta\ne0\). The invariant classification identifies this
source with \(\operatorname{Spec}k[\rho^{\pm1},\beta,\gamma,\delta^{\pm1}]\):
the weight spaces recover the two normalized generators, so these are
parameters of actual ideals, not redundant ordered presentations.
Its spectral map is
\[
 c_2=-\beta\gamma,\qquad c_3=\gamma-\beta\delta,\qquad c_4=\delta.
\]
The fiber over the fixed centered \(\mathcal H\) is therefore exactly
\[
 \operatorname{Spec}k[\rho^{\pm1},\beta]/
                              (c_4\beta^2+c_3\beta+c_2). \tag{LC9}
\]
If \(\Delta=0\), it is \(\mathbf G_m\) times a double point.
This can happen at a **simple-root spectrum**: for
\(\mathcal H=A^4-B^4\), (LC9) is
\(\operatorname{Spec}k[\rho^{\pm1},\beta]/(\beta^2)\).
Thus ramification of the actual invariant CI map is distinct from the
[repeated-root ramification of the ambient cycle map](spectral_chow_fibers.md#the-scheme-fiber-retains-nilpotents-at-repeated-spectral-roots).
At this example the ambient cycle fiber is reduced. No assertion that
(LC9) exhausts the scheme structure of the full, possibly nonreduced
CI-to-translated-cycle incidence is needed for the geometric classification.

Equivalently, after removing the free \(\rho\)-parameter, the invariant
source is a finite flat double cover of the centered spectral coefficient
space, branched at \(\Delta=0\). Divide the equation in (LC9) by the unit
\(c_4\) to see rank two freeness; its discriminant is \(\Delta/c_4^2\).
The branch divisor is not the repeated-spectral-root divisor.

The covering involution has an ambient geometric meaning. Simultaneous
coordinate reversal acts on the invariant parameters by
\[
             (\rho,\beta)\longmapsto
       \left(-\frac{c_4}{\rho},-\frac{c_3}{c_4}-\beta\right). \tag{LC9a}
\]
Indeed its action on residual factors is
\([w:u:v]\mapsto[u^4:wuv^2:wv^3]\). On (LC3), the spectral equation
rewrites the reversed first coordinate, after a common projective
rescaling, as \(-\rho^{-1}(\gamma u+c_4v)\), giving (LC9a).
Thus reversal exchanges the two generic invariant branches. They remain
two families in fixed ambient coordinates; a quotient by this additional
simultaneous symmetry would identify them. This explains the double
cover without independently changing individual components.

## Generality, higher degrees and the next distinction

The cubic and quartic classifications above give the complete geometric
fibers for \(m\le4\). Formula (LC9) computes ramification on the displayed
invariant source. At \(m=5\) the same generator-degree exclusions leave
only \((4,5)\). The entire cycle is a diagonal translate of
\(3[C_+]+2[C_-]\), with a nonzero first moment. Each such full cycle has
a smooth \(\mathbf G_m\) of proper CI ideals, computed by residual linkage
and the full Chow differential. [Cycle classification](../../results/quartic_quintic_cycle_image.md)
· [Fixed full-Chow fiber](../../results/quartic_quintic_ideal_fiber.md)

A useful all-degree comparison is a spectrum supported at one mark, with
\(r\) distinct full support quartics on its common quadric \(Q\).
If an actual generator were divisible by \(Q\), the intersection of
\(Q\) with the other generator would be a subcycle of the full CI cycle,
contradicting the same ruling-class argument above. Hence both restrictions
to \(Q\) are nonzero. Each vanishes on the \(r\) distinct quartics,
forcing \(a,b\ge3r\), and therefore
\[
                         4m=ab\ge9r^2. \tag{LC10}
\]
At the first degree type where (LC10) permits two quartics over one mark,
\((6,6)\), the [ruling pencil and local residual norm](../../results/sextic_single_spectral_quadric.md)
exclude that pair of supports even though equality in (LC10) holds.
A singleton in this degree remains open, as do sufficiently thick
higher-degree lifts.

The central length and socle recognize a specified lift. Describing a
fiber requires finding all the lifts that pass, and computing its scheme
structure also requires control of infinitesimal directions. Formula (LC9)
exhibits source ramification even when the full cycle determines a unique
CI. In type \((4,5)\), the pullback of the CI space over the reduced
realized Chow orbit has smooth two-dimensional torus fibers over its
spectra. Beyond the classified loci, determining which embedded
families satisfy the central test and computing their scheme fibers
remain open. [Both forgetful maps in type \((4,5)\)](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)

## Review scope

Independent correctness review on November 30, 2026 checked the degree
and common-quadric arguments, independently substituted (LC1)--(LC4),
reconstructed cubic-carrier uniqueness including repeated cycles, and
verified completeness against the accepted cubic-cycle and quartic-pencil
classifications. It checked the exceptional coordinate change, disjointness
and parameter recovery, and reconstructed the actual invariant-source
chart, its quadratic fiber ring and double-cover interpretation. For
(LC9a), direct reversal of the normalized generators gives
\((\rho,\beta,\gamma,\delta)\mapsto
(-\delta/\rho,-\gamma/\delta,-\delta\beta,\delta)\), so the symmetry
claim holds also over the branch scheme. The reviewer did not reprove the
inherited full classifications or assert a scheme-level classification of
the entire CI incidence. The generality and higher-degree discussion
preserves those boundaries.

The [relative-linkage tangent proof](quartic_quintic_relative_chow_tangent.md) gives an independent characteristic-zero proof of the full fixed (4,5) Chow tangent; the [cubic-socle contact route](cubic_socle_contact_recovery.md) gives the corresponding alternative geometric-point recovery.
