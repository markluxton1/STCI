# Simultaneous endpoint restrictions and moving cuts

This note retains the simultaneous restrictions of the actual equations,
the moving-cut calculation, and the decision about reference cuts from
the December 1 cuspidal-family discussion. For the other endpoint
questions, see [two-surface function extension](endpoint-framing-and-crossed-carrier.md#1-actual-functions-and-endpoint-extension),
[framed Čech classes](endpoint-framing-and-crossed-carrier.md#2-ordinary-versus-framed-cech-classes),
and [endpoint lattices and trace](endpoint-framing-and-crossed-carrier.md#3-endomorphism-lattices-and-the-commuting-trace-square).

## 3. Simultaneous endpoint restrictions and their limitation

The two doubled planes \(D_z=V(z^2),D_w=V(w^2)\) meet on
\(L^{(2,2)}=V(z^2,w^2)\), disjoint from \(Z\). The standard exact
sequence for a union of closed subschemes describes the gluing.
\[
0\to O_{D_z\cup D_w}\to O_{D_z}\oplus O_{D_w}
 \to O_{L^{(2,2)}}\to0.
\]
The structure sheaf of \(Z\) restricts to zero on the overlap.
Any nontrivial condition must use the marked equations rather
than just the endpoint structure sheaves.

Expand \(F=f+zp+wp'+zwf_{11}+\cdots\),
\(G=g+zr+ws+zwg_{11}+\cdots\).
The [first-jet theorem](../../arguments/torus/spectral_jacobian_first_jet_bridge.md)
on entire translated support gives
\(2M_1=\operatorname{Res}_{f,g}(ps-p'r)\). Thus the restrictions
of the two actual equations to the ordinary planes already determine
the scalar on that locus; the doubled planes are not required to
recover it there. The six-layer formula for a general center-avoiding
pair is different, and includes second base-degree layers.

The existing control from [first-jet bridge](../../arguments/torus/spectral_jacobian_first_jet_bridge.md)
is
\[
Q_0=zw-xy,\quad
 F=x^4-z^3w+zxQ_0,\quad G=y^4-zw^3+wyQ_0 .
\]
The pair contains the fixed quartic, avoids the center,
and intersects each endpoint plane only at the distinguished
endpoint. The mixed term \(ps-p'r=x^3y^3\) has residue 1.
It has residual curves, so the entire-support first-jet
interpretation must not be applied to it as if it were an
actual translated-only cycle. This rules out gluing,
the two endpoint supports, and the distinguished factorizations
alone as a proof of isotropy. The genuine issue is extending
the equations without introducing residual support.
See [two-sided toric boundary jet controls](../../arguments/torus/spectral_toric_boundary_jet_control.md)
for the stronger finite-depth limitations.

## 4. Moving a cut detects residual variation, not the absolute period

Let a proper pair have cycle
\([Y]=\sum_i n_i[C_i]+\mathcal R\), with no component of \(Y\)
contained in \(V(zw)\). On each reduced normalized component
let \(q\) be the pullback of \(xy/(zw)\), a rational function;
retain generic cycle multiplicities. For sufficiently general
degree-\(d\) cuts \(H_d\) avoiding the finitely many poles and
singularities of the reduced curve, push the finite Cartier
zero-cycle to the spectral line, subtract its total degree
times the reference \(O\), and take its additive class:
\[
\mathcal P(H_d)=4dM_1+\mathcal P_{\mathcal R}(H_d).
\]
Here \(M_1\) refers to the specified translated subcycle,
not the total residual-containing pair. The residual term
may vary, and may also contain constant spectral components.

For general sections \(H,H'\) of the same degree, weighted residue
reciprocity on the normalized components gives
\[
 \mathcal P(H)-\mathcal P(H')
 =-\sum_{p\in\mathrm{Poles}(q)}
    \operatorname{Res}_p(q\,d\log(H/H')).
\]
The weights in this formula and below are understood. The zeros
and poles of \(H/H'\) occur off the poles of \(q\), giving the
difference of weighted evaluations of \(q\). For
\(H_\epsilon=H+\epsilon K\), differentiating and using
\(\operatorname{Res}(d(qK/H))=0\) yields
\[
 \delta_K\mathcal P(H)
 =\sum_{p\in\mathrm{Poles}(q)}\operatorname{Res}_p((K/H)dq).
\]
Translated components give zero since \(dq=0\).
The equality uses a first-order deformation of the cut on the
normalizations, not a claim of scheme-theoretic splitting of \(Y\).

For sufficiently large \(d\), Serre vanishing gives simultaneous
interpolation of the finite jets of functions on \(Y_{\rm red}\)
needed to test this sum. Fix a cut nonvanishing at the poles,
then vary \(K\) in the ambient linear system. By Rosenlicht's
regular differential criterion, stationarity for all \(K\) at
such a cut is equivalent to the tuple of differentials
\((n_j\,dq_j)_j\) being a section of the dualizing sheaf on
\(Y_{\rm red}\), viewed inside meromorphic differentials of the
normalization. Conversely, regularity implies stationarity on
the open of general cuts; characteristic zero makes the rational
function \(\mathcal P\) constant there. This is a provisional
application of classical theory; the interpolation and residue
conventions require independent review.

At a smooth residual pole of nonconstant \(q\), this condition
fails in characteristic zero. At a singular pole it can hold:
on a cuspidal cubic with \(q=1/t\), \(dq=-dt/t^2\) is a regular
Rosenlicht differential, because its completed local ring lacks
the linear \(t\)-term. This is a model of concealment by singular
gluing, not an assertion that every such cuspidal residual component
occurs in an actual pair. Constant spectral residual components
are also invisible to the variation.
Thus stationary period does not characterize entire translated
support, and even entire support gives only constancy, not zero.
The value of the period and its variation are distinct.

## 5. Decision at the end of the first pass: park the speculative reference-cut route

The research lead questioned whether the pair supplies a distinguished
reference cut. That suggestion was parked because the moving-cut
diagnostic controls variation and there is no construction giving a
vanishing framed class from the actual pair.

The [relative Picard-zero mate chart](relative-conductor-realization-audit.md#4-actual-quartic-carrier-why-the-relative-zero-is-the-mate-fiber)
gives a concrete link between invariant embedded realization and conductor
descent. A reference cut giving this vanishing for all actual pairs is
ruled out by [STCI-R-0089](../../results/quartic_quintic_nonzero_first_moment.md). Restricted source constructions can still supply such a cut. The [coverage map](coverage-and-second-pass.md#6-connections-worth-keeping-available)
retains this direction alongside the crossed-carrier branch problem.
