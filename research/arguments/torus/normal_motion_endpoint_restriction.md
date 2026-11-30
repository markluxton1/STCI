# The normal-motion restriction map and its remaining scalar

**Independent proof review (November 30, 2026).** Reconstructed the
collective restriction kernel, its residue image, comparison with the
full critical source, actual trace weights, full endpoint-socle identity,
and centered polynomial identity. The primary-source hypotheses and
the unchanged UM1 proof boundary were checked in the written account.

Work over an algebraically closed field of characteristic zero. Let
\(Y=V(F_a,G_b)\subset\mathbf P^3\) be an actual proper homogeneous
CI with entire cycle
\[
 [Y]=\sum_{i=1}^r n_i[C_i],\qquad
 C_i=C_{[w_i:u_i:v_i]},\quad w_i u_i v_i\ne0,
 \qquad ab=4m,\quad m=\sum_i n_i.
\]
Here \(C_i=[w_i s^4:w_i s^3t:u_i st^3:v_i t^4]\). The components
are distinct; multiplicities are recorded in \(n_i\).
Use \([z:x:y:w]=[x_0:x_1:x_2:x_3]\), \(A=xy\), \(B=zw\),
\(M_{ij}=F_{x_i}G_{x_j}-F_{x_j}G_{x_i}\), \(c=a+b-2\), and the full finite
endpoint scheme \(Z=Y\cap V(B)=Z_0\amalg Z_\infty\).
The homogeneous spectral polynomial is
\(\mathcal H(A,B)=\prod_i(v_iA-u_iB)^{n_i}\); on its translated
interior \(M_1=-h_1/h_0=\sum_i n_iq_i\), with \(q_i=u_i/v_i\).

