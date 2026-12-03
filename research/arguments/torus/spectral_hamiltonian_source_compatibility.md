# Spectral Hamiltonians and the actual defining ideal

**Independent proof review (November 30, 2026).** Reconstructed the
Poisson and Hamiltonian identities, binary-degree normalization,
nonzerodivisor cancellation criterion, characteristic-zero integration,
collision-aware generic annihilation and all iterates. The criterion
recognizes the existing invariant class; no expanded UM1 coverage is
asserted.

Work over an algebraically closed field of characteristic zero. Put
\(S=k[z,x,y,w]\), \(A=xy\), \(B=zw\), and let \(J=(F_a,G_b)\)
be an actual proper homogeneous CI with entire translated-quartic cycle
\(\sum_i n_i[C_{[w_i:u_i:v_i]}]\), where \(w_i u_i v_i\ne0\).
Write \(M_{03}=F_zG_w-F_wG_z\), \(M_{12}=F_xG_y-F_yG_x\).
The [endpoint restriction calculation](normal_motion_endpoint_restriction.md#the-exact-remaining-obligation-on-the-two-global-equations)
reduces the necessary first-moment implication to
\[
                         M_{03}\in J+(B).             \tag{H0}
\]
This account tests the joint integrability of the two exact
[support-recognition identities](spectral_jacobian_first_jet_bridge.md#3-a-direct-algebraic-recognition-criterion-for-translated-support):
\[
 P(A,B)\in J,\qquad
 \Delta=AM_{12}-2BM_{03}\in J,                          \tag{H1}
\]
where \(P\) is a homogeneous pencil polynomial. The resulting source
relation does force (H0) when a reduced pencil divisor contains the actual
scheme. For the canonical multiplicity-weighted spectrum, its multiplier
already annihilates the generic reduced-support ideal. The
[minimal-annihilator follow-up](minimal_spectral_annihilator_layers.md)
further shows that the minimal colon inclusion follows from pure support
alone; its invariant top layer need not have zero moment.

## Combining both exact memberships

Define the polynomial Poisson bracket
\[
 \{f,g\}=B(f_zg_w-f_wg_z)
              -\frac A2(f_xg_y-f_yg_x).              \tag{H2}
\]
Each summand is a Poisson tensor in one coordinate pair; their
coefficients depend on disjoint pairs, so their sum is Poisson.
Since \(\{F,G\}=-\Delta/2\in J\), the actual two-generated ideal
is involutive: \(\{J,J\}\subset J\), by the Leibniz rule.
Consequently every actual \(P(A,B)\in J\) has Hamiltonian derivation
\(\delta_P=\{P,-\}\) preserving \(J\).

Let \(e=\deg_{A,B}P\), and set
\[
 D_0=2z\partial_z+x\partial_x-y\partial_y-2w\partial_w,
 \qquad X=z\partial_z-w\partial_w.
\]
Direct differentiation and binary Euler give the ambient identity
\[
 \begin{aligned}
 \delta_P
 &=-BP_BX+\frac{AP_A}{2}(x\partial_x-y\partial_y)\\
 &=\boxed{\frac{AP_A}{2}D_0-eP X}.                    \tag{H3}
 \end{aligned}
\]
Using \(P\in J\) and \(\delta_P(J)\subset J\) yields
\(AP_A D_0(J)\subset J\). Every component meets \(A\ne0\), and
the CI is unmixed, so \(A\) is a nonzerodivisor modulo \(J\).
Therefore
\[
              \boxed{P_A D_0(J)\subset J.}            \tag{H4}
\]
Likewise \(P_BD_0(J)\subset J\), using
\(BP_B=eP-AP_A\) and regularity of \(B\).

This is a consequence of both full equations, not just reduced tangency
or a normal-jet truncation. It must nevertheless retain the factor
\(P_A\): ideal involutivity does not license a divided Hamiltonian.

## A condition that actually kills the endpoint coefficient

Let \(\Lambda\) be the set of distinct homogeneous spectral marks,
and define its reduced pencil divisor
\[
              P_{\mathrm{red}}(A,B)
              =\prod_{[u:v]\in\Lambda}(vA-uB).
\]
**Scheme-theoretic reduced-pencil criterion.** If
\(P_{\mathrm{red}}(A,B)\in J\), then the actual ideal \(J\) is
invariant under the intrinsic quartic torus. In particular \(M_1=0\)
and (H0) holds.

Indeed \((P_{\mathrm{red}})_A\) is nonzero at every generic point
of the reduced support: the root is simple, and \(A,B\) are nonzero
there. Unmixedness makes it a nonzerodivisor modulo \(J\). Cancelling
it in (H4) gives \(D_0(J)\subset J\). On homogeneous forms,
\[
 D_0=2E-D,\qquad
 E=z\partial_z+x\partial_x+y\partial_y+w\partial_w,\quad
 D=x\partial_x+3y\partial_y+4w\partial_w.
\]
Since \(E\) preserves the homogeneous ideal, \(D\) does too.
In characteristic zero its diagonal eigenspaces on each finite-degree
piece are separated by polynomials in \(D\). Thus \(J\) is a sum
of weight spaces, hence invariant under the intrinsic torus. The accepted
[invariant-source moment theorem](chow_arrangement_moments.md#the-first-moment-theorem)
now kills the endpoint coefficient; the endpoint-socle theorem gives (H0).

The hypothesis concerns the actual scheme, not just distinct values in
its cycle. Equivalently, over \(k(z,w)\), the actual spectral operator
\(xy/(zw)\) has squarefree minimal polynomial. That equivalence uses
regularity of \(B\) and unmixedness to pass from generic annihilation
to polynomial membership. A repeated component may or may not have a
nilpotent spectral part; cycle multiplicity alone does not decide this.
This supplies a source criterion for entering the already-proved invariant
class, not a proof for arbitrary repeated sources.

More generally the cancellation condition is exactly \((J:P_A)=J\).
For a binary annihilator it suffices that every root occurring on the
actual support be simple; repeated roots away from that support are
harmless. Global squarefreeness is not required.

## Why the canonical Hamiltonian cannot remove its multiplier

Now use the canonical homogeneous spectrum
\[
 \mathcal H(A,B)=\prod_i(v_iA-u_iB)^{n_i}.
\]
Group its factors by their spectral mark. At a mark \(q=u/v\), let
\(N_q=\sum_{q_i=q}n_i\). On the generic Artinian block of a component
\(C_i\) with that mark, put \(\kappa_i=A-qB\). Its local algebra
has length \(n_i\), maximal ideal \(\mathfrak m_i\), and
\(\mathfrak m_i^{n_i}=0\). Since \(N_q\ge n_i\), differentiation
gives
\[
 \mathcal H_A=\text{unit}\cdot\kappa_i^{N_q-1}
 \quad\text{or }0,
 \qquad \mathcal H_A\mathfrak m_i=0.                 \tag{H5}
\]
Terms containing \(\kappa_i^{N_q}\) vanish. If several components
share this mark then \(N_q>n_i\), so the displayed derivative is
already zero on this block. Even without a collision it can vanish
if the actual spectral nilpotence index is smaller than \(n_i\).

But \(D_0(F),D_0(G)\) already belong to \(\mathfrak m_i\), since
\(D_0\) preserves each reduced translated quartic. Thus (H4) for
\(P=\mathcal H\) is automatic at every generic block. Purity extends
this fact to the whole CI. The source relation has multiplied the desired
action by something that annihilates the very discrepancy it would need
to control.

Iteration does not remove this factor. Both \(D_0\) and \(X\) fix
\(A,B,P,P_A\), and they commute. Expanding (H3) therefore gives,
as differential operators modulo \(P\),
\[
 \boxed{\delta_P^k
       \equiv\left(\frac{AP_A}{2}\right)^kD_0^k\pmod P.}
                                                               \tag{H6}
\]
For the canonical spectrum, these remain multiplied by the same
annihilating element, or its higher powers. Moreover every
\(D_0^k(F),D_0^k(G)\) still vanishes on the reduced support.

A smaller actual annihilating polynomial can give more information.
For example, use at each mark the maximum actual nilpotence index of
\(A-qB\) on its generic blocks, instead of \(N_q\). Regularity of
\(B\) and purity again give an actual homogeneous annihilator \(P\).
The valid conclusion is
\[
                   D_0(J)\subset(J:P_A).             \tag{H7}
\]
If its derivative is a zero divisor, a further argument is needed to
pass from this colon ideal to \(J\), or to extract (H0) directly.
Neither differentiation of \(P\in J\) nor repeated Hamiltonian
application supplies that step.

The [minimal-annihilator layer theorem](minimal_spectral_annihilator_layers.md#the-derivative-selects-an-invariant-top-layer)
now identifies this colon: it is pure and intrinsically invariant, and
retains the maximal spectral Jordan blocks. In fact its proof uses only
pure translated support, so even (H7) follows in that wider class without
the two-generator hypothesis. The colon need not be ACM: an actual
\((4,4)\) CI has a top layer of moment \(-1\) and complementary
cycle of moment \(+1\). The same-pair cofactor restrictions instead
give a new ruling-degree bound, while an integral Frobenius transfer
retains the full multiplicities. Neither calculation kills the endpoint
coefficient for arbitrary repeated sources.

## Consequence for the remaining global question

This calculation locates a genuine forcing mechanism: a nonzerodivisor
spectral derivative promotes the full equation identities to an action
on the actual ideal, and the established invariant-source theorem then
kills the endpoint socle coefficient. The canonical multiplicity-weighted
spectral derivative does not have that property; its action is annihilated
on the generic blocks, including all spectral collisions.

This also identifies the hypothesis needed before importing a theorem
about a scheme invariant under a vector field. Such invariance means
\(D(J)\subset J\), not merely \(D(\sqrt J)\subset\sqrt J\) or
(H4). The conormal-factorization definition is explicit in
[Cruz--Esteves, Section 4](https://ems.press/content/serial-article-files/43273?nt=1).
The local CI \((u^2-tv,v^2)\) illustrates the distinction:
its reduced support is preserved by \(\partial_t\), and the mixed
Jacobian identities hold, but \(-v=\partial_t(u^2-tv)\) is not in
the ideal. This is the existing local control in the
[mixed-minor owner](contact_jacobians_and_hamiltonian_actions.md#the-actual-socle-and-a-projection-change-lemma),
not a global translated-cycle counterexample.

The [quartic–quintic counterexample](../../results/quartic_quintic_nonzero_first_moment.md) satisfies the joint Hamiltonian
identities and has \(\Theta=2\), so (H0) fails as a universal implication.
The minimal-colon refinement still identifies invariant spectral layers.
The forcing argument applies when the indicated derivative is a
nonzerodivisor and promotes the identities to an action on the actual
ideal.
