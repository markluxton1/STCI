# Higher multiplicities of the common multiplier

Exploratory extension of [vertical_rank.md](vertical_rank.md). Same field, blowup, notation, and degree interval. The common vertical divisor of the two multipliers may now be nonreduced. Keep the reduced horizontal divisor \(D\) and its \(e\) distinct points on each common vertical fiber.

At a common fiber \(V\) of multiplicity \(\alpha\ge2\), consider a general member \(S_0\) of the same common-order pencil. Its differential induces a section
\[
 T_V\in H^0(V,\mathcal O_V(e+1)).
\]
Indeed the cut on \(E\) vanishes to order at least two along \(V\), so the differential there is entirely in the conormal direction of \(E\). The twist is \(S-E\), of fiber degree \(e+1\). In the expansion using a local exceptional parameter \(t\), this is the coefficient of \(t\) restricted to \(V\).

**Claim.** The pair is still impossible if, on every such fiber, \(T_V\) is nonzero and has no multiple zero at any of the \(e\) points of \(D\cap V\). Multiple zeros elsewhere on the fiber are allowed. In particular with distinct horizontal directions, an escape from the obstruction requires a common vertical fiber of multiplicity at least two and both actual next coefficients vanishing to order at least two at the same direction. This includes identically vanishing next coefficients. Indeed the finite set of directions is fixed, so a general pencil member fails the double-vanishing test there only if the entire pencil fails it at one of the points.

## Proof

For a general \(S_0\) the exceptional cut has multiplicity exactly \(\alpha\) on each fixed vertical and is otherwise as before. The nonzero differential on a dense open of each repeated fiber supplies generic regularity there. Bertini, reducedness elsewhere on the exceptional cut, and connectedness again give an integral normal surface. Denote the vertical coefficient in \([W]\) by \(w\). Around the whole fiber,
\[
 E|_{S_0}=D+\alpha V,\qquad W=nD+wV .
\]
At any point of \(V\setminus D\) where \(T_V\) has multiplicity \(m>0\), choose local coordinates \((x,y,t)\) so that \(E=(t)\) and \(V=(y,t)\). A local equation for \(S_0\) is
\[
 y^\alpha+tA(x,y,t)=0,\qquad \operatorname{ord}_x A(x,0,0)=m.
\]
This is an isolated singularity by normality. Its negative index is at least \(m(\alpha-1)\). Perturb locally by \(\epsilon t\) so that \(A(x,0,0)+\epsilon\) has \(m\) simple roots. At each root the equation has the form \(y^\alpha+t z\) in analytic coordinates. Use disjoint Milnor balls in the original isolating ball as in [strict_rank.md](strict_rank.md). The same point forces \(\alpha\mid w\). Indeed \(\alpha V=(t)\) on the surface there, and the local Cartier index is exactly \(\alpha\). A proper divisor of \(\alpha\) as index would write \(t\) as a unit times a nontrivial power in the normal local ring. This contradicts \(t\notin\mathfrak m^2\) at that singular point. Since \(wV\) is Cartier there, divisibility follows. Such a point exists because \(T_V\) has degree \(e+1\) and at most \(e\) simple zeros on \(D\).

Write \(w'=w/\alpha\). The divisor \((n-w')D=W-w'E\) is Cartier around \(V\), of degree \(e+w'\) on it.

At each attachment where \(T_V\) is nonzero, the surface is smooth and the two reduced curves \(D,V\) are transverse on it. Assign that point the auxiliary integer \(j_i=\alpha\).

