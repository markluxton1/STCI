# Normalized adjunction and polar contact for a generically regular carrier

**Provisional proof.** This account works from the checkout at
1132587e7c8522d30556664d9b88dfd2c5e3aec1. See the [independent check](../review/contacts/audit.md).
All paths below are relative to that checkout. The calculation uses the
actual mate, including its local orders on each singular curve.

## 1. Scope and conclusions

Work over an algebraically closed field of characteristic zero. Let
\(S=(F_a=0)\) be an integral surface in \(\mathbf P^3\), regular at the
generic point of the fixed smooth rational quartic \(C=C_0\). Assume a
proper degree-\(b\) mate \(G\) with full reduced intersection \(C\).
Write \(m=ab/4>1\). No normality of \(S\) and no generic regularity of
\(G\) are assumed. The generic transverse CI algebra is curvilinear.
The words first symbol mean the image modulo \(I_C^2\).

Let \(L=\mathcal O_{\mathbf P^1}(-\ell)\) be the free first conormal
quotient and \(s_p\) the vanishing order of the scalar first symbol of
\(F\) in its saturated line. Write \(T_p\) for the coefficient at \(p\)
of the actual top multiplication divisor \(D_{m-1}\) in the saturated
filtration. Put
\[
 q_p=(s_p+T_p)/m,\qquad k_p=\gcd(s_p+T_p,m),\qquad N_p=m/k_p.
\]
These satisfy
\[
 \sum s_p=4a-14+\ell,\qquad \sum T_p=(m-1)\ell-4(a+b)+14,
 \qquad \sum q_p=\ell-16/a.                                      \tag{1}
\]
The support of \(T\) is exactly the common singular locus on \(C\).
Its multiplicities can differ from those of the first-symbol gcd.
For these identities use the first-symbol system MV2 and the actual
socle formula MV7 in
`research/arguments/carriers/normal_carrier_divisor_geometry.md`, with
the pointwise lattice proof in
`research/arguments/normal-geometry/curvilinear_genus_and_defects.md`,
§§4–5. The slope \(\ell\) is positive in this setting and at most seven.

Let \(\nu:X\to S\) be the finite normalization, \(H=\nu^*\mathcal
O_S(1)\) and \(g\) the genus of a smooth general member cut on \(X\)
by an ambient plane. Write \(B\) for the divisorial conductor on \(X\).
For each irreducible curve \(D\subset\operatorname{Sing}S\), use the
plane curve germ from a general transverse plane. Denote by \(\delta_D\)
its delta invariant, by \(n_D\) its multiplicity and by \(r_D\) its
number of geometric branches. Put
\[
 \alpha_D=2\delta_D,\qquad \beta_D=n_D-r_D,\qquad
 \rho=\sum_D\beta_D\deg D.
\]
Thus \(\beta_D\) adds the branch multiplicities minus one. It vanishes
for any union of smooth transverse-section branches, including tangent
ones. Let \(L_{D,p}\) be the sum of the orders of \(G|_D\) along branches
of \(D\) at \(p\) on the normalization of \(D\). Then
\(\sum_p L_{D,p}=b\deg D\), by sole support and the absence of any
singular curve equal to \(C\).

