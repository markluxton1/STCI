# Exact correction at shared singularities

Provisional extension to the nonprimitive branch, for independent review.
The primitive argument in [the polar length note](01-polars.md)
does not require this extension.

Let \(X=V(F,G)\) be an actual proper homogeneous pair of degrees
\(a,b\) whose sole reduced support is a smooth rational quartic \(C\)
over an algebraically closed field of characteristic zero. Assume
\(F\) has generic order one along \(C\), and \(m=ab/4>1\). In this
note \(a\) need not be the smaller degree. All factors of \(F\) must
contain \(C\), so \(F\) is integral. Its Jacobian scheme \(\Sigma_F\)
has proper intersection with \(G\), since it misses the generic point
of \(C\). Let \(W_F\) be the length of this section. We prove
\[
 W_F=b(a^2-7a/2+4)-\sum_{P\in C}\lambda_P.               \tag{1}
\]
The nonnegative integers \(\lambda_P\) depend only on the actual
embedded multiple curve and are positive exactly where both generators
are singular. No replacement or reduced-discriminant assumption is
needed. In particular \(W_F\) has the same value for every order-one
generator of degree \(a\) of this ideal. The analogous assertion in
another degree \(b\) uses the same \(\lambda_P\).

## Local data

At a closed point \(P\) fix completed coordinates \((t,x,y)\)
with \(C=(x,y)\). Put \(D=k[[t]]\), \(K=k((t))\),
\(A=\widehat{\mathcal O}_{X,P}\), \(J=(x,y)A\).
Then \(A\) is finite free over \(D\), of rank \(m\), and
\(A_K=K[x]/x^m\) after choosing \(x\) adapted to the saturated first
layer. More precisely, put \(V_i=A\cap J_K^i\) and choose \(x\)
generating \(V_1/V_2\), choosing \(y\) with zero image there. This is
possible by the surjection from the ambient conormal and an invertible
linear coordinate change over \(D\). Then \(y=\phi(t,x)\) in \(A_K\)
where \(\phi\) starts in order at least two in \(x\). In the following
\(d_i\) is the multiplicity at \(P\) of the zero divisor of
\((V_1/V_2)^i\to V_i/V_{i+1}\). Thus the lattice of leading coefficients
of \(V_i\) in \(x^i\) is \(t^{-d_i}D\), with \(d_0=d_1=0\).
Write \(d_{\rm top}=d_{m-1}\).

These are the saturated layers and complementary products of
[the curvilinear filtration argument](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/normal-geometry/curvilinear_genus_and_defects.md).
In particular \(d_i+d_{m-1-i}=d_{\rm top}\). This also follows locally
by using \(D\)-linear Gorenstein duality on \(A\) to pair complementary
layers. The annihilator of \(V_i\) is \(V_{m-i}\) generically and hence
integrally by saturation. Restrictions of the perfect pairing to a
saturated lattice realize all its linear functionals since its
quotient is free. This gives the perfect complementary layer pairings.