At each attachment where \(T_V\) has a simple zero, use coordinates with \(D=(x,t), V=(y,t)\). The surface equation is
\[
 x y^\alpha+t A(x,y,t)=0,\qquad A(0)=0,\quad A_x(0)\ne0 .
\]
Set \(X=A(x,y,t)\) and express \(x=x(X,y,t)\). In the coordinates \((X,t)\) there is a nondegenerate quadratic part \(tX\). Translate the critical section over \(y\) and apply the parametric Morse lemma, preserving \(y\). This gives \(X' T'+y^{j_i}=0\) for some finite \(j_i>\alpha\). To see the strict inequality, the critical equations give \(X,t=O(y^\alpha)\), and substitution gives critical value of order at least \(\alpha+1\). Identical vanishing is impossible by normality. At \(y=0\) one may choose the Morse coordinates to preserve the axes of \(tX\), so \(V\) is end-marked. This isolated singularity contributes \(j_i-1\) negative squares.

For clarity the local degree of \((n-w')D\) on \(V\) is
\[
 k_i=(n-w')\alpha/j_i .
\]
At a smooth attachment this just uses \(D\cdot V=1\) locally. At a simple-zero attachment \(j_iV\) is the divisor of \(T'\). The coordinate \(T'\) restricted to \(D\) has order exactly \(\alpha\), as justified below. Thus the local degree of the Cartier divisor \((n-w')D\) on \(V\) follows by multiplying by \(j_i\) and computing the length pairing with \(j_iV\). If \(n=w'\) the value is trivially zero. A negative coefficient would give the negative of the length calculation with its absolute value.

In the complete local normal-form ring a smooth curve \(D\) parameterized by \(y\) is \(X'=u(y)y^{j_i-r}, T'=v(y)y^r\) with units and \(1\le r<j_i\). Here \(V=(y,T')\). The function \(T'-v(y)y^r\) has divisor \(D+rV\), by substitution in the equation (the multiplicity at \(V\) is exactly \(r\)). Its quotient with \(t\) implies \((\alpha-r)V\) is Cartier. Since \(V\) is end-marked its index is \(j_i\), so \(0<\alpha,r<j_i\) implies \(r=\alpha\). For the index assertion, in the invariant-ring presentation \(X'=s^{j_i}, T'=q^{j_i}, y=\zeta s q\), a generator with divisor \(rV\) pulls back to a unit times \(q^r\). The action \((s,q)\mapsto(\xi s,\xi^{-1}q)\) for \(\xi^{j_i}=1\) forces \(j_i\mid r\) by the nonzero constant term of that unit.

The local degrees sum to \(e+w'\). Therefore \(n>w'\), the \(k_i\) are positive integers and \(\sum_i k_i=e+w'\). Every smooth attachment assigned \(j_i=\alpha\) would overcount rank by \(\alpha-1\) if included in \(\sum_i(j_i-1)\). There is exactly one more zero of \(T_V\) off the attachments counted with multiplicity than smooth attachments. The lower bounds off the attachments thus give at least
\[
 \sum_i(j_i-1)+(\alpha-1)
 \ \ge\ \alpha\left((n-w')\sum_i 1/k_i-e\right)
 \ \ge\ \alpha\left((n-w')(e-w'/2)-e\right)
\]
negative squares in all. This is the estimate for \(\alpha\) copies of the simple-fiber inequality with mass \(w'\) per copy. Now \(\delta=\sum\alpha\) and \(v=\sum\alpha w'\). Equation (5) of [vertical_rank.md](vertical_rank.md) holds with the loss sum \(\sum\alpha w'(n-w')\), and its Cauchy estimate and numerical contradiction apply verbatim in orders \(e\ge3\). At \(e=2\), divisibility by \(\alpha(n-w')\) would no longer exclude \(w'=1\) on a repeated fiber.

For \(e=2,a=8\) refine the count by the term discarded in the first inequality above. The excess over \(\alpha\big((n-w')\sum_i 1/k_i-e\big)\) is at least \((e+1)(\alpha-1)=3(\alpha-1)\). A repeated fiber with \(w'=1\) has loss at most \(5\alpha/2-3(\alpha-1)\le2\alpha\). Each other fiber has loss at most \(2\alpha w'\), because the simple case already excludes \(w'=1\) and \(w'\ge2\) gives this bound directly. Hence the total loss is at most \(2v\le24<28\) as required.
