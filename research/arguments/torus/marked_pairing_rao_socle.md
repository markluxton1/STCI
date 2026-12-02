# The marked first-jet pairing on reduced-support Rao socles

**Review scope (November 30, 2026).** Independent source and extension
review reconstructed square-zero descent, module linearity, the signed
Koszul and Rao-socle identifications, and the equation-space formula below.
The distinct extension reviewer also reconstructed this written account,
including the strictness example and the full polynomial representatives.
The linked first-jet, linkage and section-hull inputs retain their existing
reviews. The new proof route is indexed under R-0083.

The conclusion is a sufficient vanishing criterion strictly weaker than
residual-speciality vanishing. It applies to actual translated-cycle CIs
with multiplicities at most two; it does not assert that the criterion
holds on every remaining source component.

## 1. The actual square-zero source and its relation space

Work over an algebraically closed field \(k\) of characteristic zero. Set
\[
 S=k[z,w,x,y],\quad B=k[z,w],\quad\mathfrak m=(z,w),
 \qquad\tau(z,w,x,y)=(z,w,-x,-y).
\]
Let \(J=(F_a,G_b)\), \(a\le b\), be a proper homogeneous CI whose entire
fundamental cycle is a sum of translated quartics, each of multiplicity
\(n_i\in\{1,2\}\). Let \(Y\) be its entire reduced support and put
\[
 A=S/J,\qquad D=I_Y/J=\operatorname{Nil}(A),\qquad C=S/I_Y=A/D.
 \tag{MP1}
\]
The projection line \(L=V(z,w)\) misses the support. Thus \(A\) is finite
graded free over \(B\), while the reduced ring \(C\) is finite and
\(B\)-torsion-free. The latter uses that every translated component
dominates the projection base. The CI has no embedded associated primes.

At each minimal prime its Artinian local algebra has length one or two,
so its maximal ideal squares to zero. Injectivity of \(A\) into the
product of these generic localizations therefore proves
\[
                         D^2=0.\tag{MP2}
\]
The depth lemma for \(0\to D\to A\to C\to0\), over the regular surface
\(B\), makes \(D\) locally free. Homogeneous lifts of a basis of
\(D/\mathfrak mD\) generate it by graded Nakayama; their number is its
rank, so they form a graded free basis. Freeness does not identify its
embedding into \(A\).

Tensoring that same sequence with \(k=B/\mathfrak m\) gives the intrinsic
reduced-support relation space
\[
 \boxed{\quad T=\operatorname{Tor}_1^B(C,k)
       \simeq(D\cap\mathfrak mA)/\mathfrak mD.\quad}
 \tag{MP3}
\]
It is a graded \(C/\mathfrak mC\)-module. In particular the action of
\(\bar A=A/\mathfrak mA=k[x,y]/(f_a,g_b)\) factors through that ring.
Here \(f=F|_L\) and \(g=G|_L\) form the actual binary regular sequence.

## 2. The determinant descends before taking residue

The canonical first-filtered map sends \(\delta\in D\cap\mathfrak mA\)
to
\[
 j(\delta)\in\mathfrak mA/\mathfrak m^2A
     \simeq\bar A\otimes_k\langle z,w\rangle.
\]
It is defined using the embedded module, not ordinary jets on a quotient
of polynomial spaces. Write \(j(\delta)=(p,q)\),
\(j(\epsilon)=(r,s)\). Then
\[
 \boxed{\quad
 \beta:\bigwedge_{\bar A}^{2}T\longrightarrow\bar A,
 \qquad\beta([\delta],[\epsilon])=ps-qr
 \quad}
 \tag{MP4}
\]
is an ordinary alternating \(\bar A\)-bilinear map of degree \(-2\).
The exterior square here uses ordinary alternation, not a super sign rule.

