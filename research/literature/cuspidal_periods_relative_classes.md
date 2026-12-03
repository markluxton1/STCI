# Literature transfer: cuspidal periods, boundary classes, and global residues

The marked cuspidal cubic records the first moment of every weighted
spectral divisor in the translated interior. This degree-zero class is
nontrivial on the actual quartic–quintic intersection of [STCI-R-0089](../results/quartic_quintic_nonzero_first_moment.md),
which has cycle \(3[C_+]+2[C_-]\) at \(q=\pm1\) and \(M_1=1\).
The original equations give an ordinary norm for every actual pair
with entire translated cycle. Descent across the cusp therefore
requires additional source-specific information. A sole-supported
complete intersection remains an open STCI question.

An effective divisor disjoint from the boundary gives one way to prove
that descent. The fixed cubic example below tests this construction. The
relative Koszul class on a resolved plane section retains the existing
period, and the toric residue calculation gives another comparison with
the equations.

## The spectral cusp and its boundary class

Use the homogeneous Chow spectrum
\[
 H(A,B)=\prod_i(v_iA-u_iB)^{n_i},\quad
 m=\sum_i n_i,\quad q_i=u_i/v_i,\quad M_1=\sum_i n_i q_i,
 \quad A=xy,\ B=zw.
\]
Here ambient coordinates are \([z:x:y:w]\), all marks are interior, and \(q_i\) is the finite spectral chart. Vanishing means \(h_1=0\) for the homogeneous coefficient, not arbitrary translation of the origin. See [spectral boundary modulus](../arguments/torus/spectral_boundary_modulus.md), [marked Chow endpoint incidence](../arguments/torus/marked_chow_endpoint_incidence.md), and [plane pencil equation bundles](../arguments/torus/plane_pencil_equation_bundles.md).

Rosenlicht's generalized Jacobian and Serre's *Algebraic Groups and Class Fields*, Ch. V, give the classical identification
\[
 J(\mathbf P^1,2\infty)\simeq \operatorname{Pic}^0(E)\simeq \mathbb G_a,
\]
where \(E\) is the rational curve obtained by pinching the doubled point at infinity. The ordinary cuspidal plane cubic is a model: \(P(q)=[q:1:q^3]\) on \(Y^2Z=X^3\), identity \(O=P(0)\), cusp at infinity. Its completed cusp ring is \(R=k[[t^2,t^3]]\), normalization \(N=k[[t]]\), \(t=1/q\). The local quotient \(N^\times/R^\times\) is the additive group via the normalized first coefficient (choice of sign for Abel–Jacobi). For \(D=\sum_i n_iP(q_i)\), the function representing \(D-mO\) on the normalization is
\[
 \prod_i(1-q_it)^{n_i}=1-M_1t+O(t^2).
\]
Its descent, the triviality of the degree-zero divisor class on \(E\), and the vanishing of the first moment are equivalent. This includes collisions. The underlying degree-zero line bundle on \(\mathbf P^1\) is always trivial; its framing at \(2\infty\) is not. In characteristic zero the additive group has no nonzero torsion; in characteristic \(p\) it is killed by \(p\); this is a compatibility observation, not a characteristic-transfer theorem.

