# Exceptional quartic Hilbert-over-Chow limits

The [selected-block source family](intrinsic_limits_linked_rao_defects.md) provides a complementary fixed-Chow comparison: the two opposite pure hulls can coincide and be non-ACM, with explicitly linked section defects.

This file owns the Chow-closure, flat-limit and characteristic-two consequences
of the exceptional quartic pencils classified in
[Quartic pencils with the fixed Chow polytope](quartic_chow_pencils.md).
Put
\[
A=x_1^3-x_0^2x_2,\qquad B=x_2^3-x_1x_3^2,\qquad
D=x_1^2x_2^2-x_0^2x_3^2,
\]
and
\[
F_\lambda=\lambda x_2A+x_1B,\qquad
G_\lambda=D+\lambda x_1A+\lambda^{-1}x_2B. \tag{1}
\]
The classification and uniqueness of the family remain in the canonical
[liaison/canonical-module proof route](quartic_chow_pencils.md#proof-route).

## Chow closure and full opposite limits

**Scope.** The invariant-family first-moment calculation in the opening
paragraph below is characteristic-independent and explicitly includes
characteristic two. The distinct-support exceptional-cycle nonclosure,
the \(H\)-orbit, and the two opposite saturated flat limits are used here
under the **characteristic-zero classification** of the exceptional family.
The final characteristic-two collision is a separate specialization of the
displayed formulas and is not a positive-characteristic classification.

The first moment vanishes on (1) by cancellation of the two opposite
ratios. On the invariant family, write \(v=\alpha+\beta u\) and the second
equation as \(u^4+\gamma u v^2+\eta v^3=0\). The root coordinate
\(\rho=u/v\) gives
\(\alpha\rho^4+(\gamma\rho+\eta)(1-\beta\rho)=0\).
The roots and their multiplicities correspond, since \(1-\beta\rho\)
is nonzero at each root. The missing cubic term gives the first moment
by Viète's formula, including in characteristic two. In that characteristic
the first moment also vanishes at a single support since its multiplicity
is four.

The exceptional cycles lie outside the Chow closure of invariant quartic
realizations. Specialize any proposed family along a trait and extend
the two generator lines by projectivity. The projective closure of the
single-translate orbit gives a proper labeling space via its four-fold
product. After finite base change the four labels specialize, and each
degree-four label in the target sum is one of the two prescribed quartics
by positivity and degree. Thus the labeled traits stay in the open
orbit, and polynomial incidence forces both limiting quartics to
contain both translates. For the normalized supports, the limiting
weight-four and weight-twelve lines are necessarily \(k x_1 A\) and
\(k x_2 B\). These forms are coprime, so their intersection is the flat
CI limit. Its cycle contains the line \(x_1=x_2=0\), a contradiction.

The \(H\) action on the exceptional fiber sends \(\lambda\) to
\(h^{-4}\lambda\) when acting on equations by weight substitution.
At \(\lambda=0\), the pencil itself tends to \(\langle x_1B,x_2B\rangle\).
Put \(D_0=x_0^2 D-x_1^2x_2 A\). The **saturated flat limit ideal** is
\[
J_0=(x_1 B,\ x_2 B,\ x_0^2 B,\ A^2,\ D_0). \tag{4}
\]
Indeed use \(G'=\lambda G_\lambda\) and the cancellation
\(x_2F_\lambda-x_1G'=-\lambda(x_0^2B+\lambda x_1^2 A)\).
Writing \(K_0=x_0^2B+\lambda x_1^2 A\), the next cancellations are
\(x_0^2F_\lambda-x_1 K_0=-\lambda A^2\) and
\(x_0^2G'-x_2 K_0=\lambda(D_0+\lambda x_0^2x_1 A)\).
All five generators of (4) therefore specialize from the parameter
saturation.

The entire special ideal and its Hilbert function follow
from **Hilbert--Burch and an exact sequence**. Put
\[
 I'=(B,A^2,D_0),\qquad T=(x_1,x_2,x_0^2),\qquad
 H_5=2x_0^2x_1^2x_2-x_1^5.
\]
The two relations
\[
 x_0^4B-x_2A^2-x_1D_0=0,\qquad
 H_5B-x_3^2A^2-x_2^2D_0=0
\]
are the columns of the Hilbert--Burch matrix
\[
 \Phi=
 \begin{pmatrix}
 x_0^4&H_5\\
 -x_2&-x_3^2\\
 -x_1&-x_2^2
 \end{pmatrix}. \tag{FL1}
\]
Its signed maximal minors are precisely \(B,A^2,D_0\).
Since \(A\) and \(B\) are coprime, \(I'\) has height two.
Hilbert--Burch gives
\[
 0\longrightarrow S(-7)\oplus S(-8)
 \xrightarrow{\Phi}S(-3)\oplus S(-6)^2
 \longrightarrow I'\longrightarrow0. \tag{FL2}
\]
In particular, \(S/I'\) is arithmetically Cohen--Macaulay,
and its Hilbert series is
\[
 H_{S/I'}(q)=
 \frac{1-q^3-2q^6+q^7+q^8}{(1-q)^4}. \tag{FL3}
\]
Geometrically, this is the **pure doubled divisor** supported on
\(C_+\cup C_-\) inside the cubic carrier \(B=0\):
away from the endpoints, the relation
\(x_1D_0+x_2A^2=x_0^4B\) makes \(I'=(B,A^2)\);
the two curves are regular and \((A,B)\) give transverse parameters.
Their multiplicities are two, accounting for all sixteen degrees
of the Cohen--Macaulay determinantal curve. The Hilbert polynomial
of this pure quotient is \(16n-34\).

The five-generator ideal (4) is \(J_0=(A^2,D_0)+BT\).
The Hilbert--Burch relations in (FL2) identify
\[
 (A^2,D_0):B=(x_0^4,H_5)\subset T,\qquad
 J_0:B=T.
\]
Consequently multiplication by \(B\) gives a short exact
sequence of graded modules
\[
 0\longrightarrow (S/T)(-3)
 \xrightarrow{\ \cdot B\ } S/J_0
 \longrightarrow S/I'\longrightarrow0. \tag{FL4}
\]
Here \(S/T\simeq k[x_0,x_3]/(x_0^2)\) is the structure
module of a length-two scheme at \(p_\infty\).
Thus (FL4) geometrically exhibits the embedded
endpoint correction and gives
\[
 \begin{aligned}
 H_{S/J_0}(q)
 &=\frac{1-q^3-2q^6+q^7+q^8}{(1-q)^4}
   +\frac{q^3(1+q)}{1-q}\\
 &=\frac{(1-q^4)^2}{(1-q)^4},
 \end{aligned} \tag{FL5}
\]
the Hilbert series of a \((4,4)\) complete intersection.
The first and last terms of (FL4) are Cohen--Macaulay of
dimensions one and two, respectively. The depth lemma
gives \(\operatorname{depth}(S/J_0)\ge1\); hence \(J_0\)
is already saturated.

The generators in (4) come from the parameter-saturated
family, so \(J_0\) is contained in its special ideal.
The generic fiber is a proper \((4,4)\) complete intersection,
and each degree of the parameter-saturated family is a
torsion-free finite module over the parameter DVR, hence free.
Its special fiber therefore has the same Hilbert function as
the generic fiber. Equation (FL5) forces equality of the
special ideal with \(J_0\). This proves the **full scheme**
limit, not only its cycle or pure hull.

### Detaching the embedded endpoint

The pure curve \(X=V(I')\) is a codimension-two **local complete
intersection**, including at the two endpoints. On \(D_+(x_0)\),
the first Hilbert--Burch relation in (FL1) expresses \(B\) in the
ideal \((A^2,D_0)\), so
\[
 I'=(A^2,D_0).
\]
On \(D_+(x_3)\), the second relation expresses \(A^2\) in
\((B,D_0)\), so
\[
 I'=(B,D_0).
\]
These two charts cover the support \(C_+\cup C_-\). Since \(I'\)
has pure height two, each displayed pair is a local regular
sequence.

Moreover (FL4) is the quotient statement
\[
 I'/J_0\simeq (S/T)(-3).
\]
After sheafification, if
\[
 Z=V_+(T)=V_+(x_1,x_2,x_0^2),
\]
then \(Z\) is the curvilinear length-two scheme at \(p_\infty\),
and \(\mathcal O_Z(-3)\simeq\mathcal O_Z\) because \(Z\) is
zero-dimensional and local. Thus there is an exact sequence
\[
 0\longrightarrow\mathcal I_{J_0}
 \longrightarrow\mathcal I_X
 \longrightarrow\mathcal O_Z
 \longrightarrow0. \tag{FL6}
\]

This is exactly the hypothesis of Chen--Nollet,
[*Detaching embedded points*, Proposition 3.1](https://msp.org/ant/2012/6-4/ant-v6-n4-p05-p.pdf):
for a codimension-two lci \(X\), a quotient by a zero-dimensional
scheme of embedding dimension at most one can be detached into
isolated points. Hence \(J_0\) is a flat limit of
\[
 X\ \cup\ \{q_1,q_2\},
\]
with \(q_1,q_2\) distinct isolated points off \(X\) on the general
fiber. Reversal gives the same conclusion for \(J_\infty\).

This gives a substantially larger vertical Hilbert family than the
proper-CI orbit. The open configuration space of two unordered
distinct points in \(\mathbf P^3\setminus X\) has dimension six,
and
\[
 X\cup\{q_1,q_2\}
\]
has Hilbert polynomial
\[
 (16n-34)+2=16n-32
\]
and fundamental one-cycle \(2[C_+]+2[C_-]\). Therefore the locus of
subschemes with this fixed one-cycle has local dimension **at least
six** at \(J_0\); the reversed statement holds at \(J_\infty\).
This identifies a six-dimensional family whose closure passes through
each computed toric boundary point. It does **not** assert that this
family is an irreducible component, that it exhausts the Chow fiber,
or that its general member is a complete intersection.

Reversal sends
\(\lambda\) to \(\lambda^{-1}\), giving the other full limit and embedded
length two at \(p_0\). The cycles agree throughout this family.
For a separate invariant of the original pairs, see the
[endpoint different](chow_endpoint_different.md#colength-and-finite-detection).

## Hilbert over Chow, and the characteristic-two collision

For a fixed exceptional cycle, the ideals \((F_\lambda,G_\lambda)\)
give a nonconstant \(H\simeq\mathbf G_m\)-orbit in the Hilbert
fiber over a **single Chow point**. The two saturated opposite limits
are fixed Hilbert points above that same cycle. The original pairs
are proper complete intersections; their limiting ideals have extra
generators and embedded endpoint length two, despite having the
unchanged fundamental cycle. Thus the Chow polytope (indeed the
entire Chow point) cannot recover the vertical Hilbert orbit.
The appropriate classical comparison is the Hilbert-state-polytope
and Gröbner-degeneration theory of
[Bayer--Morrison, *Standard bases and geometric invariant theory I*](https://doi.org/10.1016/S0747-7171(88)80043-9).
No explicit projected state polytope or general conservation law
equating different jumps to embedded length is asserted.

### Two compactifications of the exceptional orbit

A one-dimensional torus orbit has a projective
toric closure whose normalization is \(\mathbf P^1\).
Applied to the exceptional \(\mathbf G_m\)-orbit
inside the (projective) Hilbert scheme, this
identifies the normalization of its closure with
\[
 \boxed{\ \mathbf P^1,\quad
       0\longmapsto[J_0],\quad
       \infty\longmapsto[J_\infty].\ } \tag{HC}
\]
The endpoints are the two distinct saturated
limits computed above, each with an embedded
length-two correction at the corresponding
marked endpoint. This compactifies the
**classified proper-CI orbit**, not the
entire Hilbert fiber over the fixed Chow point.

There is a second, different compactification
inside \(\operatorname{Gr}(2,U)\), where
\(U=H^0(I_Y(4))\). Using
\[
 \begin{aligned}
 F_\lambda&=x_1B+\lambda x_2A,\\
 \lambda G_\lambda
   &=x_2B+\lambda D+\lambda^2x_1A
 \end{aligned}
\]
gives the Grassmannian limit
\[
 \lim_{\lambda\to0}
 \langle F_\lambda,G_\lambda\rangle
   =\langle x_1B,x_2B\rangle.
\]
Likewise, using \(\mu=\lambda^{-1}\),
\(\mu F_\lambda=x_2A+\mu x_1B\) and
\(\mu G_\lambda=x_1A+\mu D+\mu^2x_2B\)
gives
\[
 \lim_{\lambda\to\infty}
 \langle F_\lambda,G_\lambda\rangle
   =\langle x_2A,x_1A\rangle. \tag{GC}
\]
Each limiting two-plane has a common cubic
factor and is **improper**. Hence
simply intersecting its two limiting generators
does **not** give the corresponding Hilbert
flat limit. Instead one must retain the
additional generators and endpoint corrections
of \(J_0,J_\infty\).

The Grassmannian closure is more precise than its normalization.
Set
\[
 e_1=x_2A,\quad e_2=x_1B,\quad e_3=D,\quad
 e_4=x_1A,\quad e_5=x_2B.
\]
These five quartics are linearly independent by
\(I_Y(4)=AS_1\oplus BS_1\oplus kD\). In Plücker coordinates,
\[
\begin{aligned}
 F_\lambda\wedge G_\lambda
 ={}&\lambda^{-1}(e_2\wedge e_5)\\
 &+(e_1\wedge e_5+e_2\wedge e_3)\\
 &+\lambda(e_1\wedge e_3+e_2\wedge e_4)\\
 &+\lambda^2(e_1\wedge e_4). \tag{GC2}
\end{aligned}
\]
The four displayed coefficient vectors are independent: their
nonzero coordinates lie in disjoint Plücker basis positions.
After multiplying by \(\lambda\), the orbit is therefore
\[
 [1:\lambda:\lambda^2:\lambda^3]
\]
inside their projective \(3\)-space. Hence the
**scheme-theoretic Grassmannian orbit closure is a smooth rational
normal cubic (a twisted cubic)**, with the two improper endpoint
pencils in (GC). This is the expected toric orbit geometry in a
Plücker embedding; the explicit calculation identifies the embedding
degree in this case. For the classical Grassmannian torus-orbit
framework see Gelfand--Goresky--MacPherson--Serganova,
[*Combinatorial Geometries, Convex Polyhedra, and Schubert
Cells*](https://doi.org/10.1016/0001-8708(87)90059-4).

There is a close classical precedent for this boundary
phenomenon. Avritzer--Vainsencher,
[*Compactifying the space of elliptic quartic curves*](https://doi.org/10.1017/CBO9780511662652.005),
study the rational map from the Grassmannian of \((2,2)\) pencils to
the Hilbert scheme by taking the base locus. Their map is undefined
on pencils with a common component, and blowing up the improper-pencil
locus improves the extension to the Hilbert compactification. Our
\((4,4)\) twisted cubic meets the same kind of indeterminacy at the
two common-factor pencils in (GC), while \(J_0,J_\infty\) retain the
additional saturated data. This is a precedent for studying the local
graph closure of the pencil-to-Hilbert map; no claim is made that the
single blowup used in the \((2,2)\) problem resolves the present
\((4,4)\) map.

This conclusion is deliberately restricted to the Grassmannian
compactification. The Hilbert closure has normalization
\(\mathbf P^1\) and the saturated endpoint ideals computed above,
but its scheme-theoretic identification with a smooth \(\mathbf P^1\)
is not inferred from the torus action or from (GC2) alone; that would
require a separate base-change argument for the degree-four equation
bundle.

The [Plücker-linear first-normal degeneracy
locus](quartic_chow_pencils.md#hilbert--burch-and-first-normal-interpretation)
places the original \(\mathbf G_m\) in a
linear section of \(\operatorname{Gr}(2,9)\).
Its proper-CI part is exactly the classified
orbit. Both normalized closures are rational
two-ended toric curves, but their boundary
objects encode different information; no
scheme-level classification of the improper
Grassmannian section or entire Hilbert fiber
is asserted.

There is also a **single-support** phenomenon in characteristic two,
which must not be confused with the multi-support classification.
Specialize (1) at \(\lambda=1\) and reduce modulo two:
\(F=x_2A+x_1B,\ G=D+x_1A+x_2B\).
Direct expansion gives
\[
 A^2=(x_0^2+x_1x_2)F+x_1^2G,\qquad
 B^2=(x_1x_2+x_3^2)F+x_2^2G
 \quad(\operatorname{char}k=2).
\]
The reduced support of \(V(A,B)\) is \(C_0\) together with
\(L=V(x_1,x_2)\). On \(L\), \(G=x_0^2x_3^2\),
so the only points of \(L\) retained by the pair are
\(p_0,p_\infty\in C_0\). Thus \(\sqrt{(F,G)}=I_{C_0}\).
The pair is proper since a common surface factor of \(F,G\)
would divide both \(A^2,B^2\), whereas \(A,B\) are coprime.
Its ideal is non-invariant, as the distinct intrinsic weights of
both generators show. This is a characteristic-two
\((4,4)\) STCI presentation with a \((2,2)\) generic-characteristic
support splitting; it is different from the familiar four-distinct-
translate binomial splitting \((1,1,1,1)\).
This explicit characteristic-two construction makes
**no claim** to classify all multi-support quartic pencils
in that characteristic. The full uniqueness theorem
above is stated and proved in characteristic zero.

### A second flat arithmetic collision with a different normal direction

The integral forms \(F_1,G_1\) define a projective
complete intersection flat over \(\mathbf Z_{(2)}\).
Indeed their mod-two reductions form a proper
regular sequence, as shown above, and the
relative ambient polynomial ring is flat over
the DVR. The standard regular-sequence flatness
criterion makes the quotient 2-torsion-free,
hence flat. Over characteristic zero its
fundamental cycle is
\[
 2[C_+]+2[C_-],
\]
while in characteristic two it is \(4[C_0]\)
by the sole-support and Bézout degree arguments.
The two characteristic-zero branches have
contact four at each endpoint.

This is **different** from
[R-0021's flat binomial family](../../results/quartic_mu4_degeneration.md)
\((x_1^4-x_0^3x_3,\ x_2^4-x_0x_3^3)\):
its characteristic-zero fiber consists of
**four reduced translates** with pairwise
endpoint contact three, but its special cycle
is also \(4[C_0]\).

The two special fibers have distinct
**embedded generic normal directions**.
On \(x_0=1\), put
\[
 t=x_1,\qquad
 \xi=x_3-t^4,\qquad \eta=x_2-t^3
\]
and work over \(K=k(t)\) in characteristic
two. The first normal classes of the present
exceptional pair are
\[
 \operatorname{in}_1(F_1)
   =t^3(1+t^4)\eta,\qquad
 \operatorname{in}_1(G_1)
   =t(1+t^8)\eta. \tag{AR1}
\]
Both coefficient factors are nonzero in \(K\).
Thus a generator has linear normal term a unit
multiple of \(\eta\). Formal elimination
expresses \(\eta\) as a power series in \(\xi\);
the residual univariate equation has order
exactly four, since the proper intersection
is supported solely on \(C_0\) and has
generic length \(16/4=4\). The full
generic normal initial ideal is therefore
\[
 \boxed{\operatorname{in}_{(\xi,\eta)}
       (F_1,G_1)=(\eta,\xi^4).} \tag{AR2}
\]
By contrast, [R-0057](../../results/quartic_normal_initial_base_change.md)
proves that the *binomial* specialization
has \((\xi,\eta^4)\).
Both completed generic algebras are
abstractly \(K[\varepsilon]/(\varepsilon^4)\),
but their directions in the **fixed conormal
frame** are opposite. This distinguishes
the two characteristic-two embedded
degenerations even though the special
fundamental cycles coincide.

Neither flat arithmetic family is a
characteristic-zero STCI with sole support;
the present generic fiber is doubled on two
distinct quartics, and R-0021 has four.
The [prescribed \(\mathbf Z/4\) nonlifting
result](../../results/prescribed_z4_arithmetic_nonlifting.md)
concerns a much narrower supported
primitive-thickening problem, so flatness
here is not a contradiction. Nor does
(AR2) by itself establish an
associated-graded base-change theorem
analogous to R-0057. The residual line
\(L_{\mathrm{res}}=V(x_1,x_2)\) meets the
quartics at their endpoints; it is
different from the disjoint projection
line \(L_{12}=V(x_0,x_3)\) in
[R-0073's endpoint torsion](../../results/endpoint_equation_torsion.md).
The two line tests cannot be identified
without a separate comparison map.