**Proof.** It suffices to show that a representative in \(\mathfrak mD\)
pairs to zero with every element of \(D\cap\mathfrak mA\). Write it as
\(\delta=z d_1+w d_2\), with \(d_i\in D\). By (MP2), \(d_i\epsilon=0\).
Its first normal class gives
\(\bar d_i r=\bar d_i s=0\) in \(\bar A\). Hence
\(\bar d_1s-\bar d_2r=0\), proving representative independence.
For \(h\in A\), \(j(h\delta)=\bar h\,j(\delta)\); changing a lift of
\(\bar h\) changes \(h\delta\) by \(\mathfrak mD\). This proves module
linearity. The central equations \(f,g\) act trivially since their
classes in \(A\) lie in \(\mathfrak mA\). The determinant is alternating,
and coefficients of first jets have degree one less than their source
classes. This proves the degree statement. \(\square\)

The map \(\beta\), its target \(\bar A\), and the eventual residue retain
the actual CI source. The support alone determines \(T\), not this map.
Requiring only the products between the two marked first layers to vanish
would not prove descent: the argument uses annihilation against every
\(d_i\in D\).

## 3. The marked classes occupy specific signed socles

Expand the equations as
\[
 F=f+zp+wq+O(\mathfrak m^2),\qquad
 G=g+zr+ws+O(\mathfrak m^2).
\]
Their opposite-parity parts
\[
 F_{\rm op}=\tfrac12(F-(-1)^a\tau F),\qquad
 G_{\rm op}=\tfrac12(G-(-1)^b\tau G)
\]
belong to \(D\cap\mathfrak mA\). They define marked classes \(t_F,t_G\)
in \(T_a,T_b\), with first jets \(([p],[q])\), \(([r],[s])\).
Although \(A\) need not have an involution, \(C\) does, and its natural
action on \(T=\operatorname{Tor}_1^B(C,k)\) gives
\[
 t_F\in T_a^{(-1)^{a-1}},\qquad t_G\in T_b^{(-1)^{b-1}}.
 \tag{MP5}
\]
For the proof use a **full polynomial decomposition**
\(F_{\rm op}=zP+wQ\) in \(S\), choosing \(P,Q\) with the same sign
\((-1)^{a-1}\). Their images in \(C\) form the actual Koszul cycle
\((P_C,Q_C)\), representing \(t_F\) via (MP3). The raw first coefficients
\((p,q)\) need not themselves be a Koszul cycle because of higher normal
terms. The proof for \(G_{\rm op}\) is identical.

