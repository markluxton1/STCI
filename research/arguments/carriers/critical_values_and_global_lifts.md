# Which extra contacts can one homogeneous equation realize?

The [contact requirement](../../results/special_multipliers_and_residual_contact.md)
applies to one surface \(V(DF+J)\) at a time. The unexpected part is
that a coefficient can vary the contact **without changing the old
residual, or even the first normal coefficient on it**. There is a
range in which one can use ordinary linear interpolation, and a formula
for how the interpolation changes beyond it.

## A first simultaneous test

Use the simple zeros on the good open in R-0215, in characteristic
zero. Fix \(F,J\), fix the restriction of the multiplier \(D\) to
\(C\), and work in fixed local frames independent of its extension.
Let \(z\) be an ambient parameter along \(C\), \(u\) the equation
of the old strict surface \(S\) and \(w=0\) its exceptional divisor
at the chosen sheet. The divided equation is
\[
 f_D=u K_D(z,u,w)+w^r A(z,w),\qquad K_D=D+h_1 ,
\]
where forms are pulled back, \(A\) cuts the old residual on \(S\),
and \(h_1\) is fixed once the lift of \(A\) is chosen. Here
\(\partial_z K_D\) is a unit, \(r\) is the old sheet order less
the exceptional multiplicity of \(F\), and \(h_1\) vanishes along
\(w=0\). This is the local equation of R-0215 before using \(D\)
as the coordinate. The critical point in \(z,u\) is denoted by
\(z_*,u_*\). In these frames put
\[
                 \Phi_D(w)=w^{-r}f_D(z_*,u_*,w).
\]
Its order is the extra length \(l_{p,\alpha}\).

Let \(z_D\) solve \(K_D(z_D,0,w)=0\). Then
\[
          \Phi_D=A(z_D,w)\pmod {w^r}.                             \tag{1}
\]
Indeed \(f_z=0\) gives \(u_*\in(w^r)\). Next \(f_u=0\) gives
\(K_D(z_*,u_*,w)\in(w^r)\), hence \(z_*-z_D\in(w^r)\).
Substitution proves (1).

Suppose the old residual here is a smooth graph \(z=\tau(w)\),
so \(A_z\) is a unit. For a target \(1\le l\le r\), (1) gives
\[
 l_{p,\alpha}\ge l
 \quad\Longleftrightarrow\quad
 D(\tau(w),0,w)\equiv-h_1(\tau(w),0,w)\pmod {w^l}.               \tag{2}
\]
Indeed \(A(z_D,w)\) is a unit times \(z_D-\tau\), which has the
same order as \(K_D(\tau,0,w)\). This includes coincidence of the
two graphs, when (2) holds throughout this range. Changing the
lift of \(A\) changes \(h_1\) by a multiple of \(w^r\).

Pick one extension \(D_0\) of the prescribed restriction. For a
collection of such targets the test is membership of the tuple
\((-K_{D_0}(\tau,0,w)\bmod w^l)\) in the image of
\[
 H^0(\mathbf P^3,\mathcal I_C(a-k))
       \longrightarrow \bigoplus_{p,\alpha} k[[w]]/(w^{l_{p,\alpha}^{\rm target}}),
 \qquad E\longmapsto (E(\tau(w),0,w))_{p,\alpha}.                 \tag{3}
\]
A positive answer realizes the specified congruences. The new
surface still has to be integral and normal off \(C\) for the matrix
comparison. The map evaluates the **same** polynomial on every
residual arc. For order \(e>1\) of the curve ideal, the evaluations
already vanish through order \(e-1\). Even individually, arbitrary
jets need not be possible.

## What changes at higher order

At every finite truncation, the differential in direction \(E\) is
\[
                  d\Phi_D(E)=\frac{u_*}{w^r} E(z_*,u_*,w).       \tag{4}
\]
The terms differentiating the critical point vanish by its two
equations. The factor is \(-A_z(z_*,w)/\partial_z K_D(z_*,u_*,w)\),
a unit in the graph case. The points of evaluation have moved off
the old surface. Thus (4) gives a linear test for an infinitesimal
change. It does not replace the full conditions by (3) at every order.

For a local control take \(r\ge e+2\), \(M>0\), and
\[
                 f=t(u+w^r)+w^r u\big(w^r+u(1+w^M)\big).
\]
The old residual on \(u=0\) after division is \(t=0\), and the
coefficient of \(u\) restricted to that residual is \(w^{2r}\)
for every \(M\). Yet \(f_t=0\) gives \(u_*=-w^r\) and
\(f(t_*,u_*,w)=w^{3r+M}\). The extra length \(2r+M\) is unbounded.
The variable term is quadratic in \(u\). This is a formal example
only. In space, varying \(D\) by \(FP\) changes \(DF+J\) by
\(F^2P\), with \(P\) of degree \(a-2k\). The pullback to a chart
must pay the actual exceptional orders of \(F\), and every chart
uses the same \(P\).

## How to decide whether to continue

First retain the [unaffected sheets](../../results/special_multipliers_and_residual_contact.md#what-the-placement-of-the-zeros-already-decides)
in the matrix calculation. For \(h\) affected points and
\(q_0=4(a-k)\Delta/(ka)\) we need \(h>q_0\) and
\(\sum l_p\ge m h q_0/(h-q_0)\). With fixed positive residual
degree \(\Delta\), \(h\le3\Delta\) by the cubic test. As \(a\)
grows with \(k\) fixed the ratio of this required sum to
\((a-k)\Delta\) is
\[
                        (1-\Delta/(ka))\,h/(h-q_0).
\]
It is bounded away from one on the high side whenever the test is
feasible for large \(a\). Thus a bound by \((a+O(1))\Delta\)
for these actual critical orders would have real force. The
[repeated-component derivative](../../results/repeated_residual_and_normal_derivative.md)
explains why a first derivative works there. The local control
explains why the corresponding step for a simple component needs
additional input. For smooth transverse attachments on a normal surface the
[first range](../../results/contact_and_the_first_neighborhood.md)
has a global interpretation. Reaching its end everywhere would
already give a factor on the old surface. Apply (3) jointly
first. In the necessary matrix bound allow every arc reaching
the end of that range all further contact before spending effort
on higher terms.

For the surviving configurations ask which **moving** intersections
pay for (4). A proposed bound for all admissible multipliers and
fixed positive residual would have to address the
[conditional construction](../../results/two_successive_surface_replacements.md)
with total extra length quadratic in the new degree. Its reduced
old residual need not be a smooth graph on each sheet. A bound
confined to the graph setting has correspondingly narrower reach.
The [comparison at old fibers](changes_at_old_fibers.md) also shows
why depth relative to the old surface matters when changing it.
