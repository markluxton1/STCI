# Contact bounds that force a second label and an explicit adjoint

**Scope.** Work over an algebraically closed field of characteristic zero.
Let \(Y=V(F_a,G_b)\subset\mathbf P^3\) be a proper homogeneous CI with
entire cycle of translated rational quartics, distinct Chow factors
\([1:u_i:v_i]\) and positive integral weights \(n_i\). Use normalized
affine marks only for the local calculations, and \(m=ab/4=\sum n_i\).
The [normal-direction contact balance](normal_direction_contact_cost.md#signed-contact-balance-in-arbitrary-normal-orders)
and the [first-normal slope bound](../residuals/blowup_residual_geometry.md#7-computable-order-one-corollary-the-first-normal-gcd-supplies-the-slope)
already control the exceptional intersection and its residual weight.
We keep the smooth contact refinement and equation-only sufficient test,
and construct an actual adjoint whenever both opposite labels occur.
By [Djaljapayan's preprint, Theorem 1.1](https://arxiv.org/abs/2612.26121),
a singleton has smaller generator degree at least five; this is
not a bound on multiple-support degrees.

## Smoothness at both ends determines the contact of any pair

Suppose \(F\) is smooth along one orbit \(C=C_{u,v}\), with weight
\(n\). The local divisor decomposition on the smooth neighborhood
of \(C\) and \(\deg N_{C/F}=14-4a\) give
\[
 4b=(14-4a)n+\sum_{j\ne C}c_j n_j.
 \tag{1}
\]
Here \(c_j=6+\mathbf1_{u_j=u}
+\mathbf1_{v_j^2/u_j^3=v^2/u^3}\) is the known length of the
intersection with \(C\), by the two local normal equations at each
endpoint. The maximal eight occurs only at the opposite label
\([1:u:-v]\). Consequently
\[
 n\le\frac{(a-2)b}{2a-3},
\]
and equality requires every remaining label to be opposite. This
also follows directly from the existing signed balance with \(r=1\)
and the smooth first-row degree. Its use here is to identify the
remaining components, not to strengthen the scalar bound.

Now assume \(F\) is smooth at both endpoints (possibly singular
at other points of the support). For every pair of distinct
translates in \(F\) the contact is the same number
\[
 c=6+\mathbf1_{F_y(p_0)\ne0}+\mathbf1_{F_x(p_\infty)\ne0}.
 \tag{2}
\]
Indeed in \(z=1\) the coefficient of \(t^3\) in the substitution
\(F(1,t,ut^3,vt^4)\) fixes \(u\) if \(F_y(p_0)\ne0\).
Otherwise \(F_w(p_0)\ne0\) by endpoint smoothness and tangency to
the common \(x\) line. For a given \(u\), the coefficient of \(t^4\)
then fixes \(v\), so two distinct branches cannot have that same
\(u\). The other endpoint uses \(w=1\) and coordinates
\(y,v^2/u^3,v^3/u^4\) in reverse, with \(F_x(p_\infty)\) the
corresponding derivative. This proves (2), without assuming
smoothness at intermediate points.

Hence every branch along which \(F\) is smooth everywhere has the
same weight
\[
 n_{\rm sm}=\frac{cm-4b}{4a+c-14}.
 \tag{3}
\]
If \(c=8\) the endpoint conditions already leave at most an opposite
pair. The singularity scheme \(\Gamma=Y\cap\operatorname{Sing}F\)
is finite since every branch meets the smooth endpoints. Its
points in the torus can be grouped by the invariant coordinate
pair \((u_i,v_i)\). Let \(l\) count the resulting distinct singular
orbits. For a point in such a group read the local weight \(n_i\)
by the length of the transverse cut \(x=(x(p)/z(p))z\) there:
its order on the reduced smooth branch is one, and the pure CI
length equals its generic weight. This calculates the number of
labels before locating the other orbits:
\[
 N=l+\frac{m-\sum_{\rm sing}n_i}{n_{\rm sm}}.
\]
All allowed generator degrees satisfy \(a,b\ge3\); a surface of
degree below three containing a quartic would have to be its
unique supporting quadric, which cannot cut the entire cycle
with the mate (diagonal divisor versus all curves of type \((1,3)\)).
Thus (3) has positive numerator and denominator. If its value is
not integral, every branch must encounter a singularity of \(F\).
The formula then simply counts the singular branches.

## Slope bounds and a gradient-only sufficient test

In arbitrary positive normal orders \(r,s\) along one branch,
neither generator can have its supporting smooth quadric as a
factor: the other would cut a nonzero diagonal divisor on the
quadric supported wholly on translates of the same ruling class
\((1,3)\), impossible. Restriction to the quadric therefore gives
\(a\ge3r,b\ge3s\). Use
\(A_0=4(as+br)-14rs,\ M=m-rs,\ u_E\) for the direction
degree plus vertical weight of the actual strict-transform
intersection in the exceptional divisor. The cited signed balance is
\[
 n_{\rm opp}-n_6=A_0-7M+u_E .
\]
If every common horizontal root has direction-to-base slope at
least \(\rho\ge0\), its actual strict-intersection weights give
\(u_E\ge\rho(n-rs)\). The previous scalar bound
\(m-n\ge (A_0+(\rho-7)M)/(1+\rho)\) follows. In addition any
certified lower bound \(n\ge n_0\ge rs\) gives a signed estimate
\[
 n_{\rm opp}\ge A_0-7M+\rho(n_0-rs)+n_6.
 \tag{4}
\]
If the right side without \(n_6\) reaches \(m-n_0>0\) then the
rest of the cycle is precisely the opposite label, with equality.
For example a shared generic tangent direction gives \(n_0=rs+1\)
by the plane blowup intersection formula. If no common horizontal
root occurs then \(n=rs<m\), by \(a\ge3r,b\ge3s\). These are
conditional tests of actual first-row overlap, not arbitrary
embedded thickenings.

When \(\Gamma=V(F,G,\nabla F)\) is finite of length \(g\),
every orbit has generic normal order \(r=1\) and its first-normal
row has common-zero degree \(g_C\le g\) by inclusion of the restricted
gradient scheme. The [first-normal slope bound](../residuals/blowup_residual_geometry.md#7-computable-order-one-corollary-the-first-normal-gcd-supplies-the-slope)
for singleton support, using \(\rho=4a-7-g_C\), reads
\[
 0\ge b(4a^2-14a+16)-(ab-4s)g_C.
\]
Since \(s\ge1\), the equations alone imply the sufficient condition
\[
 \boxed{g<\frac{b(4a^2-14a+16)}{ab-4}\quad\Longrightarrow\quad N>1.}
 \tag{5}
\]
Either generator can be used. One may sharpen \(g\) to the length
of \(V((F,G):J,\nabla F)\), where \(J=F_xG_y-F_yG_x\): by
[Jacobian radical recognition](../equations/jacobian_radical_support.md)
the colon is the radical on the whole translated-support locus,
so the gradient scheme on the reduced branch is still included.
These tests are inconclusive when the singularity length is large.
They are consequences of the established slope inequality, not an
independent normal-order obstruction.

## A determinant constructs an adjoint from the opposite pair

Suppose both labels \([1:u:v]\) and \([1:u:-v]\) occur. Diagonally
rescale to \(C_\pm=C_{1,\pm1}\), set \(U_3=z^2y-x^3,V_3=y^3-xw^2\).
The [opposite-pair linkage](../../results/opposite_sign_quartic_union_canonical_module.md)
gives \(V(U_3,V_3)=C_+\cup C_-\cup V(x,y)\) as a reduced CI of
degree nine. The cubics are coprime; the reduced components exhaust
the degree and unmixedness excludes embedded components.
Therefore the degreewise expressions
\[
 \binom{xF}{yG}=
 \begin{pmatrix}P&R\\ S&T\end{pmatrix}
 \binom{U_3}{V_3},\qquad
 H=PT-RS\pmod{(F,G)}
 \tag{6}
\]
exist, with the two rows of coefficient degrees \(a-2,b-2\).
Then \(H\) is a nonzero logarithmic adjoint of degree \(a+b-4\),
including for repeated primary structures. The adjugate identity
gives \(U_3H=V_3H=0\) in the actual CI ring, hence zero at all
other generic points. At either selected generic branch \(x,y\)
are units and \(U_3,V_3\) are normal parameters. The change
of regular sequences (the [residue transformation law,
Cattani–Dickenstein–Sturmfels, (0.6)](https://arxiv.org/pdf/alg-geom/9404011);
equivalently the determinant comparison of Koszul complexes in
[An explicit self-duality, Lemma 2.1](https://arxiv.org/pdf/2111.06848))
maps the adjunction differential for these parameters into the
actual CI via this determinant. In the chart \(z=1\) its branch
tuple is
\[
 \frac{xy\,dt}{(U_3)_y(V_3)_w-(U_3)_w(V_3)_y}
   =\frac{xy\,dt}{-2xw}
   =\mp\tfrac12\,dt/t\quad\text{on }C_\pm.
\]
The residues cancel at both endpoints and neither vanishes.
Purity extends the identity. The normalization is the common
frame of the original ordered pair (no branchwise independent
scaling). In particular the two weights need not be known to
construct (6); the normalized coefficients \(b_\pm\) in the
balanced space are inversely proportional to their weights,
with opposite signs.

**Actual quartic–quintic.** Take the [known pair](../../results/quartic_quintic_nonzero_first_moment.md)
\(F=zU_3-wV_3+x^2y^2-z^2w^2\),
\(G=(x^2+yw)U_3+(y^2+zx)V_3\). Given just the whole translated
support and \(m=5\), start at \(C_-\). On it in \(z=1\) the
\(y,w\) derivatives of \(F\) are \(3t^{10}+2t^5+1,\,
2t^4(t^5+1)\), with no common zero. At infinity \(F_x=1\);
at zero \(F_y=1\). So \(F\) is smooth along this orbit and
\(c=8\) in (2). Equation (1) yields \(20=-2n+8(5-n)\), hence
\(n=2\) and the only possible residual branch \(C_+\) has
weight three. Equivalently \(r=s=1\), \(\rho=9\), \(A_0=22\),
\(M=4\), and the shared first direction gives \(n_0=2\); the
signed test (4) forces at least three opposite copies.
For the actual determinant use
\(xF=(xz-y^2)U_3+(z^2-xw)V_3\) and the displayed \(yG\).
Then \(H=-y(yV_3+wU_3)\). Direct reduction in the actual CI
gives
\[
 H\ne0,\qquad J=-4(zw+5xy)H=20Q_{-1/5}H
 \quad(Q_T=Tzw-xy).
\]
Thus \(20H\) is the unique normalized adjoint for the ordinary
zero \(-1/5\). This is a nonzero nilpotent-supported class
(vanishing on both reduced branches); reducing the ideal would
lose it. The polynomial reduction and nonzero remainder were
also replayed independently of the geometry.

## Reading sufficient conditions from the endpoint means

The [marked Jacobian support test](marked_character_and_residual_tests.md)
already counts labels by the span of \(J\) under the two orbit
invariants \(X=xy/(zw),L=x^4/(z^3w)\); the dimension equals the
number of distinct labels and its spectral-only subspan counts
distinct \(q_i\). The corresponding log-zero counts are
\(N-1\), with \(r-1\) ordinary and \(N-r\) exceptional.
The following small sufficient test uses already established
endpoint traces, not a stronger support classification.

Over \(k[\epsilon]/(\epsilon^2)\), take the finite flat plane
algebras \(R_0\) at \(z=1,w=\epsilon\) and \(R_\infty\) at
\(w=1,z=\epsilon\) by substituting in both equations. Define
\[
 \lambda=\frac{[\epsilon]\operatorname{Tr}_{R_0}(xy)}{ab},
 \quad \mu=\frac{[\epsilon]\operatorname{Tr}_{R_0}(x^4)}{ab},
 \quad \nu=\frac{[\epsilon]\operatorname{Tr}_{R_\infty}(y^4)}{ab}.
\]
The generic projection has four sheets per curve, each of length
\(n_i\), so trace specialization makes these the mass-weighted
means of \(X,L,R'=y^4/(zw^3)\), respectively. On any single orbit
\(LR'=X^4\), with none zero. Hence
\[
 \mu\nu\ne\lambda^4\ \text{or}\ \lambda\mu\nu=0
                  \quad\Longrightarrow\quad N>1 .
\]
If the test is inconclusive, a singleton must have
\((u,v)=(\lambda/\mu,1/\mu)\); one can substitute it into both
equations. The scalar identity alone has no converse. Centering
the corresponding invariant tuples produces actual degree-\(d\)
classes \(J(X-\lambda)/(4zw),J(L-\mu)/(4zw),J(R'-\nu)/(4zw)\),
by the balanced residue criterion; the first two already detect
every nonsingleton since \((X,L)\) separates labels. In the
quartic–quintic control the three means equal \(1/5\), so the
sufficient test succeeds.

**Scope and source disposition.** STCI-forcing-logarithmic-adjoints.md:
the signed blowup and slope budgets and Jacobian rank support
recognition remain in their prior owners. The distinct additions
are common smooth endpoint contact (and orbit count), the signed
saturation test, the finite gradient-only sufficient bound, the
actual opposite-pair determinant and controlled computation,
and the centered means corollary. Equations (5) and (6) use the
full CI and do not give a nonzero adjoint in every pair. High
singularity length and low direction degree are precisely where
the present sufficient tests leave singleton support open.
