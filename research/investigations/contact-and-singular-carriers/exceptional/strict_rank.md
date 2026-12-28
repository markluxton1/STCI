# The cost of a full exceptional cut in the intersection form of a strict carrier

Research note, 24 December 2026. Provisional deductions for independent verification. Repository inputs were read at 1132587e7c8522d30556664d9b88dfd2c5e3aec1. All fields below are algebraically closed of characteristic zero. Complex topology may be used after descending the finite data and embedding a finitely generated field in the complex numbers.

## Result

Let two actual homogeneous forms of degrees \(a\le b\) cut out the fixed smooth rational quartic set-theoretically and properly. Assume their normal orders are both at least two. Blow up the quartic and take the two **individual strict transforms**. Let \(W\) be their complete intersection and \(D=W\cap E\) its whole scheme cut on the exceptional divisor.

If \(D\) is integral, the following conclusions hold.

* The degrees are unequal.
* The strict transform of the smaller equation has a positive-dimensional singular locus through a point of \(D\) where its exceptional multiplier vanishes. In particular that strict transform cannot be normal. The argument permits a singular integral \(D\).
* The degree separation and the multiplicity of the exceptional multiplier at such points satisfy explicit inequalities below.

Only this stratum is excluded for equal degrees. A generally singular pair of equations can have a reducible, nonreduced, or embedded exceptional cut. The original fixed quartic problem remains open.

## Inputs and the geometry

Write \(B=\operatorname{Bl}_C\mathbf P^3\), \(H\) the hyperplane pullback, \(E\) exceptional, \(L=4H-E=-K_B\). On \(E=\mathbf P^1\times\mathbf P^1\) the classes are \(H=(4,0), E=(7,-1)\). By [R-0077](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/connected_normal_directions.md) and [R-0153](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/integral_exceptional_cut.md), located in the checkout at the paths recorded at the end, the two orders coincide with the degree \(e\) of \(D\) over the base, \(a,b\ge 3e\), and
\[
 D\in|\mathcal O_E(d,e)|,\quad [W]=n[D],\qquad
 ne=ab/4-e^2,\quad nd=7ab/4+7e^2-4e(a+b).
\]
Here \(n>1\) since \(e\ge2\). Locally \(W=(h,t^n)\) with \(E=(t)\) and \(h\bmod t\) defining \(D\). Put
\[
 A=4a-7e,\quad B_0=4b-7e,\quad
 K(x,e)=x^2-7xe/2+4e^2 .
\]
The two strict equations restrict to the equation of \(D\) times binary multipliers \(P,Q\) of respective degrees \(A-d,B_0-d\) on the base. They have no common zero. Both degrees are positive, since
\[
 ne(A-d)=bK(a,e),\qquad ne(B_0-d)=aK(b,e).
\]
The geometry is that each moving multiplier zero meets \(e\) directions and each such point costs \(n-1\) independent negative squares on a nearby smooth strict carrier. The total exceeds the available rank for the smaller degree.

## The available rank on the blowup

For any \(x\ge3e\) write \(S=xH-eE\). This linear system is basepoint free because \(H,3H-E\) are. A general member \(S_0\) is smooth, connected and has \(q=0\). Indeed the vanishing in the proof of R-0077 for \(K_B+S=(x-4)H-(e-1)E\) applies since \(x-4\ge3(e-1)-1\). Duality and the divisor sequence give the assertions, using \(H^1(B,\mathcal O_B)=0\).

