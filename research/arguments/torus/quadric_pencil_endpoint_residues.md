# The same CI pair on the quadric pencil: endpoint residue response

Restricting the same two defining surfaces to the canonical quadric
pencil expresses balance as a section lifting condition at its endpoints.
The actual quartic–quintic pair has nonzero first moment and fails that
condition. The calculation tests global residue reciprocity with all six ambient Jacobian
minors. It uses the actual pair and the precise quartic branching,
including arbitrary generic multiplicities. It requires no reconstruction
of the pair or characterization of the realizable cycles.

**Review (November 30, 2026).** Independent proof reconstruction checked
the critical degree and twisted-form convention, residue transitivity,
Artinian trace weights, both endpoint signs, all six minors, the
moving-quadric Jacobian identity, and the critical-degree endpoint
separator on the reducible quadric. The literature probe supplied the
applicable global residue theorem. The conclusion concerns this specified
family of residue identities, not every possible use of residues.

## The actual restriction family and its orientation

Work over an algebraically closed field of characteristic zero. Write
\([z:x:y:w]=[x_0:x_1:x_2:x_3]\), \(A=xy,B=zw\), and suppose
\[
 Y=V(F_a,G_b),\qquad [Y]=\sum_i n_i[C_{[w_i:u_i:v_i]}],
 \qquad ab=4m,\quad m=\sum_i n_i,
\]
with \(F,G\) proper and \(w_i u_i v_i\ne0\). Retain the homogeneous
spectral form
\[
 \mathcal H(A,B)=\prod_i(v_iA-u_iB)^{n_i},\quad
 h_0=\prod_i v_i^{n_i},\quad h_1=[A^{m-1}B]\mathcal H.
\]
The local parameter at the infinite member is \(t=B/A\). Thus
\[
 Q_t=V(zw-txy),\qquad
 h(t)=\mathcal H(1,t)/h_0,\qquad
 \Phi(t)=-h'(t)/h(t)=\sum_i\frac{n_iq_i}{1-tq_i},
 \quad q_i=u_i/v_i.
\]
Here \(q_i\) is only the scalar expression of its homogeneous mark.
In particular \(\Phi(0)=M_1=-h_1/h_0\). Unless stated otherwise,
\(t\ne0\) and \(1-tq_i\ne0\), so the quadric is smooth and contains
no component of \(Y\). The two restricted divisors meet only at
\(p_0=[1:0:0:0]\) and \(p_\infty=[0:0:0:1]\), each with length
\(ab\), by the [proper Cartier intersection calculation](chow_section_spectral_geometry.md#available-tool-restrictions-of-the-two-actual-surfaces-on-the-quadric-pencil).

Put \(M_{ij}=F_iG_j-F_jG_i\). Use the standard homogeneous volume form
\[
 \Omega=z\,dx\wedge dy\wedge dw-x\,dz\wedge dy\wedge dw
 +y\,dz\wedge dx\wedge dw-w\,dz\wedge dx\wedge dy.
\]
Its quadric residue \(\Omega_{Q_t}=\operatorname{Res}(\Omega/Q_t)\)
is a nowhere-zero section of \(K_{Q_t}(2)\), not an ordinary global
two-form. Since \(\deg M_{ij}=a+b-2\), the expression
\(M_{ij}\Omega_{Q_t}/(F|_{Q_t}G|_{Q_t})\) is a global meromorphic
two-form. Let \(R_0(M_{ij};t),R_\infty(M_{ij};t)\) denote its local
Grothendieck residues, with equation order \((F,G)\).

On \(z=1\), eliminate \(w=txy\); the quadric form is \(dx\wedge dy\).
On \(w=1\), eliminate \(z=txy\); it is \(-dx\wedge dy\).
There is no parameter factor, since the eliminated variable has
coefficient one in both local equations.

## Exact endpoint responses, including repeated components

**Proposition.** For the above actual pair,
\[
 \boxed{R_0(M_{03};t)=2\Phi(t),\qquad
 R_0(M_{12};t)=4m+4t\Phi(t).}                       \tag{1}
\]
The four residues for \(M_{01},M_{02},M_{13},M_{23}\) vanish, and
\[
 R_\infty(M_{ij};t)=-R_0(M_{ij};t)                 \tag{2}
\]
for all six minors. These are rational identities on the unused-fiber
open. They extend to \(t=0\), where the quadric remains smooth near
each endpoint even though it is globally reducible.

**Proof.** Complete the local curve at \(p_0\). Its ring \(E\) is
finite free of rank \(ab=4m\) over \(k[[w]]\): the projection
\([z:w]\) misses its center, and CI Cohen--Macaulayness gives
flatness. Let \(\lambda_w\) be the relative CI residue in variables
\((x,y)\), and put \(K=k((w))\). Residue transitivity gives
\[
 R_0(N;t)=\operatorname{res}_{w=0}
       \lambda_w\!\left(\frac{N}{w-txy}\right)dw. \tag{3}
\]
The denominator is invertible in \(E\otimes K\) on the unused-fiber
open. The relative Jacobian trace identity is
\[
 \lambda_w(M_{12}f)=\operatorname{Tr}_{E\otimes K/K}(f).
                                                               \tag{4}
\]
This identity includes nonreduced algebras; see
[Cattani--Dickenstein--Sturmfels, equation (4.7)](https://arxiv.org/pdf/alg-geom/9404011).

On the generic block for \(C_i\), the residue field is
\(L_i=k((\rho))\), with
\[
 x=\rho,\qquad y=(u_i/w_i)\rho^3,\qquad
 w=(v_i/w_i)\rho^4.
\]
Its Artinian length over \(L_i\) is \(n_i\). The
[mixed-minor socle lemma](contact_jacobians_and_hamiltonian_actions.md#the-actual-socle-and-a-projection-change-lemma)
and Euler's identity give the following coefficients of \(M_{12}\):
\[
\begin{array}{c|rrrrrr}
ij&12&03&01&02&13&23\\ \hline
M_{ij}/M_{12}&1&q_i/2&y/4&-3x/4&-3y/(4w)&x/(4w).
\end{array}                                                    \tag{5}
\]
The notation denotes equality of socle multiples, not division by
an invertible Jacobian. For example,
\(M_{13}=-y'(w)M_{12}\), \(M_{23}=x'(w)M_{12}\), and
\(M_{03}=-xM_{13}-yM_{23}\), giving the first nonconstant entry.

For any element of the generic Artinian block its multiplication trace
is \(n_i\) times the field trace of its residue, by a composition
series. The reduced denominator in (3) is \(w(1-tq_i)\).
The field trace of \(1\) is four, while the traces of
\(\rho^{\pm1},\rho^{\pm3}\) are zero. Equations (3)--(5) therefore give
\[
 R_0(M_{12};t)=4\sum_i\frac{n_i}{1-tq_i},\qquad
 R_0(M_{03};t)=2\sum_i\frac{n_iq_i}{1-tq_i},
\]
and zero for the other four minors. This proves (1).
Nilpotent corrections were discarded only after applying the actual
trace identity; the endpoint algebra itself was not replaced by its
reduction.

At \(p_\infty\) use \(z\) as the projection parameter. The
parametrization is
\(z=(w_i/v_i)\rho^4,x=(w_i/v_i)\rho^3,y=(u_i/v_i)\rho\).
The coefficients of \(M_{12}\) are now
\[
 1,\ q_i/2,\ y/(4z),\ -3x/(4z),\ -3y/4,\ x/4
\]
in the same order. Again only the constant coefficients survive the
degree-four field trace. The chart sign of \(\Omega_{Q_t}\) supplies
the minus sign in (2). \(\square\)

## Why constant intersection length does not give stationarity

At \(p_0\), write the actual restrictions as
\[
 f_t(x,y)=F(1,x,y,txy),\qquad g_t(x,y)=G(1,x,y,txy).
\]
Their intrinsic local Jacobian satisfies
\[
 J_t=\det\frac{\partial(f_t,g_t)}{\partial(x,y)}
     =M_{12}+txM_{13}-tyM_{23}.
\]
The quartic tangent relations in the actual CI ring are
\[
 xM_{13}+3yM_{23}=0,\qquad M_{03}=-xM_{13}-yM_{23}
\]
on \(z=1\). They follow from (5) generically and extend by
unmixedness. Consequently
\[
 \boxed{J_t=M_{12}-2tM_{03}}                       \tag{6}
\]
in the endpoint intersection algebra. Its residue is the fixed
length \(ab\). Substitution of (1) yields precisely
\[
 R_0(M_{12};t)-2tR_0(M_{03};t)=4m=ab.              \tag{7}
\]
Thus constancy of length normalizes the **moving intrinsic Jacobian**.
The ambient minor \(M_{12}\) has a compensating response:
\[
 \boxed{\left.\frac{d}{dt}R_0(M_{12};t)\right|_{t=0}=4M_1,
 \qquad R_0(M_{03};0)=2M_1.}                      \tag{8}
\]
In the [canonical-quadric interpretation](canonical_quadric_pencil_geometry.md#second-fundamental-forms-at-the-two-avoided-vertices),
this measures the same weighted quadratic bending. Equation (6)
uses the exact \(3:1\) quartic branching, not just endpoint confinement.
The [first-order endpoint reflection](nilpotent_endpoint_reflections.md)
gives a sufficient condition for the linear coefficient in (8) to
vanish on the full local algebra with its original frame. Such
reflections can exist to first order and fail to preserve the
framed response at higher order.

## What global reciprocity establishes

On a smooth unused quadric, the global residue theorem gives
\(R_0(N;t)+R_\infty(N;t)=0\) for a global numerator of the critical
bidegree \((a+b-2,a+b-2)\). It includes nonreduced intersections;
see [D'Andrea--Dickenstein, Corollary 4.6](https://arxiv.org/html/2601.13977v1#S4.SS3).
For all six mixed minors, (1)--(2) show exactly what this says:
the two endpoint response functions cancel. For example,
\[
 2\sum_i\frac{n_iq_i}{1-tq_i}
 -2\sum_i\frac{n_iq_i}{1-tq_i}=0.
\]
Differentiation does not change this: for \(k\ge0\),
\[
 \partial_t^kR_0(M_{03};0)=2k!\sum_i n_iq_i^{k+1},
 \qquad\partial_t^kR_\infty(M_{03};0)
       =-\partial_t^kR_0(M_{03};0).
\]
The theorem therefore supplies opposite-end cancellation of the entire
moment-generating function. It does not supply vanishing at either
endpoint separately. The critical degree is essential: the known
first-jet numerator \(ps-qr\) has exactly the binary CI socle degree
\(a+b-2\), so a lower-degree Euler--Jacobi vanishing cannot be
applied to it.

As a direct normalization check, the actual quartet CI
\(F=x^4-z^3w,G=y^4-zw^3\) has \(h(t)=1-t^4\). Formula (1)
gives \(R_0(M_{12};t)=16/(1-t^4)\) and
\(R_0(M_{03};t)=8t^3/(1-t^4)\). In the endpoint chart its
equations are \(x^4-txy,y^4-t^3x^3y^3\), with numerators
\(16x^3y^3,8t^3x^3y^3\); the formal residue expansion gives
the same expressions. In particular higher moments need not vanish
when the first does.

## Consequence for the necessary implication

There is a concrete geometric place for the required cancellation.
Put \(c=a+b-2\), and let \(Z_t=Y\cap Q_t\) be the finite endpoint
intersection. The critical-degree Koszul sequence is
\[
 0\longrightarrow\omega_{Q_t}
 \longrightarrow\mathcal O_{Q_t}(b-2)\oplus\mathcal O_{Q_t}(a-2)
 \longrightarrow\mathcal I_{Z_t/Q_t}(c)\longrightarrow0.
\]
Its cohomology and the evaluation sequence give
\[
 H^0(Q_t,\mathcal O_{Q_t}(c))\longrightarrow
 H^0(Z_t,\mathcal O_{Z_t}(c))
 \xrightarrow{\delta_t}H^2(Q_t,\omega_{Q_t})\simeq k
 \longrightarrow0,                                      \tag{9}
\]
where \(\delta_t\) is the sum of endpoint residues. The needed
cohomology vanishing holds on a smooth quadric, and also on the
reducible \(Q_\infty=V(zw)\), using its hypersurface sequence in
\(\mathbf P^3\). Its endpoint intersection avoids the singular line.
Let \(\epsilon_0\) be the idempotent selecting the \(p_0\)-supported
part of the finite intersection. Then
\[
 \delta_t(\epsilon_0M_{03})=R_0(M_{03};t).
\]
Thus balance is equivalent to the following **single auxiliary
section** existing at \(t=0\): a degree-\(c\) numerator \(N\)
whose class equals \(M_{03}\) on the entire \(p_0\) intersection
scheme and zero on the entire \(p_\infty\) intersection scheme.
This is a critical-degree Cayley--Bacharach lifting condition, not
a reconstruction of \(F,G\). At degree \(c+1\) evaluation is
surjective, because \(H^2(\mathcal O_{Q_t}(-1))=0\); merely
separating the endpoint neighborhoods in a larger degree is insufficient.

The two planes of the singular member make this condition elementary.
On \(P_w=V(w)\), which contains \(p_0\), start with the numerator
\(M_{03}\); on \(P_z=V(z)\), which contains \(p_\infty\), start
with zero. Modify either representative by \(FU+GV\), with
\(\deg U=b-2,\deg V=a-2\). Such modifications preserve its class
on its endpoint intersection. The representatives glue across
\(L=P_w\cap P_z\) precisely when their mismatch can be removed.
Write
\[
 F=f_0+zp+wq+O((z,w)^2),\qquad
 G=g_0+zr+ws+O((z,w)^2).
\]
The mismatch on \(L\) is
\[
 M_{03}|_L=ps-qr.
\]
Restriction of the coefficient spaces from either plane to \(L\)
is surjective. The plane intersection ideals are complete intersections,
so the allowed representative changes are exactly the indicated
degree pieces. Consequently the auxiliary section exists if and only if
\[
 \boxed{ps-qr\in(f_0,g_0)_{a+b-2}.}                \tag{10}
\]
This is the already-established first-jet cofactor class, now obtained
by separating the endpoint classes on the two planes of the singular
quadric. Its residue is \(2M_1\). The geometric gluing gives an
explicit comparison with that class; it does not prove the class zero.

The [constructive gluing follow-up](critical_degree_quadric_gluing.md)
shows how the accepted residual-speciality hypotheses force an actual
eigen-equation, annihilate one first-normal row, and supply the explicit
separator \(N=M_{03}|_{w=0}\). It also identifies critical numerators
with quadric-normal motions by linkage. The
[quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md)
has residue \(2M_1=2\), so (10) fails and the auxiliary separator
does not exist on that actual entire translated CI.

The [completed normal-motion restriction calculation](normal_motion_endpoint_restriction.md)
sharpens the target: for an actual entire translated CI,
\(M_{03}|_{Z_0}=(2M_1/ab)J_0\) in the full endpoint socle.
The sum of the linkage normal-motion sections lifts the prescribed
one-endpoint class exactly when \(M_1=0\); then \(M_{03}|_Z=0\)
and the zero section already suffices. This reconstructs the earlier
centered-differential statement and computes the collective restriction
kernel, without a symmetry or residual-cohomology assumption.

### The cuts with one-sided extension are the zeros of a log differential

On the spectral line with probe variable \(t\), use the pullbacks of
\(d\log(1-\lambda)\) under the four-point maps \(\lambda_i=q_i t\). Their
weighted sum is
\[
 \omega_{\rm sp}=d\log h(t)
  =\sum_i n_i\,d\log(1-q_i t)=-\Phi(t)\,dt.
\]
Thus the full one-endpoint response times \(dt\) is
\(-2\omega_{\rm sp}\). The [cotangent evaluation on stable spectral curves](marked_arrangement_forgetful_geometry.md#a-moving-cross-ratio-gives-the-balance-section-on-stable-curves)
identifies balance with the zero of this differential at the marked
spectral infinity \(t=0\). There is also a corresponding statement on
the full embedded cut at each finite unused value of \(t\).

In the [normalization calculation for \(M_{03}\)](normal_motion_endpoint_restriction.md#the-actual-jacobian-class-is-already-an-endpoint-socle-class),
replace \(B\) by \(B-tA\), with \(1-tq_i\ne0\) for all \(i\). The same
normalized adjunction sections \(n_i(x\,dy-y\,dx)\) divided by \(B-tA\)
have simple poles with opposite residues
\(\pm 2n_iq_i/(1-tq_i)\) at the physical endpoints. A function
vanishing at a physical endpoint cancels every pole there, giving
regularity on the normalization and hence on the actual curve by the
inclusion in its dualizing sheaf. Therefore \(M_{03}\) restricted to
either full Artin cut lies in its socle for every unused value. With
the local plane order for its intrinsic Jacobian \(J_{\epsilon,t}\),
the residue normalization gives
\[
 M_{03}|_{Z_{t,\epsilon}}
   =\frac{2\Phi(t)}{ab} J_{\epsilon,t},\qquad
 M_{03}\in(F,G,B-tA)\ \Longleftrightarrow\ \Phi(t)=0 .
\]
The opposite orientation changes the signs of both residues in the
normalization ratio. For the ideal equality use saturation of the
proper three-equation CI. Thus at a zero of the log differential the
prescribed one-sided class already vanishes on its full cut. Away from
these zeros, (9) prevents the one-sided lift.

Combine weights at equal marks and let \(r\) be the number of distinct
nonzero finite marks. The numerator of \(\Phi(t)\) after putting the
distinct factors \(1-q_i t\) in the common denominator has degree
\(r-1\), with leading coefficient \((-1)^{r-1}m\prod_i q_i\), and is
nonzero at every marked pole. Equivalently, \(h(t)\) defines a rational
map with a fully ramified pole and its marked zero fiber, leaving
\(r-1\) critical points, counted with multiplicity, off those fibers.
These points are exactly the unused pencil parameters admitting the
one-sided extension. The count locates a finite set of possible cuts.
It gives no reason that the distinguished member \(B=0\) belongs to it.
Independent review checked the normalization inclusion, both endpoint
socle coefficients, the saturated ideal comparison and the root count,
including the reducible member at \(t=0\).

For higher terms at an unused cut \(t_0\), expand in the same marked
frame with \(q_i'=q_i/(1-t_0q_i)\). The coefficient of \(v^j\) in
\(\Phi(t_0+v)\) is \(\sum_i n_i(q_i')^{j+1}\). The order of the first
nonzero coefficient is at most \(r-1\), by the numerator degree. Dividing
by that power of \(v\) and evaluating reads the first surviving framed
response of the same actual equations. This is a Taylor coefficient on
the **unused** part of the pencil. At a **used** member, where a component
of the actual CI persists, the analogous division takes place in the
[colon filtration of the full ideal](quadric_higher_order_attachment.md#the-all-order-attachment-relation).
The two orders measure different things.

<a id="outcome-and-next-mathematical-issue"></a>

### Whole-pencil reciprocity and one-endpoint stationarity

The calculation tests an actual-source mechanism, including the
entire quartic cycle, rather than discarding the equations in favor
of arbitrary divisor data. It proves that global reciprocity for
these minors, all its parameter derivatives, and the local Jacobian
normalization do not add an equation forcing \(h_1=0\): their
displayed identities are algebraically satisfied for every weighted
spectral divisor. A global numerator supplies two endpoint classes
whose residues cancel. The additional condition on an individual
source is the critical-degree separation in (9)--(10).

In this formulation, balance is one-endpoint stationarity:
\[
 \left.\frac{d}{dt}R_0(M_{12};t)\right|_{t=0}=0,
 \quad\text{equivalently}\quad R_0(M_{03};0)=0.
\]
For the quartic–quintic counterexample these quantities are \(4\)
and \(2\), respectively. The disjoint-line first-jet identity
identifies the latter scalar with
\(\operatorname{Res}_{f_0,g_0}(ps-qr)\); the global-norm and
generalized-Jacobian accounts identify the same first-order datum.
The new contribution is the exact whole-pencil response and the
compensation (6), which distinguish one-endpoint stationarity from
ordinary endpoint reciprocity and constancy of intersection length,
together with the critical-degree gluing interpretation (9)--(10).

The synthesis compared this response with the existing logarithmic
graph account, ordinary norm, marked modulus, disjoint-line residue,
and symplectic pullback. It yields the exact endpoint-separation
interpretation. After the normal-motion comparison, the same
condition is \(M_{03}\in(F,G,zw)\). The counterexample violates
this membership while satisfying whole-pencil reciprocity. The
established balanced classes retain their scope.

For the distinction between finite unused and occupied members, the [polar-map and residual-layer calculation](occupied_quadric_residual_layers.md) uses these socle responses to test unused doubled cuts, but replaces cancellation at an occupied member by ordinary/pure cut duality. The polar derivative there measures weight on other quadrics; a constant polar map need not mean a singleton.
