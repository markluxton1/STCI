# What forces the critical-degree quadric gluing

**Independent proof review (November 30, 2026).** Reconstructed the
parity separator, residual source-space and weaker parity-dimension
criteria, normal-bundle bound, critical linkage space, tangent-degree
limitation, and the exact used-quadric control including its generic
lengths and residual degree. Existing UM1 coverage is unchanged.

Work over an algebraically closed field of characteristic zero. Let
\(Y=V(F_a,G_b)\), \(a\le b\), be an actual proper homogeneous CI
whose entire cycle is \(\sum_i n_i[C_{[w_i:u_i:v_i]}]\), with
\(w_i u_i v_i\ne0\). Write \([z:x:y:w]=[x_0:x_1:x_2:x_3]\).
The question is the necessary implication \(Y\Rightarrow M_1=0\).
No converse or recovery of the defining surfaces is required here.

The [endpoint calculation](quadric_pencil_endpoint_residues.md#consequence-for-the-necessary-implication)
identifies the precise task. Set \(c=a+b-2\), \(L=V(z,w)\), and write
\[
 F=f_0+zp+wq+O((z,w)^2),\qquad
 G=g_0+zr+ws+O((z,w)^2),\qquad K=ps-qr.
\]
The binary forms \(f_0,g_0\) are a regular sequence. The critical
separator exists exactly when
\[
 K\in(f_0,g_0)_c,
 \qquad \operatorname{Res}_{f_0,g_0}(K)=2M_1.
\]
It represents \(M_{03}=F_zG_w-F_wG_z\) on the full endpoint
intersection in \(V(w)\), and zero on the full endpoint intersection
in \(V(z)\). This account gives a constructive forcing mechanism in
the already-proved residual-speciality classes, and investigates why
the immediate ruling and tangent arguments do not extend it universally.

## A direct separator from one symmetric defining equation

Let \(\tau[z:x:y:w]=[z:-x:-y:w]\). The displayed translated
quartics are preserved by \(\tau\): on their parametrizations it is
\([s:t]\mapsto[s:-t]\). This uses their particular monomial graphs,
not just the numerical bidegree of an arbitrary curve on a quadric.

**Elementary separator lemma.** For any proper homogeneous pair avoiding
\(L\), if one actual generator is a \(\tau\)-eigenform, then
\(K=0\) as a polynomial and the critical separator exists.
The translated-cycle hypothesis is needed only to identify its vanishing
class with \(2M_1\).

Indeed suppose \(\tau F=\epsilon F\). Avoidance of \(L\) implies
\(f_0\ne0\): otherwise the positive-degree binary form \(g_0\)
would give an intersection point on \(L\). Thus
\(\epsilon=(-1)^a\). Every first normal term \(zp+wq\) has
the opposite sign, since \(p,q\) have degree \(a-1\) in \(x,y\).
Consequently \(p=q=0\), and \(K=0\), regardless of the mate.
The same argument applies if \(G\) is the eigenform.

This constructs a numerator, rather than merely proving its residue zero:
\[
             \boxed{N(z,x,y,w)=M_{03}(z,x,y,0).}       \tag{G1}
\]
It is homogeneous of degree \(c\). Since its restriction to \(L\)
is zero, it is divisible by \(z\). On \(V(w)\) it equals
\(M_{03}\); on \(V(z)\) it is zero. Hence it has the required
classes on the entire finite endpoint schemes, including nilpotents.

Geometrically, \(\tau\) fixes the gluing line projectively and acts
by minus one on its normal directions. A homogeneous eigen-equation
that is nonzero along that line has no first-order normal variation.
The alternating variation of the two equations therefore vanishes.
This gives a direct characteristic-zero proof of the existing
[one-sign-eigen-equation consequence](sign_symmetry_and_actual_sources.md#1-one-sign-eigen-equation-is-sufficient),
without constructing a second CI by multiplying mates.

## How the quartic geometry can force that actual equation

Put \(D=Y_{\mathrm{red}}\), and let \(R\) be the residual to \(D\)
inside this same CI, with ideal \((F,G):I_D\). The accepted
[residual source-space identity](chow_moment_residual_speciality.md#1-a-low-degree-symmetry-criterion-from-linkage)
is
\[
 (I_D)_a/(F,G)_a\simeq H^0(R,\omega_R(4-b)),\qquad
 \dim (I_D)_a-\dim(F,G)_a=h^1(R,O_R(b-4)).              \tag{G2}
\]
It follows from Noether linkage and Serre duality; the CI Koszul
resolution gives the needed surjectivity on global sections. This is
about the actual degree-labelled equations, not arbitrary containing
surfaces.

If \(H^1(R,O_R(b-4))=0\), every degree-\(a\) equation of the reduced
arrangement is already in the actual smallest generator space. The
arrangement is preserved by the intrinsic action of weights \((0,1,3,4)\),
so that source space is preserved as well. When \(a<b\), it is the
line \(kF\), making \(F\) an eigenform. When \(a=b\), it is the
plane \(\langle F,G\rangle\), and an eigenbasis is an actual
generating pair. Apply (G1). A constant change of generators scales
\(M_{03}\) by its determinant, so the separator transfers to the
original pair.

Thus the known residual vanishing gives the constructive chain
\[
 H^1(R,O_R(b-4))=0
 \ \Longrightarrow\ \text{the smallest actual source space is invariant}
 \ \Longrightarrow\ \text{an actual eigen-equation}
 \ \Longrightarrow\ N\text{ in (G1)}.
                                                               \tag{G3}
\]

Full invariance of the smallest source space is stronger than needed.
Let \(e=\dim(F,G)_a\), so \(e=1\) if \(a<b\) and \(e=2\) if
\(a=b\). The accepted
[source-space parity bound](chow_moment_residual_speciality.md#source-space-parity-and-residual-speciality)
shows that already
\[
 h^1(R,O_R(b-4))<e
 \quad\Longrightarrow\quad
 \text{one actual smallest-degree generator is a sign eigenform}.
                                                               \tag{G3a}
\]
Indeed put \(W=(F,G)_a\subset V=(I_D)_a=V^+\oplus V^-\).
If \(W\) contains no sign eigenvector, both projections
\(W\to V^\pm\) are injective. Then \(\dim V\ge2e\), whereas
(G2) gives \(\dim V=e+h^1<2e\). In equal degrees a constant
change of the two generators now supplies the eigen-equation and (G1).
Thus residual speciality one also forces gluing when \(a=b\), without
requiring the whole source plane to be invariant.

The \((1,3)\) geometry enters quantitatively through its normal bundle.
Adjunction on the canonical smooth quadric gives
\(N_{C/Q}=O_{\mathbf P^1}(6)\), while \(N_{Q/\mathbf P^3}|_C=O(8)\).
The [accepted nontrivial normal extension](../../results/quartic_conormal_characteristic_jump.md#statement)
has middle term \(N_{C/\mathbf P^3}=O(7)^{\oplus2}\). If precisely
one component has multiplicity \(n\ge2\), the residual has length
\(n-1\) along that quartic. Its ideal-power layers are quotients of
\(O(-7j)^{\oplus(j+1)}\), \(0\le j\le n-2\). Consequently
\[
                 4b\ge7n+1
 \quad\Longrightarrow\quad H^1(R,O_R(b-4))=0.          \tag{G4}
\]
The filtration proof, including torsion in the layers, is in the
[residual-speciality owner](chow_moment_residual_speciality.md#2-one-repeated-component-with-arbitrary-multiplicity).
In particular one doubled component with any number of simple companions
is covered in every bidegree. Reduced whole CIs are covered as well,
since their actual ideal is the invariant reduced ideal.

These are explanations and an explicit separator for existing vanishing
classes. Neither the normal splitting nor (G2) proves the residual
cohomology zero for arbitrary repeated arrangements. A separator might
also exist when that cohomology is nonzero; (G3) is sufficient only.

## Critical numerators as normal motions inside a quadric

There is another precise contribution of the \((1,3)\) geometry.
Choose a reduced component \(C\subset Y\), and let \(D_C\) be its
residual in the actual CI. Noether linkage gives
\[
 (\mathcal I_{D_C}/\mathcal I_Y)(c)\simeq\omega_C(2)
       \simeq O_C(C)\simeq N_{C/Q}\simeq O_{\mathbf P^1}(6).
                                                               \tag{G5}
\]
Here \(K_Q=-2H\) and \(C^2=6\). Since \(Y\) is ACM,
\[
 H^0(\mathcal I_{D_C}(c))/H^0(\mathcal I_Y(c))
       \simeq H^0(C,N_{C/Q}),
\]
a seven-dimensional space. This specializes the standard linkage
duality, including residual schemes with shared components; see
[Franco--Kleiman--Lascu, Propositions 2.1 and 2.3](https://arxiv.org/pdf/math/0003075).
Thus actual critical-degree forms vanishing on the residual are supplied
by normal motions of the selected quartic inside its canonical quadric.

The [restriction-map computation](normal_motion_endpoint_restriction.md)
now determines the image of the sum of these section spaces. Its
collective kernel allows precisely zero-sum residue transfers between
branches, leaving one aggregate condition. For the prescribed endpoint
class, image membership is equivalent to \(M_1=0\), and then the
class itself is zero on the full endpoint scheme. Thus the image has
been computed; it supplies no additional universal vanishing condition.

Excess Cayley--Bacharach does not currently supply the membership.
On a used quadric, the residual endpoint support meets the excess curve;
the theorem's disjointness and additional numerator-vanishing hypotheses
are not automatic. Moreover the stronger clean-excess splitting for
the triple \((F,G,Q)\) would make \(O(7)^2\) a direct summand of
\(O(4a)\oplus O(4b)\oplus O(8)\), impossible by uniqueness of
splitting on \(\mathbf P^1\). These are specific failed hypotheses of
[Ein--Lazarsfeld's excess-vanishing comparison](https://www.math.stonybrook.edu/~roblaz/Reprints/Ein.Laz.CB.pdf),
not a general exclusion of a linkage or residue proof.

## The immediate tangent equations stop one degree too high

The intrinsic quartic tangent identities include
\[
 2xM_{01}=wM_{03},\quad 2yM_{02}=-3wM_{03},\quad
 2xM_{13}=-3zM_{03},\quad 2yM_{23}=zM_{03}
 \pmod{(F,G)}.
\]
They follow from the generic mixed-minor/socle calculation and CI
unmixedness, as in the [spectral--Jacobian proof](spectral_jacobian_first_jet_bridge.md#2-jacobian-identity-for-any-proper-translated-cycle-ci).
All terms have degree \(c+1\). In
\(\mathscr A=k[x,y]/(f_0,g_0)\), degree \(c\) is the socle and
\(\mathscr A_{c+1}=0\). Thus ordinary restriction of these identities
to \(L\) cannot distinguish a zero critical class from a nonzero one.
One cannot cancel a coordinate in the Artin quotient.

Differentiation must also retain the actual equation cofactors.
For example write \(2xM_{01}-wM_{03}=UF+VG\). On differentiating
in \(w\) and then restricting to \(L\), reduction modulo
\((f_0,g_0)\) still leaves \(U|_L q+V|_L s\), together with
mixed second normal derivatives on the left. Differentiation does not
preserve the ideal \((F,G)\). An elimination of these terms using
the full pair would be new input, and has not been established here.

## Exact used-quadric restrictions still require normal compatibility

A single control tests whether the same pair's exact restrictions on
every used quadric might already supply the missing cofactors. Put
\[
 f=x^4-z^3w,\qquad g=y^4-zw^3,\qquad
 P=(xy)^4-(zw)^4,
\]
and take the actual degree-twelve pair
\[
 F=f^3+\lambda zPx^3,\qquad
 G=g^3+\mu wPy^3.                                      \tag{G6}
\]
On all four quadrics dividing \(P\), the restrictions are exactly
\(f_Q^3,g_Q^3\), including their residual divisors and syzygies.
At \(\lambda=\mu=0\) the entire cycle is the four translated
quartics, each with multiplicity nine. For every parameter value the
central restrictions are \(x^{12},y^{12}\), ensuring a proper CI
avoiding \(L\). But
\[
 p=\lambda x^7y^4,\quad s=\mu x^4y^7,\quad q=r=0,
 \qquad K=\lambda\mu x^{11}y^{11}.                    \tag{G7}
\]
Its binary residue is \(\lambda\mu\), so the critical separator
fails for \(\lambda\mu\ne0\).

This pair then has residual curves, as can be seen without assuming
UM1. Substitution on any translated quartic shows that the only ones
contained are \([s^4:s^3t:u st^3:t^4]\), \(u^4=1\): the two
terms of \(F\) have different intrinsic weights, forcing \(v=1\)
and \(u^4=1\). At each such component \(f,g\) are transverse
normal parameters and \(P=y^4f+z^3wg\). The leading parts of both
perturbed equations are proportional to \(P\). Eliminating it leaves
a nonzero cubic in the remaining normal parameter, so the generic
length is three. Explicitly on \(z=1\), \(x=\rho,y=u\rho^3,w=\rho^4\),
the cubic coefficient after eliminating the linear term is
\(-\rho^{24}-(\mu u^3/\lambda)\rho^{10}\ne0\).
The four quartics account for degree \(4\cdot4\cdot3=48\),
leaving residual degree \(144-48=96\).

Thus this is a control of the proposed restriction argument, not a
counterexample to the necessary implication. It pinpoints why an
extension to all actual whole cycles must use the normal compatibility
and full intersection multiplicities, even while retaining the same
two global equations. The positive mechanism (G3) does use that actual
scheme structure, through its residual and smallest source space.

## Resulting research position

The forcing mechanism established here is control of the actual source
space by residual cohomology, followed by the explicit separator (G1). The
\((1,3)\) normal geometry gives useful hypotheses making that happen,
and also supplies the concrete critical numerator space (G5).
The tangent identities and exact restrictions on the used quadrics do
not by themselves complete the argument. Universal gluing remains open.

The [completed restriction comparison](normal_motion_endpoint_restriction.md#the-exact-remaining-obligation-on-the-two-global-equations)
requires no eigen-equation or residual-speciality vanishing. It shows
that the desired class is already an endpoint socle class with coefficient
\(2M_1/ab\). To prove universal gluing, a further actual-source argument
must kill that coefficient, equivalently prove
\(M_{03}\in(F,G,zw)\). There is no remaining independent problem of
constructing a nonzero normal-motion lift of this particular class.
