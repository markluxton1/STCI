# What the first derivative of the potential can detect

**Review status.** This extension has not received a complete independent proof check. It is kept for follow-up and is separate from the main conclusions.

This is a scope check for the marked-plane construction in
[the potential note](../../projection/hyperplane-potential.md), in its
notation and over an algebraically closed field of characteristic zero.

## Every leading coefficient occurs from degree four onward

Write \(V_\sigma\) for regular trace-free potentials of degree \(\sigma\).
On the incidence \(Z\) the equation \(P_H(t)=0\) gives
\(\Omega^1_{Z/B}=\Omega_C^1|_D\), viewed by pushforward from \(D\).
The relative derivative
\[
 V_\sigma\longrightarrow H^0(D,\Omega_C^1\otimes\mathcal O_B(\sigma))
\]
is surjective for all \(\sigma\ge4\). The threshold is sharp by the
dimensions \(30<32\) at \(\sigma=3\).

Indeed \(J=A_1/\mathcal O_B\) fits into the exact sequence
\[
 0\to J\to \pi_*\mathcal O_Z/\mathcal O_B
 \xrightarrow{d_{Z/B}} \pi_*\Omega^1_{Z/B}\to0.
\]
Locally on \(B\) choose an affine parameter on \(C\) containing all
four roots, counted with multiplicity. A polynomial \(f\) modulo \(P=P_H\)
maps to \(f'\) modulo \((P,P')\). Primitives prove surjectivity. Vanishing
means \(f'-gP'\in(P)\) for some \(g\), so \(f-Pg\bmod P^2\) lies in
the derivative kernel that defines \(A_1\). The trace splitting identifies
the middle term with trace-free sections before twisting.

The divisor sequences in the potential note give
\[
 0\to J\to\mathcal O_B(-2)^7\to T\to0,\qquad
 0\to T\to\mathcal O_B(-1)^5\to\mathcal O_B\to0.
\]
Thus \(J\) has rank three and determinant \(\mathcal O_B(-9)\).
Dualize the first sequence and use \(J=\wedge^2J^\vee(-9)\).
The exterior square of the quotient has the resolution
\[
 0\to\operatorname{Sym}^2 T^\vee(\sigma-9)
 \to T^\vee(\sigma-7)^{\oplus7}
 \to\mathcal O_B(\sigma-5)^{\oplus21}
 \to J(\sigma)\to0.
\]
Exactness follows by splitting locally. For \(\sigma\ge4\) the first term
has \(H^3=0\), since it is a quotient of
\(\mathcal O_B(\sigma-7)^{\oplus15}\) on the threefold \(B\).
The second term has \(H^2=0\) by the dual sequence for \(T\) and
\(H^3(\mathcal O_B(\sigma-7))=0\). The third term has \(H^1=0\).
Breaking the resolution into short exact sequences gives
\(H^1(J(\sigma))=0\), as required.

The marked tangent planes are the lines in
\(N^*_{C/\mathbf P^3}\otimes\mathcal O_C(1)=\mathcal O_{\mathbf P^1}(-3)^2\)
with ambient twist. Thus \(D\simeq\mathbf P^1\times\mathbf P^1\),
\(\mathcal O_B(1)|_D=\mathcal O(3,1)\), and the target has bidegree
\((3\sigma-2,\sigma)\). At \(\sigma=8\) the map has source dimension
\(360\), target dimension \(207\), and kernel dimension \(153\).
An arbitrary proposed leading coefficient can therefore be realized
by a regular potential. The two global differential annihilators still
have to exist for the same potential.

## The next coefficients

