# Two-support quartic sources: carrier forms and marked first jets

**Independent reconstruction (November 30, 2026).** A distinct endpoint
reviewer reconstructed the all-mate carrier reduction, its kernel-coefficient
tests and all canonical forms, including the common-character overlap and
the reciprocal coefficient in \(H_h\), then checked the written account.
A separate extension reviewer checked the cofactor-jet transfer and its
zero-Tor-class consequence. The quartic factor, generic-symbol, eigen-generator and
regular-initial-sequence inputs retain the review scopes at their owners.
The present reduction does not exclude every two-support source.

## Setup and the all-degree reduction

Work over an algebraically closed field of characteristic zero in ambient
coordinates \([z:x:y:w]\); put \(S=k[z,x,y,w]\). Let \((F_4,G_b)\), \(b\ge4\), be a proper
homogeneous CI whose entire cycle is \(n_1[C_1]+n_2[C_2]\), with positive
\(n_i\), \(n_1+n_2=b\), and distinct homogeneous Chow marks
\([w_i:u_i:v_i]\), \(w_iu_iv_i\ne0\). Use the interior ratios
\[
 U_i=u_i/w_i,\quad V_i=v_i/w_i,\quad q_i=U_i/V_i,\quad
 \eta_i=U_i^2/V_i,\quad h_i=V_i^2/U_i^3.
\]
Thus \(C_i=[s^4:s^3t:U_i st^3:V_i t^4]\). These are ratios of the
primary homogeneous marks; no components are independently normalized by
ambient symmetries. Put \(Y=C_1\cup C_2\) and \(Q_i=xy-q_i zw\).
The [quartic factor reduction](quartic_three_support_vanishing.md#actual-factors-and-spectral-separation)
makes \(F_4\) irreducible and gives \(q_1\ne q_2\).

**Carrier reduction.** If \(M_1=n_1q_1+n_2q_2\ne0\), then
\[
 U_1=U_2\quad\text{or}\quad h_1=h_2\quad\text{or}\quad\eta_1=\eta_2.
 \tag{TS1}
\]
This is a necessary condition for a failure of UM1, for every mate degree;
it is not a classification of actual two-support realizations.

To prove it, use the [quartic weight table](quartic_three_support_vanishing.md#quartic-weight-spaces).
When all three displayed character pairs differ, \((I_Y)_4\) has one
equation at each of weights \(4,6,7,8,9,10,12\), and no others. The
weight-eight equation is \(Q_1Q_2\). All the other equations are irreducible:

| Weights | Nonzero coefficients ensuring irreducibility |
|---|---|
| 4 | In \(a x^4+bz^2xy+cz^3w\), distinct \(U,q\) force \(a,c\ne0\); view it as linear in \(w\). |
| 6 | In \(a x^3y+bzx^2w+cz^2y^2\), distinct \(U,\eta,q\) force all three coefficients nonzero; view it as linear in \(w\). |
| 7 | In \(a x^3w+bzxy^2+cz^2yw\), the same inequalities force all three coefficients nonzero; again use \(w\). |
| 9,10,12 | Reverse the preceding arguments, using \((U,V)\mapsto(h,V^3/U^4)\), which preserves \(q\) and inverts \(\eta\). |

For weights 6 and 7 these coefficient tests are the two-row minors of
\((U,V,U^2)\) and \((V,U^2,UV)\). The linear coefficient and constant
term in the indicated polynomial variable are coprime, so Gauss's lemma
proves irreducibility. The weight-4 argument only needs its first and
last coefficients nonzero. Any actual \(F_4\) other than a multiple of
\(Q_1Q_2\) therefore has an irreducible extreme weight component. The
[regular-initial-sequence theorem](chow_realization_moment_separation.md#3-cycle-preserving-regular-initial-sequences)
forces \(M_1=0\). The remaining multiple is reducible and cannot be the
actual quartic. This proves (TS1).

For \((4,5)\), the same generic-open argument gives a proper invariant
initial pair, contrary to the [absence of invariant quartic–quintic pairs](chow_quintic_mate_partitions.md#1-there-is-no-invariant-pair-in-any-characteristic).
It does not exclude sources on the character loci in (TS1).

## Canonical quartic forms on the remaining character loci

For distinct marks with distinct \(q\), the common cubic equation space
\(\mathcal H=(I_Y)_3\) has the following possibilities:
\[
 \begin{array}{c|c}
 \text{common character}&\text{cubic equation}\\\hline
 \eta=e&H_\eta=zy^2-e x^2w\\
 U=U_0&H_U=z^2y-U_0x^3\\
 h=h_0&H_h=y^3-h_0^{-1}xw^2.
 \end{array}                                                  \tag{TS2}
\]
These follow directly from cubic evaluation. In particular the coefficient
in \(H_h\) is the **reciprocal** of \(h_0=V^2/U^3\).

If exactly one character is common, every source not already covered by
the irreducible-extreme theorem has
\[
 \boxed{F_4=HL+\lambda Q_1Q_2,\qquad\lambda\ne0,}
 \tag{TS3}
\]
where \(H\) is its common cubic and \(L\in S_1\). For common \(\eta\),
the quartic space consists of \(HS_1\) and the three weight-4,8,12
equations. Its weight-4 and weight-12 equations are irreducible. Nonzero
moment forces their coefficients in \(F_4\) to vanish, leaving (TS3).
For common \(U\) but nonconstant \(h\), the space consists of \(H_US_1\)
and the weight-8,9,10,12 equations. The latter three are irreducible, so
successively removing possible highest weights gives (TS3). The common
\(h\) case is reversal. In each case \(\lambda=0\) would make \(F_4\)
reducible. The identity
\[
 F_4=\det\begin{pmatrix}H&-\lambda Q_1\\Q_2&L\end{pmatrix}
\]
is homogeneous: its entry degrees are \((3,2;2,1)\).

The only overlap of the three character loci is common \(U\) and common
\(h\). Then \(V_2=-V_1\), \(q_2=-q_1\), and the weight table gives
\[
 (I_Y)_4=H_US_1+H_hS_1+kQ_1Q_2,\qquad
 F_4=H_UL+H_hM+\lambda Q_1Q_2.                              \tag{TS4}
\]
Here \(\lambda\) may be zero: the two cubic summands need not share a
factor. A simultaneous equality involving \(\eta\) would instead make
the two paired supports identical. The
[retained exceptional carriers](quartic_exceptional_carrier_geometry.md#all-mate-degrees-on-a-retained-exceptional-carrier)
give actual covered sources on the overlap, with balanced weights
and mate degrees divisible by four. For general (TS4), the
[quadric residual comparison](two_support_overlap_quadric_residual.md)
forces an endpoint or singular contact on the heavier support.
An actual balanced mate on the same carrier also excludes an
unequal mate by homogeneous section division.

For \((4,5)\), every outer irreducible extreme would give the impossible
invariant pair. Thus every actual source satisfies (TS3) or (TS4),
regardless of its moment.

The [residual conics of (TS3)](two_support_residual_conics.md) compare
the same mate on \(V(L,Q_1)\) and \(V(L,Q_2)\). In every mate degree
they force equal weights if \(L=0\) misses the endpoints, and a line
cut excludes all four coordinate planes. In type \((4,5)\) the
remaining conic cases are impossible as well. Thus any actual
\((4,5)\) source must have form (TS4), with opposite marks and
unequal weights, so its first moment is nonzero. The
[\((3,2)\) realization](../../results/quartic_quintic_nonzero_first_moment.md)
has \(M_1=1\). On its [fixed quartic](two_support_overlap_quadric_residual.md#all-mate-degrees-on-the-explicit-fixed-quartic),
all whole-translated mates are powers of the quintic restriction,
with exactly the degrees \(5j\) and weights \((3j,2j)\).

For the particular common-\(\eta\) pair with opposite \(U\) and common \(V\), the [all-mate carrier exclusion](binomial_pair_carrier_exclusions.md#no-quartic-carrier-in-any-mate-degree) combines the extreme-binomial degeneration with an endpoint line comparison on the residual carrier. This is narrower in support but stronger in mate-degree scope than the \((4,5)\) conic comparison.

## Generic normal structure and the exact mate condition

The [ruling argument on every used quadric](minimal_spectral_annihilator_layers.md#a-single-full-block-on-each-used-quadric-in-smaller-degree-at-most-five)
gives a normal parameter pair \(F,Q_i\) at \(\eta_{C_i}\).
Thus the actual generic CI algebra is curvilinear of length \(n_i\)
and \(Q_i\) acts as a uniformizer. This is stronger than generic
regularity of \(F\). The independent
[quartic first-symbol calculation](../quartic_specialization_and_symbols.md#4-which-symmetric-algebra-sections-come-from-quartics)
also explains that regularity by identifying the whole degree-four
space of equations that vanish to order two along a translate.
Neither proof imposes smoothness at either common endpoint.

For fixed integral \(F\), the whole-cycle mate condition is the exact
linear system
\[
 \ker\left[
 S_b/(F S_{b-4})\longrightarrow
 \bigoplus_{i=1}^2
 \mathcal O_{F,\eta_{C_i}}/\mathfrak m_i^{n_i}
 \right],\qquad n_1+n_2=b.                                 \tag{TS5}
\]
Choose local frames for \(\mathcal O_F(b)\) to write the map. A nonzero
class in this kernel gives a proper pair with orders at least \(n_i\).
Their degrees already sum to \(4b\), so degree exhaustion gives the exact
multiplicities and excludes further components. CI purity excludes extra
embedded support. Equivalently, the actual divisor is
\(\operatorname{div}_F(G)=n_1C_1+n_2C_2\). The
[Hodge/APic criterion](../carriers/fixed_carrier_descent_and_cartier_models.md#the-normalized-hodge-matrix-and-downstairs-almost-cartier-indices)
is exact on these generically regular carriers: it requires both the
normalized Hodge-kernel condition and actual downstairs local Cartierness
of \(n_1C_1+n_2C_2\). Numerical equality on the normalization alone
does not suffice. No additional global generator-lifting test remains
after those hypotheses hold.

## Small marked images and the higher-product boundary

Put \(A=S/(F,G)\), \(D=I_Y/(F,G)\), \(\mathfrak m=(z,w)\),
and \(\bar A=A/\mathfrak mA\).
Let \(\tau(z,x,y,w)=(z,-x,-y,w)\), and put
\(F_{\rm op}=\tfrac12(F-\tau F)\). Write
\(H=H_0(x,y)+zH_z+wH_w+O((z,w)^2)\) and
\(L=\ell(x,y)+\alpha z+\beta w\). Since \(Q_1Q_2\) has no first normal layer,
\[
 f=F|_{V(z,w)}=H_0\ell+\lambda x^2y^2,\qquad
 j(F_{\rm op})=(\alpha H_0+H_z\ell,\ \beta H_0+H_w\ell).     \tag{TS6}
\]
The coefficients are taken modulo the actual binary CI \((f,g)\), as in
the [marked filtered-jet map](sign_symmetry_and_actual_sources.md#linkage-and-the-filtered-parity-generated-inclusion).
For common \(\eta=e\),
\[
 F_{\rm op}=H_\eta\ell,\qquad f=\lambda x^2y^2,\qquad
 j(F_{\rm op})=(y^2\ell,-e x^2\ell).
 \tag{TS7}
\]
This image lies in the two-dimensional plane spanned by
\((xy^2,-e x^3)\), \((y^3,-e x^2y)\). If
\(G=g+zr+ws+\cdots\), the marked value is
\[
 2M_1=\operatorname{Res}_{f,g}\bigl(\ell(y^2s+e x^2r)\bigr).
 \tag{TS8}
\]
For common \(U\), (TS6) is \((-U_0\alpha x^3,-U_0\beta x^3)\); common \(h\)
gives \((\alpha y^3,\beta y^3)\). On (TS4), write
\(L=\ell+\alpha z+\beta w\), \(M=m+\gamma z+\delta w\). Then
\[
 f=-U_0x^3\ell+y^3m+\lambda x^2y^2,\qquad
 j(F_{\rm op})=(-U_0\alpha x^3+\gamma y^3,-U_0\beta x^3+\delta y^3).
 \tag{TS9}
\]
These are small source-dependent images inside the ambient quartic
first-jet space \(\bar A_3\otimes\langle z,w\rangle\), of dimension
eight for every mate degree. They do not identify the image of
the actual mate-order system (TS5) with its annihilator.

On the common-\(U\), common-\(h\), and overlap branches, these full
formulas give \(F_{\rm op}\in\mathfrak mD\): each common cubic lies
in \(I_Y\) and is multiplied by a base-linear form. Thus its class in
\(T_D=(D\cap\mathfrak mA)/\mathfrak mD\) is zero. If an actual
row change transfers the mate's marking into \(\operatorname{Ann}D\),
the [annihilator determinant](higher_nilpotent_marked_pairing.md#1-annihilating-ideals-replace-square-zero-descent)
vanishes before residue. No additional Rao-head test is needed on these
branches. This is conditional on the actual row change.

The common-\(\eta\) form also shows why annihilation of the full nilradical
cannot be assumed. If \(\ell\ne0\),
then \(H_\eta\ell\) is a unit times the generic nilpotent parameter on
every component of multiplicity at least two. On the dense torus, \(H_\eta,Q_i\) are
independent normal parameters and \(\lambda Q_{3-i}\) is a unit, so (TS3)
makes \(H_\eta\) a parameter on the DVR \(\mathcal O_{F,\eta_{C_i}}\).
Also \(\ell|_{C_i}\ne0\) generically because the quartic is nonplanar.
In \(k(C_i)[[t]]/(t^{n_i})\), \(D=(t)\) and
\(\operatorname{Ann}_A D=(t^{n_i-1})\). Thus \(F_{\rm op}\notin
\operatorname{Ann}_A D\) whenever some \(n_i\ge3\). If \(\ell=0\), the
actual quartic is sign-even and its moment is already zero. No analogous
annihilator membership is asserted for the original marked pair in general.

## Transfer purpose and stopping boundary

### The remaining row change is global interpolation of a cofactor jet

On an exact one-character locus, write \(H\) for the common eigen cubic.
It is a uniformizer on \(F\) at the generic point of each \(C_i\), by
the same normal-parameter argument used for (TS7). The actual mate has
a local expression
\[
 G=A_iF+B_iH^{n_i},\qquad B_i\text{ a unit}.
 \tag{TS10}
\]
The cofactor has homogeneous degree \(b-4\); it is a rational local
section, not necessarily an ambient polynomial. Applying \(\tau\) and
passing to the actual local CI gives
\[
 G_{\rm op}=(-1)^b\tau(A_i)F_{\rm op}.
 \tag{TS11}
\]
If the actual quartic is not sign-even, \(F_{\rm op}\) has generic
nilpotent order one: it is \(H\) times a nonzero linear form. Thus an
ambient multiplier \(K\in S_{b-4}\) transfers the mate into
\(\operatorname{Ann}D\) exactly when, at every component with \(n_i\ge3\),
\[
 K\equiv(-1)^b\tau(A_i)\pmod{H^{n_i-2}}.
 \tag{TS12}
\]
Here \(K\) multiplies \(F_{\rm op}\). The corresponding actual row
change is \(G'=G-H_{\rm row}F\), with
\(K=(-1)^{b-4}\tau(H_{\rm row})\). This is a bijective
reparametrization of the same ambient polynomial space.
The ambiguity in (TS10) changes \(A_i\) by a multiple of \(H^{n_i}\),
so these required jets are well-defined. Components of multiplicity one
or two add no condition. On the common-\(U,h\) overlap, use the exact
quotient below; no common-cubic uniformizer or order-one marking is assumed.

This prescribes one value on a triple component, and both a value and
first normal jet on a quadruple component. The rational cofactor may have
poles where the first symbol of \(F\) vanishes. The first normal jet in
(TS12) must be computed in the actual local algebra, including
\(\tau F=F-2F_{\rm op}\). The reduced value of \(A_i\) alone loses
possible normal contributions. In degree \((4,5)\) the
[conic and line exclusions](two_support_residual_conics.md#remaining-scope)
leave only the overlap, where this uniformizer test is unavailable.

Once one actual \(K\) meets all these generic congruences, CI purity gives
global annihilator membership. The unresolved step is obtaining that same
ambient section, not a further endpoint test after it has been obtained.

### What is learned and where the probe stops

The \((4,5)\) locus contains the explicit \((3,2)\) counterexample
to UM1 on the two-character carrier. The
[simple-contact comparison](two_support_overlap_quadric_residual.md#quintic-mates-with-simple-contact)
characterizes the carrier of every \((3,2)\) source whose heavy
contact divisor has ten simple points away from the endpoints. It
excludes the \((4,1)\) profile under those hypotheses. The
[cycle theorem](../../results/quartic_quintic_cycle_image.md) excludes it
on every carrier, and the [ideal classification](../../results/quartic_quintic_ideal_fiber.md)
shows that every actual \((3,2)\) source has the ten simple contacts
in characteristic zero. The cofactor tests for these profiles require the
orders in (TS5). Their higher nilpotence prevents automatic use of the
[square-zero Rao-socle descent](marked_pairing_rao_socle.md).
The [higher-nilpotent pairing owner](higher_nilpotent_marked_pairing.md)
retains the actual row-change target: replacing \(G\) by \(G-H_{\rm row}F\) can
transfer its marked class into \(\operatorname{Ann}_A D\) precisely when
its class vanishes in
\[
 D_b/\bigl((D\cap\operatorname{Ann}_A D)_b+S_{b-4}F_{\rm op}\bigr).
\]
The same ambient multiplier must work on both components. On the
explicit counterexample the quartic marking is in \(\mathfrak mD\)
by (TS9), so an annihilator row change would force moment
vanishing. The nonzero moment thus certifies failure of that
row change for this actual source.
The [general whole-cycle continuation](whole_cycle_cofactor_transfer.md)
proves generic cofactor divisibility without a common eigen cubic on any
integral carrier regular at its supported generic points. It also shows
that the fixed-cycle mate kernel is a line when nonempty, identifies the
two remaining extension classes, and factors the marked scalar through
the cofactor defect under the stated head-map hypothesis. These replace
a further partition calculation as the general interpretation of this probe.