Put \(S=\operatorname{Ann}_A(J)=V_{m-1}\), \(B=A/S\). The ideal \(S\)
is free of rank one over \(D\). The relative Jacobian
\(F_xG_y-F_yG_x\) generates \(S\). Indeed both the generic and special
Artin fibers have length \(m\), so their complete-intersection
Jacobians generate their socles in characteristic zero. The generic
statement puts the determinant in \(S\) by torsion freeness, and
nonvanishing on the special fiber gives generation. See
[the relative Jacobian proof](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/actual_pair_top_socle_and_colength.md#3-the-relative-jacobian-generates-the-actual-socle).
This step needs only the actual supported pair and finite freeness.
In particular the gradient ideal of \(F\) on \(A\) contains \(S\).

## Passing to the penultimate curve

Let \(e_F(P)\) denote the zero multiplicity at \(P\) of the first
normal equation of \(F\) as a section of the saturated conormal kernel,
and let \(w_F(P)\) denote the colength in \(A\) of
\((F_x,F_y,F_t)\). The order of \(F_y(t,0,0)\) is \(e_F(P)\), by
the chosen conormal frame. The formal chain rule applied to
\(F(t,x,\phi(t,x))=0\bmod x^m\) gives in \(B_K=K[x]/x^{m-1}\)
\[
 F_x=-F_y\phi_x,\qquad F_t=-F_y\phi_t .
\]
The full gradient ideal in \(B\) is therefore \(F_yU\) where
\[
 U=B+B\phi_x+B\phi_t \subset B_K.
\]
Here coefficients of \(\phi\) are Laurent series and the formal
derivatives are taken before reducing modulo \(x^{m-1}\).
Multiplication by \(F_y\) is generically invertible with determinant
of valuation \((m-1)e_F(P)\). Since the ideal contains \(S\) in \(A\),
\[
 w_F(P)=(m-1)e_F(P)-\operatorname{length}_D(U/B).
                                                               \tag{2}
\]
In particular for two order-one generators \(F,K'\) of the same
ideal, even of different degrees,
\[
 w_F(P)-w_{K'}(P)=(m-1)(e_F(P)-e_{K'}(P)).
\]
The ratios encode the actual graph on the penultimate scheme. Their
finite lattice correction in (2) survives arbitrary singularities at
the closed point.

The derivative \(\partial_x\) on \(K[x]/x^m\) with values in
\(K[x]/x^{m-1}\) restricts to an injective \(D\)-linear map
\(J\to U\). Indeed it is generically an isomorphism of those
\(m-1\) dimensional spaces after restricting the source to \(J_K\),
and the chain rule gives the containment. The determinant of the
image lattice versus \(B\) has valuation
\(-\sum_{i=1}^{m-1}d_i+\sum_{i=0}^{m-2}d_i=-d_{\rm top}\).
This follows by differentiating an adapted basis with leading terms
\(t^{-d_i}x^i\). Each \(i\) is a unit in \(D\). Hence
\[
 \lambda_P:=\operatorname{length}_D(U/\partial_x J)
   =\operatorname{length}_D(U/B)-d_{\rm top}.             \tag{3}
\]
The equality with \((m-1)e_F(P)-w_F(P)-d_{\rm top}\) shows independence
of the adapted coordinates. The expression through \(U\) also makes
independence of the generator choice clear.

For a lower bound, take the derivative with respect to \(t\) of the
same adapted element in \(V_i\). After reduction to \(B_K\), this
derivative belongs to \(U\) by the chain rule. If \(d_i>0\) and
\(i\le m-2\), its leading coefficient is
\(-d_i t^{-d_i-1}\) in degree \(i\), whereas the leading lattice of
\(\partial_x J\) in degree \(i\) is \(t^{-d_{i+1}}D\).
Filtering both lattices by \(x\)-order gives
\[
 \lambda_P\ \ge\
 \#\{1\le i\le m-2:\ d_i=d_{i+1}>0\}.                    \tag{4}
\]
At every nonprimitive point \(d_{\rm top}>0\), and
\(d_{m-2}=d_{\rm top}\) by complementary duality. At every primitive
point \(A=D[x]/x^m\) in these adapted coordinates, so \(U=\partial_x
J=B\). To see the support directly, if \(d_{\rm top}=0\), all
the \(d_i\) vanish by monotonicity. Subtracting leading coefficients
successively gives \(A=D[x]/x^m\) and an ambient smooth equation.
Thus (4) and (3) prove the asserted positivity criterion.

## Summing and comparing with the reduced common divisor case

Globally write the first saturated layer as
\(\mathcal O_{\mathbf P^1}(-\ell)\). Its conormal kernel has degree
\(\ell-14\), so \(\sum_P e_F(P)=4a-14+\ell\).
The CI socle identity gives
\(\sum_P d_{\rm top}(P)=(m-1)\ell-4(a+b)+14\).
Indeed finite duality gives \(S=\omega_C\otimes\omega_X^{-1}|_C\)
globally, and the saturated top layer is \(S\).
Summing (2) and (3) now gives (1) using \(4m=ab\).

If \(a\le b\) and the common first-normal divisor is reduced, take
the [general normal replacement and RG1](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/normal_carrier_divisor_geometry.md#reduced-common-first-normal-divisor-a-uniform-marked-ade-and-rank-test).
At a shared point its equation is \(K'=tu-v^r\) in marked
coordinates and the ideal is \((K',u^{m/r})\) with \(1<r<m\).
Thus \(e_{K'}=1\), \(w_{K'}=r-1\),
\(d_i=\lfloor i/r\rfloor\), and (2) and (3) give
\[
 \lambda_P=(r-1)(m/r-1).
\]
Here (4) is sharp. In particular a multiple first-normal zero of the
smaller equation costs the same local correction as a simple one at
a fixed marked type.

## Scope

Formula (1) is complementary to the upper bound (1) in the
[primitive note](01-polars.md). For example, at an integral
order-one carrier of degree \(a\), with \(d=a-1\) and normalized
sectional genus \(g\), one has
\[
 \sum_P\lambda_P\ \ge\
 b(a^2-7a/2+4)-\max\{d^3,\ b(d^2-d-2g)+(d+2g)^2/d\}.
\]
That lower bound can be negative. The remaining global question is
how large the local losses can be on one actual pair, with that same
sectional genus. The formulas do not apply to a carrier singular along
all of \(C\), where the Jacobian cut is improper.
