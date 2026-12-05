# Arrangement strata, endpoint planarity, and separate vanishing orders

**Scoped review (November 23, 2026):** the generalizations branch supplied
the three extensions below; distinct technical and generalizations reviewers
independently reconstructed the arguments and this written account, including
the four-component corollary. [R-0082](../../results/arrangement_strata_and_orders.md)
records scope and limits.

Work over an algebraically closed field of arbitrary characteristic. Let
\(Z=\{(u_i,v_i)\}_{i=1}^m\subset T=(\mathbf G_m)^2\), \(m\ge1\),
have distinct points, and give \(A_Z=\bigcup_i C_i\) its reduced union
structure, where
\[
 C_i=[s^4:s^3t:u_i st^3:v_i t^4],\qquad
 (\alpha_i,\beta_i)=(v_i^2/u_i^3,v_i^3/u_i^4).
\]
The opposite-coordinate map is a torus automorphism. These statements
extend the [endpoint defect calculation](arrangement_endpoint_delta.md)
and the [relative arrangement construction](relative_arrangement_blowup_family.md).
They concern distinct reduced arrangements; collisions and nonreduced
fundamental cycles require separate arguments.

## 1. Constant Hilbert polynomial already gives flat re-formed unions

Let \(B_m=\operatorname{Conf}_m(T)\) be the ordered configuration space,
and put \(M=4(m-1)\). For \(0\le n<M\), let \(E_{0,n}\) have columns
\((u_i^av_i^b)_i\) for \(3a+4b\le n\), and define \(E_{\infty,n}\)
using \((\alpha_i,\beta_i)\). For \(n\ge M\), both evaluation ranks
are \(m\): ordinary degree at most \(m-1\) interpolates \(m\) distinct
points, and has weighted degree at most \(M\).

**Proposition.** Let \(S\subset B_m\) be reduced and locally closed.
If the Hilbert polynomial of the geometric reduced union \(A_Z\) is
constant on \(S\), the full finite endpoint-rank vector is locally
constant on \(S\). The union formed anew over \(S\), with ideal
\[
 I_S=\bigcap_i I_{C_{i,S}}\subset\mathcal O_{\mathbf P^3\times S},
\]
is flat over \(S\), and its ideal intersection commutes with every
further base change from \(S\).

**Proof.** The exact endpoint formula gives
\[
 P_{A_Z}(d)=4md+m-\delta_0-\delta_\infty,\qquad
 \delta_0+\delta_\infty
 =2mM-\sum_{n<M}(\operatorname{rank}E_{0,n}
                     +\operatorname{rank}E_{\infty,n}).
\]
Thus the finite sum of ranks is constant. Each rank is lower
semicontinuous. Around any \(s\in S\), take the intersection of the
finitely many open neighborhoods where each rank is at least its value
at \(s\). Constancy of their sum forces equality for every rank there.
For \(m=1\) the vector is empty and the conclusion is immediate.

Locally invert a nonzero minor of each prescribed rank. All larger
minors vanish at every point, hence vanish as functions because \(S\)
is reduced. Row and column operations give an identity block and a
zero block, so each evaluation cokernel is locally free. The
coefficient calculation at the two endpoints identifies the
normalization-discrepancy module of the union formed over \(S\) with
\[
 Q_S\cong\bigoplus_{n<M}
       (\operatorname{coker}E_{0,n}\oplus
        \operatorname{coker}E_{\infty,n})
\]
as an \(\mathcal O_S\)-module. Away from the endpoints the branches
are disjoint. Consequently, in
\[
 0\longrightarrow\mathcal O_{A_S}
 \longrightarrow\bigoplus_i\mathcal O_{C_{i,S}}
 \longrightarrow Q_S\longrightarrow0,
\]
the last two terms are \(S\)-flat. The first is therefore flat, and
the sequence stays exact after every base change. Tensoring also
preserves the defining ideal sequence because \(\mathcal O_{A_S}\)
is flat. Its pulled-back ideal is exactly the kernel of restriction
to the pulled-back branches, hence their ideal intersection. \(\square\)

A Hilbert polynomial need not determine one rank vector globally:
different clopen pieces of its locus can have different vectors.
For example, two-curve defect pairs \((4,3)\) and \((3,4)\) have the
same sum. The local constancy above is all that the flat-family proof
needs; no finer rank stratum is necessary. Reducedness is used to
turn pointwise vanishing of minors into vanishing of functions, not
in the semicontinuity argument itself.

