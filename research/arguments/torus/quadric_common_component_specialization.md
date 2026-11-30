# Common quartic components in the moving quadric pencil

The same two surfaces constrain not only which curves become common
components on a used quadric, but how those components disappear when
the quadric moves. The first response is a specific determinant section.
Its quadric-normal part is multiplied by the fixed boundary equation
\(B=zw\), and, when it cuts the common divisor properly, it determines
the entire limiting intersection scheme at the two endpoints.

**Independent proof review (November 30, 2026).** Reconstructed the
normal-speed comparison, residual determinant, full special ideal,
effective endpoint equalities, exact properness criterion, and both
actual CI examples. A written-state review checked the section lifts,
nonreduced common divisors, and overlapping residual basepoints. The
literature review checked the full proof of the cited specialization
formula. No additional UM1 vanishing coverage is asserted.

**Prior-work comparison.** The
[quadric restriction account](chow_section_spectral_geometry.md#available-tool-restrictions-of-the-two-actual-surfaces-on-the-quadric-pencil)
already gives the common-divisor classes, residual intersection number,
endpoint lengths, and extension across unions of quadrics. The
[product calculation](transverse_chow_quadric_graph_gluing.md#degree-exhaustion-in-the-fixed-quadric-product)
already gives both ruling resultants. Neither is recalculated as a new
constraint here. The determinant construction is classical: compare
[Lazarsfeld, *Excess intersection of divisors*, Proposition 3.1, pp. 293–295](https://www.numdam.org/item/CM_1981__43_3_281_0.pdf#page=14)
and the repository's
[common-quadric boundary](../equations/common_quadric_chow_boundary.md#the-full-special-scheme).
That boundary moves the defining equations through a common surface
factor. Here the equations stay fixed and their carrier quadric moves.
The specific comparison with its normal speed, the exact properness
criterion, and the resulting endpoint attachment law are the additions.

## Fixed surfaces and one used member

Work over an algebraically closed field of characteristic zero. Let
\(Y=V(F_a,G_b)\subset\mathbf P^3\) be a proper homogeneous CI whose
entire cycle is \(\sum_i n_i[C_{[w_i:u_i:v_i]}]\), with
\(w_i u_i v_i\ne0\). Put \(A=xy\), \(B=zw\), and
\(Q_{[u:v]}=V(vA-uB)\). The endpoints are
\(p_0=[1:0:0:0]\), \(p_\infty=[0:0:0:1]\).

Fix a used smooth member. On its pencil chart write
\(q_0=u/v\), \(\kappa=A-q_0B\), and
\[
                    Q_\tau=V(\kappa-\tau B).
\]
This is a local coordinate on the homogeneous pencil, not a change of
the distinguished boundary members. Write \(Q=Q_0\) in this local
family and \(H=\mathcal O_Q(1,1)\). Neither actual generator contains
\(Q\), by the established ruling argument. Its maximal common divisor is
\[
 D=\sum_{C_i\subset Q}e_iC_i,\qquad D\sim(3h,h),
 \qquad h=\sum e_i,
\]
in the ruling order used in the restriction account. Interchanging the
rulings gives the equivalent \((1,3)\) convention. Factor
\[
                     F|_Q=df,\qquad G|_Q=dg.          \tag{S1}
\]
Here \(d\) defines \(D\), while the residual sections \(f,g\) have
no common divisor. Thus \(W=V_Q(f,g)\) is finite, of length
\[
                    2ab-4h(a+b)+6h^2.                 \tag{S2}
\]
At this point no assertion is made that its points on \(D\) lie at
the endpoints. The ambient CI multiplicities \(n_i\) can exceed the
common-divisor orders \(e_i\).

## The normal speed is forced by the pencil

Trivialize the smooth quadric family near \(\tau=0\) by diagonal
ambient projectivities fixing the endpoints. On the fixed \(Q\), write
the pullbacks of the same two equations as
\[
 F_\tau=df+\tau\dot F+O(\tau^2),\qquad
 G_\tau=dg+\tau\dot G+O(\tau^2).
\]
Their first cancellation is the actual global section
\[
 \sigma=f\dot G-g\dot F
 \in H^0\bigl(Q,\mathcal O_Q((a+b)H-D)\bigr).          \tag{S3}
\]
It is determined by this family; the two derivatives cannot be chosen
independently.

There is an intrinsic ambient-normal section
\[
 \nu\in H^0\bigl(D,\mathcal O_D((a+b-2)H-D)\bigr).    \tag{S4}
\]
It is the determinant of the actual conormal map
\(\mathcal O_D(-aH)\oplus\mathcal O_D(-bH)
\to\mathcal I_D/\mathcal I_D^2\). Locally lift \(d,f,g\) and write
\[
 F=df+\kappa F_1,\qquad G=dg+\kappa G_1;
 \qquad \nu=fG_1-gF_1\pmod{(d,\kappa)}.
\]
The determinant description makes the section independent of those
lifts, with its indicated line-bundle transition.

It also has a direct geometric meaning. Let \(R_D\) be the actual
residual curve after removing \(D\) from the CI, with
\(\mathcal I_{R_D}=\mathcal I_Y:\mathcal I_D\). The local
complete-intersection residual determinant identity gives
\[
 \mathcal I_{R_D}=(F,G,fG_1-gF_1),\qquad
                         V_D(\nu)=D\cap R_D.          \tag{S4a}
\]
Indeed the matrix expressing \((F,G)\) in the regular sequence
\((d,\kappa)\) has determinant \(fG_1-gF_1\); its Koszul
comparison generates the residual ideal modulo \((F,G)\).
Restriction to \(D\) then gives the second equality. This is
scheme-theoretic even when the residual shares components with \(D\).

The moving quadric's velocity \(V\) satisfies \(V\kappa=B\) on
\(Q\). On \(D\), therefore,
\(\dot F=f\dot d+BF_1\), \(\dot G=g\dot d+BG_1\).
The common tangential motion cancels, leaving
\[
                         \boxed{\sigma|_D=B\nu.}      \tag{S5}
\]
This is the geometric role of the fixed base of the pencil. On each
quartic \(B\) has divisor \(4p_0+4p_\infty\). The motion normal
to its carrier thus vanishes to order four at each endpoint. Arbitrary
deformations of two divisors on a fixed quadric need not have this factor.

## The exact intersection scheme left at a used member

Assume first that \(\sigma|_D\) is a nonzerodivisor, so its zero
scheme on \(D\) is finite. Let \(Z_{\rm lim}\) be the special fiber
of the flat closure of \(V_Q(F_\tau,G_\tau)\) for \(\tau\ne0\),
after removing the special vertical components by parameter saturation.
Then its exact ideal sheaf on \(Q\) is
\[
                 \boxed{\mathcal I_{Z_{\rm lim}}
                          =(df,dg,\sigma).}           \tag{S6}
\]
This is a scheme statement, including the attachment at residual
basepoints. Those basepoints need not be disjoint from \(D\).

For a direct proof put \(I_0=(df,dg,\sigma)\). Since
\(\sigma\in(f,g)\) and \((d,\sigma)\) is a regular sequence,
\(I_0:d=(f,g)\). Indeed, in
\(dH=d(af+bg)+\sigma r\), reduction modulo \(d\) forces \(r=dr'\).
Hence there is an exact sequence
\[
 0\longrightarrow\mathcal O_W(-D)
 \xrightarrow{\cdot d}\mathcal O_{V(I_0)}
 \longrightarrow\mathcal O_{V(d,\sigma)}\longrightarrow0. \tag{S7}
\]
The right term has length \(4h(a+b)-6h^2\); with (S2) this gives
length \(2ab\). The parameter-saturated family contains
\((fG_\tau-gF_\tau)/\tau\), whose specialization is \(\sigma\).
Thus the flat limit is a subscheme of \(V(I_0)\). Projectivity and
flatness give it the same length \(2ab\), proving equality.

Changing the trivialization changes \(\sigma\) by
\(fV(dg)-gV(df)=d(fVg-gVf)\in(df,dg)\), so (S6) is intrinsic.
An arbitrary lift of \(B\nu\) from \(D\) is insufficient: it can
change the attachment at \(W\). Formula (S6) uses the actual section
(S3), which the family specifies modulo \((df,dg)\).

Nearby unused quadrics meet the CI only at the two endpoints, each
with length \(ab\). Taking the effective cycles in (S7), therefore,
\[
 \operatorname{div}_D(\sigma)+[W]
                       =ab[p_0]+ab[p_\infty].          \tag{S8}
\]
This is the dynamic Segre formula, here proved with its full special
scheme. Combining it with (S5) yields
\[
 \boxed{\operatorname{div}_D(\nu)+[W]
             =(ab-4h)([p_0]+[p_\infty]).}              \tag{S9}
\]
Effectivity now proves that both contributions are endpoint-supported.
The formula records their separate lengths at each endpoint, beyond
their already-known total intersection number.

Equivalently, using (S4a), it is the geometric balance
\[
 \boxed{[D\cap R_D]+[W]
                 =(ab-4h)([p_0]+[p_\infty]).}         \tag{S9a}
\]
The way the common quartics meet the rest of the actual CI and the
intersection of the two residual divisors on their carrier must fit
this same endpoint budget. These contributions cannot be prescribed
independently.

On the normalization of a component \(C_i\), the nonzero section
\(\nu|_{C_i}\) has degree
\[
                         4(a+b-2)-6h.                 \tag{S10}
\]
Its only zeros are the two endpoints, so it is a homogeneous monomial
up to scalar. If their orders are \(r_i,t_i\), then
\[
 \begin{aligned}
 r_i+t_i&=4(a+b-2)-6h,\\
 \sum_i e_i r_i+\operatorname{length}_{p_0}W&=ab-4h,\\
 \sum_i e_i t_i+\operatorname{length}_{p_\infty}W&=ab-4h.
 \end{aligned}                                        \tag{S11}
\]
Multiplicities \(e_i\) are retained if \(D\) is nonreduced.

## When the component disappears at first order

The properness hypothesis has an exact geometric meaning:
\[
 \sigma|_D\text{ is a nonzerodivisor}
 \quad\Longleftrightarrow\quad
 n_i=e_i\text{ for every component of }D.              \tag{S12}
\]
At its generic point, \(\mathcal I_D=(\kappa,\eta^{e_i})\)
contains \(\mathcal I_Y\). The determinant of the two actual equations
in these generators is a unit precisely when they generate
\(\mathcal I_D\), by Nakayama. This is equivalent to equality of
the two Artinian lengths. Equivalently, \(\kappa\) already vanishes
in the actual generic algebra. Thus (S12) allows multiplicity within
the quadric; it excludes remaining thickness normal to that quadric.
By (S4a), it also says exactly that \(D\) and its actual residual
\(R_D\) share no curve component.

If \(n_i>e_i\), the first cancellation is a generic zero divisor
on that component. It does not cut the excess curve down to a finite
scheme. The actual limit is still defined by the prescribed moving
family, but (S6)–(S11) cannot be applied using its first derivative.
Higher normal terms are needed. This is not repaired by replacing
\(e_i\) by \(n_i\) in the first-order formula.

The [higher-order attachment account](quadric_higher_order_attachment.md)
retains the entire persistent vertical scheme and its meeting with the
horizontal endpoint family. Its full attachment can extend into a thick
parameter fiber. It applies the existing canonical-ideal relation to
these actual primary parts and computes the full higher cancellation
for every power \((F,G^r)\) of the example below.

## A visible example of the endpoint attachment

Use the known actual reduced \((4,4)\) arrangement
\[
                 F=x^4-z^3w,\qquad G=y^4-zw^3.
\]
Its four carrier marks satisfy \(q^4=1\). Trivialize the quadrics by
\[
 [z:x:y:w]=[ru:su:qrv:sv],\qquad
 ([r:s],[u:v])\in\mathbf P^1\times\mathbf P^1.
\]
Near \(q=1\), set \(d=s^3u-r^3v\). The actual restrictions are
\[
 F_q=su^3d,\qquad
 G_q=-rv^3d+(q^4-1)r^4v^4.                             \tag{S13}
\]
The common quartic at \(q=1\) is \(D=V(d)\). On it, away from
the endpoints, the last term prevents a common zero as soon as
\(q^4\ne1\). The component appears at the used member without
nearby intersection points spreading along its interior.

Here \(f=su^3\), \(g=-rv^3\), and
\(\sigma=4r^4su^3v^4\). On the quartic parametrized by
\(([r:s],[u:v])=([r:s],[r^3:s^3])\),
\[
             \sigma=4r^{13}s^{13},\qquad
             B=r^4s^4,\qquad \nu=4r^9s^9.
\]
The residual scheme \(W=V(su^3,rv^3)\) has length three at each
endpoint. Thus each limiting endpoint length is
\[
                        13+3=16,
\]
or, after removing the forced pencil-motion contribution,
\(9+3=16-4\). Formula (S6) also specifies how these contributions
are attached; it does not replace them by a disjoint union.

The same example exhibits the first-order limit of the argument.
Replace the second surface by \(G^2\). This is an actual \((4,8)\)
CI with twice each quartic in its entire cycle. At \(q=1\) its
common divisor with \(F_q\) is still \(d\), but on \(D\)
\[
                     (G_q)^2=(q^4-1)^2r^8v^8.
\]
The common component persists through first-order motion of the quadric;
its first nonzero departure is quadratic. Thus even actual whole-cycle
CIs need not satisfy the first-order properness condition.

## Geometric scope

The new information is the constrained departure from a common divisor:
the same surfaces give the specific section (S3), the pencil forces its
boundary factor (S5), and proper departure gives the full attachment
scheme (S6) and the separate effective endpoint relations (S9).
These assertions retain residual basepoints and permit nonreduced
common divisors. They do not require a separator, a residue transfer,
or reconstruction of the defining surfaces.

This does not establish universal first-moment vanishing. If the
properness condition holds on every used member, the CI lies in the
already-covered scheme-theoretic reduced-pencil class. Its geometric
description is now more explicit. The higher-order account supplies
the appropriate full attachment scheme when this condition fails,
and an exact calculation through arbitrary orders in the power family.
For the squared example its attachment lengths are \(50,34\), while
the ordinary limiting fiber has lengths \(32,32\); those are different
schemes. Detailed constraints on general persistent components remain
to be understood, without substituting the known residue calculation.