On the minimal resolution \(\pi:Y\to X\), write \(\pi^*C=C'+R\)
and \(K_{\rm rel}=K_Y-\pi^*K_X\). Use Mumford's numerical pullback for
Weil divisors. Define
\[
 \Delta_p=(R\cdot C')_p,\qquad
 \epsilon_p=((R-K_{\rm rel})\cdot C')_p,\qquad
 b_p=\frac1m\sum_D\alpha_D L_{D,p},\qquad
 w_p=\frac1m\sum_D\beta_D L_{D,p}.
\]
The subscript \(p\) means contributions over that point. For \(X\)
smooth at the point of \(C\) both \(\Delta_p,\epsilon_p\) are zero.
The formulas below do not require \(K_X\) to be \(\mathbf Q\)-Cartier.

**Pointwise conclusions.**
\[
 \boxed{\epsilon_p+b_p=s_p-q_p,\qquad
       0\le w_p\le\epsilon_p,\qquad
       \epsilon_p\ge 1-1/N_p.}                                \tag{2}
\]
The first two statements give
\[
 \boxed{\sum_D(\alpha_D+\beta_D)L_{D,p}\le (m-1)s_p-T_p.}       \tag{3}
\]
In particular a branch of a stationary singular curve, meaning
\(\beta_D>0\), can meet \(C\) only over a singular point of \(X\).
For every marked point with \(\epsilon_p<1\),
\[
 \epsilon_p=1-1/N_p,\qquad
 \sum_D\alpha_D L_{D,p}=(m-1)s_p-T_p-m+k_p.                   \tag{4}
\]
In that case \(k_p\) divides the order of \(G\) along **each curve
branch on \(X\)** through that point other than \(C\). For a downstairs
branch of \(D\), multiply its order by the ramification index of the
chosen normalized curve branch above it before asserting divisibility.

**Global conclusions.**
\[
 \boxed{\frac{8(g+1)}a-2
   =\sum_p\epsilon_p
   \ge \sum_p\max\{w_p,1-k_p/m\},\qquad
 \rho\le 2g+2-\frac a2.}                                      \tag{5}
\]
If \(r\) denotes the number of distinct zeros of the first symbol of
\(F\), then
\[
 g\ge 1+\frac a8(r+2-\ell).                                   \tag{6}
\]
There is no sum of the two entries inside the maximum. A conductor
branch can account for part of the same correction forced by the local
denominator.

## 2. Numerical adjunction and local orders

The first reductions are those of STCI-R-0133 and its proof in
`research/arguments/carriers/normalization_sectional_genus_adjunction.md`.
The inverse of \(G\) on the finite normalization is a Cartier divisor
with no isolated components. Its reduced support is one curve, by
generic regularity and sole support, and that curve maps isomorphically
to the smooth \(C\). Its divisor is \(mC\sim bH\) on \(X\). Thus
\(C\equiv4H/a\) and \(C^2=16/a\). On a resolution, the strict transform
\(C'\) maps isomorphically to \(C\) by properness and the valuative
criterion for its smooth DVRs.

Finite duality gives \(K_X=(a-4)H-B\). Indeed the finite normalization
has dualizing module the homomorphisms to the hypersurface dualizing
module, and \(\operatorname{Hom}_S(\nu_*\mathcal O_X,\mathcal O_S)\)
is the conductor by multiplication in the common function field.
See [Stacks, finite dualizing modules](https://stacks.math.columbia.edu/tag/0BUK)
and [comparison with duality](https://stacks.math.columbia.edu/tag/0BUL).
A general ambient plane avoids the singular points of \(X\), and its
section is smooth on \(X\) and maps to the normalization of the
integral plane section on \(S\). Thus
\[
 B\cdot H=(a-1)(a-2)-2g,\qquad K_X\cdot H=2g-2-a.
\]
Intersecting \(K_Y+C'\) with \(C'\) gives the equality in (5).
Minimality and negative definiteness yield \(R\ge0\) and
\(K_{\rm rel}\le0\). These signs are also proved by the matrix
calculation below.

Choose local ambient parameters \(t,u,z\) with \(t|_C\) a parameter,
\(C=(u,z)\), and \(z\) a generator of the torsion-free conormal quotient.
Take \(u\) in the complementary line so \(F_u|_C\) has order \(s_p\).
The function \(z^m/G\) on \(S\) is regular by \(S_2\), using the DVR at
the generic point of \(C\) and invertibility of \(G\) away from \(C\).
The actual power–socle identity gives
\[
 \operatorname{ord}_p((z^m/G)|_C)=s_p+T_p=m q_p .
\]
For the nonnormal version see
`research/arguments/carriers/normal_index_socle_and_torsion.md`,
“Intrinsic divisor on a possibly nonnormal generically regular carrier”,
and `research/arguments/carriers/normal_carrier_symbolic_torsion.md`,
“Normality is unnecessary”. Equivalently at the generic point of \(C\)
the determinant \(j=F_uG_z-F_zG_u\) has initial coefficient
\(mF_u/(z^m/G)\) in order \(m-1\) on \(S\). Its class generates the
actual socle over \(k[[t]]\) by the finite flat CI Jacobian theorem,
so \(z^{m-1}\) has order \(m q_p-s_p\) against that generator. This
is exactly \(T_p\). The Jacobian assertion follows by passage to both
generic and closed Artinian CI fibers and Nakayama, as in
`research/arguments/torus/contact_jacobians_and_hamiltonian_actions.md`,
“Actual socle and a projection-change lemma”.

On \(Y\), \(\operatorname{div}(z)=C'+Z\) locally with \(Z\) effective
and no \(C'\) component. Hence
\[
 \Delta_p+q_p=(Z\cdot C')_p\in\mathbf Z_{\ge0}.               \tag{7}
\]
The integer is positive whenever \(s_p>0\). In particular smoothness
of \(X\) at that mark requires \(m\mid s_p+T_p\).

To obtain the first equality in (2), take the hypersurface residue
\(\eta=dt\wedge dz/F_u\). Its pullback is a rational two-form on \(X\)
with divisor \(-B\) locally by finite duality. On \(Y\) its divisor is
\(-\pi^* B+K_{\rm rel}\), with numerical pullback for \(B\).
The \(m\)-canonical form \(\eta^{\otimes m}/G\) has along \(C'\) a
pole of order \(m\). Its logarithmic residue is
\[
 (dt)^{\otimes m}\left.(z^m/(G F_u^m))\right|_C .
\]
The order at \(p\) is \(m(q_p-s_p)\). On the smooth surface \(Y\),
adjunction computes this order by restricting the divisor of the form
after adding \(mC'\). This gives
\[
 q_p-s_p=((-\pi^* B+K_{\rm rel}-R)\cdot C')_p .
\]
The local projection formula gives
\(((\pi^*B)\cdot C')_p=(B\cdot C)_p\) since \(C\) is
\(\mathbf Q\)-Cartier. Indeed exceptional parts are orthogonal to
numerical pullbacks, so the same local intersection can also be
computed as \(B'\cdot\pi^*C\) for the strict conductor \(B'\).
The conductor pushforward coefficient along \(D\) is \(2\delta_D\),
by transverse plane section as detailed in §3. Therefore
\((B\cdot C)_p=b_p\). This proves the asserted local identity.

The computation matches the usual log different for the pair
\((X,C+B)\), with \(K_X+C+B\) \(\mathbf Q\)-Cartier.
[Kollár, Claim 87.5](https://web.math.princeton.edu/~kollar/book/chap2.pdf#page=43)
describes its residue definition. The separate number \(\epsilon_p\)
was computed numerically. Invoking an adjunction statement for
\(K_X+C\) alone would require an additional check of its hypotheses.

## 3. The stationary branches and the residual polar

There are two ways to see the relevant coefficients. At the generic
point of a curve \(D\) of the singular locus, take a general transverse
section and split residue fields geometrically. On one branch use a
uniformizer \(v\), and write \(x=x(v),y=y(v)\) for parameters in
the transverse plane, of minimum order \(e\). A general linear \(x\)
has order \(e\). For a local reduced plane equation \(f\), the residue
generator \(dx/f_y\) pulls back to a generator of the normalized
dualizing module multiplied by a pole of order \(c\), the conductor
exponent on this branch. This is the same finite-duality computation
as in §2 in dimension one. In characteristic zero
\(\operatorname{ord}_v f_y=c+e-1\), and both partials have order at
least \(c+e-1\). The sum of the exponents \(c\) over branches is
\(2\delta_D\). For example, if \(A\subset\bar A\) is the local plane
curve normalization with conductor \(I\), dualizing
\(0\to A\to\bar A\to\bar A/A\to0\) over the Gorenstein curve gives
\(\operatorname{length}(A/I)=\delta_D\), since \(\bar A\) is maximal
Cohen–Macaulay and local duality preserves the length of a finite module.
Adding \(\operatorname{length}(\bar A/A)\) gives the assertion.

To see the compatibility with the surface conductor, one can work at
general geometric points over \(D\). The normalization is smooth there.
The curves above \(D\) are smooth and map étale to the smooth part of
\(D\) after discarding finitely many points in characteristic zero.
Choose a local ambient coordinate \(l\) varying along \(D\) and complete
it by two transverse coordinates. On a branch upstairs take coordinates
\(l,v\) with the branch curve \(v=0\). Dividing the pulled-back
hypersurface residue \(dl\wedge dx/F_y\) by \(dl\) restricts to the
preceding curve residue on \(l=\mathrm{const}\). A general such slice
preserves the order of every residual unit, so the surface conductor
coefficient is the same \(c\), counted with the degree of the branch
curve over \(D\). This also identifies \(\beta_D\) with the coefficient
of the pushed-forward ramification divisor of the normalization map
to the ambient threefold, defined by the two-row minors of its
differential on the smooth part of \(X\). Indeed the minor using
\(l,x\) has order \(e-1\) and every minor has at least that order.
This is the codimension-one version of the Jacobian and conductor
formula. Compare [Fernández-Hernández and Nuño-Ballesteros, Theorem 3.1](https://link.springer.com/article/10.1007/s13163-024-00507-3)
and the algebraic smooth-source proof in
`research/arguments/carriers/conductor_jacobian_local_residue_proof.md`.

On \(X\) near \(p\) consider the divisor of the rational two-form
\[
 \Psi=\frac{dt\wedge dG}{G}.
\]
Along the generic point of \(C\) it has a simple logarithmic pole with
residue up to sign \(m\,dt\). On the normal surface write
\(\operatorname{div}_X\Psi=W-C\). The residual \(W\) is effective
and does not contain \(C\). Away from \(C\), its defining form uses
two pulled-back ambient differentials divided by a unit. It contains the
ramification divisor just described. On \(Y\) the divisor of \(\Psi\)
plus \(C'\) is \(\pi^* W-R+K_{\rm rel}\), using numerical pullback.
The residue has order zero at \(p\) since \(t|_C\) is a parameter and
\(m\ne0\) in the ground field. Consequently
\[
 (W\cdot C)_p=\epsilon_p\ge
 \frac1m\sum_D\beta_D L_{D,p}=w_p.                             \tag{8}
\]
The equality with intersection on \(X\) uses the same local projection
formula as in §2. In particular any stationary branch meeting \(C\)
forces a singularity of the normalization there. Summation and
\(b/m=4/a\) give the second bound in (5).

For a check wholly on \(S\), the locally defined function
\(j^m/G^{m-1}\), with \(j\) from §2, is regular by \(S_2\). Its order
on \(C\) is \((m-1)s_p-T_p\), since its generic restriction equals
\(m^m(F_u|_C)^m/(z^m/G)|_C\). On \(X\),
\(j\,\eta=\pm dt\wedge dG\), so the divisor of this function is
\(m(B+W)\). Intersecting with \(C\) gives the same result. In
particular (3) is a bound involving \(2\delta_D+\beta_D\), not the
Tjurina number of the section. The latter is used in the separate
upper bound for three polars.

The weaker bound from the ordinary Gauss map is another useful check.
Resolve the linear system of first polars on a smooth model dominating
\(X\), and let \(P\) be the nef class defining the resolved Gauss map.
For a general plane section the fixed polar degree lost along \(D\)
is \((\alpha_D+\beta_D)\deg D\) by the branch computation above.
Thus \(P H=2a+2g-2-\rho\). The saturated Gauss map on the strict
quartic has degree \(4(a-1)-\sum s_p=10-\ell\) as a pulled-back
hyperplane bundle, including any mapping degree. Since
\((4/a)H\equiv C'+R\) with effective exceptional \(R\) on this model,
\[
 10-\ell\le(4/a)P H,\qquad
 \rho\le 2g-2+(\ell-2)a/4.
\]
The logarithmic argument in (8) gains \(a\ell/4-4\), nonnegative by
(1). Neither argument alone forces developability.

## 4. Denominators and the exceptional graph

Suppose first \(X\) is singular at the marked point. The strict curve
meets exactly one exceptional curve \(E_j\) with intersection one.
Indeed a parameter on \(C\) lifted to the local ring of \(X\) has
positive integral order along every exceptional component of the
fiber, and the total order on \(C'\) is one. Connectedness of the
exceptional fiber and properness ensure there is an intersection.
Write \(M=(-E_i E_j)\) on this block, \(d_i=-E_i^2\) and
\(\eta_i=K_Y E_i=2p_a(E_i)-2+d_i\). The diagonal is positive,
off-diagonal entries nonpositive, and \(M\) is positive definite.
It has nonnegative inverse. For instance, if \(Mx\ge0\), decomposition
into positive and negative parts gives
\(x_-^TMx\le-x_-^TMx_-\), forcing \(x_-=0\). Minimality gives
\(\eta_i\ge0\), since a rational curve of arithmetic genus zero has
\(d_i\ge2\). On this block the vectors of \(R\) and of
\(R-K_{\rm rel}\) are
\[
 r=M^{-1}e_j,\qquad v=M^{-1}(e_j+\eta),\qquad
 \Delta_p=r_j,\quad \epsilon_p=v_j.                            \tag{9}
\]
In particular \(v\ge r>0\) by connectedness.

We show directly that \(v_j<1\) forces a chain of smooth rational
curves with \(C'\) meeting its end. Count edges with intersection
multiplicity and include the incoming edge from \(C'\). Starting at
\(j\), follow the unique outgoing edge as long as it exists and the
current vertex is rational of arithmetic genus zero with only that
one outgoing edge. If one first encounters positive arithmetic genus
or at least two outgoing edges, put a comparison vector \(y\) equal
to one along the path up to that vertex. At a rational fork also put
\(1/2\) on each of the two selected outgoing neighbors, putting just
\(1/2\) on a repeated neighbor joined by multiple edges. Use zero
elsewhere. No earlier vertex can be an extra neighbor, by the choice
of the first fork. Then \(My\le e_j+\eta\). At an interior vertex
the two units from the adjacent vertices or the incoming edge supply
the required two. At the last vertex either the genus term suffices
or two half-units supply the other unit. At an added rational neighbor,
\(d_i/2-1\le d_i-2\) since \(d_i\ge2\), and at an added neighbor of
positive genus the inequality is even weaker. Hence \(v_j\ge1\),
a contradiction. If the path terminates with no such obstruction,
connectedness gives the claimed chain.

Order the chain from its marked end \(j=1\) to the last vertex \(l\).
Put \(N=\det M\) and \(N'\) equal to the determinant after deleting
its first row and column, taking the empty determinant to be one.
Then \(r_1=N'/N\) and \(M(\mathbf 1-v)=e_l\), including the
one-vertex case. The corner cofactor equals one, so
\(v_1=1-1/N\). The recurrence for consecutive tail determinants
\(D_i=d_iD_{i+1}-D_{i+2}\), ending in \(D_{l+1}=1,D_{l+2}=0\),
gives \(\gcd(N,N')=1\). Therefore the reduced denominator of
\(\Delta_p\) is exactly \(N\). By (7) this is \(N_p\).
If \(X\) is smooth at the mark, (7) instead gives \(N_p=1\)
and \(\epsilon_p=0\). For \(\epsilon_p\ge1\) the claimed lower
bound is automatic. This proves (2) and (4).

For \(\epsilon_p<1\) the exceptional coefficients of \(mR\) are all
multiples of \(k_p=m/N_p\) by (9) and the adjugate formula. The
coefficient of \(C'\) in the pullback divisor of \(G\) is also
divisible by \(k_p\). Pulling this divisor back along the lift to \(Y\)
of the normalization of any curve branch on \(X\) different from \(C\)
gives the divisibility in §1. The lift exists by properness because
the branch is generically outside the exceptional image. A downstairs
curve may have an inverse branch ramified over the mark, which explains
the factor required in the downstairs version.

For (6), combine \(\epsilon_p\ge\Delta_p\) with (7), (1) and (5).
Equality in (6) holds precisely if the integer in (7) is one at every
zero of \(F\)'s first symbol
and all the exceptional blocks met by \(C'\) are crepant. For the
second claim use (9) and the strict positivity of the inverse on a
connected block. In this equality case \(\epsilon_p=1-q_p<1\).
Consequently each singular normalized mark has a chain of smooth
rational \((-2)\)-curves with \(C'\) meeting an end. The
[rational double point criterion and graph classification of Cossec–Dolgachev–Liedtke, Propositions 0.4.8–0.4.9](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=85)
identify this as a rational double point of type A. It is a marked
\(A_{N_p-1}\) singularity with \(q_p=1/N_p\). Smooth normalized marks
have \(q_p=1\). The marked chain description is also consistent with
[Jaffe, Theorem 4.1](https://arxiv.org/pdf/alg-geom/9410008#page=15)
and [Ellia, Lemmas 9–10](https://arxiv.org/pdf/1409.3801#page=5).

## 5. An explicit bound when the common divisor is reduced

This part additionally uses two provisional inputs. These are the
three-polar upper bound in the standalone
[smaller surface argument](../polars/01-polars.md) and the
[shared polar correction](../polars/shared-polar-correction.md).
The use of these inputs is conditional on their verification.
The normalized adjunction and polar contact statements in §§1–4 are
independent of them.

Assume \(5\le a\le b\), with the smaller equation generically regular
along \(C\), and suppose the common first-symbol divisor is reduced,
possibly empty. The larger equation can be replaced by a general
\(G+AF\) of the same degree without changing the ideal. By MV2–MV4
and RG1 of
`research/arguments/carriers/normal_carrier_divisor_geometry.md`,
the new larger equation has only end-marked \(A_{r_i-1}\) points at
the common marks \(p_i\), with \(1<r_i<m\) and \(h_i=m/r_i\) integral.
At such a point \(s_G=1\) and \(T_i=h_i-1\). There can also be moving
simple zeros of the larger equation where \(F\) is smooth. Define
\[
 n=\#\{p_i\},\qquad D_0=4a-14+\ell-n,\qquad
 d=a-1,\qquad J_0=8(g-1)-a(n+2-\ell).
\]
Here \(D_0\) counts the excess multiplicities at the common marks
plus the entire multiplicities at all unshared zeros of \(F\).
By (6), \(J_0\ge0\). For the \(L\) in the three-polar argument set
\(U=L-d-2g\). That argument in fact gives
\[
 0\le\sum_D(r_D-1)\deg D\le U\le d^2-d-2g
\]
by retaining the transverse branch terms in
\(\mu_D=2\delta_D-r_D+1\).

**Polar constraint.**
\[
 \boxed{\frac b4 J_0+b U+\sum_i(r_i-1)\le L^2/d+D_0.}          \tag{10}
\]
Indeed on the reduced common locus the shared losses are
\(\lambda_i=(r_i-1)(h_i-1)\). Thus
\[
 \sum_i\lambda_i
 =mn-\sum_i h_i-\sum_i(r_i-1)
 =m(n-\ell)+4b+D_0-\sum_i(r_i-1).
\]
Substitute into
\(b(a^2-7a/2+4)-\sum_i\lambda_i\le b(d^2-L)+L^2/d\)
to obtain (10).

**Consequence.** If the smaller equation has a multiple first-symbol
zero or an unshared zero, then
\[
 \boxed{ b\le4\big((a-1)^3+D_0\big)
          \le4\big((a-1)^3+4a-7\big).}                       \tag{11}
\]
In the presence of an unshared zero, \(J_0\ge a\) by (6), improving
the first bound by a factor of \(a\). With any transverse multibranch
singular curve one has \(U\ge1\), improving the first bound by a factor
of four. For (11) it remains to examine \(J_0=U=0\).

Under these two equalities the number \(r\) of distinct roots of the
smaller first symbol equals \(n\), so every first-symbol root is common.
Equality holds in (6). Hence on the normalization every marked point
is smooth or end-marked \(A_{N_p-1}\) with \(q_p=1/N_p\).
For such a point write \(s_p=1+d_p\). Since
\[
 k_p=m/N_p=h_i+d_p\ge2,
\]
the pullback of \(G\) to the completed local normalization has a
\(k_p\)-th root. In fact at a smooth point \(C\) is Cartier, and
at an end-marked \(A_{N_p-1}\) point the standard local equation
\(UV=W^{N_p},\ C=(U,W)\) gives \(\operatorname{div}(U)=N_p C\).
The remaining unit has a \(k_p\)-th root by completeness and
characteristic zero.

Here is the descent step in detail. The finite normalization has
one point over \(p\), so the completed normalization is local and
normal by excellence. It is the finite birational normalization of the
completed hypersurface ring \(A_p\), which is a domain by this inclusion.
Away from the finitely many exceptional points of each singular curve
of \(S\), the transverse hypothesis \(U=0\) means all singular curves
are geometrically unibranch. In particular over such a generic curve
point the normalization has a single point with the same residue field.
After the flat local completion, any height-one prime on a singular
curve still contracts to its generic point. Indeed its contraction has
height at most one by flatness, and it contains the corresponding
curve ideal. The fiber of the finite normalization remains geometrically
a single point with the same residue field after this base change.
Elsewhere in height one, including the prime of \(C\), the ring is normal.
Thus at every height-one singular prime the proposed root \(v\) is a unit,
since \(G\) cuts only \(C\). In the finite subalgebra \(A_p[v]\) its
residual fiber is a quotient of the separable polynomial algebra
\(\kappa[T]/(T^{k_p}-\bar G)\). The preceding singleton condition and
lying over make this quotient precisely \(\kappa\), so Nakayama puts
\(v\) in the localized ring. The \(S_2\) intersection of height-one
localizations gives \(v\in A_p\). This is the local version of the
unit-power argument in
`research/arguments/carriers/conductor_descent_algebra.md`, §§2–4.

Lift \(v\) to the completed ambient ring. It vanishes on \(C\), so
\(G=v^{k_p}+AF\) there implies that the first symbol of \(G\) is
a regular multiple of that of \(F\). As \(s_G=1\), this forces
\(s_p=1\). This finishes (11).

**What survives at very large \(b\).** The exceptional alternative to
(11) says all the smaller-symbol roots are simple and shared. Each is
then a normal end-marked \(A_{r_i-1}\) singularity of \(F\) itself.
For example, in the coordinates \(G=UV-W^{r_i}\) at the common mark,
the smaller equation has the form \(F=U^{h_i}+A G\) after multiplying
it by a unit. Since \(s_F=1\), \(A\) is a unit. Replacing \(V\)
by \(V+U^{h_i-1}/A\) is an invertible coordinate change preserving
\(C\), because \(h_i\ge2\). No singular curve can occur away from
the mark, since such a projective curve would meet \(G\), and all
the marks just identified are isolated singularities. Thus \(F\) is
normal. The three-polar bound with \(L=d^2\) gives
\(\sum_i(r_i-1)\le d^3\). The established exact mate-index theorem
[STCI-R-0113](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/normal_carrier_hodge_and_exact_index.md)
now gives least mate degree
\(4\,\operatorname{lcm}_i r_i/a\). In particular it is bounded
by \(4\operatorname{lcm}(1,\ldots,d^3+1)/a\). This bound is deliberately
coarse. One can enumerate only the finite multisets satisfying
\(\sum_i1/r_i=\ell-16/a\), \(n=4a-14+\ell\) and the rank bound.
The given degree \(b\) can still be an arbitrary multiple since higher
powers of a mate cut out the same reduced support. No existence in
this alternative is asserted.

This proves, subject to the two named polar inputs, a bounded-degree
reduction at each fixed smaller degree for this reduced-divisor stratum.
For unrestricted common multiplicities the separate
[ambient normal order argument](ambient_normal_order.md) supplies a
uniform conclusion about unshared and excess roots, leaving a different
full-divisibility case open.
