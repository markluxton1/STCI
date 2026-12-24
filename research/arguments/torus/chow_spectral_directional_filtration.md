# Quartet spectra, directional limits, and the nilpotent filtration

**Status:** research account (2026-11-30); independently checked geometric deductions are identified in the review scope below. Characteristic zero, algebraically closed ground field. The existing reviewed norm, parity and symplectic results are linked rather than claimed anew. The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md) has nonzero first moment on the entire translated cycle.

## Spectral and Hilbert-scheme interfaces

Write \(z=x_0,w=x_3,x=x_1,y=x_2\). For a proper pair with entire translated cycle, \(E=k[z,w,x,y]/(F,G)\) is finite free of rank \(4m=ab\) over \(A=k[z,w]\). Let \(X,Y\) be coordinate multiplication. The correct spectral coordinate is \(q=xy/(zw)\), not its inverse. On the generic fiber,
\[
 \det(A_1 I-B_1 XY/(zw))=H_\sigma(A_1,B_1)^4,\qquad
 \operatorname{Tr}(XY)=4M_1zw .
\]
The homogeneous pencil is \(A_1 zw I-B_1XY\), a degree-two graded map. The fourth power is the projection degree; it is not a new component multiplicity. The [paired determinant](chow_arrangement_moments.md#a-two-operator-determinant-recovers-the-full-transverse-chow-polynomial) already recovers the full paired Chow polynomial. The binary projection alone loses paired information. Multiplication by a universal quartic Chow factor on a finite length parameter algebra gives its norm, independent of nilpotents except for lengths; an arbitrary cycle does not specify a unique parameter algebra. Vaccarino's [representation quotient](https://arxiv.org/abs/math/0608655) identifies the symmetric product of an affine scheme in characteristic zero with the affine conjugacy quotient of its finite dimensional representations; it does not identify a cycle with its cyclic embedded lifts. D'Andrea–Jeronimo's [trace formulas](https://arxiv.org/abs/math/0503721) compute multiplication traces, not their vanishing.

The [symplectic owner](chow_hilbert_symplectic_form.md) already proves, for the Hilbert lift \(\Phi:\mathbf A^2\to\operatorname{Hilb}^{4m}(\mathbf A^2)\),
\[
 \Phi^*\omega=2M_1\,dz\wedge dw,\qquad
 2M_1=\operatorname{Res}_{f,g}(p s-r t),
\]
where \(F=f+zp+wr+\cdots,\ G=g+zt+ws+\cdots\). The universal-family residue proof identifies the form with the actual first jets. The [trace primitive](chow_hilbert_symplectic_form.md#4-weighted-chow-configurations-and-hamiltonian-nullity) gives the horizontal cycle description, including on an everywhere nonreduced family:
\(\Phi^*\vartheta_H=M_1(w\,dz+3z\,dw)\).
The first-order pairing lies in the one-dimensional socle \(B_{a+b-2}\) of \(B=k[x,y]/(f,g)\).

At the homogeneous central CI, the scalar-weight-one tangent space is \(B_{a-1}\oplus B_{b-1}\), of dimension \(2\min(a,b)\). The symplectic weight is two, so its pairing on this space is perfect. Vanishing of the two translation traces leaves a symplectic space of dimension \(2\min(a,b)-2\) (translations split off in characteristic zero). All other forbidden polarized moments \(p_{r,s}=\operatorname{Tr}(X^rY^s)\), with \(r+3s\not\equiv0\bmod4\), have degree at least two and impose no linear condition there. Thus first-order cycle symmetry does not suffice. The [twisted cubic plus line control](chow_hilbert_symplectic_form.md#2-endpoint-collapse-and-a-gorenstein-center-do-not-force-isotropy) already disproves isotropy from axis punctuality. See Bejleri–Stapleton, [The tangent space of the punctual Hilbert scheme](https://arxiv.org/abs/1604.04915). Smooth isotropic-fiber reasoning cannot be extended to its full singular tangent space.

The [sign-invariant ACM theorem](chow_acm_parity_vanishing.md) is stronger than full intrinsic-torus invariance: if \(\Phi(-z,-w)=\Phi(z,w)\) even to first order, the differential vanishes at the center, and hence \(M_1=0\). The earlier invariant monomial tangent calculation is another route: no tangent weight simultaneously lowers both exponents at a monomial ideal of the plane (the standard arm/leg weight description); parity kills the terms linear in \(z,w\), and the mixed \(zw\) term would require weight \((-1,-1)\). It adds no coverage to the existing sign theorem.

## The orbit-cycle locus and the middle exceptional curve

The generic cycle is a sum of orbits of \(\mu_4:(x,y)\mapsto(ix,-iy)\). The quotient has equation \(UV=T^4\), with \(U=x^4,V=y^4,T=xy\). A quartet contributes \(U=\alpha z^3w,V=\beta zw^3,T=qzw\), where \(\alpha\beta=q^4\); these scalars are determined by its Chow factor, not new configuration coordinates. For the fixed curve all three are one. Ito–Nakamura's [orbit Hilbert scheme theorem](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/69098/) gives the minimal resolution of the complex \(A_3\) singularity; here the explicit charts below suffice over \(k\). Kuznetsov's [Quiver varieties and Hilbert schemes](https://arxiv.org/abs/math/0111092) relates the equivariant Hilbert scheme and Hilbert scheme of the minimal resolution through affine \(A_3\) quiver stability. It does not make arbitrary repeated schemes equivariant.

Let the orbit-cycle locus be the inverse image under Hilbert–Chow of the image of \(\operatorname{Sym}^m(\mathbf A^2/\mu_4)\) under the orbit-cycle map (the origin maps to four times the origin). Over a free orbit of multiplicity \(m\), the full fiber is a product of four punctual length-\(m\) Hilbert schemes of the plane, dimension \(4(m-1)\) by Briançon; the invariant fiber is the diagonal after transport, dimension \(m-1\). The orbit-cycle condition is strictly weaker than ideal invariance for \(m>1\). Nonlinear lifting through this locus, not just its Zariski tangent space, is the issue.

For the fixed curve the spectral base map is \((z,w)\mapsto(z^3w,zw^3,zw)\). On its torus \([U:T^2]=[z:w]\). Blow up the base origin; on the chart \(w=hz\), the adjacent resolution chart has coordinates \((c,h)=(z^2,h)\) with \((U,V,T)=(c^2h,c^2h^3,ch)\). The opposite chart interchanges \(z,w\). Thus the exceptional base line maps isomorphically to the middle exceptional curve. This statement concerns the reduced orbit lift, not an arbitrary length-\(4m\) scheme.

The [actual Hilbert-image surface comparison](hilbert_cycle_surface_cover.md)
explains why a nonzero symplectic pullback would not automatically turn
this calculation into a contradiction. Such a lift must separate the
finite cycle deck group. Its proper image normalization lies over the
normalization of the cycle surface in \(k(z,w)\). For the fixed quartet,
that cover has a smooth toric resolution with the original \(\mathbf A^2\)
as its middle chart and exceptional chain \((-3,-3)\); the two-form can
degenerate on the added boundary. This is a comparison model, not an
actual nonzero-moment Hilbert lift.

### The fixed-cycle directions are exactly the null directions

**Scoped review (November 30, 2026):** a distinct reviewer reconstructed
the following form, dimension and smooth-locus qualifications. Work with
the reduced fixed-multiplicity stratum of \(r\) distinct free orbits of the
actual symplectic action \(\zeta(x,y)=(\zeta x,\zeta^{-1}y)\), with
multiplicities \(n_i\) and \(m=\sum_i n_i\). Locally after ordering the
support, its inverse image in \(\operatorname{Hilb}^{4m}(\mathbf A^2)\)
is the orbit-configuration base times
\(\prod_{i,\zeta}\operatorname{Hilb}^{n_i}_0(\mathbf A^2)\).
The base has dimension \(2r\); each punctual factor has dimension \(n_i-1\).
The classical product and dimension inputs are
[Nakajima, §3.2, (3.6) and Theorem 3.7](https://member.ipmu.jp/hiraku.nakajima/TeX/hokkaido.pdf).

The [trace primitive on the Hilbert scheme](chow_hilbert_symplectic_form.md#4-weighted-chow-configurations-and-hamiltonian-nullity)
expresses the form on a smooth test family as the weighted sum of the
support forms. On the smooth locus with submersive support projection,
the form on the orbit-cycle stratum is consequently
\[
 \omega_H=\sum_i n_i\sum_{\zeta\in\mu_4}
       dx_{i,\zeta}\wedge dy_{i,\zeta}
       =4\sum_i n_i\,dx_i\wedge dy_i.
\]
The second equality uses the symplectic action of \(\mu_4\). The form
has rank \(2r\) because the support projection is submersive and the
weighted form on the orbit-configuration base is symplectic. The
total stratum dimension is \(4m-2r\), so its radical is precisely the
space of vertical fixed-cycle directions, of dimension \(4m-4r\).

At fixed cycle, all the choices of punctual structures therefore
give the same horizontal form. A particular fixed cycle can admit
many such choices, yet the actual family over the projection plane
always measures the same \(2M_1\). The geometry relevant to vanishing
is how the horizontal motion and punctual structures extend
together through the singular central collision as a homogeneous
cyclic family. The [central-CI converse](chow_hilbert_symplectic_form.md#a-central-binary-ci-gives-the-global-two-equation-source)
identifies the required extension with a global CI. The ray calculation
below gives simultaneous constraints on its central ideal, beyond the
form on the smooth orbit stratum.

## Simultaneous directions for sole support

Suppose the actual pair has cycle \(m[C_0]\). Let \(\ell\) be the least positive exponent annihilating the nilradical of the generic transverse local algebra of length \(m\) (the last nonzero normal degree is \(\ell-1\)). The separable degree-four extension of the base field does not change this exponent. For each direction \([r:s]\) with \(rs\ne0\), set \((z,w)=(\tau r,\tau s)\). The reduced orbit has the flat family
\[
 (P,H)=(xy-\tau^2rs,\ sx^2-ry^2).
\]
Indeed it is a finite free rank-four CI over \(k[\tau]\) (central binary forms are coprime; equivalently use the basis \(1,x,y,x^2\)). At \(\tau=0\) it gives \(J_{r,s}=(xy,sx^2-ry^2)\). The restricted full family remains finite free. Its generic fiber contains the reduced orbit and is annihilated by \((P,H)^\ell\): the radical identities hold after inverting \(zw\), since the original free algebra has no base torsion, and therefore also on these rays. Flatness over \(k[\tau]\) extends the inclusions from \(\tau\ne0\), on both the full algebra and the reduced orbit algebra. Hence its common central ideal \(L=(f,g)\) satisfies
\[
 J_{r,s}^{\ell}\subseteq L\subseteq J_{r,s}.
\]
In characteristic zero the span of \((sx^2-ry^2)^\ell\) gives every even-exponent degree-\(2\ell\) monomial; \(xy(sx^2-ry^2)^{\ell-1}\) gives every odd-exponent one. Intersecting the right ideals gives \((xy,x^3,y^3)\) (in degree two the common space is \(kxy\), and every cubic lies in each ideal). Thus
\[
 (x,y)^{2\ell}\subseteq L\subseteq(xy,x^3,y^3),\qquad
 \ell\ge\left\lceil (a+b-1)/2\right\rceil.
\]
This uses sole support, actual finite flatness, and homogeneous CI central fiber for the numerical bound. It does not presume curvilinearity. For \((4,4),(4,5),(4,6),(6,6),(6,8),(8,8)\) the bounds are respectively \(4,4,5,6,7,8\), with lengths \(4,5,6,9,12,16\). These are necessary conditions, not new degree exclusions.

Compare the existing [conormal socle and Loewy bounds](../normal-geometry/socle_and_loewy_bounds.md) and [full layer budget](../../results/full_conormal_socle_budget.md): they already use the entire generic Hilbert function and global conormal layers, not just an exponent. No claim is made that this directional inequality improves them. Morales–Simis, *Symbolic powers of monomial curves in P^3 lying on a quadric surface* (1992), is a directly relevant symbolic Rees algebra source; whether its formulas subsume or strengthen the directional calculation remains to be checked against the full paper. The geometric gain is the simultaneous family of embedded ideals on the exceptional line.

## First-order borderline and a negative control

Put \(d=a+b-2\). A degree-\(2\ell\) relation has first-order value in \(B_{2\ell-1}\). The bound above implies \(2\ell-1\ge d\); only equality can give nontrivial first-order information. Assume \(2\ell=a+b-1\). With the socle identified with \(k\) by residue, the deformation gives functionals \(\lambda,\mu:k[x,y]_{2\ell}\to k\), representing the values of relations modulo \((z,w)^2\). For \(j=0,\ldots,\ell\),
\[
 (r\lambda+s\mu)((xy)^j(sx^2-ry^2)^{\ell-j})=0.
\]
These force
\[
 \lambda=c[x^{\ell+1}y^{\ell-1}],\qquad
 \mu=c[x^{\ell-1}y^{\ell+1}].
\]
To see this, index the monomials by exponent \(x^{\ell+k}y^{\ell-k}\). For \(j=\ell\) the two middle values vanish; \(j=\ell-1\) leaves equal values of \(\lambda\) at \(k=1\) and \(\mu\) at \(k=-1\) and kills the two opposite values. For \(h=\ell-j\ge2\) the extreme \(k=\pm h\) coefficients are forced zero by the outermost and next outermost powers of \(r,s\) (for \(h=2\) the middle values already vanish); all interior contributions vanish or, for odd \(h\), cancel by equality of the two middle binomial coefficients. This proves the claim by induction.

The functionals are the degree-\(d+1\) restriction of the maps \(L\to B\) of degree \(-1\). Perfect graded CI duality implies that this restriction determines both tangent vectors: evaluate on each generator times every complementary-degree polynomial. Hence \(c=0\) implies \(M_1=0\). Both functionals annihilate \(L^2\), by \(k[x,y]\)-linearity with target \(B\). If \(c\ne0\), then for \(a\le b\) this forces the coefficients at \(x^{\ell\pm1}y^{\ell\mp1}\) of \(f^2H\) to vanish for every \(H\) of degree \(b-a-1\); without that hypothesis the conclusion is only that \(c\) times each coefficient is zero. No implication \(c=0\) has been established. This borderline requires odd \(a+b\); it gives no extra first-order condition for \((6,6)\).

Explicit control: \(F=x^6-zy^5,\ G=y^6-wx^5\) has central \(B=k[x,y]/(x^6,y^6)\) and pairing \(\operatorname{Res}(x^5y^5)=1\), while the degree-12 first-order conditions for \(\ell=6\) are automatic (the socle degree is ten). The first-order translation traces vanish, e.g. by monomial weight at the central point. This is only a test of the stated linearized conditions, not an actual quartet-cycle family or counterexample to UM1.

## Retained construction: the saturated nilpotent filtration

Pull the actual cyclic quotient \(E\) back to the blown-up base, and write \(N_K\) for the nilradical over its generic field. On this base the saturated lattices are
\[
 \mathcal F^j=E_{\rm bl}\cap N_K^j\subset E_K .
\]
These are coherent saturated submodules (kernels of restriction to the generic quotients), multiplicative, and agree with the generic normal filtration. They retain the actual coordinate multiplication and are locally free on the blown-up surface, as proved below. Their successive quotients need not be vector bundles, and specialization need not recover powers of the specialized nilradical. Distinguish saturation from ordinary powers of the reduced orbit ideal; ranks alone forget the multiplication and relation maps.

The outer-layer calculation and balanced control below explain the present limit of comparison with the [formal normal layer budget](../../frameworks/formal-normal-geometry/socle_budgets_and_arithmetic_comparisons.md): no relation from the intermediate multiplication maps to the socle pairing is established, and further work on this flag is parked. If a later comparison needs locally free quotients, Raynaud–Gruson flattening supplies modifications under its generic-flatness and finite-presentation hypotheses; it does not preserve the original central fiber automatically.

## Degeneration controls: trace-zero is a larger cycle locus

The closed first-moment hyperplane on the translated Chow open is much larger than the realized locus. For example two distinct translates with moments \(q,-q\) have reduced degree-eight union and zero moment but are not a CI: type \((2,4)\) would require a common quadric, and the unique quadrics differ; type \((1,8)\) would require a plane. Closure of the covered CI cycle loci remains in this hyperplane, even when their schemes cease to be CIs. No general inclusion for arbitrary CIs is established.

Haiman–Sturmfels' [multigraded Hilbert schemes](https://escholarship.org/uc/item/8gv0g7md) are projective for a positive grading. Ordinary-degree graded limits preserve the Hilbert function, and their projectivizations preserve the cycle here because the intrinsic torus fixes the original cycle. Neither freeness over \(A\) nor CMness follows. For an explicit actual translated-cycle CI put
\[
 f=x^4-z^3w,\quad g=y^4-zw^3,\quad I=(f^2,g^2+z^4f).
\]
The reduced intersection \((f,g)\) consists of four distinct quartics (the possible values of \(xy/(zw)\) are fourth roots of unity). The displayed pair is proper with the same radical and total degree 64. Its full minimum-weight limit is calculated below: it has \(z\)-torsion and is not \(A\)-flat, but its pure hull is the invariant CI \((f,g^4)\), hence ACM. Thus the failure of flatness of the full boundary is compatible with applying the parity theorem after removing its embedded endpoint correction. Compare the [existing full-limit controls](../torus_hilbert_boundary.md).

Even the ordinary CI Hilbert function plus invariance and translated support is insufficient for moment vanishing in the graded Hilbert scheme. On the smooth quadric \(Q=V(Q_0)\), \(Q_0=zw-xy\), take the Cartier divisor \(D=4C_0\), of class \((4,12)\) up to exchange, degree 16 and arithmetic genus 33. Thus its Hilbert polynomial is the \((4,4)\) polynomial, but \(M_1=4\). The graded Hilbert-function difference \(h_{(4,4)}-h_D\), beginning at degree two, is
\[
 1,4,8,12,15,16,15,12,7,0,\ldots .
\]
Indeed \(h_D(n)=(n+1)^2-h^0(Q,\mathcal O_Q(n-4,n-12))\), by the surjection onto quadric sections, and the CI function follows from its Koszul series. This difference, shifted back by two, is an O-sequence by Macaulay's growth criterion (and is zero thereafter). Choose an Artinian monomial ideal \(K\) of the four-variable polynomial ring with that quotient Hilbert function. Put \(J=Q_0K+(I_D)_{\ge12}\). Below degree 12 the only equations of \(D\) are multiples of \(Q_0\); from degree 12 onward \(J=I_D\). Thus \(J\) is bihomogeneous for the intrinsic weights, has exactly the \((4,4)\) graded Hilbert function, and saturates to \(I_D\). Its moment is nonzero. This is a nonsaturated graded ideal, not a demonstrated degeneration of an actual CI. The example rules out the stronger Hilbert-function-only proposal, not the conjecture for actual limits. It complements the [existing Cartier-quadruple control](../quartic_specialization_and_symbols.md#6-what-the-symmetric-algebra-does-and-does-not-explain).

### An actual boundary with an ACM pure hull

The preceding \((8,8)\) example follows from a general elementary
flat-limit calculation. Let \(P,Q,H\) be a homogeneous regular
sequence in \(S=k[z,w,x,y]\), with degrees \(p,q,2q-p>0\).
For an integer \(r>0\), take the closure of the proper pairs
\[
                  (P^2,HP+t^rQ^2),\qquad t\ne0.
\]
The full special ideal, its pure hull, and their quotient are
\[
 \begin{aligned}
 J&=(P^2,HP,PQ^2,Q^4),& I_X&=(P,Q^4),\\
 0\longrightarrow S/(P,H,Q^2)(-p)&\longrightarrow S/J
       \longrightarrow S/(P,Q^4)\longrightarrow0.       \tag{DG1}
 \end{aligned}
\]
The first map is multiplication by \(P\). The height-three hypothesis
on \((P,Q,H)\) is essential to the finite-point correction.

**Proof.** Parameter saturation gives \(PQ^2\) from
\(P(HP+t^rQ^2)-HP^2\), then \(Q^4\) from
\(Q^2(HP+t^rQ^2)-H(PQ^2)\), dividing by \(t^r\) each time.
Thus the displayed \(J\) is contained in the full special ideal.
Since \(\gcd(P,Q)=1\),
\(J:P=(P,H,Q^2)\): in a relation modulo the first three
generators, divisibility of \(Q^4e\) by \(P\) forces
\(P\mid e\). This proves (DG1).
Its first and last terms are CM of dimensions one and two, so
\(\operatorname{depth}S/J\ge1\) and \(J\) is saturated.
With Hilbert-series variable \(v\), the numerator of (DG1) is
\[
 (1-v^p)(1-v^{4q})+
 v^p(1-v^p)(1-v^{2q-p})(1-v^{2q})
                    =(1-v^{2p})(1-v^{2q}).
\]
It is exactly the generic CI\((2p,2q)\) numerator. Degreewise
flatness of the parameter-saturated closure forces equality of its
special ideal with \(J\). The kernel sheaf in (DG1) is
zero-dimensional of length \(2pq(2q-p)\), and its quotient is pure,
proving the pure-hull claim. Both cycles are \(4[V(P,Q)]\).
If the forms are torus eigenforms and \(HP\) has smaller weight
than \(Q^2\), the family with \(r\) equal to the weight gap
is the minimum-weight orbit degeneration. \(\square\)

For \(P=f,Q=g,H=z^4,p=q=4\), their weights are \(4,12,0\),
so \(r=20\). Consequently
\[
 \operatorname{in}_{\min T}I=(f^2,z^4f,fg^2,g^4),\qquad
 I_X=(f,g^4).
\]
The pure hull is an invariant CI of type \((4,16)\). The embedded
correction \(S/(f,z^4,g^2)(-4)\) has length \(128\) at
\(p_\infty=[0:0:0:1]\). It changes the Hilbert polynomial from
\(64n-512\) for the pure hull to \(64n-384\) for the full
\((8,8)\) limit, without changing its cycle. The opposite limit is
the proper invariant CI \((f^2,g^2)\).

This explains why the full boundary can lose projection flatness while
its invariant pure hull still computes zero moment by the ACM parity
theorem. It resolves the earlier uncertainty about this example's pure
hull, not the arbitrary-limit question. Vanishing for the original pair
was already covered by its sign-eigen generator. Independent review on
November 30 reconstructed (DG1), parameter saturation, the Hilbert
numerator, purity, the degree generalization and the length-128 correction.

### A further actual-source test

The symmetric AS7 control tests a source built on the non-invariant
exceptional quartic pair, beyond the eigenform hypothesis of (DG1).
Set
\[
 A=x^3-z^2y,\quad B=y^3-xw^2,\quad D=x^2y^2-z^2w^2,
\]
\[
 F=yA+xB,\quad G=D+xA+yB,\quad H=z^3x+w^3y,
 \qquad I=(F^2+HG,G^2).
\]
This is the [actual AS7 construction](sign_source_controls.md#1-breaking-ideal-symmetry-while-retaining-an-eigen-generator)
with cycle \(8[C_{1,1}]+8[C_{1,-1}]\). Reversal
\((z,x,y,w)\mapsto(w,y,x,z)\) fixes the source and exchanges
its two intrinsic limits. An exact characteristic-zero
[replay](chow_spectral_directional_filtration.support/as7_boundary.sing)
computes the full minimum-weight initial ideal, with numerator
\((1-q^8)^2\), and identifies its pure hull as
\[
 K=(A,B^8):(zxyw)^\infty,
 \qquad
 0\to S(-23)\oplus S(-24)
 \to S(-3)\oplus S(-22)^2\to K\to0.
\]
Saturation by \(zw\) removes exactly the projective embedded
endpoint contributions and any irrelevant torsion. There can be no
isolated embedded point in the coordinate torus, since its longitudinal
orbit is one-dimensional and the associated-point set is finite.
The resolution proves that **both pure hulls are ACM**. Their polynomial
is \(64n-650\), so each full limit has total embedded correction
266. Reversal exchanges limits; it does not determine how that length
is distributed between the two endpoints of a single limit.

A distinct reviewer replayed the full initial and saturation calculation,
checked its geometric interpretation and reconstructed a Hilbert--Burch
certificate. This bounded probe does not establish that one pure hull
is always ACM. A direct calculation for the iterated AS7b source was
stopped as it became substantially more expensive, with no result for
that candidate. The completed examples favor retaining the source's
multiplication maps as the next structural question, rather than
expanding a sequence of larger initial ideals.

## Follow-up: canonical outer layers, and reassessment

For sole support, the blowup base carries the rank-four orbit algebra \(\mathcal R\), the explicit lift through the \(A_3\) resolution above. The quotient \(\widetilde E\to\mathcal R\) extends the generic reduction because \(\mathcal R\) is flat and the original equations vanish generically. Its kernel is \(\mathcal F^1\), a vector bundle. On the exceptional line \(D\), the orbit family has ideals \((xy,sx^2-ry^2,x^3,y^3)\) for \([r:s]\), including \(rs=0\). Its graded pieces have degrees 0,1,2 and bundles \(\mathcal O_D,\mathcal O_D^2,\mathcal O_D(1)\), the last from the moving degree-two relation. Hence \(\mathcal R_D=\mathcal O_D^3\oplus\mathcal O_D(1)\). Since \(\widetilde E_D=B\otimes\mathcal O_D\), its kernel has splitting \(\mathcal O_D^{4m-5}\oplus\mathcal O_D(-1)\). With a fixed CI dualizing generator, the Gorenstein pairing identifies \(\mathcal S=\operatorname{Ann}(\mathcal F^1)\) with \(\mathcal R^\vee\); thus \(\mathcal S_D=\mathcal O_D^3\oplus\mathcal O_D(-1)\). In the generic curvilinear case this is the saturated final layer \(\mathcal F^{m-1}\) (for \(m>1\)).

Every \(\mathcal F^j\) is locally free on the smooth blown-up surface: it is the kernel of a map from a vector bundle onto a torsion-free quotient, so satisfies the depth-two/reflexivity criterion. Each \(\mathcal F^j/\mathcal F^{j+1}\) is torsion-free, as a subsheaf of \(\widetilde E/\mathcal F^{j+1}\). Thus the filtration inclusions remain injective on restriction to the exceptional Cartier divisor: its local equation is a nonzerodivisor on these quotients, so the relevant \(\operatorname{Tor}_1\) vanishes. The successive quotients need not be vector bundles, and their restrictions can have torsion at exceptional points. Annihilator lattices are saturated; when the generic associated graded is Gorenstein, perfect graded duality gives \((\mathcal F^j)^\perp=\mathcal F^{\ell-j}\) by equality generically. Otherwise Iarrobino's symmetric decomposition of Artinian Gorenstein algebras suggests a relative refinement, rather than forcing the same equality.

In the generic curvilinear case, an invertible \(\mathcal R_D\)-module of reduced degree \(e\) has underlying vector bundle degree \(1+4e\): the augmentation ideal filtration has graded pieces twisted by its reduced line bundle. The final layer instead has degree \(-1\), so is not invertible as an \(\mathcal R_D\)-module. This is also visible in the two nongorenstein orbit fibers at the ends of \(D\). It does not force a nonzero moment or identify a sufficient condition for its vanishing.

An actual balanced control is \(F=f^2,\ G=g^2+z^3xf\) for \(f=x^4-z^3w,\ g=y^4-zw^3\). Over the original projection base its generic transverse algebras at the four orbit components are curvilinear of length four; the saturated flag is \((f,g)\supset(f)\supset(fg)\supset0\). The successive quotients are free over the base. In detail one can work over \(A[f,g]\), with the free basis \(x^iy^j\) for \(0\le i,j<4\), and then use the relations \(f^2=0,\ g^2=-z^3xf\) to obtain the free basis on the four blocks \(1,g,f,fg\) (or the filtration by \(f\) and the two free subquotients modulo \(f\)). The quotient \((f)/(f,g)^2\) is \(S/(f,g,z^3x)\) up to the \(f\)-generator shift, since \((f,g)^2=(fg,z^3xf)\) in the full algebra. The multiplication defect is present even at zero moment. This flag is for the four-translate control on the original base, not the sole-support orbit family on the blowup.

**Research decision:** park further study of \(\operatorname{Sym}^j_{\mathcal R}(\mathcal F^1/\mathcal F^2)\to\mathcal F^j/\mathcal F^{j+1}\) and the opposite annihilator flag. The outer layer geometry is explicit, but the balanced control demonstrates that existence of a multiplication defect or of a flat flag does not distinguish the conjecturally impossible cycles. No link from the remaining intermediate layer maps to the symplectic pairing has been established, and novelty relative to the existing conormal-filtration literature is unverified. Redirect to the [spectral collision and forgetful geometry](spectral_forgetful_collision_strata.md); the original transcript is preserved in [the conversation record](../../investigations/spectral-forgetful-chat/README.md).

## Independent geometric review scope

The integration review independently reconstructed the ray-family ideal inclusions and Loewy bound, the first-order recurrence and its CI-duality interpretation, the displayed degeneration controls, the exceptional-line outer-layer splittings, saturation and annihilator arguments, and the balanced control's free flag and multiplication defect. It corrected the nonzero-\(c\) hypothesis in the coefficient test and the behavior of saturated filtration inclusions under Cartier restriction. The norm, parity and symplectic theorems remain inherited inputs; the proposed relative symmetric decomposition, any connection from intermediate multiplication maps to the moment, and comparison with the full Morales–Simis formulas remain unproved or unchecked as stated. The review does not turn the stopping decision into a theorem excluding all future uses of the filtration.

The [middle-cubic directional degree bound](middle_cubic_bound_and_full_fibers.md) measures the degree of the minimal polynomial of the middle character on the actual slice, not the coupled nilpotent filtration above. Its equality implies balance; no general transfer of this equality to unrestricted pairs is known.
