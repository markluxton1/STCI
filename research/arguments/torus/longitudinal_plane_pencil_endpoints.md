# Endpoint collapse and traces in the longitudinal plane pencil

A complete intersection disjoint from the axis of a plane pencil gives a
moving configuration of \(ab\) points in affine planes. For the pencil through
\(V(x_0,x_3)\), collapse of the whole configuration at each end forces its
weighted sum to vanish throughout the pencil. The individual coordinate traces
express this condition on the defining equations. The mixed trace records the
spectral first moment on the locus of entire translated cycles.

## The affine planes and their moving configurations

Work over an algebraically closed field of characteristic zero. Put
\(S=k[x_0,x_1,x_2,x_3]\), let \(F,G\) be forms of positive degrees \(a,b\), and
write \(Z=V(F,G)\). The axis is \(L=V(x_0,x_3)\), and the origin line is
\(L'=V(x_1,x_2)\). Over \([s:t]\in B=\mathbf P^1\), the plane is
\(H_{[s:t]}=V(sx_3-tx_0)\). The incidence variety of all these planes is the
projective bundle of lines in \(\mathcal O_B(-1)\oplus\mathcal O_B^{\oplus2}\).
Locally one can write its fiber coordinates as
\([r:u:v]\mapsto[sr:u:v:tr]\). The common line \(r=0\) forms the product
\(B\times L\) inside this bundle.

Removing \(B\times L\) gives the total space of \(\mathcal O_B(1)^{\oplus 2}\).
For example, over \(x_0\ne0\) the affine coordinates in a fiber are
\((x_1/x_0,x_2/x_0)\). Over \(x_3\ne0\) they are divided by \(x_3/x_0\).
Their origin is the point where the plane meets \(L'\).

Assume \(Z\cap L=\varnothing\). Equivalently, the binary restrictions of
\(F,G\) to \(L\) have no common zero. These restrictions also force a proper
intersection. In each plane the restrictions of \(F,G\) have no common curve,
since every projective plane curve meets the line \(L\). Thus
\(Z\to B\) is a finite flat multisection of degree \(N=ab\). Its fiber at
\([s:t]\) is the length-\(N\) scheme \(V(F,G,sx_3-tx_0)\). Freeness of the
graded algebra below gives the flatness; Bézout gives the fiber length. The
points can branch or be repeated. On the fixed quartic
\(C=[h^4:h^3k:hk^3:k^4]\), the projection is \([h:k]\mapsto[h^4:k^4]\).

The **endpoint conditions** say that the fiber at \([1:0]\) is supported at
\(p_0=[1:0:0:0]\) and the fiber at \([0:1]\) at
\(p_\infty=[0:0:0:1]\). They specify the supports and lengths of these fibers.
Each condition alone rules out a point of \(Z\) on \(L\). A global section
contained in \(Z\) must take the value zero in both endpoint fibers of
\(\mathcal O_B(1)^{\oplus2}\), so its image is the zero section \(L'\).

## What the two collapses force

In a fiber with affine origin, write its points as \((u_j,v_j)\) with local
lengths \(m_j\). The weighted sum \(\sum_j m_j(u_j,v_j)\) transforms by the
same transition rule as the individual vectors. Its coordinates are the
traces of multiplication by the two affine coordinates in the finite fiber
algebra. In a local Artin factor, multiplication by a function has the
function's value at the supporting point as its sole eigenvalue, repeated
according to the length of that factor. The traces therefore give a regular
section of \(\mathcal O_B(1)^{\oplus2}\) even through ramification and
nonreduced fibers.

The two endpoint collapses make this sum vanish at two distinct base points.
A section of \(\mathcal O_B(1)^{\oplus2}\) with these two zeros vanishes
identically. In homogeneous notation, if \(\mu_h\) denotes multiplication
by \(h\), then
\[
  \operatorname{Tr}(\mu_{x_1})=\operatorname{Tr}(\mu_{x_2})=0.
\]
If either trace is \(c_0x_0+c_3x_3\), a nonzero \(c_0\) rules out collapse
at \(p_0\), and a nonzero \(c_3\) rules it out at \(p_\infty\). A zero sum
permits several points with cancelling coordinates. For an entire cycle of
translated quartics, the four values over a generic parameter on each
translate already sum to zero in each coordinate.

## From the equations to the endpoint tests

Let \(A=k[x_0,x_3]\) and \(R=S/(F,G)\). Since \(R\) is a complete
intersection and \(R/(x_0,x_3)\) has finite length, \(x_0,x_3\) form a
regular sequence on \(R\). The binary quotient has Hilbert series
\[
  (1+q+\cdots+q^{a-1})(1+q+\cdots+q^{b-1}).
\]
Lift a homogeneous basis of this quotient to \(R\). The lifts generate over
\(A\) by graded Nakayama, and the regular sequence gives the same Hilbert
series as the free \(A\)-module on these lifts. Hence they are an \(A\)-basis
of rank \(N\). Localizing at \(x_0\) or \(x_3\) and taking degree zero
trivializes the finite algebra over the corresponding affine chart of \(B\).

For a linear form \(\ell\) set \(P_\ell(T)=\det(TI-\mu_\ell)\). The exact
endpoint tests are
\[
 P_{x_1}(T)\equiv P_{x_2}(T)\equiv T^N\pmod{x_0x_3}.
\]
Specializing at either end tests that both affine coordinates have only zero
eigenvalues there. Each coefficient of \(T^{N-j}\) is homogeneous of degree
\(j\) in the base coordinates. Its vanishing at both ends is equivalent to
divisibility by \(x_0x_3\). For \(j=1\) this recovers the two trace identities.

To construct the matrices, multiply the lifted basis elements by \(x_1\) or
\(x_2\) and express the results using the degree-\(d\) Koszul sequence
\[
  0\to S_{d-a-b}\xrightarrow{(-G,F)}S_{d-a}\oplus S_{d-b}
  \xrightarrow{(F,G)} S_d\to R_d\to0.
\]
The basis degrees are at most \(a+b-2\), so the products use this sequence
only in degrees \(d\le a+b-1\). The two arrows are linear in the coefficients
of the pair, and the cokernels have constant rank on the open set of pairs
whose binary restrictions are coprime. The characteristic coefficients are
basis-independent regular functions on that open set. Thus the endpoint
congruences also give equations on the open set of candidate pairs through
\(C\), obtained by restricting to \((I_C)_a\times(I_C)_b\).

## The mixed trace and the spectral moment

The endpoint conditions force \(\operatorname{Tr}(\mu_{x_1x_2})\) to vanish
at both ends. This trace is quadratic in \(x_0,x_3\), so it can retain a term
\(c x_0x_3\). For \(N\ge2\) and with the individual traces zero, the coefficient
of \(\alpha\beta T^{N-2}\) in \(P_{\alpha x_1+\beta x_2}(T)\) is
\(-\operatorname{Tr}(\mu_{x_1x_2})\).

If the entire cycle consists of translates with generic multiplicities
\(n_i\) and marks \(q_i=x_1x_2/(x_0x_3)\), each translate contributes four
points with weight \(n_i\) over the generic parameter. Hence
\[
 \operatorname{Tr}(\mu_{x_1x_2})=4x_0x_3\sum_i n_iq_i=4x_0x_3M_1.
\]
This recovers the [spectral trace identity](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets).
The [actual quartic–quintic pair](../../results/quartic_quintic_nonzero_first_moment.md#statement)
has the two endpoint collapses and \(M_1=1\). It realizes the mixed coefficient
that the two boundary values permit.

Even through \(C\), the endpoint tests permit residual support. For example,
\[
 F=x_0x_3-x_1x_2,\qquad
 G=x_1^4+x_2^4-x_0x_3(x_0^2+x_3^2).
\]
Both endpoint algebras have ideal \((uv,u^4+v^4)\) in affine coordinates and
length eight at the origin. On the Segre quadric
\((x_0,x_1,x_2,x_3)=(AS,AT,BS,BT)\), the restriction of \(G\) is
\((AT^3-BS^3)(A^3T-B^3S)\). The two factors cut out \(C\) and its image under
exchange of \(x_1,x_2\). The projection retains the centered configurations
and both endpoint collapses of this union.

A question for continuation is what the **interior** configurations reveal
about the pair through \(C\) once the endpoint congruences are imposed. The
boundary gives support and trace conditions. The two equations still have to
cut the fibers simultaneously as \(F(sr,u,v,tr)\) and \(G(sr,u,v,tr)\).
The [plane-family criterion](plane_pencil_equation_bundles.md#3-the-generator-bundles-local-plane-ci-versus-global-projective-ci)
describes the obstruction to choosing one global pair from a prescribed
family of plane ideals.
