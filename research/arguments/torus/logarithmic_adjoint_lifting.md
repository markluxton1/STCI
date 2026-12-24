# Homogeneous logarithmic adjoints at ordinary and exceptional zeros

Work over an algebraically closed field of characteristic zero. Let
\(Y=V(F_a,G_b)\subset\mathbf P^3\) be a proper homogeneous CI with entire
cycle of translated quartics \(\sum_i n_i[C_i]\), distinct Chow marks
\([1:u_i:v_i]\), \(u_iv_i\ne0\), and \(m=\sum_i n_i=ab/4\).
In coordinates \([z:x:y:w]\) write
\[
 A=xy,\ B=zw,\ D=z^3w,\ Q_T=TB-A,\ L_{S,T}=z^2Q_T-Sx^4,
 \quad J=F_xG_y-F_yG_x,\quad d=a+b-4.
\]
Use \(q_i=u_i/v_i\) and \(h_i=1/v_i\) in this pencil chart,
\(R=k[z,x,y,w]/(F,G)\), and \(N\) distinct labels. The [marked
Jacobian decomposition](marked_character_and_residual_tests.md#exact-incidence-on-the-jacobian-span)
gives \(J=\sum_iJ_i\) in degree \(d+2\). Under CI adjunction \(J_i\)
represents the tuple \(4n_i B\,dt/t\) on its normalization and zero on
the others. This uses the [finite CI trace and endpoint determinant comparison](embedded_jacobian_endpoint_cuts.md#2-one-fixed-socle-line-controls-the-entire-motion),
not reduction of the scheme. In the common adjunction frame the balanced tuples
\[
 U=\{b\in k^N:\sum_i n_i b_i=0\},\qquad
 H(b)\in R_d,\qquad BH(b)=\sum_i b_iJ_i
\tag{1}
\]
are actual homogeneous adjoints. [Rosenlicht's criterion](https://doi.org/10.1007/s11565-024-00495-8)
makes the simple-pole tuple \((4n_i b_i\,dt/t)_i\) a section of the
reduced dualizing sheaf exactly at this balance; finite closed-immersion
duality gives its inclusion in \(\omega_Y\). These classes are
annihilated by the nilradical of \(R\). Their existence and dimension
\(N-1\), and the degree drops for the plane \(z=w\), already belong
to the cited owner.

Here we retain the actual multiplication identity in the quartic net,
its first-order replacement at an occupied quadric, and a separate
plane cut. We use the [pencil's marked test curve](marked_pencil_test_curves.md)
with finite poles \(q_i+Sh_i\) and compensating pole at infinity, not
the enlarged boundary that includes zero with zero residue. The zero
test concerns differentiation in the \(T\) direction, not a zero of
the absolute two-variable differential.

## The occupied-direction lift

The relative differential of
\(\mathcal P(S,T)=\prod_i(T-q_i-Sh_i)^{n_i}\) vanishes at a finite
unused member precisely when \(L_{S,T} H=z^2J\) for some \(H\in R_d\).
Indeed multiplication is injective since the member misses the generic
points of all branches; division there prescribes
\(b_i=1/(T-q_i-Sh_i)\). This quotient descends exactly by (1).
At \(S=0\) this is the ordinary quadric criterion \(Q_TH=J\),
as also follows by the known [endpoint residue test](quadric_pencil_endpoint_residues.md).

For a cluster \(I_c=\{i:q_i=c\}\), write \(J_c=\sum_{i\in I_c}J_i\)
and \(K_\xi=\xi D-x^4\). The exceptional differential in
\(T=c+S\xi\) is \(\omega_c=\sum_{i\in I_c}n_i\,d\xi/(\xi-h_i)\).
For a direction away from these poles,
\[
 \boxed{\omega_c(\xi)=0\quad\Longleftrightarrow\quad
 Q_cH=0,\qquad K_\xi H=z^2J_c\quad\text{for some }H\in R_d.}
 \tag{2}
\]
Off the cluster the first identity forces zero at generic points; on
the cluster the second multiplies by a generic unit and fixes
\(H\) to the socle tuple with \(b_i=1/(\xi-h_i)\). The balance criterion
and purity prove both directions and uniqueness in the graded CI ring.
No curvilinearity is assumed. The entire primary structure need not
lie on \(Q_c\). With \(\mathcal C\) the set of distinct \(q\)'s,
\[
 B^{|\mathcal C|-1}J_c=J
 \prod_{e\in\mathcal C\setminus\{c\}}\frac{A-eB}{c-e}.
\]
This is interpolation on the Jacobian span; \(B\) is regular on \(R\).
On \(Q_c\), \(K_\xi=(x/c)(\xi z^2y-cx^3)\) modulo \(Q_c\);
the latter cubic pencil can therefore replace the directional quartic
when multiplied by a class annihilated by \(Q_c\).

The same test uses the full \(J\) without selecting the cluster.
In \(R[\epsilon]/(\epsilon^2)\) the equivalent condition is the
existence of \(H_0\ne0,H_1\) in the balanced adjoint subspace (1) with
\[
 \boxed{(z^2Q_c+\epsilon K_\xi)(H_0+\epsilon H_1)
                  =\epsilon z^2J.}
 \tag{3}
\]
At order zero \(H_0\) is supported on the cluster. At order one
\(Q_cH_1\) vanishes at its generic points, and the restriction is
precisely (2). Conversely take that \(H_0\) and prescribe the
coefficients of \(H_1\) off the cluster to be \(1/(c-q_i)\). The free
coefficients inside the cluster can make their weighted sum zero since
\(m_c=\sum_{I_c}n_i\ne0\). Purity extends the resulting identity.
One could instead require \(H_0,H_1\) to be annihilated by the
nilradical in degree \(d\); the same generic argument forces the tuple
of \(H_0\). An unrestricted first correction in \(R_d\) is **not**
covered by the reverse implication on a nonreduced CI.

A common determinant describes the zeros in the test plane. Let
\(W=\{\sum_i z^2b_iJ_i:b\in k^N\}\subset R_{d+4}\). Multiplication
by \(L_{S,T}\) maps the space (1) to \(W/k z^2J\). This is a square
map described by the diagonal entries \(\ell_i=T-q_i-Sh_i\) from
the weighted hyperplane \(U\) to the quotient by constants. Its
determinant, up to a fixed nonzero factor, is
\[
 \Delta(S,T)=\sum_i n_i\prod_{j\ne i}\ell_j
       =\frac{\partial_T\mathcal P}{\prod_i\ell_i^{n_i-1}} .
 \tag{4}
\]
This is, up to scale, the same determinant as the existing
[weighted compression](marked_character_and_residual_tests.md#the-logarithmic-zero-divisor-as-a-compression-of-the-actual-adjoint-space);
the additional comparison here is its actual degreewise net multiplication
and normalized lifting property (3). Expand the bordered diagonal matrix
with constants column and weights row. At \((0,c)\) the kernel has dimension \(|I_c|-1\), the balanced
tuples supported in the cluster. In \(T=c+S\xi\) the initial term is
\[
 S^{|I_c|-1}\prod_{j\notin I_c}(c-q_j)
       \sum_{i\in I_c} n_i\prod_{j\in I_c\setminus\{i\}}(\xi-h_j).
\]
The proper transform of the polar curve cuts out the exceptional
zeros with multiplicities. Its initial polynomial has nonzero
leading coefficient in \(\xi\), hence no zero at the attaching
point at infinity. When all marks collide after forgetting the
auxiliary anchor the old pencil component contracts.

The zeros generate the balanced space, including multiplicities.
For a zero of order \(k\) use the reciprocal powers up to \(k\),
on all marks for ordinary zeros and on the cluster for exceptional
zeros. Differentiation of the residue sum gives their balance.
For \(l\) distinct poles, their total number is \(l-1\). A linear
combination vanishing at all \(l\) poles, viewed as a rational
function of the pole coordinate, has denominator of degree \(l-1\)
and numerator of degree at most \(l-2\); hence it vanishes and every
partial-fraction coefficient vanishes. The ordinary space has
coefficients constant within a cluster, and each exceptional space
has sum zero inside its cluster. Their direct sum gives \(U\), by
\(m_c\ne0\). This is a basis on the expanded pencil, not an
independent test that a given tuple can be realized by a CI.

## An independent endpoint plane degree test

On \(x=z\) in \(w=1\) use coordinates \(Z=z/w,Y'=y/w\).
Set \(f=F(Z,Z,Y',1),g=G(Z,Z,Y',1)\) and
\[
 C=k[Z,Y']/(f,g),\qquad j=f_Zg_{Y'}-f_{Y'}g_Z,\qquad e=a+b-2 .
\]
The cut misses \(w=0\): on each quartic it meets only the opposite
endpoint (order three) and the point at \(t=1\) (order one). The local
lengths are \(3m\) at the endpoint \((0,0)\) and \(n_i\)
at \((h_i,q_i)\), by proper intersection of the pure CI. The top
forms of \(f,g\) are coprime. The degree filtration has
\(\dim C_{\le e-1}=ab-1\) and \(C_{\le e}=C\) by the binary
homogeneous CI Hilbert series: the top-form quotient surjects onto
the associated graded algebra with equal length. Prescribe a class
on the product of local Artin factors, zero on the full complement
including the endpoint:

| Direction | Selected factors | Prescribed class |
|---|---|---|
| Ordinary unused \(T\) | all \((h_i,q_i)\) | \(j/(T-Y')\) |
| Exceptional unused \(\xi\) | \(q_i=c\) | \(j/(\xi-Z)\) |

The divisions are only in selected factors, even if the parameter
is zero. By [Cattani–Dickenstein–Sturmfels, (1.18) and (4.7)](https://arxiv.org/pdf/alg-geom/9404011)
the global residue vanishes on degrees \(<e\) and
\(\operatorname{Res}(j b)=\operatorname{Tr}_C(b)\).
Euler–Jacobi has the required no-common-leading-zero hypothesis;
the characteristic-zero statement follows by descent to a finitely
generated coefficient field embedded in \(\mathbf C\).
The nonzero residue functional thus has kernel \(C_{\le e-1}\).
On the prescribed classes it evaluates to the respective reciprocal
sums with weights \(n_i\). No class has degree \(\le e-2\):
multiplication by its corresponding linear denominator would give
the selected Jacobian, with residue the nonzero sum \(m\) or \(m_c\).
Thus the minimum degree is **exactly \(e-1\) at a zero and \(e\)
otherwise** (away from poles). This plane includes a large endpoint
factor and gives a different drop than the \(z=w\) plane in the
marked Jacobian calculation.

## Whole-pencil homogeneous identity for the two boundary choices

Now denote \(\mathcal N=2(F_zG_w-F_wG_z)\), and use the *opposite*
quadric sign \(A-TB\) in this calculation only. The known
[polar map](occupied_quadric_residual_layers.md) for the distinct
spectral marks \(q_1,\ldots,q_r\) of total weights \(m_i\) has
\[
 P(T)=\prod_i(T-q_i)^{m_i},\quad R_*(T)=\prod_i(T-q_i),
 \quad R_i=R_* /(T-q_i),\quad
 L(T)=\sum_i m_i R_i,\quad K(T)=\sum_i m_i q_i R_i=TL-mR_*.
\]
The ordinary zeros of \(d\log P\) and \(d\log(P/T^m)\) are the
homogenized zeros of \(L,K\) in degree \(r-1\); neither vanishes at
a mark, they have no common zero, \(K(0)\ne0\) and \(L^h(\infty)\ne0\).
The ratio \(K/L=T-mP/P'\) is the previous polar map. A full toric
log-boundary frame \(d\log T\) instead introduces an extra forced
zero at \(T=0\) for the first form, which is not one of its ordinary
zeros. Constancy means one supporting quadric, not necessarily
one translate.

Let \(e_i\) be the meromorphic tuple \(n_j\,dt/t\) on the branches
with mark \(q_i\), zero on the others, and let
\(U_q=\{\sum_i c_i e_i:\sum m_i c_i=0\}\) denote the corresponding
degree-\(d\) classes. Write \(W_q=\bigoplus_i k Be_i\) for their
meromorphic tuples made regular in degree \(d+2\). The actual Jacobian
formulas give \(J=4\sum_i Be_i,\mathcal N=4\sum_i q_i Be_i\).
Over the pencil with coordinate \([X:Y_0]\), \(T=X/Y_0\), there is
an exact sequence
\[
 0\longrightarrow U_q\otimes\mathcal O(-1)
  \xrightarrow{Y_0A-XB} W_q\otimes\mathcal O
  \xrightarrow{\lambda_q}\mathcal O(r-1)\longrightarrow0,
 \qquad \lambda_q(Be_i)=m_i\prod_{j\ne i}(X-q_jY_0).
\tag{5}
\]
Indeed the diagonal entries \(q_iY_0-X\) have at most one zero
and even then kill no nonzero balanced vector. The last polynomials
have no common zero, the composition vanishes by balance and the
ranks give exactness. Hence \(\lambda_q(J)=4L^h\) and
\(\lambda_q(\mathcal N)=4K^h\), where superscript \(h\) denotes
homogenization. For any unused member a class of \(W_q\) is
divisible by the member exactly when its generically prescribed
quotient satisfies balance. The quotient line in (5) computes
these full cut classes; at occupied marks this assertion concerns
only the displayed subspaces, not cancellation on the full CI.

For \(r\ge2\) put
\[
 S(T)=4\sum_i (L(T)-mR_i(T))e_i\in U_q[T].
\]
The coefficients balance and the parameter degree is at most
\(r-2\) (leading coefficients cancel). The scalar identity
\((q_i-T)(L-mR_i)=q_i L-K\) now gives **one homogeneous relation
for the entire pencil**
\[
 \boxed{L(T)\mathcal N-K(T)J=(A-TB)S(T)\quad\bmod(F,G).}
 \tag{6}
\]
Each coefficient of \(S\) is a degree-\(d\) polynomial class, by
(1). This homogenizes in \([X:Y_0]\) to degree \(r-1\), in
particular at occupied members and the boundary. For \(r=1\)
it reads \(\mathcal N=q_1J\) with \(S=0\). At an unused member,
vanishing of either Jacobian class on the cut is equivalent to
the corresponding homogeneous numerator \(K^h\) or \(L^h\)
vanishing. The endpoint residue owner proves the local ratios,
while (6) retains a simultaneous polynomial lift, including
used members without dividing by their zero divisors. Every unused member
is a nonzerodivisor on the curve; at a used member (6) is a relation,
not an assertion of proportional nonzero classes after restriction.

## Actual controls

**Reduced sextic–octic.** Use the [existing checked
control](translated_quadric_collision_controls.md) \(F=x^6-z^4y^2\),
\(G=(y^4-zw^3)(y^4+2xyw^2-zw^3)\), reduced with twelve branches.
The group \(c=1\) contains \((u,v)=(1,1),(-1,-1)\), and its
differential is \(2\xi\,d\xi/(\xi^2-1)\), with a simple zero
at \(\xi=0\). Set
\[
 P_{10}=\frac{z^2x^2G+y^4w^2F}{xy-zw},\qquad H=-8P_{10}.
\]
Direct division has zero remainder. At the two branches on \(z=1\)
the values of \((P_{10},J)\) are \((6t^{22},48t^{26})\) and
\((-2t^{22},-16t^{26})\), respectively. At the other ten branches
the numerator vanishes and denominator is generically nonzero.
Consequently \(Q_1H=0\) and \(-x^4H=z^2J_1\) modulo the ideal,
using **reducedness** here to test equality on the branches.
The doubled-label control in the same owner instead has the
two-pole form \(2\,d\xi/(\xi-1)\), without exceptional zero.

**Quartic–quintic whole-pencil lift.** In the [actual
\((4,5)\) pair](../../results/quartic_quintic_nonzero_first_moment.md),
put \(U_3=z^2y-x^3,V_3=y^3-xw^2\),
\(F=zU_3-wV_3+A^2-B^2\),
\(G=(x^2+yw)U_3+(y^2+zx)V_3\). Then
\(P=(T-1)^3(T+1)^2\), \(L=5T+1\), \(K=T+5\).
There is even a lift to the entire quartic surface:
\[
 \begin{aligned}
 S&=48((x^2-yw)U_3+(zx-y^2)V_3),\\
 U_T&=(10+2T)(w^2y+xz^2)+(11+31T)(wx^2+y^2z),\\
 (5T+1)\mathcal N-(T+5)J&=(A-TB)S+U_T F.
 \end{aligned}
\]
The polynomial identity follows by direct expansion (also exactly
replayed). The unused cuts at \(-5,-1/5\) give the two vanishings
already modulo \((F,A-TB)\). In general only the relation modulo
both equations was proved.

**Scope.** The degree tests and lifts tell us which adjoints are
encoded by the actual homogeneous equations, not whether a
nonzero balanced tuple must exist. For singleton support \(U=0\).
Nonconstancy of the polar ratio would force multiple supporting
quadrics, but a single quadric can itself contain several labels.
The full ordinary/exceptional zero divisor is automatic from the
marked cycle, so these tests do not prove unrestricted STCI
impossible.

**Source comparison.** STCI-log-zeros-and-adjoints.md: retain the
actual net quotient, normalized first-order lift with annihilator
restriction, determinant and reciprocal-power basis, independent
\(x=z\) plane test and explicit exceptional adjoint. Ordinary
balance and four-point degree drops already belong to the marked
Jacobian and residue owners. STCI-logarithmic-differentials.md:
retain the exact degreewise pencil sequence, joint identity at every
member, and stronger lift on the quartic. The resolved spectral
fibration belongs to [the Chow fan](chow_quotient_fan_and_blowup_comparison.md);
the scalar degree, constancy, distinguished log boundary, derivative
at occupied marks and matrix-Jordan-pole tests are already in
[the polar map](occupied_quadric_residual_layers.md),
[stable test curves](stable_marked_test_curve_pullback.md), and
[the spectral annihilator layers](minimal_spectral_annihilator_layers.md).
