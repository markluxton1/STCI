# The exact change of projection order on special pencils

**Provisional supplement to hyperplane-potential.md.** Same setup and base
field. Let \(X\) be a pure thickening of \(C\) of generic length \(m\)
and last nonzero nilradical power \(r\), with nilradical \(J\).
Pure means Cohen–Macaulay of dimension one here. At a marked point
\(p\), take a pencil of planes disjoint from \(C\) in its center,
a plane \(H\) of contact \(e\ge2\), and divide \(H\) by a pencil member
nonvanishing at \(p\) to get a local projection parameter \(s\).
In the completed reduction write \(s=t^e\) after a change of parameter.
Lift \(t\) to \(\mathcal O_{X,p}^{\wedge}=A\), so \(s=t^e+v\), \(v\in J\).
The following formulas refer to this factor after completion and separation
of the distinct reduced points over the pencil value.

## A criterion valid at every contact, without normal flatness

The restricted order \(A_r\) defined by the derivative kernel in the
companion note has branch
\[
 R+s^r k[[t]],\qquad R=k[[s]].
\]
Indeed the kernel modulo \((t^e-s)^{r+1}\) consists of functions whose
derivative in \(t\) is divisible by \((t^e-s)^r\). Its elements
\[
 1,\qquad \int_0^t u^{a-1}(u^e-s)^r\,du,\quad 1\le a<e
\]
form an \(R\)-basis. They specialize to \(1,t^{er+a}/(er+a)\) in
the rank-\(e\) kernel modulo \(s\), proving the claim by Nakayama.
Their reduced values are \(1,c_a s^r t^a\), with
\(c_a=\int_0^1 u^{a-1}(u^e-1)^r\,du\ne0\). All integrals mean polynomial
primitives over the prime field. Units in the local equation of the
Cartier divisor have no effect on the derivative kernel.

The restricted order is saturated inside the actual projected algebra
exactly when
\[
 t^{e(r+1)-1}\ne0\text{ in } A/sA
 \quad\Longleftrightarrow\quad
 v^r\notin tL,\qquad L=(J^r)^{\rm sat}\subset A .
 \tag{5}
\]
Here saturation means taking the inverse image of the generic layer
inside \(A[1/t]\). Indeed a submodule of a free \(R\)-module is saturated
precisely when reduction of a basis is independent. The powers displayed
above are independent exactly when the highest power survives, by the
nilpotence of \(t\) in the fiber. This gives the left test. Moreover
\(JL=0\) by generic vanishing and purity, \(A/L\) is torsion-free over
\(k[[t]]\), and \(s\) acts injectively on \(A/L\) since \(s=t^e+v\)
is a unit after inverting \(t\). Hence \(L\cap sA=sL=t^e L\).
Now \(t^{e(r+1)-1}=(-1)^r t^{e-1}v^r\) on the fiber, proving (5).
For \(r=0\) the order is already the full reduction.

The right test is independent of the pencil through \(H\).
The image of the framed normal covector of \(H\) under
\(N^*_{C,p}\to J/(tJ+J^2)\) is the class of \(v\). Replacing
the lift of \(t\) changes \(v\) by a term in \(tJ+J^2\).
The precise global tensor is
\[
 \operatorname{Sym}^r N_C^* \longrightarrow L,\quad
 L=(J^r)^{\rm sat}.
\]
For general pure \(X\), \(L\) need not have rank one. In an actual
degree-\((a,b)\) sole-support CI, it is the entire socle along \(C\),
since generically the transverse algebra is Gorenstein and both
submodules are saturated. Finite duality then gives
\(L=\omega_C\otimes\mathcal O_C(-\sigma)\) with the ambient twist.
No primitivity or absence of common singularities is needed.

It follows that for any such pair, the locus in the marked tangent
surface \(D\) of (5) failing is exactly the vanishing locus of this
binary form on the fibers. Its divisor has bidegree
\[
 (7r-4\sigma-2,\ r)
\]
using the splitting \(N_C=\mathcal O_{\mathbf P^1}(7)^2\) and the
resulting product structure. This is a divisor of the top tensor.
The statement about (5) is set-theoretic and makes no identification
of multiplicities with lengths of saturation defects.
For \((6,6)\) the bidegree is \((22,8)\). In that case the divisor
equals the eighth multiple of the graph of the kernel direction
plus the pullback of the divisor \(2T\) of
research/arguments/carriers/sextic_pair_reduction.md. Indeed the
saturated direction line \(J/J^{2,\rm sat}\) receives the first
conormal symbols and its eighth power maps into \(L\) with divisor
\(D_8=2T\). The same calculation works for a generically curvilinear
CI in other bidegrees with its corresponding top multiplication
divisor. In particular, at each nonprimitive point of such a CI
every tangent plane gives a strict enlargement under saturation.