BM4–BM6 of the boundary-modulus account give every actual pair with
entire translated cycle a normalized fourth-power carrier norm
\(H(T,1)^4/T^{4m}\) with first coefficient \(-4M_1\). In [STCI-R-0089](../results/quartic_quintic_nonzero_first_moment.md),
the normalized spectral function is \((1-t)^3(1+t)^2\) with first
coefficient \(-1\), and the fourth-power norm has first coefficient
\(-4\). The additive local symbols on normalized carrier cuts measure
this same coefficient in aggregate. A pointwise modulus and a
restricted source locus on which cancellation holds are distinct
inputs. [Branchwise modulus and aggregate trace](../arguments/torus/spectral_boundary_modulus.md#3-sufficient-pointwise-trivializations-and-the-remaining-boundary)

## Both marked spectral points

For the moduli \(0+\infty\), \(2\infty\), \(0+2\infty\), and \(2[0]+2[\infty]\), the generalized Jacobians of \(\mathbf P^1\) are respectively \(\mathbb G_m\), \(\mathbb G_a\), \(\mathbb G_m\times\mathbb G_a\), and \(\mathbb G_m\times\mathbb G_a^2\). These follow from the local unit groups modulo the indicated powers of the maximal ideals, divided by the diagonal constants. A modulus containing \(0\) requires a reference divisor disjoint from it. For nonzero finite marks and reference \(m[c]\) with \(c\ne0,\infty\), the function \(\prod_i(T-q_i)^{n_i}/(T-c)^m\) has value \(\prod_i q_i^{n_i}/c^m\) at zero, logarithmic derivative \(m/c-\sum_i n_i/q_i\) there, and first coefficient \(mc-M_1\) in \(1/T\) at infinity. The reference shift is part of these spectral invariants. The [physical endpoint reversal](../arguments/torus/marked_chow_endpoint_incidence.md) preserves the mark \(q\).

A positive tensor power of the marked degree-zero cusp class can be
trivial in characteristic zero only when the class itself vanishes.
Torsion therefore proves balance on a source class that independently
imposes it. The [conditional \((2,12)\) root-surface analysis](../arguments/spectral/conditional_2_12_surface_and_symbol_geometry.md)
uses the absence of additive 12-torsion for a different line bundle
on specific cuspidal strata. Keeping these two classes distinct
preserves the scope of that exclusion.

The [coalescing spectral modulus](../arguments/torus/spectral_cusp_pole_and_addition.md)
keeps the divided difference of the nodal ratio as its two marks
merge. Its special residue reads the same first coefficient as the
actual pencil-graph pole. It also identifies the fourth-power norm
of the framed transition on the original scheme.

## Endpoint cusps versus spectral cusp

Projection of the fixed quartic \([S^4:S^3T:ST^3:T^4]\) from \(p_\infty\), after removal of the common factor, yields \([S^3:S^2T:T^3]\) on \(Y^3=X^2Z\). The same holds after exchanging endpoints and for diagonal translates. In endpoint coordinates \(w=1,\ s=z/x\), a component has \((z,x,y)=(\alpha_i s^4,\alpha_i s^3,q_i s)\), \(\alpha_i,q_i\ne0\). Projection from \(p_\infty\) gives \([z:x:y]=[\alpha_i s^3:\alpha_i s^2:q_i]\), whose cusp has ring \(k[[s^2,s^3]]\). Here \(s\) is longitudinal, not the inverse spectral variable \(t=1/q\). Do not identify the two curves or parameters without a comparison map.

The graph construction in [the marked cusp trace account](../arguments/torus/marked_cusp_trace_modules.md) uses the longitudinal cusp ring and multiplication \(T\) by \(y\), with generic trace \(sM_1\). Its determinant \(\det(1-T)=\prod_i(1-sq_i)^{n_i}\) defines the same scalar first-order gluing defect. Fixed-Chow presentations give both free and nonfree graph modules. A clutching line on an auxiliary cusp can encode that coefficient even for a nonfree module, but this does not identify it with an ambient restriction forced trivial by the original CI. Freeness, stable periodicity and local duality cannot be silently assumed to imply the desired vanishing.

## Transferable argument 1: periods from effective divisor classes

Colombo–van Geemen–Looijenga, [*Del Pezzo Moduli via Root Systems*](https://arxiv.org/abs/math/0702442), §3, opens with the restriction of marked divisor classes orthogonal to the anticanonical cuspidal curve. The additive period is explicit: for distinct smooth points in coordinates \([1:q:q^3]\),
\[
 \det(1,q_i,q_i^3)_{i=1}^3
  =\prod_{i<j}(q_j-q_i)(q_1+q_2+q_3).
\]
Collinearity is balance; six points on a conic are balanced, and more generally a length \(3d\) effective Cartier divisor on the smooth locus is in \(|O_E(d)|\) precisely when its moment vanishes, with the chosen flex origin. This extension follows directly from \(O_E(1)\simeq O_E(3O)\) and surjectivity of restriction of plane forms. Multiplicities use Cartier divisors rather than repeated evaluation columns. The paper's moduli theorem, Theorem 3.1, concerns marked Fano surfaces of degrees \(2,3,4,5\); it is not a theorem about arbitrary weighted spectral blowups.

Sakai, [*Rational Surfaces Associated with Affine Root Systems and Geometry of the Painlevé Equations*](https://repository.kulib.kyoto-u.ac.jp/handle/2433/181435), gives a model for the mechanism: effective divisors disjoint from an anticanonical boundary restrict trivially. Blow up distinct smooth spectral marks on a plane cuspidal cubic, retaining their weights \(n_i\). For \(3\mid m\), with \(h,e_i\) the pullback line and exceptional classes and \(E'\) the strict transform,
\[
 \beta=(m/3)h-\sum_i n_ie_i,\quad \beta\cdot E'=0,\quad
 r_{E'}(\beta)=-M_1.
\]
An independently constructed effective representative disjoint from \(E'\)
forces balance. If \(3\nmid m\), pad the divisor with copies of \(O\)
and include them in the marking. Orthogonality determines the degree of
the restriction. Its triviality still requires an independent argument.
Interpolating a plane curve from the marks with the prescribed intersection
divisor is equivalent to balance.

### An actual mate gives a line, including at a collision

In the [fixed cubic \((3,4)\) construction](../arguments/torus/chow_realization_moment_separation.md#4-the-cubicquartic-case),
divide the actual quartic mate by \(zw^3\) on the torus. The carrier
equation \(z^2y=\lambda x^3\) turns \(y^4/(zw^3)\) into \(\lambda q^3\),
so the restriction is \(\lambda q^3+Bq+D\). Adding a multiple of the
cubic to the mate leaves this restriction unchanged. On the plane cusp
\(P(q)=[q:1:q^3]\), this comes from the line
\(\lambda Z+BX+DY=0\). Its coefficients come from the actual mate, and
the torus calculation gives their intersection multiplicities as the actual
cycle lengths. With three distinct marks, blowing up their points separates
the strict transforms of the cubic and the line. This recovers the
effective divisor from the equations on the known carrier family.

When the divisor is \(2P(a)+P(-2a)\), the line is tangent at \(P(a)\).
On the blowup of the two distinct points, the class
\(h-2e_a-e_{-2a}\) has no effective representative. A degree-one effective
plane image is a line with multiplicity at most one at \(P(a)\), and adding
effective exceptional components cannot increase that multiplicity in the
strict-transform class. Blow up a second time at the remaining intersection
above \(P(a)\) on the strict transform of the cubic. The line and cubic then
separate, and the line has class \(h-e_{a,1}-e_{a,2}-e_{-2a}\) in the
total-transform basis. This distinguishes spectral contact order from
ambient point multiplicity in the proposed surface construction. Independent
review checked the restriction of the mate and the two blowup models.

The fixed-carrier [endpoint interpolation](../arguments/torus/spectral_resonance_endpoint_interpolation.md#3-actual-endpoint-interpolation-gives-the-resonance-arrangement-on-a-fixed-cubic-carrier)
explains the linear system after collision. The [opposite-endpoint test](../arguments/torus/opposite_endpoint_moment_compatibility.md#4-a-conditional-transfer-that-also-permits-noncyclic-algebras)
shows why transporting it further must retain actual root lengths.
The source-specific construction problem is to determine which other
carriers yield a section or trivialization from both equations. Starting
with an already centered spectral polynomial recovers the period without
identifying such a carrier condition.

The [Weierstrass line section](../arguments/torus/elliptic_line_and_translated_quartics.md#one-line-and-one-quartic-surface)
extends this actual example across smooth elliptic and nodal fibers. The
line divisor stays equivalent to \(3O\), while the homogeneous lift includes
a boundary line with coefficient eight. Only the cuspidal member of this
marked family has its prescribed triple as an entire CI cycle.

### Open question on recovering a spectral plane section

Start with an actual proper homogeneous CI \(Z=V(F,G)\) in
characteristic zero whose entire cycle is
\([Z]=\sum_i n_i[C_i]\), with \(C_i\) translated quartics. This pair
determines \(D_Z=\sum_i n_iP(q_i)\) on the marked cuspidal cubic \(E\).
The weights are the actual generic intersection lengths, and the
marks are the spectral projections of the actual supports. Let
\(m=\deg D_Z\) and let \(O\) be the flex at \(q=0\).

**Which additional conditions on the actual pair yield
\(D_Z\sim mO\)?** For such a divisor, \(D_Z+jO\) is a plane section of
degree \((m+j)/3\), where \(j\in\{0,1,2\}\) makes \(m+j\) divisible
by three. Contact orders record the actual intersection lengths at
repeated spectral marks. Padding or taking a positive multiple
cannot trivialize the nonzero class in [STCI-R-0089](../results/quartic_quintic_nonzero_first_moment.md).

On the fixed \((3,4)\) carrier the restriction of the mate gives a line
section on \(E\) after dividing by its fixed factor. The
[reversed-quartic carrier sections](../arguments/torus/elliptic_line_carrier_restriction.md#restricting-an-actual-mate-to-the-spectral-cusp)
give a second source map in every mate degree and preserve the weighted
torus cuts and pole at the origin. Both constructions obtain regularity
at the cusp from specific carrier geometry. Beyond these sources the
ordinary fourfold norm still exists on the normalization, and the
first coefficient measures whether it descends for the pair in hand.

### A conic and a secant give the mixed profile a tangent test

In the seven-support simple/double \((6,8)\) profile, let \(W\) be the five doubled
spectral marks counted once and \(U\) the two simple marks. The actual
once-link singles out the doubled block, and the full spectral divisor
is \(2W+U\). Write \(H_E\) for the line class on the marked spectral
cubic. There is a unique conic cutting \(W+A\) and a unique line
cutting \(U+B\), for smooth points \(A,B\). Indeed multiplying the
monic polynomials for the marks in \(W\) and \(U\) by one linear
factor gives the required missing coefficient in degrees six and
three. Its residual roots are respectively \(q(A)=-\sum_W q_i\)
and \(q(B)=-\sum_U q_i\). This uses the prescribed contact orders
if spectral marks coincide.

The divisor condition \(2W+U\sim4H_E\) is equivalent to
\(2A+B\sim H_E\). Thus the **third intersection of the tangent at
\(A\) must be \(B\)**, including flex contact if \(A=B\).
This is an explicit geometric target for a comparison between the
actual doubled block and its simple complement. Interpolation from
their marks always constructs \(A,B\). The [paired endpoint separators](../arguments/torus/paired_conormal_endpoint_separation.md#five-reduced-residual-branches-in-type-68)
already force the tangent incidence when neither endpoint has four
collinear doubled marks. On the remaining configurations, a source
argument could force it by inducing the relevant section from an
ambient equation or a divided cofactor.

## Transferable argument 2: relative Koszul classes

Take a general plane avoiding the two endpoints and meeting the four base lines of the quadric pencil in four transverse base points with no three collinear. Resolve the restricted conic pencil by blowing up those points: \(p:X\to \mathbf P^1_T\), and set \(B_X=p^*(2\infty)\). The finite plane section \(W\) of the actual CI avoids the base points and \(B_X\). Its pullback Koszul resolution is exact on \(B_X\), giving a relative perfect-complex class in \(K_0(X,B_X)\). Choose a degree-matched reference \(W_0\) supported over \(0\) and avoiding the base points (e.g. a general degree-\(a\) plane form intersecting \(x^b\), with the general plane and form chosen accordingly). Both resolutions use the same line bundles. Thus their absolute classes agree.

**Fiber reduction.** Proper pushforward induces an isomorphism
\[
 p_*:\mathrm{CH}_0(X\mid B_X)
       \xrightarrow{\sim}\mathrm{CH}_0(\mathbf P^1\mid2\infty).
\]
Indeed any exceptional curve of the blowup is a section \(s\), with \(s^*B_X=2\infty\), so \(p_*s_*=1\). Every fiber off infinity is a smooth rational curve or a connected union of two rational curves meeting at one point. Within a smooth fiber, a rational function relates any point to the section point. In a reducible fiber, apply this argument on each component through their meeting point. These curves are disjoint from \(B_X\), so their principal-divisor relations satisfy the modulus condition. Therefore every point \(r\in X\setminus B_X\) is equivalent to \(s(p(r))\), giving \(s_*p_*=1\). The degree-zero part of this group is consequently \(\mathbb G_a(k)\), with coordinate \(\sum_j e_jp(r_j)\) for \(\sum_j e_j=0\), in the distinguished finite spectral chart.

Binda–Krishna, [*Zero Cycles with Modulus and Zero Cycles on Singular Varieties*](https://arxiv.org/html/1512.04847), §5.2, gives the proper modulus pushforwards used here; Theorem 13.4(1) identifies the zero-cycle subgroup by the exact sequence
\[
 0\longrightarrow\mathrm{CH}_0(X\mid B_X)
 \longrightarrow K_0(X,B_X)
 \longrightarrow\operatorname{Pic}(X,B_X)\longrightarrow0.
\]
Its hypotheses hold: \(X\) is a smooth projective surface over an algebraically closed field and \(B_X\) is an effective Cartier divisor. Filtering each finite sheaf \(\mathcal O_W\) by residue fields, all supported away from \(B_X\), identifies its canonical supported Koszul class with its local-length zero-cycle class. Hence the difference for \(W,W_0\) already lies in the subgroup computed by the fiber reduction. It retains no further information about the equation maps within relative \(K_0\).

A general plane cuts each translated quartic in degree four, retaining the cycle multiplicities, and the reference has length \(ab=4m\) over zero. Thus
\[
 p_*[W]-p_*[W_0]=4(D_q-m[0]).
\]
The relative class has additive coordinate \(4M_1\), so in characteristic zero its vanishing is equivalent to \(M_1=0\). Equivalently, the pushforward determinant has normalized rational function
\[
 \frac{H(T,1)^4}{T^{4m}}=1-4M_1/T+O(T^{-2}),
\]
with \(H(T,1)\) monic. This is the [BM6 framed norm](../arguments/torus/spectral_boundary_modulus.md#every-actual-pair-has-such-a-product-of-norms). The opposite determinant convention inverts the function. The full relative \(K\)-group need not be exhausted by this additive subgroup; the supported Koszul difference considered here is.

**Exact weighted plane control.** Fix one translated quartic \(C\) with spectral mark \(q\ne0\). For a general plane \(H\), its section consists of four distinct points on the smooth conic \(H\cap V(xy-qzw)\). No three are collinear. Two different pairings of the four points give products of secant lines \(Q,R\), whose intersection is exactly those four points, transversely. Therefore the plane CI
\[
 W=V(Q^2,R^2),\qquad \deg Q^2=\deg R^2=4,
 \qquad [W]=4[H\cap C]
\]
has local length four at each point and exactly the weighted section cycle of a hypothetical type-\((4,4)\) CI with sole cycle \(4[C]\). It avoids the pencil base points and \(B_X\). Compared with a type-\((4,4)\) reference over zero, its pushforward is \(16([q]-[0])\), with normalized function
\[
 (T-q)^{16}/T^{16}=1-16q/T+O(T^{-2}).
\]
Thus even this exact weighted plane section, its two equations, equal absolute Koszul class and canonical doubled-boundary frame coexist with a nonzero relative class. This construction is a plane CI; it does not supply global equations for \(4[C]\) in \(\mathbf P^3\). Any further vanishing argument must use a constraint from that original global source. There is no additional unknown cycle class on this resolved plane section to recover by further relative-\(K_0\) calculations.

## Transferable argument 3: toric global residues

See [the Newton-defect and residue argument](../arguments/torus/toric_residue_newton_defect.md) for the full calculation, known balanced control, presentation-dependence, unbalanced plane control, and precise stopping point.

## Cartier limits in the invariant mate chart

[Melo–Rapagnetta–Viviani, Equation (2.5) and Proposition 2.5](https://arxiv.org/abs/1406.2299)
use twisted Abel maps \(D\mapsto I_D\otimes L\) to describe the
compactified Jacobian locally for a connected reduced Gorenstein
curve. For the integral plane quartics \(\Gamma_\beta\) of the
[relative carrier audit](../investigations/dec01-cuspidal-family/relative-conductor-realization-audit.md#3-the-relative-picard-interpretation),
the map distinguishes a fixed invertible ideal class from a
general rank-one torsion-free ideal approaching the conductor.
The known actual mate chart lies in \(|mO|\), where \(O\) is the smooth
point at \(t=\infty\).

Let the carrier parameter \(\beta\) extend over a DVR and let the
generic divisor in this chart have degree \(m\). The relative line
bundle is \(\mathcal O(mO)\). Its sections are precisely the
polynomials in \(R\) with degree at most \(m\) in \(t\), by the
normalization chart at \(O\); their monic distinct-degree basis is
(RC3) of the carrier audit. Rescale the generic section so its basis
coefficients are integral with at least one unit. Its special section
is nonzero because the specialized basis still has distinct leading
degrees. Since the fibers are integral, this extended section cuts
a relative effective Cartier divisor, finite flat of degree \(m\).
It is the unique Hilbert limit of the generic divisor by separatedness.
This argument gives the relative fixed-class extension directly.

The conductor ring (RC1) now restricts which boundary collisions can
be Hilbert limits in this chart. If the special value of \(\beta\) is
nonzero and the divisor meets the conductor point, the constants at
\(0\) and \(\beta\) both vanish. Write its local equation as
\(aX+bY\bmod X^2N\). At \(0\) the leading terms through degree three
are \(-a\beta t^2+(a-b\beta)t^3\). At \(\beta\), the coefficient of
\(t-\beta\) is \(\beta^2(a+b\beta)\). The possible positive
normalization orders on the two branches are therefore
\[
 (2,j)\ (j\ge1),\qquad (3,1),\qquad (i,j)\ (i\ge4,\ j\ge2).
\]
The conductor ideal permits independent higher terms starting at
order four on the first branch and order two on the second. Thus
each pair in the list occurs for a completed local Cartier equation. At \(\beta=0\), the local ring is
\(k[[t^3,t^4]]\), so the positive order is \(3,4\), or at least \(6\).
Length at the singular point is the sum of the normalization orders,
by comparing multiplication by the local equation on the curve ring,
its normalization and their finite quotient. In particular a length-five
limit supported at the coalesced conductor point is excluded in the
fixed class. These restrictions are local. They do not construct
global mates for every order in the list.

This boundary calculation uses the fixed line bundle supplied by
the actual invariant mate. The Abel-map theorem does not assign that
line bundle to an arbitrary pair of homogeneous equations. Independent
geometry review on December 2 reconstructed the relative Cartier limit
and the local conductor orders, with the finite-degree restriction above.

## Literature and continuity

- Rosenlicht (1954), *Generalized Jacobian Varieties*, and Serre, *Algebraic Groups and Class Fields*, Ch. V: the cusp and doubled modulus are established constructions.
- Bloch–Esnault, [*An Additive Version of Higher Chow Groups*](https://arxiv.org/abs/math/0112101); Kahn–Saito–Yamazaki, [*Reciprocity sheaves I*](https://webusers.imj-prg.fr/~bruno.kahn/preprints/rec-7.1.pdf): additive cycles and modulus reciprocity; compare BM3 for an already precise sufficient norm condition.
- Colombo–van Geemen–Looijenga and Sakai: the significant transferable mechanism is an independently effective/disjoint ambient divisor, not another expression of the moment.
- Relative Koszul classes on this conic-pencil surface reduce to the marked spectral divisor by the rational fibers. The weighted plane control shows why a new source constraint must use the original global presentation.
- Toric residues: compare the actual boundary dualizing algebras rather than treating Newton counts as a trace constraint. Pure Newton-polytope route should be parked after the bounded test.