This does not identify \(I_S\) with the restriction of the universal
union ideal from \(B_m\). It also says nothing about flatness of
\(\mathcal O/I_S^n\) for \(n>1\), or specialization of the Rees
algebra. The distinction and the sufficient normal-flatness condition
remain those in the [relative construction](relative_arrangement_blowup_family.md).

## 2. Intrinsic endpoint planarity and the four-component threshold

Call an endpoint germ **planar** when the reduced union is contained
in a smooth formal surface in the completed ambient threefold.

By [R-0105](../../results/translated_arrangement_endpoint_planarity.md), planarity at \(p_0\) is equivalent to all \(u_i\) being constant or all \(v_i=A+Bu_i\) for fixed scalars \(A,B\). At \(p_\infty\) the same alternatives apply to \((\alpha_i,\beta_i)\). This criterion uses the first two relevant normal coefficients of a smooth formal equation and has no characteristic restriction.

**Proposition.** If \(m\ge5\) and both endpoint germs are planar,
then \(v_i=Bu_i\) for one \(B\ne0\). Thus all components lie on
the common smooth quadric \(x_0x_3-Bx_1x_2=0\). In particular, every
reduced scheme-theoretic complete-intersection arrangement with
\(m\ge5\) is nonplanar at at least one endpoint.

**Proof.** If both alternatives in the lemma are vertical, then
\(u_i=U\), \(\alpha_i=K\) force \(v_i^2=KU^3\), allowing at most
two distinct points. If the first is vertical and the second affine,
then
\[
 v_i^3-DUv_i^2-CU^4=0,
\]
allowing at most three. In the reverse mixed case,
\((A+Bu_i)^2-Ku_i^3=0\), again a nonzero cubic, since \(K\ne0\).
Thus for \(m\ge5\) both relations must be affine:
\(v_i=A+Bu_i\), \(\beta_i=C+D\alpha_i\). The \(u_i\) are
distinct, and each is a root of
\[
 P(u)=(A+Bu)^3-Du(A+Bu)^2-Cu^4.
\]
Five distinct roots force \(P=0\). Its constant and degree-four
coefficients give \(A=C=0\); the remaining coefficient gives
\(B^2(B-D)=0\). Nonzero \(v_i=Bu_i\) implies \(B\ne0\), so
\(D=B\). This works in every characteristic.

