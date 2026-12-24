# Actual CI deformations over a repeated Chow cycle

**Independent review, November 30, 2026.** Correctness and generalizations
independently reconstructed (D1)–(D9), including the global homogeneous
witness, the quadratic rank and the actual-incidence qualifications. Their
concern about arbitrary affine CI tangents was resolved by the direct
residue integration-by-parts proof below. Geometry, literature, editorial
and research-picture reviews checked the embedded/cycle distinction,
the primary norm/trace input, exposition and synthesis against earlier
controls. The review does not establish first-moment vanishing outside
the inherited proved cases or determine the tangent image of the whole
translated incidence.

Work over an algebraically closed field of characteristic zero. This
account studies the map from actual homogeneous CI ideals to their Chow forms. It proves
that two realizations of the same repeated translated cycle can have
different first-order Chow images, and separates that phenomenon from the
quadratic behavior of the first spectral coefficient at the displayed
sources. The formerly proposed universal implication actual whole
translated CI cycle \(\Longrightarrow h_1=0\) is false by the
[quartic–quintic counterexample R-0089](../../results/quartic_quintic_nonzero_first_moment.md).
The displayed balanced families remain controls for the geometry of
the source-to-Chow map; they do not realize a sole-supported CI.

The **reduced translated incidence** means the reduced inverse image of
the entire-translated-cycle locus under this source-to-Chow map. Regular
identities holding on its geometric points therefore hold on this
reduced scheme, including on its tangent vectors. No analogous statement
is presumed for a larger infinitesimal thickening of that incidence.

## The trace differential and the embedded ideal