The [critical-degree gluing construction](critical_degree_quadric_gluing.md#critical-numerators-as-normal-motions-inside-a-quadric)
supplies seven numerator classes for each component. Here the collective
restriction map is computed without an eigen-equation or a residual
cohomology-vanishing hypothesis. Its image has exactly one aggregate
residue condition. For the prescribed class
\(\sigma=\epsilon_0M_{03}|_Z\), membership is equivalent to
\(M_1=0\), and in that case \(\sigma\) is already zero.
The computation does not prove universal moment vanishing.

## The actual source and the collective restriction kernel

Put \(D=Y_{\mathrm{red}}\), let
\(\nu:\widetilde D=\coprod_i C_i\to D\) be normalization, and set
\[
 \mathcal T=\nu_*\omega_{\widetilde D},\qquad
 \mathcal W=\omega_Y,\qquad
 \mathcal E=\omega_D/\mathcal T,\qquad
 \mathcal Q=\mathcal W/\mathcal T.
\]
Pushforwards to \(Y\) are suppressed. Finite duality gives actual
inclusions
\[
 \mathcal T\subset\omega_D
 =\mathcal Hom_Y(O_D,\omega_Y)\subset\mathcal W.
                                                               \tag{N1}
\]
These inclusions are unweighted. The \(n_i\) enter the distinguished
Jacobian section below, not the definition of the trace maps.
See [Stacks, Lemma 53.4.5](https://stacks.math.columbia.edu/tag/0E31)
and the finite-duality formulation in
[Battistella--Bozlee, Remark 4.5](https://doi.org/10.1017/fms.2024.76).

By adjunction, \(\mathcal W(2)=O_Y(c)\). Noether linkage identifies
the summand \(\omega_{C_i}(2)\) with the actual degree-\(c\) forms
vanishing on the residual to \(C_i\), modulo the CI equations.
Quadric adjunction identifies it with \(N_{C_i/Q_i}=O_{\mathbf P^1}(6)\).
Thus the map in question is precisely
\[
 \rho:H^0(\mathcal T(2))
 =\bigoplus_iH^0(C_i,N_{C_i/Q_i})
 \longrightarrow H^0(Z,\mathcal W(2)|_Z).             \tag{N2}
\]
CI ACMness lifts these source sections to ambient homogeneous forms.

Define
\[
 \mathcal V=\mathcal T(2)/B\mathcal T,\qquad
 \kappa:\mathcal V\longrightarrow\mathcal W(2)|_Z,
 \qquad \mathcal J=\operatorname{im}\kappa.
\]
All three are supported on the finite endpoint scheme. The exact
restriction kernel is
\[
 \boxed{\ker\kappa=\mathcal Q[B]=\mathcal E[B],}
 \qquad \mathcal Q[B]:=\ker(B:\mathcal Q\to\mathcal Q(2)).
                                                               \tag{N3}
\]
The first equality is the snake lemma for multiplication by \(B\)
on \(0\to\mathcal T\to\mathcal W\to\mathcal Q\to0\).
For the second, \(\mathcal W/\omega_D\) is an invertible twist of
the structure sheaf of the residual to \(D\) in \(Y\). That residual
is Cohen--Macaulay by same-dimensional linkage, and none of its components
lies in \(B=0\). Hence multiplication by \(B\) is injective on this
quotient. Apply this to
\(0\to\mathcal E\to\mathcal Q\to\mathcal W/\omega_D\to0\).
The linkage statement includes shared components; see
[Franco--Kleiman--Lascu, Proposition 2.1](https://arxiv.org/pdf/math/0003075).

Thus the generic nilpotent quotient supplies no extra restriction kernel.
The kernel comes from the reduced normalization defect. Locally
\(\mathcal E\) is dual to \(\nu_*O_{\widetilde D}/O_D\); the latter's
annihilator is the conductor. No Gorenstein hypothesis on \(D\), or
formula \(\mathcal T=\mathfrak c\omega_D\), is needed.
Although each single-component linkage inclusion remains injective after
restriction, their sum need not: (N3) records cancellation between branches.

## The image is cut out by exactly one aggregate residue

On each normalization component, \(B\) has divisor
\(4p_0+4p_\infty\). Thus \(\mathcal V\) has length \(8r\), and
the normalized restriction sequence gives
\[
 0\longrightarrow H^0(\mathcal T(2))
 \longrightarrow H^0(\mathcal V)
 \xrightarrow{\delta}H^1(\mathcal T)\simeq k^r
 \longrightarrow0.                                      \tag{N4}
\]
Here \(H^0(\omega_{C_i})=0\), while
\(H^1(\omega_{C_i}(2))=H^1(O(6))=0\). In residue coordinates,
\(\delta\) records the sum of the two endpoint residues on each
normalized component, after dividing its prescribed numerator by \(B\).

The collective kernel removes exactly the zero-sum vectors:
\[
 \boxed{\delta H^0(\mathcal E[B])
       =\ker\bigl(k^r\xrightarrow{\sum}k\bigr).}       \tag{N5}
\]
For necessity, represent a local class of \(\mathcal E[B]\) by a
dualizing differential on \(D\) whose product with \(B\) is regular
on the normalization. Rosenlicht's criterion requires the sum of its
residues at each endpoint to vanish. Therefore the sum of its component
residue totals is zero.

Conversely choose arbitrary \((a_i)\) with \(\sum_i a_i=0\). At
\(p_0\), prescribe the local tuple \(a_i\,d\rho_i/\rho_i\), and
take zero at \(p_\infty\). Every regular function on \(D\) takes
the same value on all branches at \(p_0\). Since these poles are simple,
the tuple satisfies the full Rosenlicht test, including multiplication
by every such regular function. It belongs to \(\omega_D\), and its
product with \(B\) belongs to \(\mathcal T(2)\) locally. Its class
is therefore a section of the endpoint-supported \(\mathcal E[B]\)
and realizes the prescribed vector. The applicable reduced-curve
criterion is stated in the proof of
[Battistella--Bozlee, Corollary 3.8](https://doi.org/10.1017/fms.2024.76).

It follows from (N4)--(N5) that
\[
 0\longrightarrow\operatorname{im}\rho
 \longrightarrow H^0(\mathcal J)
 \xrightarrow{\mathcal R} k\longrightarrow0,\qquad
 \mathcal R(\xi)=\sum_i\delta_i(\widetilde\xi),       \tag{N6}
\]
where \(\widetilde\xi\) is any lift to \(H^0(\mathcal V)\).
Equation (N5) makes \(\mathcal R\) independent of the lift.
There is no separate requirement that each component residue vanish.

Naturality with \(0\to\omega_Y\xrightarrow B\omega_Y(2)
\to\omega_Y(2)|_Z\to0\) also gives
\[
 \operatorname{im}\rho
 =H^0(\mathcal J)\cap
 \operatorname{im}\bigl(H^0(\omega_Y(2))
                 \to H^0(\omega_Y(2)|_Z)\bigr).       \tag{N7}
\]
Indeed the ambient image is cut out by the total residue, with
\(H^1(\omega_Y)=k\) and \(H^1(\omega_Y(2))=0\), by CI ACMness
and duality. Hence for a prescription in \(H^0(\mathcal J)\), normal
motions suffice whenever any critical-degree numerator suffices.

## The actual Jacobian class is already an endpoint socle class

Let \(\alpha=M_{03}\in H^0(\omega_Y(2))\), using the ordered
adjunction convention of the [endpoint residue calculation](quadric_pencil_endpoint_residues.md).
Under (N1) it is the image of
\[
 \alpha_i=n_i(x\,dy-y\,dx)|_{C_i}
       \in H^0(C_i,\omega_{C_i}(2)).                 \tag{N8}
\]
The homogeneous differential has twist two. To check the multiplicity
normalization, use the finite projection with local base coordinate
\(w\). The relative CI Jacobian \(M_{12}\) represents multiplication
trace, while the generic socle identity gives
\(M_{03}=(q_i/2)M_{12}\) on the \(i\)-th Artinian block. Trace there
is \(n_i\) times its residue-field trace. On that normalized branch
\((x\,dy-y\,dx)/dw=q_i/2\), so unweighted finite duality sends
exactly (N8) to \(M_{03}\) generically. Purity extends equality
globally. Thus \(\alpha\) belongs to \(H^0(\mathcal T(2))\).

In the local parameter \(\rho=t/s\) at \(p_0\),
\[
 \theta_i:=\frac{\alpha_i}{B}
       =2n_iq_i\frac{d\rho}{\rho}.                  \tag{N9}
\]
This is a global meromorphic differential on \(C_i\), with only
simple poles at its two endpoints and opposite residues. Rosenlicht
therefore gives
\[
 \theta\in H^0(\omega_D)
 \quad\Longleftrightarrow\quad M_1=0.               \tag{N10}
\]
A regular extension in \(\omega_Y\) must also be in \(\omega_D\):
its product with the nilradical is generically zero, hence zero by purity.
Thus regularity on the full CI cannot weaken this residue test.

There is a more precise scheme-theoretic conclusion. If a local function
\(h\) vanishes at an endpoint, its restriction to every normalized
branch does too. Then \(h\theta\) is regular even on the normalization,
so \(h\alpha\in B\omega_Y\). Nilpotent \(h\) already annihilates
\(\alpha\). Consequently \(\alpha|_{Z_0}\) lies in the full local
Artin CI socle. With \(J_0\) its ordinary plane Jacobian,
\(\operatorname{Res}J_0=ab\) and the established residue formula
\(\operatorname{Res}\alpha=2M_1\) imply
\[
 \boxed{M_{03}|_{Z_0}=\frac{2M_1}{ab}J_0.}          \tag{N11}
\]
The same scalar multiplies the ordinary plane Jacobian at infinity;
the global two-form reverses orientation there, giving residue \(-2M_1\).

Now \(\sigma=\epsilon_0\alpha|_Z\) lies in \(H^0(\mathcal J)\).
Its canonical normalization lift has residue vector \((2n_iq_i)_i\).
Equations (N5)--(N11) yield
\[
 \boxed{\sigma\in\operatorname{im}\rho
 \ \Longleftrightarrow\ M_1=0
 \ \Longleftrightarrow\ \alpha|_Z=0
 \ \Longleftrightarrow\ \sigma=0.}                 \tag{N12}
\]
For the forward implication use (N6). For the middle implication use
\(\alpha=B\theta\) with \(\theta\in H^0(\omega_D)\), which is
vanishing on the full finite scheme, not just its two underlying points.
Thus in the affirmative case the zero normal-motion section already
meets the prescribed endpoint condition.

## The exact remaining obligation on the two global equations

The global version of (N11), with the same scalar at both endpoints, is
\[
 M_{03}-\frac{2M_1}{ab}M_{12}
   =zw\,H+FU+GV,
 \quad \deg H=a+b-4,\quad\deg U=b-2,\quad\deg V=a-2.
                                                               \tag{N13}
\]
The CI ideal \((F,G,zw)\) is saturated, or equivalently one can use
the ACM section lifting on \(Y\), to pass from endpoint-scheme
vanishing to this polynomial identity. It holds under the entire-cycle
hypothesis with no source-symmetry assumption.

What remains for universal gluing is to force the scalar term in (N13)
to disappear: prove, from the actual two equations and their entire
translated cycle, that
\[
                 \boxed{M_{03}\in(F,G,zw).}          \tag{N14}
\]
This is equivalent to \(M_1=0\); (N11) ensures that a nonzero scalar
cannot be hidden in the ideal. It requires a new source constraint that
kills the distinguished endpoint socle coefficient. Computing more
normal-motion sections or their image does not supply that constraint:
the image calculation is complete, and the prescribed class vanishes
whenever it can be lifted.

The [joint Hamiltonian follow-up](spectral_hamiltonian_source_compatibility.md)
tests the full spectral and Jacobian memberships against this obligation.
It supplies a conditional route to actual ideal invariance, but shows why
the canonical spectral derivative and all its iterates cannot simply be
cancelled. The [Hilbert-image surface probe](hilbert_cycle_surface_cover.md)
also retains the finite cover and possible boundary degeneracy that a
minimal-resolution argument would have to control. Neither proves (N14)
for arbitrary repeated sources.

The [minimal-annihilator follow-up](minimal_spectral_annihilator_layers.md)
proves that the derivative colon is an invariant top spectral layer, but
an actual CI can give it nonzero moment and a nonzero Rao defect. Its
weighted Hamiltonian inclusion already follows from pure support. The
same two equations add a cofactor/ruling degree bound and an integral
transfer retaining all generic lengths; the transferred endpoint class
still has coefficient \(2M_1\). The remaining issue is cancellation
across the actual layers, not invariance of the colon.

The [earlier centered-differential account](transverse_chow_quadric_graph_gluing.md#centered-differential-and-scalar-part-of-the-spectrum)
already recorded regularity, the endpoint socle coefficient and the
centered identity. The argument here independently reconstructs those
claims by normalization and actual trace, and computes the collective
restriction kernel and image. No eigen-equation, normal-flatness,
Gorenstein reduction, or residual-speciality vanishing was imposed.
The new conclusion closes the proposed image-membership investigation;
it does not establish or refute universal vanishing on the uncovered CI
sources. Proved UM1 coverage is unchanged.
