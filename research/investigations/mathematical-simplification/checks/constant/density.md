# Two successive gluing tests for every remaining constant-direction family

Provisional, for independent review at the mathematical snapshot 4c716e40. Fixed quartic over an algebraically closed field of characteristic zero. Let a proper sextic pair have sole reduced support \(C\) and \(E_1=\mathcal O(-7)\). Use the paired-layer profile in [the sextic reduction](../../../../arguments/carriers/sextic_pair_reduction.md#the-complete-necessary-divisor-profile), and put
\[
 A=D_2,\quad B=D_3,\quad T=D_4,\quad V=B-A,\quad E=T-2A.
\]
Here \(A,V,E\) are effective, \(\deg T=11\), and \(A+2B\le2T\). Thus \(\deg A\le5\). The degree-two and three rows are treated separately. For \(\deg A=4,5\), I show that **in each remaining fixed direction, only a proper closed subset of the parameter space of actual embedded triples can extend**. This excludes generic triples even within those families. It is a necessary condition, not a claim that an actual sextic pair varies over a dense family.

## Pole bounds

Assume \(A\) is reduced. The input inequality gives \(V\le E\), coefficient by coefficient. In either adapted chart write
\[
 m=\beta v^2+\gamma v^3+\xi v^4\pmod {v^5}.
\]
Here \(v\) frames the first saturated line and \(m\) kills it. The pole divisor of \(\beta\) is \(A\). At a point of multiplicities \(u=A_p,\ b=B_p,\ e=E_p\), and parameter \(\pi\), the regular element \(\pi^u(m-\beta v^2)\in P_3\) gives \(\operatorname{ord}\gamma\ge-u-b\) since \(v^3\) has divisor \(B\) in \(E_3\). If \(u>0\), use
\[
 \pi^b(m-\beta v^2-(\gamma/\beta)mv)\in P_4.
\]
Its coefficients are regular because \(b\ge u\) and \(\operatorname{ord}\beta=-u\). Thus \(\xi-\gamma^2/\beta\) has pole at most \(b+T_p\). The removed term has pole at most \(u+2b\). If \(u=0\), use \(\pi^b(m-\beta v^2-\gamma v^3)\in P_4\). As \(b\le u+e\), this proves
\[
 (\gamma)_\infty\le 2A+E,\qquad (\xi)_\infty\le3A+2E.
\]
No smoothness or singularity type of a sextic surface is used.

## The two linear conditions and their quadratic successors

In the original chart \([z:x:y:w]\), \(z=1\), write \(t=x,\ v=y-t^3,\ m=w-t^4-(3t/2-\theta)v\), with \(\theta=1\) for the mixed direction and \(\theta=0\) for the finite axis. Reversal exchanges the axes. On the opposite chart use
\[
 R=y/w,\qquad a=t/w-R^3,\qquad v'=2/w+R^4-3Rt/w,\qquad m'=a/2+\theta v'.
\]
At first order \(v'=t^{-7}v\) modulo \(v^2\), and the linear coefficient of \(m\) in \(m'\) is \(t^{-7}\). For each \(i=2,3,4\) in increasing order set \(f_2=\beta,\ f_3=\gamma,\ f_4=\xi\) and compute
\[
 f'_i(1/t)=t^{7i}[v^i]\left(m'-\sum_{j=2}^{i-1} f'_j(R)(v')^j\right)
        =t^{7(i-1)} f_i(t)+P_i(t).
