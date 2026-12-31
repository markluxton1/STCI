# What the marked quartic forces on a joining line

30 December 2026 · Algebraically closed ground field of characteristic zero

Continue the December 29 note *Two endpoint pencils and a homogeneous lift over \(k(C)\)*. Keep the actual generic plane curves, including their fixed components. Write
\[
 C=[s^4:s^3t:st^3:t^4]\subset X=V(F_a)\subset\mathbf P^3_{z,x,y,w},
 \qquad u=x/z,\quad v=w/y,\quad ab=4m.
\]
The axes are \(B=V(z,x)\) for \(u\) and \(A=V(y,w)\) for \(v\). The parameters coincide on \(C\). Except for its quadric \(Q=zw-xy=0\), a carrier gives a dominant map to the product of the two bases. The fiber at the generic point of that product is the part of
\[
 [z:x:y:w]=[\lambda:u\lambda:\mu:v\mu]
\]
on \(X\) off the two axes.

Assume degree-\(b\) equations \(g_u,g_v\) on the two full generic planes cut only the moving mark with length \(m\) and the corresponding fixed endpoint with length \(3m\). The ratio is taken in the same frame on the joining line.

**Conclusion.** The marks force a product identity. They do not generally force a scalar ratio. Below is a family with unbounded degrees where the ratio of the underlying linear equations actually generates the field of the generic moving fiber. Even on the normalization the two equations have equal orders along every branch over \(C\). These carriers contain both axes. For the separate question excluding contained axes, §4 gives a positive result for reducible members and identifies what remains open.

## 1. The norm is forced

