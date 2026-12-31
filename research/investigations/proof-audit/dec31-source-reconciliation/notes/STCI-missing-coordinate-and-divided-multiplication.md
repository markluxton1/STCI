# The missing coordinate in the divided multiplication pairing

29 December 2026 · Follow-up to the homogeneous pure-power test

**Conclusion.** The ordinary predecessor defect gives zero in the direct product test. There is a distinct way to insert the missing coordinate, by multiplying a section supported scheme-theoretically on the reduced curve. Its pairing has two terms. One term alone can be misleading even when the pure power extends.

## Setup

Write \(h=s^2t^2\), \(V=\langle s^4,s^3t,st^3,t^4\rangle\), \(H=\mathcal O_C(1)\), and \(n=a+b-4\). Parentheses on sheaves denote ambient twists. For the hypothetical sole-support complete intersection \(X\) on the smooth rational quartic, put
\[
 I=I_C,\quad J=I_X,\quad K=J:I=I_Y,\quad T=K/J=\omega_C(-n).
\]
Assume \(a,b\ge5,\ q>r=\max\{i:I^i\mathcal O_X\ne0\}\). Use
\[
 B=J/JK,\quad U=(I^q+JK)/JK,\quad M=B/U=J/I_Z,\quad I_Z=JK+I^q .
\]
Take the pure-power map \(\mu=v^{\otimes q}/\delta_0\) regular and descending from \(I^q\) to \(U\to T\). We study this map itself, which is the homogeneous correction problem for stationary lower jets. For a moving lower jet the test concerns the difference from a reference lift, which need not land in \(T\) or split into two maps on \(U\).

Write \(\partial_j:H^0(M(j))\to H^1(U(j))\) for the boundary of \(0\to U\to B\to M\to0\). The functional in the previous test is
\[
 P_\mu(w)=\operatorname{Tr}_C\big(\mu_*\partial_n w\big),\qquad
 w\in H^0(M(n)).
\]
It factors through \(H^0(M(n))/\operatorname{im}H^0(B(n))=H^1(I_Z(n))\). By [duality for proper curves](https://stacks.math.columbia.edu/tag/0E31), its vanishing is equivalent to extending \(U\to T\hookrightarrow\mathcal O_X\) to \(B\to\mathcal O_X\).

## 1. The direct predecessor contribution vanishes

The [once-link computation](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/normal-geometry/incoming_coordinate_sections.md) gives the one-dimensional exceptional quotient of sections of \(Y\) at twist \(n-1\). Its boundary under \(0\to T\to\mathcal O_X\to\mathcal O_Y\to0\) is
\[
 V^\perp\subset H^1(\omega_C(-1))=H^0(H)^*.
\]
The boundary detects \(h\). This does not put \(h\) in the degree-\(n\) deficiency space of \(Z\). Indeed \(Z\supset X\supset C\), so \(h\) cannot lift to \(Z\) as a linear section. Also \(B(n)=\mathcal O_Y(b-4)\oplus\mathcal O_Y(a-4)\) misses the exceptional twist in both entries.

Stronger, for **every** \(e\in H^0(\mathcal O_Y(n-1))\) and \(w\in H^0(M(1))\),
\[
 P_\mu(ew)=\langle e|_C,\mu_*\partial_1 w\rangle .
\]
The sequence defining \(\partial\) is a sequence of \(Y\)-modules, and the action on \(T\) factors through \(C\). Since \(n-1\ge2\), the restriction of \(e\) to \(C\) is the restriction of an ambient form \(f\) of the same degree. Thus \(P_\mu((e-f)w)=0\). The exceptional class admits a representative with zero restriction, and changing that representative only recovers ordinary ambient products. In fact an arbitrary multiplier on \(Y\) vanishing along \(C\) is invisible in this calculation at any complementary twists.

## 2. The product with the missing coordinate itself

Let \(D=0:_M I\). For \(m\in H^0(D(n-1))\), \(hm\) makes sense in \(H^0(M(n))\) since \(D\) is a sheaf on \(C\). There are two associated objects
\[
 \lambda_m=\mu_*\partial_{n-1}m\in H^0(H)^*,\qquad
 b_m\in H^0(N\otimes\omega_C(-1)),\qquad
 b_m(x)=\mu(x\widetilde m).
\]
Here \(\widetilde m\) is any local lift to \(B(n-1)\). For \(x\in I\) the product lies in \(U(n-1)\), its value is independent of the lift since \(\mu(IU)=0\), and it vanishes on \(I^2\). Thus \(b_m\) is defined on \(N^\vee\). It consists of two binary linear forms since \(N=\mathcal O_{\mathbf P^1}(7)^2\).

Write \(\gamma(h)\in H^1(N^\vee(1))\) for the obstruction to lifting \(h\) to \(V(I^2)\). This is the nonzero rank-two class computed in the [graph-normal calculation](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/normal-geometry/section_defects_and_exceptional_cover_controls.md#the-specified-missing-coordinate-and-the-graph-normal-extension). With the Čech boundary convention \(u_j-u_i\),
\[
 \boxed{P_\mu(hm)=\lambda_m(h)+\langle\gamma(h),b_m\rangle.}
\]
Indeed choose ambient local lifts \(h_i\) and lifts \(m_i\) to \(B(n-1)\). On overlaps
\[
 h_jm_j-h_im_i=h_i(m_j-m_i)+(h_j-h_i)m_j .
\]
Applying \(\mu\) and trace gives the formula. For \(l\in V\) one has \(P_\mu(lm)=\lambda_m(l)\). After the four ambient products pass, \(\lambda_m\) lies on the familiar missing-coordinate line. The fifth product asks whether its value is cancelled by the graph term. A nonzero graph class does not force a nonzero contraction.

There is a useful check. If a homogeneous extension \(\phi:B\to\mathcal O_X\) exists, it induces \(\bar\phi:M\to\mathcal O_Y\). By functoriality \(\lambda_m\) is exactly the once-link boundary of \(\bar\phi(m)\). Yet \(P_\mu(hm)=0\), so this boundary evaluated on \(h\) is cancelled by the second term. This explains why isolating the old exceptional boundary is insufficient.

## 3. A constraint on the correction term

Let \(\nu_v(JK)\) be the first normal degree of an initial form of \(JK\) nonzero on \(v\) generically. Descent of \(\mu\) requires \(\nu_v(JK)>q\). If there is one more degree of vanishing, \(\nu_v(JK)>q+1\), then \(b_m\) is parallel to \(v\) generically.

Indeed represent \(m\) locally by \(g\in J\) after trivializing the twist. For normal parameters \(x,y\), write \(xg=f_x,\ yg=f_y\bmod JK\) with \(f_x,f_y\in I^q\). The degree-\((q+1)\) symbol of \(xf_y-yf_x\in JK\) vanishes on \(v\). Hence \(x(v)b_m(y)=y(v)b_m(x)\), as claimed. If the saturated direction has degree \(\rho\) as a map to the projective normal direction line, its subbundle of \(N\) is \(\mathcal O_{\mathbf P^1}(7-\rho)\). Thus \(b_m\) lies in a line of degree \(1-\rho\), and vanishes if \(\rho\ge2\) under the extra vanishing hypothesis. This removes only the correction term.

**Scope.** The direct product vanishing is unconditional in the stated setup. The second formula evaluates a specified auxiliary section \(m\). It neither supplies such a section with nonzero pairing nor asserts that these products span the degree-\(n\) deficiency space. No quartic endpoint or incoming family is constructed or excluded.