## Reading the tensor directly from the potential

Write \(k_0=\sigma-r\). On the affine chart
\(C(t)=(1,t,t^3,t^4)\) let \(x,y\) be the two simple roots approaching
a general tangent plane at \(x=y\), \(\delta=x-y\) and
\(c=P_H''(x)/2\) at the collision. In the frames of the companion
note the top dualizing coefficient is
\[
 \theta(H_{\rm normal}^r)=
 {(-2)^{\sigma+1}\prod_{i=0}^{\sigma}(2k_0+1-2i)
       \over 2\binom{2r}r}\
 c^{-k_0}\!
 \lim_{\delta\to0}
 { U(x,H)-U(y,H)\over \delta^{2k_0+1}} .
 \tag{6}
\]
To prove this, \(\partial_{h_0}\delta\) has leading term
\(-2/(c\delta)\) since each root differentiates to
\(-1/P_H'\). Thus differentiating the difference \(\sigma+1\) times
produces the odd term of order \(-2r-1\) with precisely the displayed
product and factor \(c^{-\sigma-1}\) before normalization.
The difference of the two residue expansions in (4) has leading
coefficient \(2\binom{2r}r c^{-r-1}\theta(H_{\rm normal}^r)\).
Equating them proves (6). The normalized expression has regular
extension to all of \(D\) via the tensor on the left. In an actual CI
the generator \(\theta\) identifies \(L\) with the indicated dualizing
line, so vanishing of the expression is exactly the condition of (5)
failing. For \(r=\sigma\) the right hand side simplifies to
\(-r!\,d_{Z/B}U\) in the \(dt\) frame. This relative derivative on
the marked tangent locus is well-defined there since \(P'_H=0\).
It recovers the divisor for a sextic pair even at triple and quadruple
roots.

## The exact jump at simple tangencies of a primitive multiple

Assume \(m\ge 2\) and \(X\) has completed local form
\(k[[t,u]]/(u^m)\) at the marked point, with \(C=(u)\), and \(e=2\).
Assume it has a generically curvilinear algebra, so \(r=m-1\).
Formal Morse splitting over \(k[[u]]/(u^m)\) writes
\(s=T^2+\phi(u)\), with \(T\) a parameter reducing to \(t\) and
\(\phi(0)=0\). Indeed lift to formal power series, solve \(s_t=0\)
for the center and take a unit square root of the remaining quadratic
coefficient. Write \(j=\operatorname{ord}_u\phi\), taking \(j=\infty\)
for zero. Then the saturated projected order is exactly
\[
 R+s^{\lfloor (m-1)/j\rfloor}tR .
 \tag{7}
\]
The étale lift of \(t\) is the chosen square root of \(s\). In \(A[1/T]\)
the element \(s^q\sqrt{s}\) is the finite sum
\[
 \sum_{i=0}^{\lfloor (m-1)/j\rfloor}
 \binom{q+1/2}i T^{2q+1-2i}\phi(u)^i .
\]
The distinct powers of \(T\) prevent cancellation, so the smallest
\(q\ge0\) giving a regular element is the indicated floor. Every
intermediate order is \(R+s^q tR\) by the splitting of the reduction
over \(R\), proving (7). In particular \(j=1\) away from the kernel
direction and \(j\ge2\) on that direction. A simple tangent plane in
the kernel direction drops the defect from \(m-1\) to at most
\(\lfloor(m-1)/2\rfloor\). For a hypothetical sextic pair and a
primitive point this is a drop from eight to at most four.
The number \(j\) is computed on the actual thickening, so it cannot
be replaced by a guessed tangent direction at a nonprimitive point.

The restricted basis and the \(r=\sigma\) derivative comparison
were suggested by the independent projection verifier. The saturated
last-layer test and (7) give their intrinsic and local extensions.
These statements turn a known global symbol into a family of exact
projection tests. A criterion forcing or forbidding one pair of
annihilators in all degrees remains separate.