Let \(K\) have characteristic zero and let
\(A=K[x,y]/(F,G)\) be a finite complete intersection. Write
\(J=F_xG_y-F_yG_x\), use the ordered residue with orientation
\(dx\wedge dy\), and put \(\{h,j\}=h_xj_y-h_yj_x\).
For the embedded first-order deformation
\[
 (F+\epsilon U,G+\epsilon V),\qquad \epsilon^2=0,
\]
and a fixed ambient polynomial \(h\),
\[
 \boxed{\quad
 d\operatorname{Tr}(h)(U,V)
 =\operatorname{Res}_{F,G}
       \bigl(-U\{h,G\}+V\{h,F\}\bigr).
 \quad}                                                     \tag{D1}
\]
Here \(U,V\) range over \(A\), since the CI conormal module is
\(I/I^2\simeq A^2\). This is the all-polynomial version of the
reviewed [second-layer residue differential](second_layer_source_compatibility.md#1-actual-source-layers-and-their-quadratic-response),
where \(h\) is quadratic and \(U,V\) have specified degrees.

**Proof.** Use \(\operatorname{Tr}(h)=\operatorname{Res}(hJ/(FG))\),
where the notation includes the differential \(dx\wedge dy\).
Differentiating gives
\[
 \operatorname{Res}\left(
 \frac{h(\{U,G\}+\{F,V\})}{FG}
 -\frac{hJU}{F^2G}-\frac{hJV}{FG^2}\right).
\]
Residues of total derivatives vanish. Apply this to
\(d(hU\,dG/(FG))\) and \(d(hV\,dF/(FG))\). The resulting
identities replace the two double-pole terms by
\[
 \operatorname{Res}\frac{U\{h,G\}+h\{U,G\}}{FG},\qquad
 -\operatorname{Res}\frac{V\{h,F\}+h\{V,F\}}{FG},
\]
respectively, and cancellation gives (D1). This argument uses the
residue transformation and differentiation laws on finite-flat local
CI deformations, so it does not require a reduced central algebra or
a fixed global bound on the representatives of \(U,V\). On a reduced
fiber it is simply implicit differentiation of the roots. \(\square\)

Perfect residue duality now gives an exact intrinsic criterion:
\[
 \boxed{\quad d\operatorname{Tr}(h)=0
 \text{ on every embedded CI tangent}
 \iff \{h,I\}\subseteq I.\quad}                             \tag{D2}
\]
Thus the cotangent directions killed by the CI-to-cycle differential
are Hamiltonians whose vector fields preserve the **embedded ideal**.
The right side is unchanged by replacing the two generators of that
ideal. It is not a condition merely on its radical. For homogeneous
sources, restrict (D1) to the actual global generator-degree spaces;
one cannot replace those spaces by arbitrary local \(A^2\) when
claiming a globally realizable direction. The test \(h\) is an
ambient polynomial, not its class modulo \(I\): an element of \(I\)
can have zero trace at the given point and a nonzero trace derivative.

For a finite transverse slice, its norm polynomial
\(\det(TI-M_h)\) is a Chow coordinate. Consequently the family of
trace differentials is genuinely cycle cotangent information. The
norm/trace correspondence is Baranovsky,
[*Norm functors and effective zero cycles*](https://arxiv.org/abs/0902.4763),
§2.2 and §3.1. His Example (2) identifies the cotangent space at
\(n[P]\) of a smooth surface's symmetric power with
\(\mathfrak m_P/\mathfrak m_P^{n+1}\). This includes infinitesimal
splitting directions beyond the two-dimensional moving-support
diagonal. Traces on a field-valued fiber discard nilpotents; their
derivatives in families can retain them. Reducing \(A\) before using
(D1) would discard precisely the information in (D2).

## Identical Chow cycles with different actual-source differentials

Use \((z,x,y,w)=(x_0,x_1,x_2,x_3)\) and set
\[
 P=x^4-z^3w,\qquad Q=y^4-zw^3,\qquad H=z^3x.
\]
The reviewed [fixed-cycle family](residue_cycle_and_scheme.md#4-same-cycle-and-central-pairing-different-generic-local-algebras)
is
\[
 I_\tau=(P^2+\tau H Q,Q^2).                                  \tag{D3}
\]
These are actual proper homogeneous CIs of type \((8,8)\), free of
rank 64 over \(B=k[z,w]\), with the same entire cycle
\[
 4\sum_{\zeta^4=1}[C_{[1:\zeta:1]}].
\]
Their generic local algebra changes from the square algebra at
\(\tau=0\) to a curvilinear algebra at \(\tau\ne0\). The following
calculation determines an actual effect of that change on the map,
using the same degree-\((8,8)\) source throughout.

Take \(L=x^3w\), hold the first generator fixed, and perturb the
second generator by \(\epsilon P L\). For multiplication by the
fixed ambient polynomial \(PQ\),
\[
 \boxed{\qquad
 d\operatorname{Tr}_{B[x,y]/I_\tau\,/B}(PQ)(0,PL)
       =48\tau z^6w^2.
 \qquad}                                                    \tag{D4}
\]
At \(\tau=0\), every embedded CI tangent, even one not induced by
global homogeneous equations, instead annihilates this observable:
\[
 d\operatorname{Tr}(PQ)_{I_0}=0.                              \tag{D5}
\]
Hence the actual homogeneous CI-to-Chow differential has different
images at two points lying above **exactly the same Chow point**.
This conclusion concerns differential images, not just nonisomorphic
algebras in a cycle fiber.

**Proof.** The following identity works more generally for a proper
equal-degree pair \((P,Q)\) and forms \(H,L\) of that degree, on a
finite transverse slice where the perturbed pair is finite:
\[
 d\operatorname{Tr}(PQ)_{(P^2+\tau HQ,Q^2)}(0,PL)
       =3\tau\operatorname{Tr}_{K[x,y]/(P,Q)\,/K}(HL).         \tag{D6}
\]
Indeed, with \(J_0=\{P,Q\}\), (D1)'s numerator is
\[
 PL\{PQ,P^2+\tau HQ\}
 =PL\bigl((-2P^2+\tau HQ)J_0
              +\tau Q^2\{P,H\}+\tau PQ\{Q,H\}\bigr).
\]
Modulo \((P^2+\tau HQ,Q^2)\) this is
\(3\tau PQHLJ_0\). The residue transformation law, applied to
\[
 \begin{pmatrix}P^4\\Q^2\end{pmatrix}
 =\begin{pmatrix}P^2-\tau HQ&\tau^2H^2\\0&1\end{pmatrix}
   \begin{pmatrix}P^2+\tau HQ\\Q^2\end{pmatrix},
\]
gives
\[
 \operatorname{Res}_{P^2+\tau HQ,Q^2}(PQHLJ_0)
 =\operatorname{Res}_{P^4,Q^2}(P^3QHLJ_0)
 =\operatorname{Res}_{P,Q}(HLJ_0)
 =\operatorname{Tr}_{K[x,y]/(P,Q)}(HL).
\]
The middle equality is the standard power-of-generators residue
transformation. This proves (D6). In the displayed homogeneous
example, \(HL=z^3w x^4\equiv z^6w^2\pmod{(P,Q)}\), and the
original quartic-pair algebra has rank 16. This proves (D4) over
\(K=k(z,w)\), hence over \(B\) since the trace is polynomial.
At \(\tau=0\),
\(\{PQ,P^2\}=-2P^2J_0\) and
\(\{PQ,Q^2\}=2Q^2J_0\); (D2) proves (D5). \(\square\)

This direction explicitly leaves the whole-translated-cycle incidence.
For an arbitrary such cycle, homogeneous factor coordinates give
\[
 \operatorname{Tr}(PQ)
 =4z^4w^4\sum_i n_i
 \left(\frac{w_i}{v_i}-1\right)
 \left(\frac{u_i^4}{w_i v_i^3}-1\right).                    \tag{D7}
\]
This follows on each quartic from
\(x^4=(w_i/v_i)z^3w\) and
\(y^4=(u_i^4/(w_i v_i^3))zw^3\); each curve has four points on
the generic projection fiber, counted with its cycle multiplicity.
Thus every tangent to the reduced translated incidence has
\(d\operatorname{Tr}(PQ)\) in \(kz^4w^4\). Formula (D4) is outside that line when
\(\tau\ne0\). The distinction remains after retaining simultaneous
ambient symmetries: the calculation uses one fixed ambient frame and
compares actual ideals in it, rather than changing components
independently. No assertion about the dimension or equality of the
tangent images of the translated incidence itself is made.

### The fixed Chow point does not determine liftable translated splittings

For (D3) at \(\tau=0\), the family
\[
 (P^2,Q^2-t^2(zw^3)^2)
\]
splits each weight-four component into two weight-two translates, all
on \(P=0\). Indeed each \((P,Q\pm tzw^3)\) has cycle given by the
four roots for \(y^4=(1\mp t)zw^3\); the four translated quartics
exhaust its degree, and Cartier additivity gives the weights. The
displayed pair is a relative CI: the central sequence is regular, and
over the completed parameter the quotient is flat by the regular
sequence criterion. For \(\tau\ne0\) that same Chow arc cannot lift
through \(I_\tau\), even allowing both generators to move. At one of the
original points on \(z=w=1\), choose formal coordinates \(P,Q\)
(their respective \(x,y\) derivatives are nonzero). In any putative
lift, an equation limiting to \(P^2+\tau HQ\) exists by lifting the
degree-eight generator space. Its special \(Q\)-derivative is nonzero.
Hence it determines a single formal \(Q\) for every \(P,t\); the two
prescribed branches have the same \(P=0\) and distinct \(Q\). This
distinguishes actual liftable splittings, not values of \(M_1\) on the
fixed fiber. The exhibited moving cycle is balanced.

<a id="embedded-smoothing-from-reduced-translated-arrangements-is-closed"></a>

### A reduced Chow approach need not lift through the embedded source

Every reduced translated arrangement is fixed as an embedded scheme by
the intrinsic sign involution \(\iota(z,x,y,w)=(z,-x,-y,w)\). The
fixed locus is closed on each Hilbert scheme: it is the equalizer of the
identity and the induced involution on that separated scheme. Hence a
non-invariant CI cannot be reached by *any* flat embedded family of
reduced translated arrangements in the fixed ambient space.

This applies to (D3) for every nonzero shear parameter \(\tau\).
Both \(P,Q\) are even and \(H\) is odd. If \(I_\tau\) were invariant,
subtracting conjugate generators would put \(HQ\) in \(I_\tau\).
In degree eight this would be a scalar combination of its two
generators. Reduction modulo \(Q\) forces the coefficient of
\(P^2+\tau HQ\) to vanish, since \(P^2\notin(Q)\); the other term
cannot give \(HQ\) since \(H\) is not a multiple of \(Q\).
This rules out all fully reduced translated splittings through this
embedded source in the fixed ambient space, not just the prescribed
partially splitting arc above.

The shared Chow point nevertheless is a limit of reduced translated
CI cycles of the same type. Set
\[
 J_t=\bigl(P^2-t^2(z^3w)^2,\ Q^2-t^2(zw^3)^2\bigr).
\]
Both equations are monic binomials in \(P,Q\), respectively, and
factor into the quartics
\[
 x^4-(1+\epsilon t)z^3w,\qquad
 y^4-(1+\eta t)zw^3,\qquad \epsilon,\eta\in\{1,-1\}.
\]
For units \(a,b\), the pair \((x^4-az^3w,y^4-bzw^3)\)
has the four translated components
\(C_{[a:q:1]}\), where \(q^4=ab\). Their degrees exhaust its
degree sixteen, and the torus intersection is generically reduced.
The complete intersection has no embedded components, so it is the
reduced union. Apply this with \(a=1+\epsilon t\) and
\(b=1+\eta t\) over \(k((t))\), allowing an algebraic field
extension for the roots. The sixteen full factors are distinct:
different \(\epsilon\) give different first coordinates, and for
fixed \(\epsilon\) the two choices of \(\eta\) give disjoint
root sets. Their degrees exhaust the degree sixty-four intersection
\(J_t\), which is therefore a reduced translated arrangement.

The two degree-eight equations of \(J_t\) are monic in \(x\)
and \(y\), respectively; their quotient is free on
\(x^iy^j\), \(0\le i,j<8\), over \(k[[t]][z,w]\).
Thus this is a flat embedded CI family with special fiber
\(J_0=I_0=(P^2,Q^2)\). Its special cycle is exactly
\(4\sum_{\zeta^4=1}[C_{[1:\zeta:1]}]\), the cycle of every
\(I_\tau\). The cycle admits this reduced Chow approach, but for
\(\tau\ne0\) the approach cannot have embedded limit \(I_\tau\).

## The first spectral coefficient is quadratically critical at zero-jet sources

For an arbitrary proper homogeneous source avoiding \(V(z,w)\), write
\[
 \begin{aligned}
 F&=f+zp+wq+O((z,w)^2),\\
 G&=g+zr+ws+O((z,w)^2),
 \end{aligned}
 \qquad
 \Theta=\operatorname{Res}_{f,g}(ps-qr).
\]
Suppose all four first layers vanish at a source point:
\(p=q=r=s=0\). Then \(d\Theta=0\) on the entire homogeneous
CI source. For a source arc through that point, using dots for its
first-order coefficient variations,
\[
 \boxed{\quad
 \Theta(t)=t^2\operatorname{Res}_{f,g}
           (\dot p\dot s-\dot q\dot r)+O(t^3).
 \quad}                                                     \tag{D8}
\]
The central binary equations may vary: variation of their residue
functional only contributes starting at order three because its
numerator starts at order two. This argument works in local source
charts, so it does not require global frames of minimal generators.

For an actual whole-translated-cycle family over a reduced base,
the [reviewed first-jet bridge](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets)
identifies \(\Theta=2M_1\). In homogeneous Chow coordinates,
\[
 \mathcal H(A,B)=\prod_i(v_iA-u_iB)^{n_i},\qquad
 h_0=[A^m]\mathcal H,\quad h_1=[A^{m-1}B]\mathcal H,
 \qquad M_1=-h_1/h_0.
\]
Here \(h_0\) is a unit after a local trivialization of the Chow line
on the translated interior. Consequently, for such arcs,
\[
 h_1(t)
 =-\frac{h_0(0)}2t^2
       \operatorname{Res}_{f,g}(\dot p\dot s-\dot q\dot r)
       +O(t^3).                                             \tag{D9}
\]
In particular the first spectral coefficient is stationary to first
order at every zero-first-layer source, including **every member of
(D3)**. Their distinct full Chow differentials therefore do not give
distinct first-order \(h_1\) behavior. Infinitesimal families whose
geometric points alone are translated do not automatically qualify:
the bridge must hold on the actual reduced translated incidence, or
on a specified scheme structure where it has been proved.

The quadratic expression in (D8) is not automatically zero. If
\(a\le b\), the central Artin-Gorenstein algebra
\(\mathscr A=k[x,y]/(f_a,g_b)\) has a perfect pairing
\(\mathscr A_{a-1}\times\mathscr A_{b-1}\to k\), with both
factors of dimension \(a\). Thus on the four effective jet classes
\((\dot p,\dot q,\dot r,\dot s)\) it is a nondegenerate split
quadratic form of rank \(4a\). This is the two-vector version of
the existing [critical symplectic pairing](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets),
not a new source vanishing theorem. Its value on directions that
integrate **inside the whole translated incidence** remains the
relevant restriction. Even vanishing of this quadratic term would
leave higher orders and components without zero-jet specializations.

## Scope, synthesis and remaining geometric question

The Poisson-normalizer description applies to any finite planar CI in
characteristic zero. The global witness uses equal degrees to keep
\(P^2+\tau HQ\), \(Q^2\) and \(PL\) homogeneous in the same source
space. It proves that even complete paired Chow data does not
determine the source differential. The underlying phenomenon is not
peculiar to quartic multiplicity partitions; (D6) is a general
square-shear identity. The quartic instance matters because the
entire fixed cycle and both actual homogeneous realizations are
already known, and (D7) verifies exactly which incidence the witness
leaves.

Compared with the existing changing generic algebras, constant residue
pairing and changing endpoint cyclicity in
[the cycle/scheme account](residue_cycle_and_scheme.md), the new
content is the different first-order image of the **same actual
source-to-cycle map**. Compared with
[source-parameter geometry](chow_source_parameter_geometry.md), this
is a local differential distinction, independent of whether the
global source fiber is affine or contains complete curves. The
norm/trace cotangent description explains why forgetting the embedded
ideal before differentiating cannot compute that image.

The [December 24 changing-multiplicity comparison](orbit_endpoint_examples.md#changing-the-multiplicity-budget-on-a-retained-pair)
concerns a different family: the reduced pair is a prescribed subcurve
of a fixed-type \((4,5)\) interpolation with additional residual
degree. Its source identities do not identify the retained pair with the
entire cycle, or supply a flat degree-reduction operation on CI ideals.

This derivative in source coefficients is distinct from the derivative in
\((z,w)\) used by the [Hilbert-scheme symplectic lift](chow_hilbert_symplectic_form.md).
All members of (D3) have zero first normal layers, so their projection-family
differential at the binary center and their pulled-back two-form vanish,
although their source-to-Chow differential images differ. The central-CI
converse provides actual generators for a qualifying Hilbert lift; it does
not constrain these source-parameter tangents further.

For \(h_1\), these sources instead expose a quadratic criticality
already implicit in the first-jet formula. The known
[first-jet](first_jet_source_compatibility.md) and
[second-layer](second_layer_source_compatibility.md) controls admit
nonzero quadratic response while retaining a marked translated
component and selected trace conditions; their residual cycles leave
the translated family. Formula (D7) shows the same failure explicitly
for the new differential witness. Thus unrestricted source tangents
alone do not determine the image of the *actual whole-translated-cycle
incidence* in these source deformation spaces,
including whether it constrains the weighted support-block motion
and the quadratic expression (D8) at these balanced sources. R-0089
shows that the whole actual image need not be balanced. The local
formulas here identify restrictions to test on a specified incidence
component, rather than a missing universal vanishing mechanism.

The synthesis stops here because the available exact comparisons
identify a genuine embedded dependence of the map, but supply no
further restriction on that incidence. Universal embedded smoothing
from reduced translates in the fixed ambient space is false, even
though the displayed shared cycle has a reduced CI Chow approach.
Universal inclusion in the full fixed-degree reduced-CI Chow closure
is also false by the [exceptional quartic cycle](quartic_hilbert_chow_limits.md#chow-closure-and-full-opposite-limits).
Universal inclusion after spectral projection is false as well:
[R-0089](../../results/quartic_quintic_nonzero_first_moment.md) gives a
nonzero-moment \((4,5)\) source, whereas the same-degree reduced
spectral image is empty. This refutes UM1, without providing sole
support or settling the original STCI question.
The [powered exceptional comparison](spectral_closure_degree_tests.md#powered-exceptional-cycles-full-nonclosure-and-spectral-closure)
gives full Chow nonclosure in every type \((4,4n)\), while those
same spectral polynomials admit reduced CI approaches of that type.

## Fixed origin and subtraction of a first residual trace

For a finite transverse flat block \(B_A\) over a local Artin algebra \(A\) over a field
of characteristic zero, assume the whole Hilbert–Chow point is fixed
at \(m[0]\). The fixed-origin section is scheme-theoretic:
the ambient origin is contained in every such family, not only every
geometric point. Indeed [Haiman, *t,q-Catalan numbers and the Hilbert
scheme*, Proposition 2.10, pp. 215–216](https://math.berkeley.edu/~mhaiman/ftp/hilb-qtcat/discrete-math.pdf#page=15)
proves that the scheme-theoretic punctual fiber \(P_m\) is reduced and
that the reduced inverse image of \(P_m\) in the universal family is
\(P_m\times\{0\}\), projecting isomorphically onto \(P_m\).
Haiman's hypotheses are an algebraically closed field of characteristic
zero or larger than \(m\). The resulting universal origin section can be
pulled back before reducing \(A\). In the transverse function-field case
one can first extend to an algebraic closure and then descend containment
by faithful flatness.

There is also a direct trace proof valid for this finite flat block.
Lift a monomial basis including \(1\) from its central algebra. Since the
cycle is fixed, all positive-degree monomials have zero trace. The trace
of an ambient function vanishing at the origin is consequently \(m\)
times the coefficient of \(1\) in its reduction in this basis. That
coefficient vanishes since \(m\) is invertible. Thus restriction to the
origin factors through \(B_A\); it is an augmentation
\(B_A\twoheadrightarrow A\) with kernel \(\mathfrak n_A\).
This argument uses the characteristic-zero norm/trace equivalence,
as in sections above, and does not require curvilinearity.

For an actual homogeneous Chow-fixed CI family, restricting the full
Chow form to admissible general plane sections gives fixed plane Chow
forms. The local factors of the generic transverse section have distinct
reduced supports, and the preceding test on each factor shows the
deformed equations contain the fixed reduced support generically.
Over dual numbers purity of the fixed curve extends this containment
through the endpoints. One fixed pencil is used only for necessary
tests; no sufficiency for the full Chow map is asserted.

If the block is a relative finite complete intersection, its Frobenius
duality gives a free rank-one
\(L_A=\operatorname{Ann}_{B_A}(\mathfrak n_A)\), reducing to the central
socle. In fact an \(A\)-linear perfect pairing \(B_A\simeq B_A^\vee\)
identifies \(L_A\) with
\(\operatorname{Hom}_A(B_A/\mathfrak n_A,A)\);
the dual of the split \(A\)-module quotient embeds as a direct summand.
Therefore \(B_A/L_A\) is flat of rank \(m-1\).
Multiplication by an ambient function \(h\) on \(L_A\) is the scalar
\(h(0)\), so
\[
 \operatorname{Tr}_{B_A/L_A}(h)
    =\operatorname{Tr}_{B_A}(h)-h(0).
\]
The first residual is again Chow-fixed as a transverse block.
For \(m\ge2\) the fixed-origin section exists on it as well. There is no
automatic iteration of this socle-removal argument: the residual need
not be Gorenstein. The length-four examples
\(K[v]/(v^4)\) and \(K[u,v]/(u^2,v^2)\) have residuals respectively
\(K[v]/(v^3)\) and \(K[u,v]/(u^2,uv,v^2)\), with different nilradical
multiplication.

For a fixed smooth singleton \(C\), relative flatness, base-change and
unique recovery of the two degree-labelled equations from the embedded
once-linked curve were already proved in
[the residual liaison owner](../residuals/residual_liaison.md#2-the-residual-uniquely-remembers-the-complete-intersection).
The [penultimate equation bundle](../normal-geometry/penultimate_equation_bundle.md#detecting-the-last-step-on-a-fixed-embedded-curve)
tests existence of a return link, not just local multiplicity. Do not
replace these results by new conjectures about residual uniqueness.
For \(2[Y]+[C]\), with \(Y\) reduced pure locally CM and \(C\) a smooth
component, the relative line-layer construction over dual numbers
generalizes the geometric-point construction in [R-0147](../../results/quartic_quintic_ideal_fiber.md#the-extra-layer-of-the-link):
the first residual has a quotient layer on \(C_A\) of degree
\(g(C)-1-(a+b-4)\deg C/2\). At the generic points of the reduced branches, the length-three and
length-two central algebras are curvilinear (being Gorenstein); the fixed-Chow
coordinate test and purity give the annihilator by \(I_{C,A}\).
The exact relative proof and quotient tangent interpretation are in
[the geometric Chow tangent proof](quartic_quintic_relative_chow_tangent.md).
At larger singleton multiplicities the corresponding nilradical is
not generally an \(\mathcal O_C\)-module.

**Source.** `STCI-R0147-geometric-proof.md`, generalizations
sections 1–7. The rectangular-CI differential, ambient trace jets and
singleton return-link uniqueness already have their canonical proofs
in this account and the cited owners. Only the fixed-origin section,
first residual trace and the dual-number line-layer extension are
additional here.