\]
The prime indicates the opposite chart. Take \(m=\sum f_i v^i\) in this formula. It is essential to keep the moving parameter \(R\) in the sum. \(P_i\) here denotes a correction polynomial in the lower coefficients and their derivatives, independent of \(f_i\), unrelated to the saturated subsheaf notation above. The rule for \(P_3\) agrees with the mixed formula in [the multiplicity-six contact calculation §2](../../../../arguments/residuals/extracted_multiplicity_six_quartic_contact.md#2-the-moving-second-chart-through-cubic-order).

Let \(\delta,H\) be affine polynomials of the binary divisors \(A,E\), retaining their homogeneous degrees \(a_0=\deg A,\ e_0=11-2a_0\) at infinity. By the pole bounds the numerator \(X=\delta^2H\gamma\) and its opposite counterpart are polynomials. In the overlap,
\[
 X'(1/t)=t^3 X(t)+J,\qquad J=t^{-11}\delta^2 H P_3.
\]
Indeed \(2a_0+e_0=11\). The expression \(J\) is Laurent polynomial, linear in \(H\). The powers \(t^1,t^2\) must vanish, and \(X\) is uniquely determined as the negative of the polynomial part of \(J/t^3\). For \(Y=\delta^3H^2\xi\),
\[
 Y'(1/t)=t^{a_0-1}Y(t)+K,\qquad K=t^{-(22-a_0)}\delta^3H^2 P_4.
\]
Now powers \(t^1,\ldots,t^{a_0-2}\) in \(K\) must vanish. These are homogeneous quadrics in \(H\). Indeed the recurrence gives \(P_3\) affine-linear in \(\beta,\dot\beta\), and \(P_4\) linear in \(1,\beta,\dot\beta,\ddot\beta,\beta^2,\beta\dot\beta,\gamma,\dot\gamma\) over Laurent polynomials, where dots denote \(t\)-derivatives. The factors \(\delta^3 H^2\) clear all denominators, also in \(\dot\gamma\) since \(\gamma=X/(\delta^2H)\). This defines a closed incidence in the projective space of nonzero \(H\) up to scale, hence a closed condition on the triple family by projectivity.

## Degree four

By [the complete triple classification](../../../../arguments/local-cohomology/contact_parity_and_mf6.md#every-possible-degree-four-triple), only the mixed direction occurs. Here \(\delta=16+t(t+2)R_2\), \(R_2\) monic quadratic and \(\beta=3R_2/(8\delta)\). Thus \(H\) is cubic. The two linear and two quadratic conditions do not always have a simultaneous projective solution. At \(R_2=t^2\), \(\delta=t^4+2t^3+16\) is squarefree. In increasing powers of \(t\) the linear matrix is
\[
 \begin{pmatrix}-4&20&56&-176\\ -5&-4&20&56\end{pmatrix}.
\]
Write the kernel cubic as \(H=156x+104y+(-50x+276y)t+29xt^2+29yt^3\). The two quadratic coefficients, up to nonzero scalars, are
\[
 3465x^2+5084xy-56460y^2,\qquad
 835x^2+2834xy+210y^2.
\]
They have no common projective root. This proves the asserted proper closed condition after adjoining the discriminant locus.

In particular, exceptional choices of a triple cannot be dismissed just because a generic member fails. There is a useful extra exclusion independent of squarefreeness. If \(\deg B\le5\), replace \(H\) in the cubic test by a binary linear form vanishing on \(V\). This uses the stronger bound \(A+B\) on \(\gamma\) and the exponent \(t^{-9}\), with four forbidden coefficients. The four-by-two Hankel minor calculation in [the contact proof §3](../../../../arguments/residuals/extracted_multiplicity_six_quartic_contact.md#3-intrinsic-one-unit-annihilator-and-the-degree-argument) applies verbatim because \(P_3\) is intrinsic to the graph. It forces \(\delta=(t^2+2t+4)^2\). The fixed mixed cubic \(C_3\) of its §4 contains this triple. This contradicts the section test since \(E_3(3)\) has degree \(\deg B-9<0\) and all subsequent layers are negative.

In fact that particular triple cannot occur for any \(B\). The same cubic \(C_3\) forces \(\deg B=9\) and gives a nowhere-zero section of \(E_3(3)\). The equality \(A+2B=2T\) shows \(C_3^2\) frames \(E_6(6)\). Use the coordinate rescaling \([z:x:y:w]\mapsto[z:x/2:y/8:w/16]\), writing \(C_3\) for the transformed homogeneous polynomial. Now \(\delta=(t^2+t+1)^2\) and \(m=w-t^4-(3t-1)v/2\) has \(\beta=3(t^2+t+2)/(8\delta)\). Compare local sections \(z^2 t v C_3^2\) and \(-w^2 (x/w-(y/w)^3)C_3^2\) of \(\omega_Z=\mathcal O_Z(8)\) on the respective charts. Their difference lies in \(E_8(8)=\omega_C\) because the generic order-seven terms agree. The affine frame \(z^2 v^2 C_3^2/\delta\) is regular and nowhere zero by the multiplication divisors. The difference coefficient in this frame, taking the second minus the first, has Laurent residue
\[
 [t^{-1}]\frac{\delta(-8\beta t^4+3t^2+1)}{4t^3}=3/2.
\]
This is impossible by the duality argument of [the weighted connecting map](../../../../arguments/residuals/fivefold_weighted_trace.md#intrinsic-sequence-on-ambient-ideals), since \(H^1(\omega_C)\to H^1(\omega_Z)\) is injective.

## Degree five

Now \(H\) is linear. The first two conditions already require the two-by-two Hankel determinant to vanish. Its entries are the three coefficients in powers \(1,2,3\) of \(t^{-10}\delta^2P_3\), up to row or column reversal.

* For the axis, \(\delta=1+t^2(a+bt+ct^2+dt^3)\) and \(\beta=3(a+bt+ct^2+dt^3)/(8\delta)\). The entries are \((2a,-b,a^2-4c)/16\). They have nonzero determinant for \(\delta=1+t^2+t^5\).
* For the mixed direction consider \(\delta=16+t^5\), \(\beta=3(t^3-2t^2+4t-8)/(8\delta)\). The entries are \((32,24,8)\), giving nonzero determinant.

Both examples are squarefree with actual pole degree five. In either direction the parameter space is an open subset of the projective kernel of the linear annihilation map from binary quintics to \(H^1(\mathcal O(-2))\). Indeed the quadratic transition above fixes the numerator of \(\beta\) uniquely by polynomial division since \(5<7\), and the no-cancellation condition is open. The two examples follow by direct substitution into that transition. Therefore the failed specializations suffice to prove density in each family, after setting aside the discriminant locus. The axis at infinity follows by reversal.

The companion density_check.py replays the three small specializations over the rationals using only the displayed chart rule. These tests concern the first few layers. They do not construct homogeneous equations or exclude a sextic pair on every special locus.