The standard inputs are the binary resultant product formula ([Gelfand, Kapranov, Zelevinsky, Chapter 12](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/gelkapzel.pdf)), the [vertical kernel of Laface–Ugaglia, Proposition 2.1](https://iris.unipa.it/retrieve/2f62da9e-79b3-4556-919f-fa1ef64fa25a/1708.02797.pdf), and the distinction between a product and its finite covers. [Rosenlicht's units theorem](https://math.stanford.edu/~conrad/papers/unitthm.pdf) factors units on a product of geometrically connected, geometrically reduced varieties. It does not give such a factorization on the cover. The [recent degree bound, Theorem 1.1](https://hexagonmath.org/pdf/2612.05475v1) concerns global equations with sole support, which is stronger than the generic plane hypotheses here.

Use homogeneous parameters \(U=[U_0:U_1]\), \(V=[V_0:V_1]\) in the joining-line parametrization. Over \(k(U)\) the resultant of \(F,g_u\) on the line, as a form in \(V\), is
\[
 c(U)(U_0V_1-U_1V_0)^m V_0^{3m}.
\]
Indeed the joins sweep out the \(u\)-plane as the pencil through \([U_0:U_1:0:0]\), a point disjoint from the two marks. The resultant is the product of the linear forms of their projections with their local lengths. This follows also by taking the determinant of multiplication by a line equation on the finite plane intersection. The reversed resultant over \(k(V)\) is
\[
 d(V)(U_0V_1-U_1V_0)^m U_1^{3m},
\]
absorbing the sign into \(d\). On the standard affine charts their quotient separates into a function of \(u\) times a function of \(v\).

If neither axis is contained, this quotient is exactly
\[
 \mathrm{Nm}_{k(X)/k(u,v)}(g_u/g_v)=\alpha(u)/\beta(v).
\]
With fixed axes the product formula also has factors at the two fixed roots, with multiplicities. These factors must be divided out before interpreting the quotient as the moving norm. In either case a resultant aggregates values. It does not compare two individual points.

## 2. A counterexample in unbounded degrees

Use the three surfaces
\[
 Q=zw-xy,\qquad L=x^3-z^2y,\qquad M=y^3-xw^2.
\]
For any \(n\ge2\), take a general homogeneous form \(R_n\) of degree \(n\) and put
\[
 \boxed{\quad F=(xyQ)^n+L M^{n-1}R_n.\quad}
\]
For **every** \(b\ge1\) use the equations
\[
             g_u=(y-u^3z)^b,\qquad
             g_v=(x-v^{-3}w)^b .
\]
Thus \(a=4n,\ m=nb\). No upper bound or relative size condition on \(b\) is used.

**Integrality.** The system spanned by \((xyQ)^n\) and \(LM^{n-1}H^0(\mathcal O(n))\) has no common divisor. Off \(LM=0\) its map includes the degree-\(n\) Veronese coordinates after projection. It is therefore an immersion there with image of dimension three. Bertini irreducibility and generic smoothness give an integral general member on that open, and no component can lie in its complement. Equivalently apply [Bertini for an immersion](https://stacks.math.columbia.edu/tag/0G4F) on that open and the usual smoothness theorem. For the codimension-two intersection in the cited lemma, take two powers of general planes and a third missing the generic point of their intersection. Normalize the nonzero coefficient of the first summand to one.

**Full plane intersections.** The first chord is the line through the mark and \(p_\infty\), the second through the mark and \(p_0\). On them respectively
\[
\begin{aligned}
 F(z,uz,u^3z,w)&=u^{4n}z^{3n}(w-u^4z)^n,\\
 F(z,v^{-3}w,v^{-1}w,w)&=v^{-4n}w^{3n}(z-v^{-4}w)^n .
\end{aligned}
\]
These identities give lengths \(n,3n\) directly on each line. Raising the equation of a proper Cartier cut to the \(b\)-th power multiplies the lengths by \(b\). Both axes lie in \(X\), but the calculation already counts them. Neither axis has been removed from the plane intersection.

**Generic joining line.** On \(z=1,\ y=r,\ w=vr\), divide the restriction of \(F\) by its fixed power \(r^{2n-2}\). The moving equation is
\[
 (u(v-u))^n r^2+(u^3-r)(r-uv^2)^{n-1}R_n(1,u,r,vr)=0.
\]
Its degree is \(2n\) for general \(R_n\). The other fixed power, at infinity, is \(2\). The moving equation is irreducible by localization of the integral carrier, and separable in characteristic zero. Here the ratio of the underlying linear forms is
\[
                 h=\frac{r-u^3}{u-r/v^2}.
\]
This is a projective coordinate on the joining line, since the two zeros \(u^3\) and \(uv^2\) are distinct there. Hence \(k(u,v)(h)=k(X)\). In particular the ratio for \(b=1\) separates all \(2n\) moving points.

## 3. Why no power works, even with equal branch orders

Near \(\eta_C\) in \(z=1\), \(L,M\) are transverse parameters, as is seen by differentiating in \(y,w\). On the exceptional line of the blowup of \(C\) the initial direction \(\xi=L/M\) of a branch of \(X\) satisfies
\[
 \left(-\frac{u^5}{2}\xi-\frac1{2u}\right)^n
               +R_n(1,u,u^3,u^4)\xi=0.
\]
Indeed \(xyQ\equiv-(u^5 L+u^{-1}M)/2\) modulo \((L,M)^2\). In the coordinate \(q=u^6\xi\) this is
\[
                    (q+1)^n+\gamma(u)q=0,
 \qquad \gamma(u)=(-2)^n u^{n-6}R_n(1,u,u^3,u^4).
\]
For general \(R_n\) the coefficient \(\gamma\) is nonconstant. The polynomial has \(n\) distinct geometric roots, all finite and nonzero. Thus blowing up separates the ordinary branches over the generic point, and both \(L\) and \(M\) have order one on each. The marked equations have order \(b\) on every branch.

But \(h=w^2 L/M\) in this chart, so its branch residues are \(u^2 q_i\). If \(h^b\in k(u,v)\), those residues raised to the \(b\)-th power would agree. Indeed a base function with nonzero finite value on these branches is a unit at the generic diagonal, and has the same residue on each. Then \(q_i/q_1\) would be constant roots of unity for all \(i\). The product of the roots is \((-1)^n\), so each \(q_i\) would be constant, contradicting nonconstant \(\gamma\).

This argument treats all powers simultaneously. It detects a discrepancy already on the reduced exceptional directions. In terms of [full conductor descent](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/fixed_carrier_conductor_criterion.md), equality of orders on the normalization leaves the leading units unconstrained. Here even their relative residues differ. Each actual equation exists in its own plane. Their quotient need not be a unit of the unnormalized local ring.

For \(n\ge4\) one can also arrange that the only lines on \(X\) are \(A,B\) and the secant \(V(x,y)\). Any line outside \(LM=0\) imposes \(n+1>4\) independent linear conditions on \(R_n\), whereas lines vary in dimension four. On \(LM=0\) one must have \(xyQ=0\), giving just these lines and \(C\) by substitution. All three lines meet \(C\). The discrepancy here does not depend on introducing a disjoint line.

## 4. Neither axis contained — a positive result before matching

Here is a way to force agreement that uses the endpoint lengths **separately** on each pencil. Assume \(X\) normal, neither axis contained. For the \(u\)-pencil let \(Z=X\cap B\) as a divisor of degree \(a\) on the axis. A member is \(\sum_i e_{ti}D_{ti}\) as a plane curve. Its components give effective divisors
\[
               Z_{ti}=D_{ti}|_B,\qquad \sum_i e_{ti}Z_{ti}=Z.
\]
Here restriction is in the plane of that member. No Cartier assumption on \(D_{ti}\) in \(X\) is needed.

Write \(\mathrm{div}(g_u)=mC+\sum c_{ti}D_{ti}\) on \(X\). Then
\[
                         \boxed{\sum_{t,i}c_{ti} Z_{ti}=0.}
\]
Indeed cut by another generic plane of the same pencil. On each member the cutting line is exactly \(B\). At each point of \(B\) the contribution of the rational section is the prescribed endpoint length or zero, precisely the contribution from \(mC\). This calculation follows by writing the rational section as a quotient and subtracting the proper local intersection lengths of its numerator and denominator. In particular this balance holds *before* having a common section on \(X\).

In the rational vector space of divisors supported on \(Z\), modulo \(\mathbf Q Z\), suppose the only relations among the component divisors of the reducible members are the individual whole-member relations. Then \(c_{ti}=\lambda_t e_{ti}\) for every member, including those of irreducible support. The boxed balance gives \(\sum_t\lambda_t=0\). If each member has multiplicities of gcd one, all \(\lambda_t\) are integers. In that case
\[
                         g_u\prod_t\ell_t^{-\lambda_t}
\]
is a regular degree-\(b\) section with divisor \(mC\), where \(\ell_t\) is the member equation. It lifts by the hypersurface sequence. For example, to compute the polynomial after writing the corrected section as \(M_0/D_0\), solve the linear identity \(M_0=D_0G+FJ\) in the prescribed degrees. Without the gcd hypothesis this step gives a lift after clearing denominators.

If the opposite generic plane curve has only one normalization point above its fixed endpoint, its prescribed sections are unique up to base scalars. The moving point is smooth since \(X\) is normal and the pencil is transverse there. At the fixed point the unique branch order is determined by the colength, with the residue degree taken into account. The quotient of two such sections is therefore a unit on the projective normalization, hence a base scalar. Consequently the original \(g_u/g_v\) is scalar on the generic joining line in the integral-correction case. This applies in particular when the opposite endpoint is smooth on \(X\). If both pencils admit the integral correction, the two global lifts have identical divisor and are proportional, with no endpoint uniqueness assumption.

**A geometric instance.** Suppose the \(u\)-pencil has just two reducible members, all members reduced, and every axis point belongs to a single component of each of these two members. The axis itself need not be reduced in \(X\). Form a bipartite graph on the components of the two members by joining the components containing the same axis point. Each edge gives an equation \(c_i+c'_j=\mathrm{constant}\), after dividing by the local multiplicity of \(Z\). Connectivity alone makes the coefficients constant on each side. This can force the desired lift even when both pencils have reducible members. The same axis-divisor calculation works with any number of members, using their full intersection multiplicities.

## 5. Scope

The counterexample answers the unrestricted question for the specified equations. It does not assert that every other choice of equations on these carriers fails to match. In the family both axes are contained and the carrier is nonnormal along \(C\). The marked directions even have equal orders on all geometric branches, so adding that equality alone does not repair the assertion.

When neither axis is contained, the full pair of plane cuts always gives the separated norm. The balance in §4 gives actual agreement in the circumstances stated there. It does not decide the case of arbitrary dependent axis divisors on both sides. In particular no general conclusion for normal carriers with neither axis contained follows from the counterexample. No global STCI mate or new degree exclusion is claimed.