There is a uniform version for the nested subspaces. Write
\(J_q=A_q/\mathcal O_B\), so \(J=J_1\). For \(q\ge1\) one has
\[
 0\to J_q\to J_{q-1}\to
 \pi_*\big((\Omega_C^1\otimes\mathcal O(-(q-1)Z))|_D\big)\to0.
\]
Indeed for the unique lift modulo \(P^q\) in the derivative kernel,
take \(f'/P^{q-1}\) on \(D\). This is the coefficient of
\(d_C f\) in the indicated ideal power, restricted to \(D\).
Changing a representative by \(P^q g\) changes the coefficient by
\(qP'g+Pg'\), which vanishes on \(D\). Conversely vanishing there
allows such a change to make \(f'\) divisible by \(P^q\).
For surjectivity integrate any multiple of \(P^{q-1}\) in the chosen
affine chart. These are coefficients of successive differences once
earlier data are fixed. No splitting of the filtration is used.

In fact \(H^1(J_q(\sigma))=0\) whenever \(\sigma\ge4q\).
Set
\[
 E=\mathcal O_B(-q-1)^{4q+3},\quad V=\mathcal O_B(q)^{4q+1},
 \quad d=\sigma-6q-3.
\]
The divisor sequences give
\(0\to J_q\to E\to T_q\to0\) and
\(0\to\mathcal O_B\to V\to T_q^\vee\to0\).
Since \(\det J_q=\mathcal O_B(-6q-3)\), there is a resolution
\[
 0\to \operatorname{Sym}^2T_q^\vee(d)
 \to (T_q^\vee\otimes E^\vee)(d)
 \to (\wedge^2 E^\vee)(d)
 \to J_q(\sigma)\to0 .
\]
The third term has zero intermediate cohomology. To compare the first
two, let \(b:V\to E^\vee\) be the map through \(T_q^\vee\).
If \(e\) is the image of \(1\) in \(V\), the following rows are exact,
with all terms subsequently twisted by \(d\).
\[
\begin{array}{ccccccccc}
0&\to&V&\xrightarrow{e\cdot}&\operatorname{Sym}^2 V&\to&
\operatorname{Sym}^2T_q^\vee&\to&0\\
&&\downarrow b&&\downarrow&&\downarrow\\
0&\to&E^\vee&\xrightarrow{e\otimes}&V\otimes E^\vee&\to&
T_q^\vee\otimes E^\vee&\to&0
\end{array}
\]
Here the middle arrow sends \(xy\) to \(x\otimes b(y)+y\otimes b(x)\).
The two middle bundles after twisting are sums of lines of degrees
\(\sigma-4q-3\) and \(\sigma-4q-2\), respectively, hence have no
higher cohomology. Thus the first term of the resolution has zero
\(H^3\), and \(H^1(J_q(\sigma))\) is the cokernel of
\[
 H^3(V(d))\xrightarrow{b} H^3(E^\vee(d)).
\]
By Serre duality its dual is \(H^0(J_q(6q-1-\sigma))\), since
\(\ker b^\vee=J_q\). Put \(m=6q-1-\sigma\le2q-1\). For \(m\le q\)
there are no such sections by the injection into \(E(m)\).
Otherwise the simple branch description gives odd order at least
\(2q+1\) for a section in the trace splitting. Formula (1) of the
potential note places it in \(H^0(W_{m-q},\omega_{W_{m-q}}(-m))\).
Nonvanishing would force \(4m\le7(m-q)-2\) by the conormal layers,
contradicting \(m\le2q-1\). This proves the vanishing.

After twist by \(\sigma\), the \(q\)-th target has bidegree
\((3\sigma-7q+5,\sigma-q+1)\).
At \(\sigma=8\), the second target has dimension \(16\cdot8=128\).
Consequently the space of differences after matching the first two
coefficients has dimension \(153-128=25\). Its image in the third
target of dimension \(9\cdot7=63\) cannot be surjective. This concerns
the linear symbol data prior to imposing either homogeneous equation.

### Exactness of the third layer in degree eight

The remaining \(25\) dimensions inject into the third target. Indeed
\(H^0(J_3(8))\) injects into \(H^1(W_5,\mathcal O_{W_5}(8))^\vee\)
by the odd order bound and (1).
The latter vanishes as follows. Write \(E_C=N^*_{C/\mathbf P^3}\).
All layers through the fourth have degree \(32-7i\ge4\), hence zero
\(H^1\). It suffices to prove surjectivity of the connecting map
\[
 H^0(\operatorname{Sym}^4 E_C(8))\longrightarrow
 H^1(\operatorname{Sym}^5 E_C(8))
\]
from the two consecutive layers of \(\mathcal O_{W_5}(8)\).

Use the two-chart frames of the conormal splitting proof in
`research/arguments/quartic_specialization_and_symbols.md`.
On \(X_0=1\) put \(u=X_1,\ V=X_2-u^3,\ U=X_3-u^4-3uV/2\).
On \(X_3\ne0\) put \(z'=X_2/X_3,\ \alpha=X_1/X_3-(z')^3,\)
\(\beta=X_0/X_3-(z')^4,\ U'=\alpha/2,\ V'=2\beta-3z'\alpha\).
The linear terms of \(U',V'\) are \(u^{-7}U,u^{-7}V\).
For the quadratic term in \(U'\) containing only \(V\), set \(U=0\)
and expand \(z'=u^{-1}(1+V/u^3)/(1+3V/(2u^3))\). For the quadratic
term in \(V'\) containing only \(U\), set \(V=0\) and expand
\(z'=u^{-1}/(1+U/u^4)\). The resulting terms are
\[
 [V^2]U'=-3u^{-9}/8,\qquad [U^2]V'=3u^{-12}.
\]

The source basis consists of \(u^d U^a V^{4-a}\), \(0\le a,d\le4\).
Subtract this lift from its opposite lift
\(X_3^8(z')^{4-d}(U')^a(V')^{4-a}\) in the first chart.
The coefficients with \(U\)-exponent \(a-1\) and \(a+2\) are
\[
 -3a\,u^{d-2}/8,\qquad 3(4-a)u^{d-5}.
\]
All other terms have \(U\)-exponent \(a\) or \(a+1\) and coefficient
proportional to \(u^{d-3}\) or \(u^{d-4}\), respectively. This also
follows by assigning weights \(1,4,3\) to \(u,U,V\), since the lifts
have weight \(d+a+12\). Only exponents \(-2,-1\) of \(u\) survive in
\(H^1(\mathcal O_{\mathbf P^1}(-3))\).

For \(d=0\) and \(1\le a\le4\) this covers the \(u^{-2}\) classes
with \(U\)-exponents \(0,\ldots,3\). For \(d=4\) and \(0\le a\le3\)
it covers the \(u^{-1}\) classes with \(U\)-exponents \(2,\ldots,5\).
Modulo these, \(d=1,\ a=1,2\) supplies the two missing \(u^{-1}\)
classes and \(d=3,\ a=2,3\) supplies the two missing \(u^{-2}\)
classes. This gives all twelve classes. Thus the successive dimensions
for regular potentials of degree eight are \(207,128,25\), with no
further kernel.

## A potential with twenty sextic annihilators sharing a cubic

At a marked affine root \(t\), take
\[
 U=h_3^7(h_3 t+h_2/4).
\]
Viète's formula gives trace zero. At \(w=1/t\) the expression
\(h_3t=-h_2-h_1w^2-h_0w^3\) proves regularity. Its relative derivative
is \(h_3^8\,dt\) on the affine chart.

Write \(c(z)=(1,z,z^3,z^4)\). Implicit differentiation gives
\(\partial_{h_i}t=-\operatorname{res}_t c_i(z)\,dz/P_H(z)\).
Differentiating twice more yields
\(\partial_{h_0}^2\partial_{h_2}t=\partial_{h_1}^3t\), since both
numerators are \(z^3\). Thus the irreducible cubic
\(Q=X_0^2X_2-X_1^3\) annihilates \(U\).

For any nonzero allowed potential of degree \(\sigma\), the adjunction
argument of the note forces every pair of coprime annihilators of
degrees \(a,b>0\) to have \(a+b\ge\sigma+4\). Otherwise the associated
nonzero dualizing section would inject into
\(H^0(V(F,G),\mathcal O(a+b-4-\sigma))=0\) by the Koszul resolution.
Consequently every annihilator of the displayed \(U\) of degree
\(d\le8\) is divisible by \(Q\). Its degree-six kernel is exactly
\(Q S_3\), of dimension twenty. It contains no proper sextic pair.