Each \(C_i\) has the unique quadric
\(x_0x_3-(v_i/u_i)x_1x_2\): among the ten quadratic monomials,
only \(x_0x_3\) and \(x_1x_2\) have the same binary exponent on
the parametrization. This quadric is smooth, so any common quadric
is of the form just obtained.
No reduced CI union of these curves lies on a common smooth quadric.
Indeed, every component is nondegenerate, so the ideal has no linear
equation. The quadric in a two-generated homogeneous CI ideal can
therefore replace a degree-two minimal generator. On the quadric a
degree-\(N\) second generator cuts class \((N,N)\), whereas the
union has class \((m,3m)\), up to swapping rulings. These cannot
agree for \(m>0\); see the [fixed-quadric comparison](fixed_carrier_chow_arrangements.md#comparison-with-the-fixed-smooth-quadric).
\(\square\)

**Corollary (four components).**
For \(m=4\), the reduced union is a \((4,4)\) CI if and only if
both endpoint germs are planar and there is no common quadric.

**Proof.** For sufficiency, the vertical and mixed cases above cannot
contain four points, so both relations are affine. If \(P=0\), the
same coefficient comparison gives a common quadric. Otherwise its
four distinct nonzero roots force \(C\ne0\), since \(C=0\) would
give degree at most three. They also force \(A\ne0\): for \(A=0\),
\(P=u^3(B^2(B-D)-Cu)\) has at most one nonzero root. Thus the two
affine relations have nonzero intercepts, and the established
[two-endpoint line criterion](arrangement_endpoint_delta.md)
gives the reduced \((4,4)\) CI. Conversely, that criterion supplies
the two smooth formal surfaces for a reduced \((4,4)\) CI, while
the quadric argument just proved excludes a common quadric. \(\square\)

The local planarity criterion needs no global CI assumption. Its
five-component consequence is a necessary geometric condition for
reduced CIs, not an exclusion of all such CIs or of arbitrary
set-theoretic pairs. For a repeated fundamental cycle, support on a
quadric need not put that quadric in the CI ideal; the generator
bridge used here is then unavailable.

## 3. The separated model retains every separate vanishing order

Use the [smooth separated model](relative_arrangement_blowup_family.md):
\(\psi:W'\to\mathbf P^3\) is the resolved quotient-graph morphism,
the lifted \(\widetilde C_i\) are disjoint smooth curves, and
\[
 b:\widehat W_Z=\operatorname{Bl}_{\coprod_i\widetilde C_i}W'
 \longrightarrow W'
\]
has exceptional divisors \(\widetilde E_i\). Put
\(g=\psi b\), \(H=g^*\mathcal O_{\mathbf P^3}(1)\).

**Proposition.** For arbitrary integers \(n_i\ge0\),
\[
 g_*\mathcal O_{\widehat W_Z}(-\sum_i n_i\widetilde E_i)
 =\bigcap_i I_{C_i}^{\,n_i}.
\]
Consequently, for every \(d\ge0\),
\[
 H^0(\widehat W_Z,\mathcal O(dH-\sum_i n_i\widetilde E_i))
 \cong H^0(\mathbf P^3,(\bigcap_i I_{C_i}^{\,n_i})(d)).
\]
The powers on the right are ordinary ideal-sheaf powers, with
\(I^0=\mathcal O\).

**Proof.** Proper birationality onto normal \(\mathbf P^3\) gives
\(g_*\mathcal O_{\widehat W_Z}=\mathcal O_{\mathbf P^3}\), so
the left side is a sheaf of regular functions on the target. For
the blow-up of a smooth codimension-two center, the order along
its exceptional divisor is the generic ideal order at that center:
in regular normal coordinates it is the lowest total normal degree.
The graph map is an isomorphism at the generic point of each \(C_i\)
in the dense projective torus. Thus a regular function belongs to
the left side exactly when it belongs to every symbolic power
\(I_{C_i}^{(n_i)}\).

Here symbolic and ordinary ideal-sheaf powers agree; order zero is
tautological. For \(n\ge1\), at any point of
the smooth integral curve \(C_i\), its regular prime ideal \(I\)
satisfies
\[
 \operatorname{gr}_I\mathcal O
 \cong\operatorname{Sym}_{\mathcal O/I}(I/I^2),
\]
a polynomial algebra over a domain after a local trivialization.
If \(a\notin I\), multiplication by its nonzero degree-zero class
is injective on every graded piece. Hence \(ab\in I^n\) forces
\(b\in I^n\): otherwise take the first nonzero initial class of
\(b\) below degree \(n\). Thus \(I^n\) is \(I\)-primary and
\(I^{(n)}=I^n\). This proves the sheaf identity; the projection
formula and global sections prove the stated dictionary. \(\square\)

The mechanism is generic isomorphism plus primary powers of the
smooth individual curves. It does not require the pulled-back
singular arrangement ideal to be invertible. The dictionary records
arbitrary separate orders along the components, strengthening the
order-one containment dictionary; it does not identify
\(\bigcap_i I_{C_i}^n\) with \((\bigcap_i I_{C_i})^n\), establish
Rees base change for the singular union, or control the residual
support of an equation pair. No nonflat relative specialization
claim for these higher powers is made.


## 4. Finite actual mate monoids on the rational-singularity locus

**Research status.** Proposed application of established surface divisor theory
and R-0114, 2026-12-04; not independently reviewed. This addresses variation
of actual multiplicity cones, not the unrestricted quartic STCI conjecture.

### Existing theory and the gap

[Lipman, *Rational singularities, with applications to algebraic surfaces and
unique factorization*, §§14,17, Propositions 14.2 and 17.1](https://www.numdam.org/item/PMIHES_1969__36__195_0/)
gives the injection of the local divisor class group of a rational surface
singularity into the exceptional discriminant group. The injection is
sufficient; surjectivity on an arbitrary algebraic local ring is not
required. Over our algebraically closed field the degree lattice of the
exceptional curves is the usual integral lattice. The same result is used
in the ADE calculations in
[fixed-carrier restriction lifts](fixed_surface_restriction_lifts.md#ade-local-classes-and-the-global-sextic-correction-budget).
[Liu–Hu–Qin, *Boundedness of total Cartier indices for rational singularities
in families*, Theorem 1.3, arXiv:2605.22782](https://arxiv.org/abs/2605.22782)
is a recent preprint giving a uniform common multiple of Cartier indices for
normal projective rational-singularity fibers of any finite-type projective
family in characteristic zero. We use the older surface theorem instead,
because it retains the actual marked class relations and only needs rational
singularities along the marks.

The [fixed-profile properness argument](quintic_mate_family.md#a-closed-locus-for-a-fixed-cycle)
already gives closed realization loci for a specified cycle and mate degree.
The missing issue is whether all degrees can be treated together. An
unbounded collection of closed loci need not stabilize.

### Exact matrix and lattice description

Let \(k\) be algebraically closed of characteristic zero. Let \(X\subset
\mathbf P^3\) be a normal integral degree-\(a\) hypersurface with distinct
marked integral curves \(C_i\), \(1\le i\le s\), of degrees \(e_i\).
Assume every singularity on their union is rational; no assumption on
singularities away from that union is needed. Take a projective resolution
\(\rho:\widetilde X\to X\), isomorphic over the regular locus, with exceptional
curves \(E_\alpha\) and strict transforms \(\widetilde C_i\). Use the matrices
\[
 A_{\alpha\beta}=E_\alpha\cdot E_\beta,\qquad
 B_{\alpha i}=E_\alpha\cdot\widetilde C_i,\qquad
 G_{ij}=\widetilde C_i\cdot\widetilde C_j .
\]
The matrix \(A\) is negative definite, block diagonal over the singular
points. If there are no exceptional curves the terms involving \(A,B\)
are empty. Put \(e=(e_i)_i\). The exact formula is
\[
 Q=G-B^{\mathsf T}A^{-1}B-ee^{\mathsf T}/a,\qquad
 M_X=\{n\in\mathbf Z_{\ge0}^s: Qn=0,\ A^{-1}Bn\in\mathbf Z^{\#E}\}.
 \tag{MC1}
\]
The correction to the strict transform of \(\sum n_iC_i\) is
\(-A^{-1}Bn\); orthogonality to every exceptional curve gives this
coefficient vector and hence the displayed Mumford intersection matrix.
At a rational singularity the Lipman injection identifies the local
class with the intersection-degree vector \(Bn\) modulo the image of the
exceptional matrix in the integer lattice. Thus the local class vanishes
exactly when the correction is integral. At an off-support singularity
\(Bn=0\) on its whole block, and the divisor is already zero locally.
The exact mate monoid theorem
[R-0114, AC1](../../results/normalized_hodge_almost_cartier_monoid.md#statement)
now gives MC1, including actual ambient equation lifting and
\(b=(e^{\mathsf T}n)/a\in\mathbf Z\) for nonzero realized vectors.
No new Picard or conductor argument is being assumed.

In particular
\[
 \operatorname{cone}(M_X)=\ker Q\cap\mathbf R_{\ge0}^{s}.
 \tag{MC2}
\]
Indeed the right side is a rational polyhedral cone; a positive
multiple of each integral generator satisfies the congruence in MC1
(for instance use \(|\det A|\), or 1 for the empty matrix).
The monoid is finitely generated by the lattice form of Gordan's lemma.
The rational cone answers existence of a mate after allowing a
positive multiple of a given rational direction; the congruence
answers the exact integral weights. For the hypersurface setting,
rational surface singularities are Gorenstein and hence Du Val. This
does not widen the singularity type beyond ADE; it organizes all
marked relations at once instead of treating each weight separately.

### Variation in a finite-type marked family

Consider any finite-type family of such normal degree-\(a\) carriers
and a fixed number of labeled, distinct integral curves of fixed degrees
given by flat projective families (for example, the universal incidence
with distinct interior translated quartics). Restrict attention to fibers
with rational singularities along the marks.

There are only finitely many actual monoids \(M_X\) on this locus.
Here is a stratification argument that does not assume simultaneous
resolution over the original base.

On an irreducible reduced base, resolve the geometric generic surface,
including its marked strict transforms and all exceptional components.
The resolution, its exceptional curves and the marked strict transforms
are defined over some finite extension of the function field. Replace
a dense open of the base by its normalization in that extension, a
finite surjective cover after shrinking, and shrink further so the base
is regular. Spread the projective resolution, the isomorphism away from
the singular points, the finitely many singular-point sections and the
marked and exceptional curves. These are finitely presented data.
After shrinking the cover, the resolution is a smooth projective family
of geometrically integral surfaces, each fiber maps birationally onto
the corresponding normal carrier and is an isomorphism off the spread
exceptional images. The exceptional locus is exactly the listed relative
curves: remove the images of the exceptional-locus discrepancy and of any
extra fiber components, which miss the generic point by construction.
The marked strict transforms are also the listed relative geometrically
integral curves, since they dominate their respective marked curves and
agree over the isomorphism open. These relative curves can be taken
flat effective Cartier divisors after shrinking, since the ambient
family is smooth over the regular base. One may shrink the original
base further to retain a surjective cover, because the original finite
map is closed. Intersection degrees of these Cartier divisors are
constant in the smooth projective family, by constancy of Euler
characteristics and the surface intersection formula. Thus \(A,B,G\)
are constant on the cover (or its finitely many connected components).
Repeat the construction on each component of the closed complement of
the retained base open. Noetherian induction gives finitely many matrix
types; relabeling exceptional components does not change MC1. This
argument actually gives finite constructible matrix strata via the
images of the covering pieces. It does not require that the
rational-singularity locus itself be proved constructible here.

On the indicated rational-on-support locus MC1 therefore gives only
finitely many monoids, hence finitely many possible rational cones and
Hilbert bases. In particular, for fixed \(a\) and \(s\) in the universal
marked-quartic family, existence of any full-support mate is witnessed
by one of a finite set of weight profiles: for each possible monoid
with full-support elements, take a sum of Hilbert-basis elements whose
supports cover all the marks. This gives an existential uniform upper
bound on the least mate degree on this locus. It is not an effective
degree cutoff from the current proof and does not establish that any
of the strata with a full-support monoid is nonempty. For a fixed
support and a fixed family the existing properness theorem also shows
that each individual realized profile persists under specialization
within the integral-carrier locus; thus the monoid can enlarge, not
lose that profile, under such a specialization.

### Why the hypothesis matters: a literature control

[Kollár, *Families of Varieties of General Type*, Example 4.19](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook.pdf#page=151)
uses the normal projective cone \(X\) over a smooth plane cubic \(E\):
a ruling line \(L_p\) is \(\mathbf Q\)-Cartier exactly at torsion marks
\(p\in E\) with a flex as origin. This is a classical example of
nonconstructible variation of the Q-Cartier condition. It also gives
an explicit control on the *actual* mate monoid, not just abstract
Cartierness. For distinct ruling lines over \(p_i\),
\[
 M_X=\{n\in\mathbf Z_{\ge0}^s:\ 3\mid\sum_i n_i,\
                  \sum_i n_i p_i=0\text{ in }E\}.
 \tag{MC3}
\]
Necessity follows by restricting an actual mate to a general plane
section avoiding the vertex, identified with \(E\), so its divisor
is \(\sum n_ip_i\) and its degree-\(b\) line bundle is
\(\mathcal O_E(b)=\mathcal O_E(3b[0])\). Conversely this divisor
relation gives a section on \(E\); it lifts to a degree-\(b\) plane
form by \(H^1(\mathbf P^2,\mathcal O(b-3))=0\). Regard the form as
independent of the vertex coordinate. Its intersection with the
cone has exactly the prescribed ruling-line cycle. Thus for one
mark of torsion order \(N\), the least positive multiplicity is
\(\operatorname{lcm}(3,N)\), and for a nontorsion mark no mate exists.
All ruling lines have the same numerical class on the cone (by the
ruled resolution), but the actual monoids vary infinitely; the locus
with any mate is not constructible over \(\mathbf C\).

This example uses lines, not the fixed quartic. It is a failure shield
against a general finite-stratification assertion, not a counterexample
in our specific translated-quartic family.

### Reassessment

The numerical/congruence description handles all degrees simultaneously
on the rational-on-support locus, and packages the earlier ADE
calculations without repeating the carrier proof. What remains is to
determine which marked numerical strata can actually occur for the
quartic family, and how the actual local class relations vary at
nonrational marked singularities or on nonnormal carriers. The cone
example identifies a concrete Picard/torsion mechanism for that gap;
it does not justify assuming an elliptic exceptional component in our
families. Before computing more individual profiles, investigate whether
the geometry of the actual carriers restricts their exceptional
intersection and Picard data. In particular neither the full normal
non-ADE nor the generically singular carrier frontier is closed.