The intersection numbers are \(H^3=1,H^2E=0,HE^2=-4,E^3=-14\). Also \(c_2(B)H=10\) by adjunction on the blowup of a general plane at its four transverse intersections with the quartic. Its topological Euler characteristic is seven. Then \(c_2(B)E=16\) follows either from adjunction on the exceptional product or from \(c_2(B)L=24\). Consequently
\[
 S^3=x^3-12xe^2+14e^3,\quad S^2L=4x^2-8xe-2e^2,\quad SL^2=12x-18e .
\]
Adjunction and Noether's formula give
\[
 c_2(S_0)=S^3-S^2L+10x-16e,\qquad
 K_{S_0}^2=S^3-2S^2L+SL^2,
\]
\[
 h^{1,1}(S_0)=\frac{5c_2(S_0)-K_{S_0}^2}{6}
 =\frac23 S^3-2x^2+4xe+e^2+\frac{19x-31e}3.
\]
The real intersection form has negative index \(h^{1,1}-1\). Local vanishing cycles in disjoint contractible ambient balls are also orthogonal to \(H,E\). These span signature \((1,1)\) on the smooth member as the Gram determinant \(x(14e-4x)-16e^2\) is negative. Thus the usable bound is
\[
 R(x,e)=\frac23 S^3-2x^2+4xe+e^2+\frac{19x-31e}3-2. \tag{1}
\]
Using the weaker bound \(R+1\) changes none of the exclusions.

For isolated hypersurface singularities on an actual member, take disjoint Milnor balls and a general global smoothing in this basepoint-free system, choosing the perturbing section nonzero at the finitely many points. Negative definite local subspaces retain their intersection forms in the global smooth surface and are mutually orthogonal. Their span injects by nondegeneracy. Other singularities, even nonisolated ones elsewhere, cause no difficulty. The \(A_{n-1}\) Milnor lattice contributes \(n-1\) negative squares.

## Moving the larger carrier

