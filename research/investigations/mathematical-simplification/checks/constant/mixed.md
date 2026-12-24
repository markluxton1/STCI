# Excluding an order-two member in a singleton sextic pencil

Provisional proof for independent review, continuing [the low-degree test](low.md) at the mathematical snapshot 4c716e40. Assume an algebraically closed field of characteristic zero throughout. This addresses every proper \((6,6)\) intersection with sole reduced support the fixed quartic and a pencil member \(G\) of generic normal order two. It does not exclude a pencil in which every member has order one.

## Setup

Write \([z:x:y:w]=[s^4:s^3t:st^3:t^4]\), \(q=zw-xy\). By [the mixed-order blowup count, §1](../../../../arguments/carriers/sextic_exceptional_order_histories.md) there is an order-one companion \(F\), the generic transverse algebra is curvilinear of length nine, \(L=\mathcal O(-7)\), and \(2\le\deg A\le4\) for \(A=D_2\). The proof in [the low-degree test](low.md) excludes degrees two and three. We assume \(\deg A=4\).

[The degree-four triple calculation](../../../../arguments/local-cohomology/contact_parity_and_mf6.md#every-possible-degree-four-triple) gives the mixed direction and, after torus normalization, the monic polynomial
\[
 \delta(t)=t(t+2)R_2(t)+16,\qquad R_2(t)\text{ monic quadratic},
\]
whose zero divisor is \(A\). In particular \(\delta(0)=\delta(-2)=16\). This input concerns the pure triple alone, with no multiplicity-six assumption. To see it directly, multiply the mixed cocycle \(3t^{-5}-3t^{-4}/2+3t^{-3}/4-3t^{-2}/8\) by \(\delta\) of degree at most four and set coefficients of \(t^{-1},t^{-2}\) to zero. If the degree-four coefficient vanishes, \(\delta\) as a binary quartic contains the three simple poles of the degree-three triple. Its correction would coincide with that triple by \(H^0(\mathcal O(4-7))=0\), contradicting actual degree four. Otherwise set the coefficient to one and the two equations give the displayed polynomial. The two axis directions were already excluded by actual pole contraction in [the sextic reduction](../../../../arguments/carriers/sextic_pair_reduction.md#the-constant-direction-triple-and-its-actual-defects).

On \(z=1\) put \(x=t, v=y-t^3, m=w-t^4-3tv/2+v\). Over the generic field write
\[
 m=\beta v^2+\gamma v^3+\xi v^4+O(v^5).
\]
The pole divisor of \(\beta\) in adapted frames is \(A\). With coefficients regular in \(t\), write
\[
 F=hm+kv^2+emv+fv^3+am^2+\cdots,\qquad
 G=cm^2+dmv+g v^3+\cdots,
\]
where the dots have no monomials of ordinary degree below three, and the pure cubic terms are displayed. In particular \(d\) denotes a coefficient. The absent pure \(v^2\) term of \(G\) vanishes by the graph. Write \(s_p=\operatorname{ord}_p h\), \(u_p=A_p\). Then \(k=-h\beta,\ g=-d\beta\) and \(s_p\ge u_p\). The divisor \(S=\operatorname{div}(h)\) has degree 17 by the first-symbol line \(\mathcal O(-7)(6)\). As in [the low-degree test](low.md), put \(T=D_4\), \(\deg T=11, D_8=2T\).

## Two smooth cuts

The following divisors are effective:
\[
 D=2T-S,\quad W=4T-6A-S=2T-6A+D,\quad
 \deg D=5,\quad\deg W=3.
\]
Indeed apply [the determinant of a Cartier cut, CF1](../../../../arguments/normal-geometry/curvilinear_genus_and_defects.md#determinant-of-a-cartier-cut) locally. On \(v=0\) the equation of the slice has generic order one and first symbol a unit. The punctual length of the cut is \(2T_p\). Dividing the equations on this smooth surface by their common factor \(m\) leaves the equations \(F/m\) and \(m(G/m^2)\). Additivity gives
\[
 2T_p=s_p+I_p(F/m,G/m^2)\big|_{v=0}.
\]
Here and below the residual lengths are finite by sole support and maximal generic common factor, and \(I_p\) means local intersection length. In particular \(D_p>0\Rightarrow c(p)=0\).

On \(m=\lambda(t)v^2\) choose regular \(\lambda\) with \(\operatorname{ord}_p(\lambda-\beta)=-u_p\), always possible and automatic at a pole. The slice equation has generic order two and first nonzero saturated symbol a unit. CF1 gives punctual length \(4T_p-7u_p\). Write the substituted equations as \(v^2F_*,v^3G_*\). Additivity gives
\[
 4T_p-7u_p=(s_p-u_p)+I_p(F_*,G_*),
 \qquad F_*(t,0)=h(\lambda-\beta),\quad
 G_*(t,0)=d(\lambda-\beta).
\]
Thus \(I_p(F_*,G_*)=W_p\). Both arguments apply in adapted frames at every point. In particular
\[
 s_p=6u_p-2D_p+W_p,\qquad W_p\equiv D_p\pmod 2.
 \tag{1}
\]

## The agreement ruling

On \(Q=(q=0)\) we have \(m=Lv\), \(L=1-t/2\) in this paragraph only. Write \(F|_Q=vR_F\), \(G|_Q=v^2R(y)\). Here \(R\) is a nonzero binary quartic on the ruling line and \(R_F\) intersects each of its rulings in degree three. This follows by subtracting the \((1,3)\) curve once and twice on \(Q\), respectively. No component can be shared. We have
\[
 R_F(t,0)=Lh,\qquad R(t^3)=L^2c+Ld .
\]
Thus \(R(8)=0\). Denote its multiplicity by \(j\). At \(p_0=(t=2)\) let \(r\) be the intersection length of \(R_F\) with the ruling \(y=8\), so \(1\le r\le3\). Since the symbol of \(q\) has a simple zero there, CF1 gives
\[
 8+2T_{p_0}=s_{p_0}+1+jr,
 \qquad D_{p_0}=jr-7.
\]
Consequently \((j,r)=(3,3),(4,3)\) or \((4,2)\).

## A local consequence of the graph

Write \(u=u_p>0,s=s_p\), and \(\operatorname{ord}=\operatorname{ord}_p\). For the cases below the following elementary observation is useful. The order-three and order-four equations for \(F\) and the order-four and order-five equations for \(G\) read
\[
\begin{aligned}
 0&=h\gamma+e\beta+f,\\
 0&=h\xi+e\gamma+a\beta^2+[mv^2]F\,\beta+[v^4]F,\\
 0&=d\gamma+c\beta^2+[mv^2]G\,\beta+[v^4]G,\\
 0&=d\xi+2c\beta\gamma+[mv^2]G\,\gamma+
 [m^2v]G\,\beta^2+[mv^3]G\,\beta+[v^5]G.
\end{aligned}\tag{2}
\]
Only the generic coefficients of actual equations have been used.

## Case \(r=3\)

At \(p=p_0\), \(D_p=2\) or \(5\). In either case \(u>0\) by (1) since \(W_p\le3\). Take the second smooth cut through the ruling \(y=8\), by choosing \(\lambda(t)=(1-t/2)/(8-t^3)\), regular at 2. Put \(v_0(t)=8-t^3\), a uniformizer. On this cut \(G_*\) is divisible by \(v-v_0(t)\), and \(F_*(t,v_0(t))\) has order \(r-1=2\). Thus \(W_p\ge2\).

If \(j=4\), (1) gives \(W_p=3\), \(s=6u-7\). Hence \(u\ge2\) and \(s-u\ge3\). Since \(F_*(t,0)\) has order \(s-u\) and \(F_*(t,v_0(t))\) has order two, \(F_*\) has no linear term. But \(I_p(F_*,G_*/(v-v_0))=1\), impossible since two equations generating the maximal ideal of a smooth surface must have independent linear parts.

If \(j=3\), (1) gives \(W_p=2\), \(s=6u-2\). Therefore \(G_*/(v-v_0)\) is a unit. Evaluating at \(v=0\) gives \(\operatorname{ord}d=u+1\). Also \(\operatorname{ord}c\ge1\) since \(D_p>0\). Now (2) gives
\[
 \operatorname{ord}\gamma\ge-3u,\qquad
 \operatorname{ord}\xi\ge-5u .
\]
Indeed the numerators on solving for these two coefficients have orders at least \(1-2u\) and \(1-4u\), respectively. Since \(\operatorname{ord}(h\gamma)\ge3u-2\ge1\), first \(\operatorname{ord}e\ge u\). The restriction of \(F\) to the ruling has order \(r+1=4\), with \(m=O(v^2)\) there and \(\operatorname{ord}k=s-u\ge3\). Hence \(f(p)=0\), the only potentially surviving cubic on that arc. Applying (2) again gives \(\operatorname{ord}e\ge u+1\). In the fourth-order equation of \(F\) every term except \(a\beta^2\) has order strictly greater than \(-2u\), so \(a(p)=0\).

Thus both equations on the closed normal slice \(t=2\) have order at least three, and their pure \(v^3\) coefficients vanish since \(f(p)=0\) and \(g=-d\beta\). Their intersection length exceeds nine by the local intersection inequality with strictness for a common tangent. This contradicts length nine, since the completed CI is free of rank nine over the lifted curve parameter by purity.

## Case \((j,r)=(4,2)\)

Now \(D_{p_0}=1\). The remaining unit of intersection of \(R_F\) with \(y=8\) must be at \(p\) with \(t(p)=2\omega\), \(\omega^3=1,\omega\ne1\), by sole support. The quadric cut at this point is transverse, giving \(2T_p=s_p+4\), i.e. \(D_p=4\). Since \(W_p\le2\), (1) and \(s_p\ge u_p\) imply \(u=u_p\ge2\).

The agreement point cannot be another pole. Otherwise the monic polynomial \(\delta(2x)/16\) has roots \(1,\omega,\omega\) and constant term one. Its fourth root would be \(\omega\), giving value \(-2\) at \(-1\), contrary to \(\delta(-2)/16=1\). Therefore \(u_{p_0}=0\), so \(W_{p_0}=2T_{p_0}+1\ge3\) since \(2T_{p_0}=1+s_{p_0}\). This forces \(W_p=0\) and \(s=6u-8>u\).

At \(p\) the second smooth cut has \(F_*(p)=0\), hence \(G_*(p)\ne0\) and \(\operatorname{ord}d=u\). The identity \(R(t^3)=L^2c+Ld\) with \(L\) a unit gives \(\operatorname{ord}c\ge u\), since \(u\le4\). From (2),
\[
 \operatorname{ord}\gamma\ge-2u,\qquad
 \operatorname{ord}\xi\ge-3u .
\]
As \(s-2u=4u-8\ge0\), we obtain \(\operatorname{ord}e\ge u\). The fourth-order equation of \(F\) again gives \(a(p)=0\) because \(s-3u>-2u\). Since \(\operatorname{ord}k=s-u>0\), \(F\) has multiplicity at least three at \(p\) in the ambient threefold. Its restriction to the ruling has order exactly two there, one from \(v\) and one from \(R_F\). Contradiction.

This closes the last mixed row if the foregoing deductions are confirmed. In particular a singleton sextic pencil would have every member of generic order one and two linearly independent first-symbol coefficients. The passage from the pair to its saturated layers and the fixed-curve triple calculation are essential hypotheses.