Let \(N=C_B^{**}\) and \(Q_Y=N/C\). The
[section-hull construction](chow_section_parity_defect.md#1-the-finite-free-section-hull)
makes \(N\) a finite graded free algebra and \(Q_Y\) a finite-length
section/Rao module of the reduced support. The exact sequence with \(N\)
and the two-variable Koszul complex give sign-preserving identifications
\[
 \boxed{\quad T\simeq\operatorname{Tor}_2^B(Q_Y,k)
        \simeq\operatorname{soc}_{\mathfrak m}(Q_Y)(-2).\quad}
 \tag{MP6}
\]
Thus \(T_d^{(-1)^{d-1}}\) is the nonstandard-parity socle piece of
\((Q_Y)_{d-2}\): standard parity there is \((-1)^{d-2}\).
This is the Rao module of \(Y\), not the defect of its sign-conjugate
thick union and not a cyclic-generation defect of an abstract extension.

## 4. Sufficient vanishing conditions and the spectral coefficient

The later [annihilator comparison](higher_nilpotent_marked_pairing.md#4-marked-criteria-and-the-square-zero-strengthening)
strengthens the socle criteria below: the relevant signed socle mapping
to zero in \(Q_Y/\mathfrak mQ_Y\) suffices, and in equal degrees rank
at most one of that map suffices. The original criteria remain useful
without computing the head map.

The [first-jet formula](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets)
now reads
\[
 \operatorname{Res}_{f,g}\beta(t_F,t_G)=2M_1.
 \tag{MP7}
\]
In homogeneous paired Chow factors \([w_i:u_i:v_i]\), let
\(H(A_2,B_2)=\prod_i(v_iA_2-u_iB_2)^{n_i}\) and write its first two
coefficients as \(h_0,h_1\). On the translated interior,
\(M_1=\sum_i n_i u_i/v_i=-h_1/h_0\). Hence (MP7) detects the same
weighted spectral coefficient; it is not an additional independent test.
The residue uses degree \(a+b-2\), the binary Gorenstein socle degree.

Each of the following therefore suffices for \(M_1=0\):

- Either signed socle piece in (MP6), in degree \(a-2\) or \(b-2\),
  is zero with the signs specified in (MP5).
- If \(a=b\), the signed socle piece in degree \(a-2\) has dimension
  at most one. Its two marked classes then pair to zero by alternation.
- The two marked classes lie in one cyclic \(\bar A\)-submodule of \(T\).
  In particular cyclicity of \(T\) suffices, since (MP4) then vanishes.

Presence of these signed classes is not a converse: it neither constructs
a source nor forces its marked pairing nonzero. When the criterion fails,
the source-dependent map and its marked classes still need to be studied.

## 5. Computing the signed spaces from equations of the support

For \(\varepsilon=(-1)^{d-1}\), there is a direct formula
\[
 \boxed{\quad T_d^\varepsilon
 =\frac{(I_Y)_d^\varepsilon}
 {z(I_Y)_{d-1}^\varepsilon+w(I_Y)_{d-1}^\varepsilon}.\quad}
 \tag{MP8}
\]
Indeed \(S\) is free over \(B\), so the ideal sequence identifies
\(T=(I_Y\cap\mathfrak mS)/\mathfrak m I_Y\). Every degree-\(d\)
polynomial of sign \(\varepsilon\) vanishes on \(L\), which proves (MP8).
If \(h_e^\varepsilon=\dim_k(I_Y)_e^\varepsilon\), then
\[
 \dim T_d^\varepsilon
 =h_d^\varepsilon-2h_{d-1}^\varepsilon+h_{d-2}^\varepsilon.
 \tag{MP9}
\]
The sign \(\varepsilon\) is held **fixed** in all three terms; negative
degrees contribute zero. For the denominator intersection, a relation
\(zU=wV\) gives \(U=wW,V=zW\). Since \(z\) is a nonzerodivisor on
the reduced translated-support ring, \(W\in I_Y\). The intersection is
therefore \(zw(I_Y)_{d-2}^\varepsilon\), proving (MP9).

## 6. Residual cohomology and strictness of the criterion

For the actual residual \(R=V(J:I_Y)\), the
[linkage comparison](sign_symmetry_and_actual_sources.md#linkage-and-the-filtered-parity-generated-inclusion)
identifies \(D_d\simeq H^1(R,\mathcal O_R(a+b-4-d))^\vee\).
Its first-jet pairing now factors through the smaller relation space (MP3).
Thus vanishing of residual speciality at \(d=a\) implies the criterion,
but nonzero cohomology need not leave any class capable of carrying it.
The residual here is the reduced union of doubled components; \(Q_Y\)
instead uses the entire reduced support, including its simple components.

For a concrete covered example take
\(P=x^4-z^3w\), \(Q=y^4-zw^3\), and \(J=(Q,P^2)\), of type \((4,8)\).
The reduced support \(Y=V(P,Q)\) is the four-quartic CI; every component
is doubled. Here \(C\) is ACM, so \(Q_Y=T=0\), but \(D_4=k\cdot[P]\) has
dimension one. Equivalently \(R=Y\) and \(h^1(\mathcal O_Y(4))=1\).
This proves strictness relative to residual-cohomology vanishing inside
known UM1 coverage, without positing an uncovered example.

For larger multiplicities, \(D^2=0\) need not hold and the descent proof
does not apply. The [higher-nilpotent owner](higher_nilpotent_marked_pairing.md)
instead gives an annihilating-ideal cross-pairing, the exact ambient
row-transfer condition and the restricted products measuring failed
scalar descent. The [relative jet comparison](relative_chow_source_jets.md)
also keeps specialization of this module separate from special reduction;
no flatness or base-change assertion for these signed socles is presumed.
The [quartic three-support theorem](quartic_three_support_vanishing.md)
and [cubic continuation](chow_realization_moment_separation.md#multiple-supports-in-every-mate-degree)
settle every multiplicity-at-most-two source with smaller degree at most
four. The [quintic support bound](chow_source_parameter_geometry.md#a-quintic-generator-can-contain-at-most-four-supports)
excludes the simple/double locus in lower degree five. With the
residual-line comparison below, the remaining module question has
\(a\ge6\) and \(a\le b<2a-2\). The marked value
\(\beta(t_F,t_G)\) lies in the one-dimensional binary socle, where
residue is an isomorphism. Its vanishing, rather than nullity of the
whole exterior-square map, is exactly what UM1 requires.

## The conormal incidence of actual simple and double sources

Take distinct marked supports \(Y=\bigcup_i C_i\), choose multiplicities
\(n_i\in\{1,2\}\), and assume \(ab=4\sum_i n_i\). Require both
homogeneous equations to contain \(Y\) and their intersection to be proper.
Then the exact profile is equivalent to the global conditions
\[
 d_NF\wedge d_NG=0\quad\text{in}\quad
 H^0(C_i,\det N^*_{C_i/\mathbf P^3}\otimes\mathcal O_{C_i}(a+b))
 \qquad(n_i=2).
\]
At the generic point of \(C_i\) the ambient local ring is regular of
dimension two. By Nakayama, the intersection has length one exactly
when the two linear normal parts generate its maximal ideal. A zero
wedge on a marked double therefore gives generic length at least two.
Bézout exhausts the degree, giving equality at every mark and removing
all other components. This uses a global section on each marked curve
and does not require a choice of ribbon or a presentation at either endpoint.
For equal degrees the equations are linear in the Plücker coordinates
of the source pencil, as in the [quartic model](quartic_chow_pencils.md#hilbert--burch-and-first-normal-interpretation).
For unequal degrees the wedge is invariant under \(G\mapsto G+HF\).

For an actual double the rank is exactly one. Rank zero would leave the
whole quotient by the square of the transverse maximal ideal, of length
three. Choose a transverse parameter \(u\) from one equation and a
second parameter \(t\). The ideal then has the form \((u,t^2)\).
In the blowup chart \(u=ts\), dividing by the common exceptional
factor gives \((s,t)\). Thus the one additional unit of local
intersection multiplicity is one transverse intersection at a unique
point of the exceptional normal line. This is the first nontrivial
case of the [Noether contact formula](../residuals/generic_contact_depth.md#2-contact-depth-theorem).
It also recovers the direction of the
[generic ribbon quotient](full_chow_scheme_fibers.md#explicit-classification-of-all-pure-doubles-of-the-fixed-quartic)
from the same two global sections. The quotient of the conormal
bundle by the saturated row line gives the pure double on that
component. Off the shared endpoints, this is the entire actual local
CI, so the two sections of the saturated row line have no common
zero there. Taking the pure primary closures and intersecting them
recovers the pure union. A proposed construction using independent
choices of such directions must still establish the CI property
at the shared endpoints.

The remaining comparison is whether these conormal equations on the
reduced proper incidence force \(\beta(t_F,t_G)=0\) on a moving marked
stratum surviving the signed head criteria. The wedge uses the normal
directions along the marked curves. The residue uses jets along the
disjoint projection line. A comparison must use the same two ambient
sections on both sides and vary the marks, since the scalar is already
constant on a fixed Chow fiber.

## A residual cut by the projection line forces a cyclic pair

Let the actual profile be all-double of type \((a,2a-2)\), \(a\ge3\), and
suppose \(F,\tau F\) are coprime. The actual source \((F,G)\)
[self-links \(Y\)](self_linkage_spectral_pairing.md#3-all-double-sources-and-their-support-module).
The auxiliary CI \((F,\tau F)\) links \(Y\) to a pure residual \(R\)
of degree \(a^2-a(a-1)=a\). Its intersection with \(L=V(z,w)\)
agrees with the auxiliary CI there, because \(L\) misses \(Y\).
The two equations restrict to proportional forms on \(L\), namely
\(f\) and \((-1)^a f\). Thus \(D_L=R\cap L\)
is the scheme of length \(a\) cut by \(f\) on \(L\).

The two ordinary graded CI liaison dualities give, as \(S\)-modules,
\[
 (Q_R)_d \simeq (Q_Y)_{2a-4-d}^{\vee}
             \simeq (Q_Y)_{d+a-2}.
\]
The twists come from the auxiliary \((a,a)\) and original \((a,2a-2)\)
intersections. This uses graded liaison for the auxiliary pair, which
meets \(L\), and uses no identification of involutions under duality.
The marked classes in \(T_a,T_{2a-2}\) therefore correspond by (MP6)
to \(k[z,w]\)-socle classes of \(Q_R\) in degrees \(0,a-2\).

Choose independent general \(z',w'\) in the pencil of planes through
\(L\). Both meet \(R\) properly, so both cut \(D_L\) as schemes by
degree exhaustion. Their ratio \(\beta=w'/z'\) is a global unit on
\(R\). Take \(h\in H^0(\mathcal O_R(d))\) representing a socle class
for \(d=0\) or \(a-2\). The section \(z'h\) comes from an ambient
polynomial of degree \(d+1<a\), which vanishes on \(D_L\).
Its restriction to \(L\) must vanish, so it is of the form
\(z'P+w'Q\). Dividing by the Cartier equation \(z'\) on \(R\)
shows that \([h]=Q[\beta]\) in \(Q_R\).

If \(\beta\) is scalar, the degree-zero socle vanishes. If its
minimal polynomial has degree at least three, both \(h\) and
\(\beta h\) must lie in \(\langle1,\beta\rangle\) for \(d=0\), by
applying the same argument to \(w'h\). Independence of
\(1,\beta,\beta^2\) forces \(h\) to be constant, so the degree-zero
socle again vanishes. If the minimal polynomial is quadratic,
\([\beta]\) itself is killed by \(z',w'\): the sections \(z'\beta=w'\)
and \(w'\beta=z'\beta^2\) are ambient. Both marked classes are in the
cyclic module generated by that one class, under the two module
isomorphisms above. By (MP4) and (MP7) the moment vanishes. The
argument covers both a quadratic polynomial with distinct roots and
one with a double root. It makes no reducedness or connectedness
assumption on \(R\).

The equality \(\deg R=\operatorname{length}(R\cap L)\) is the
geometric reason for the critical bidegree. If the residual degree
is larger, two planes through \(L\) can cut different divisors
and the ratio need not be a global unit. If \(F,\tau F\) share a
factor, this auxiliary linkage is unavailable.

### A small excess controls the conjugate normal directions

Let the actual reduced support have \(r\) distinct translates, and
assume \(F,\tau F\) are coprime. The auxiliary residual \(R\) has degree
\(a^2-4r\) and \(R\cap L\) has length \(a\). A general plane through \(L\)
therefore cuts at most \(e=a^2-4r-a\) units of length off \(L\).
Every translated quartic misses \(L\) and contributes four to such a
cut, counted with its generic multiplicity. Thus when \(e<4\) the
auxiliary residual contains no translated quartic. The auxiliary CI
then has generic length one on every marked curve, so \(F,\tau F\)
give independent normal directions at its generic point.

In the simple/double range this also identifies the once-residual
ideal of the **original** \(J=(F,G)\). The class of \(\tau F\) lies
in \(D=I_Y/J\). By the independent normal directions, it generates
the generic nilradical on each doubled curve, and the nilradical is
zero on the simple curves. The associated primes of \(S/J\) are
the marked generic primes. Testing multiplication there gives
\(\operatorname{Ann}_{S/J}(\overline{\tau F})
=\operatorname{Ann}_{S/J}(D)\), hence
\[
                         J:\tau F=J:I_Y .
\]
This identifies the residual ideal without asserting that
\(\overline{\tau F}\) generates \(D\) at the closed points or that
the marked pairing vanishes. In type \((6,8)\) with seven distinct
supports, \(e=2\). The projection comparison and the colon
identification were independently reconstructed.

### The two marked slots on an excess-two residual

In the seven-support simple/double \((6,8)\) profile, let \(W\) be the reduced
union of the five doubled curves and put \(K=(F,\tau F)\).
The original once-residual is \(W\), so \(J:\tau F=I_W\).
In the auxiliary CI, \(G\) is zero at the simple generic points of
\(Y\) and a unit at the generic points of \(R\). Purity gives
\(K:G=I_R\). Adding the other equation to each CI gives the same
graded quotient \(S/(F,G,\tau F)\). The two multiplication sequences
identify its vertex torsion with \(Q_W(-6)\) and \(Q_R(-8)\),
respectively. This links \(Q_R\) and \(Q_W\) through both original
equations and the conjugate. The triple ideal need not be
\(\tau\)-stable, so this identification supplies no sign comparison.

For the sign comparison use the auxiliary link between \(Y\) and
\(R\). The involution swaps \(F,\tau F\), so equivariant adjunction
gives \(\omega_{V(K)}\simeq\mathcal O_{V(K)}(8)\otimes\mathrm{sgn}\).
The ambient determinant is \(+1\). The equivariant Rao duality is
therefore \((Q_R)_d\simeq (Q_Y)_{8-d}^{\vee}\otimes\mathrm{sgn}\).
Graded duality exchanges the socle and head and dualizes their
natural map. The odd socle-to-head tests on \(Y\) in degrees \(4,6\)
become the even tests on \(R\) in degrees \(4,2\), respectively.
Vanishing of either whole even image suffices by the
[head–socle criterion](higher_nilpotent_marked_pairing.md#4-marked-criteria-and-the-square-zero-strengthening).

#### The auxiliary plane-cut dichotomy

The pure auxiliary residual \(R\) has degree eight, and \(D_L=R\cap L\)
has length six. Near \(L\), \(R\) is the auxiliary CI itself since
\(Y\) misses \(L\). For a general plane through \(L\), let \(s=0\)
cut \(L\) on the plane and let \(t\) be a local coordinate on \(L\)
at a root \(p\) of \(f=F|_L\), of multiplicity \(m_p\). Choose local
coordinates with \(\tau(t,s)=(t,-s)\). The even and odd parts of \(F\)
give the completed plane-cut ideal \((P(t,s^2),sQ(t,s^2))\).

Put \(B_p=k[[t,u]]/(P(t,u))\), with \(u=s^2\). The even and odd summands
of the cut algebra are \(B_p/uQB_p\) and \(s(B_p/QB_p)\), respectively,
by the free basis \(1,s\) before imposing the equations. The element
\(u\) is regular on \(B_p\) since \(P(t,0)\) is nonzero. Multiplication by \(u\)
gives an exact sequence
\[
 0\longrightarrow B_p/QB_p\xrightarrow{\ u\ }B_p/uQB_p
 \longrightarrow B_p/uB_p\longrightarrow0.
\]
The local plane-cut length is therefore \(m_p+2\ell(B_p/QB_p)\).
An excess occurs at \(p\) precisely when \(Q(0,0)=0\). For a general
direction this happens exactly when the odd linear normal term of
\(F\) at \(p\) vanishes in both directions, so the set of excess roots
is independent of the general plane. Since \(\sum_p m_p=6\) and a general
plane cuts a Cartier divisor on \(R\) of length eight, there are two cases.

- **Off-line length two.** Each general plane cut agrees locally with \(D_L\)
  at every point of \(D_L\). In particular, \(D_L\) is effective Cartier
  on \(R\), and the ratio \(w'/z'\) of two general independent planes
  is a unit along \(D_L\). Removing this fixed divisor from the pencil
  gives a morphism to \(\mathbf P^1\) with general fiber of length two.
- **Off-line length zero.** Both units of excess lie at one binary root.
  There \(I_{D_L}=(z',w')\) cannot be principal. If it were principal,
  a general linear combination of the two generators would generate it
  locally and cut exactly \(D_L\). Regularity of \(w'/z'\) there would
  also give \(w'\in(z')\), again contradicting the length gap. At the
  other roots the plane cuts agree with \(D_L\) and the ratio is a unit.
  Each reduced component of \(R\) lies in a plane through \(L\), since
  the projection on \(R\setminus L\) has empty general fiber.

#### What the Rao class still has to satisfy

Here a socle representative \(h\) in degree \(d=2\) or \(4\) still
satisfies \(h=A_0+(w'/z')A_1\) as rational sections, with \(A_i\)
ambient forms. In fact an ambient lift of \(z'h\) vanishes on
\(R\cap L\) of length six, so its degree \(d+1<6\) forces it to
vanish on \(L\). The same holds for the lift of \(w'h\).
The [two-line separators on \(W\)](paired_conormal_endpoint_separation.md#five-reduced-residual-branches-in-type-68)
already give \(M_1=0\) when neither endpoint has four collinear
doubled marks. In the off-line length-two case the general projection
fiber has length two. Its even coordinate algebra consists of
constants. If there are two distinct points, they are exchanged
by \(\tau\). A double point at the unique fixed point of the affine
plane has its square-zero direction in the odd part. Consequently,
on the horizontal generic part in that case, an even section divided by
a power of a longitudinal linear form reads as a rational function of
the base parameter.

On the remaining configurations, the question is whether the even
degree-two \(k[z,w]\)-socle-to-head map of \(Q_R\),
\[
 (0:_{Q_R}(z,w))_2^+ \longrightarrow (Q_R/(z,w)Q_R)_2^+,
\]
has zero image. The two ambient lifts must be compatible with regularity
in the relevant plane-cut case, including any components in special
planes. If the image survives, the common quotient \(S/(F,G,\tau F)\)
retains the actual mate for comparison with \(Q_W\). Realization of these
remaining configurations is unverified. The equivariant and common-quotient
comparisons and the plane-cut dichotomy were independently checked.

### The square-zero range \(b\ge2a-2\)

Suppose the multiplicities are at most two and \(F,\tau F\) are
coprime. The same link to the entire reduced support \(Y\) gives a
residual of degree \(a^2-\deg Y\) meeting \(L\) in length \(a\).
Any general plane through \(L\) cuts at least that length, so
\(\deg Y\le a(a-1)\). On the other hand,
\(ab=4\sum_i n_i\le 2\deg Y\). If \(b>2a-2\), these inequalities
are incompatible. If \(b=2a-2\), they are equalities and every
support is doubled. The cyclic pairing argument above gives \(M_1=0\).

This yields vanishing for every actual simple/double source with
\(b\ge2a-2\), including reducible \(F\). To see this, factor \(F\).
Each irreducible factor \(P\) of degree \(c\le a\), paired with the
same \(G\), gives a proper CI whose whole cycle is a subcycle of the
original and still has multiplicities at most two. A sign eigenfactor
gives vanishing by the one-generator theorem. Every other irreducible
factor is coprime to its sign conjugate, and \(b\ge2c-2\), so the
preceding argument applies. Additivity of the cycle and weighted
moment proves the claim, with the exponents of the actual factors.

This coverage uses the whole translated cycle. The
[central-root argument](marked_jet_degree_constraints.md) still
describes the first-jet product equations and the borderline
root-defect mechanism. Its particular vanishing conclusion in this
range follows from the stronger source geometry above.

## Consequence in smaller degree five

The wide-mate theorem covers every quintic simple/double source
since \(5b=4\sum n_i\) forces \(4\mid b\) and thus \(b\ge8=2a-2\).
In fact the [quintic carrier geometry](chow_source_parameter_geometry.md#a-quintic-generator-can-contain-at-most-four-supports)
proves there are no such sources: any actual quintic lower generator
has at most four distinct supports, even allowing higher multiplicity.
This further conclusion uses irreducible extreme components and
the vertex test for an invariant quintic. The auxiliary sign-linkage
proof instead applies to all smaller degrees in the wide-mate range.