Use the actual replacement \(G+JF\), with \(J\) a general homogeneous form of degree \(b-a\). The exceptional multiplier varies in the system spanned by \(Q\) and \(P\cdot H^0(\mathbf P^3,\mathcal O(b-a))|_C\). This system is basepoint free and positive, even for equal degrees. In characteristic zero its general divisor has simple roots away from the finitely many branch values, singular values of \(D\) and zeros of \(P\). The generic-fiber map \(D\to C\) has degree \(e\) and is separable. At each of the \(e(B_0-d)\) intersections the strict \(F'\) and \(t\) are independent parameters. In local analytic coordinates the moving strict member is
\[
 F' w+t^n v,\qquad v\text{ a unit}.
\]
Indeed \((F',G')=(F',t^n)\) by the local form of \(W\) and the unit multiplier of \(F'\) there. The restriction of \(w\) to \(D\) has a simple zero, so \(F',w,tv^{1/n}\) are coordinates. This is an isolated \(A_{n-1}\). Formula (1) forces
\[
 e(B_0-d)(n-1)=aK(b,e)-e(B_0-d)\le R(b,e). \tag{2}
\]

## The fixed smaller carrier and multiple multiplier zeros

At a zero of \(P|_D\), the strict \(G'\) is a generator modulo \(t\), so
\[
 F'=G'w+t^n v,\qquad v\text{ a unit},\quad w|_D=P/Q
\]
in compatible trivializations. This identity holds in local analytic rings as well, by extension of the actual local equations. It does not require that \(D\) be smooth at the point. Set \(k_P=\operatorname{length}\mathcal O_{D,p}/(P)\), writing \(p\) for the point in question. Each such point is singular on \(F'\).

**If the singularity of \(F'\) is isolated**, its Milnor form has at least \(k_P(n-1)\) negative squares. To see this, perturb locally to \(F'+\epsilon G'\), using frames pulled from the base on \(E\). For small generic \(\epsilon\), the function \(w+\epsilon\) on \(D\) has \(k_P\) simple zeros on the smooth locus near \(p\). This follows by passing to the normalization of the reduced curve germ, on which the sum of the vanishing orders equals the given length. Equivalently the map to a disk defined by \(w\) is finite flat of that degree. These simple zeros each give an \(A_{n-1}\) by the previous coordinate argument. Their negative lattices inject into the original Milnor form. Explicitly, within an isolating Milnor ball a nearby regular level of the perturbed function can be taken with all these local Milnor balls inside. A path of parameters avoiding the analytic discriminant identifies that regular fiber with the original Milnor fiber by boundary transversality and proper submersion. This use of isolation is essential.

If \(z\) is the sum of \(k_P\) at those multiplier zeros that are nonisolated singularities of \(F'\), the bound is
\[
 \big(e(A-d)-z\big)(n-1)\le R(a,e). \tag{3}
\]
The total \(\sum k_P=e(A-d)\) uses the full divisor on \(D\), including ramification.

## The strict numerical contradiction

Write \(x\ge3e\). Then
\[
 \begin{aligned}
 G(x,e)&=xK(x,e)-e(4x-7e)-R(x,e)\\
 &=x^3/3-7x^2e/2+12xe^2-28e^3/3
   +2(x-e)(x-3e)-(19x-31e)/3+2.
 \end{aligned}
\]
The derivative of the cubic part in \(x\) is \((x-3e)(x-4e)\), so it is at least its value \(4e^3\) at \(4e\). With \(t=x-3e\ge0\), the remaining terms are \(2t^2+(4e-19/3)t-26e/3+2\). Thus \(G(x,e)>1\) for all \(e\ge2\).

Equations (2) and (3) consequently imply
\[
 (b-a)K(b,e)\ge G(b,e)+ed>0,\qquad
 z(n-1)\ge (b-a)K(a,e)+G(a,e)+ed>0. \tag{4}
\]
This proves both exclusions and quantifies the remaining singular-curve requirement. The nonisolated locus meeting \(D\) cannot be \(D\) itself, since \(F'\) is generically regular there. No claim of normality of the original degree-\(a\) carrier is involved.

For \(a=b=4e\), \(d=e,n=3e\). The required \(8e^2(3e-1)\) negative squares already exceed \(h^{1,1}=20e^3-15e^2+15e\) by \(e(4e^2+7e-15)>0\). This removes the integral full cut even when its Picard torsion condition and all early Cartier lift tests hold.

## A broader application to saturated first relations

The same conclusions hold if the following hypotheses replace integrality of the full exceptional cut.

1. The full generic ordinary normal initial ideal is a binary complete intersection of degrees \((e,s)\) in the sense that its two forms are coprime, with \(2\le e<s\). The integers themselves need not be coprime.
2. The actual degree-\(e\) first kernel in \(\operatorname{Sym}^e N_C^*\) is a line subbundle.

Indeed the minimum of the displayed orders is \(e\). Thus \(a,b\ge 3e\), \(es=ab/4\), and \(n=s-e\ge5e/4>1\). By R-0093, equivalently the corollary R-0010, the ordinary graded algebra is locally free by layers and has coprime binary generators of degrees \((e,s)\) in every fiber.

Locally choose lifts \(P_0,H_0\) in the actual ideal of those graded generators. They generate the actual ideal by successive initial reduction and Krull intersection, so their change from the two displayed equations is invertible at every point. Divide both pullbacks by the same \(t^e\). The new ideal is generated by \(P_0/t^e\) and \(t^n H_0/t^s\). The second factor \(H_0/t^s\) is a unit at the whole first root by fiberwise coprimality. This is the argument of §2 in `research/arguments/spectral/singular_root_actual_pair_bridge.md` with arbitrary orders. Consequently the common-order transforms have ideal \((h,t^n)\) everywhere on their full root \(D\), and \([W]=n[D]\) as cycles. One may use the common-order divisor classes in the intersection calculation above even before knowing whether one divided equation contains \(E\), since the other has exact order \(e\) and their intersection is proper. The resulting inequalities \(A,B_0>d\), together with joint generation of the first relation, show that both displayed orders do equal \(e\). A lone positive-degree multiplier would vanish.

If the first root has positive base degree, R-0008 and R-0011 make the full root reduced. The latter uses that restriction to any doubled component of positive bidegrees detects the ambient Picard class by the logarithmic first Chern class in characteristic zero. At zero base degree, the actual first relation is constant and the next space consists only of its linear multiples since \(s\ge e+2\). The factor argument in R-0033 and the quadratic normal obstruction for the fixed curve rule this out. Hence the full root is reduced, though possibly reducible. Everything in (1)–(4) applies. A general moving multiplier avoids the finite singular and branch sets, and the local index estimate for the smaller multiplier uses only a reduced curve germ with no component on a fiber.

## Where a nonisolated singularity must go

In (3) one can include in the paid count every zero belonging to a connected component of the singular locus of the smaller strict surface contained in a fiber of \(B\to\mathbf P^3\). In particular some singular curve must survive downstairs, apart from the original quartic.

Here is the local-topological justification. Write \(\Sigma\) for such a compact connected component with positive dimension. Take a compact neighborhood \(K\) with smooth boundary transverse to the central surface in its regular part, disjoint from every other singular component and from the other selected neighborhoods. It can be taken in the inverse image of an affine open over which the pullbacks of \(\mathcal O(a),\mathcal O(b)\) are trivial. The two strict equations there have the same bundle twist \(-eE\). Perturb the smaller by a small scalar multiple of the larger on that neighborhood. This splits its multiplier zeros into the required simple moving zeros. Any resulting local \(A_{n-1}\) germs have disjoint Milnor balls in the interior of \(K\).

Compare their local smoothings to a general global smoothing of the smaller member by using the two-parameter family \(F'+\epsilon G'+\eta M\) on this open, where \(M\) is a general member of the smaller system chosen nonzero at the finitely many central multiplier zeros and smoothing the central surface. Boundary transversality is open on the compact boundary. For parameters in a sufficiently small ball all critical points in \(K\) stay in its interior, and their incidence maps properly to the parameter ball. Its image is a proper analytic subset by the proper mapping theorem and the smooth fibers on \(\epsilon=0\). Its complement is path connected. Smooth fibers on \(K\) over that complement are diffeomorphic along a path by the proper submersion theorem with boundary. Choose the small generic \(\epsilon\) so that its parameter line in the \(\eta\)-direction is not contained in this discriminant. Then a sufficiently small generic \(\eta\) gives the negative subspaces from the split points, which therefore inject into the global smoothing. Although \(K\) may contain a whole exceptional fiber, the cycles start in contractible ambient balls. Continuous transport through the fibers in \(K\) gives a homotopy of their maps into \(B\), so they remain nullhomologous in \(B\) and orthogonal to both ambient divisor classes throughout. A single global choice of \(M\) works for the finite collection.

This argument uses a common local trivialization on a neighborhood of an entire connected singular component. If a nonvertical singular curve is attached to a vertical singular fiber one cannot count that fiber independently this way. If every connected component meeting the smaller multiplier zeros had image a point, the argument would give (3) with \(z=0\), already impossible. Any positive-dimensional singular component projecting to \(C\) would be a component in \(E\) dominating \(C\). The strict surface is generically regular on each of its horizontal curves there by reducedness of \(D\), leaving a singular curve off \(C\) on the original smaller carrier.

## Sources and scope

* Repository proof owners at the stated commit are `research/results/connected_normal_directions.md` (R-0077), `research/results/integral_exceptional_cut.md` (R-0153), `research/arguments/carriers/normal_carrier_divisor_geometry.md` (MV1–MV9 and the smooth-threefold extension), and `research/arguments/residuals/k3_marked_lattice.md` (local smoothing in the presence of other singularities). Existing MV1 explains the moving singularity. The rank on this blowup and the comparison (2)–(4) are the new application.
* The same general local method occurs in Djaljapayan, [D4, Lemma 3.1](https://arxiv.org/pdf/2612.26121), for a normal quartic. The local splitting argument is the method of [D5, §4.1, p. 13](https://hexagonmath.org/pdf/2612.05475v1), where an isolated singularity is perturbed inside a Milnor ball. No use is made of the computer-assisted D5 exclusion. [Jaffe, introduction, pp. 2–3](https://arxiv.org/pdf/alg-geom/9410008) separates the no-common-singular and generically regular hypotheses in iterated curve blowup. Neither is imposed on the original equations here.
* The exceptional cut being integral is stronger than having one irreducible horizontal direction set-theoretically. In particular (2)–(4) do not automatically apply to the \((6,8;2,2)\) equality edge with a nonreduced or embedded cut. The next comparison must retain the multiplicity of every component and the fixed vanishing after symbol division.
