# Index concentration with arbitrary multiplicities

**Review status.** This extension has not received a complete independent proof check. It is kept for follow-up and is separate from the main conclusions.

**Provisional proof for fresh verification.** This extends the arithmetic restriction of [04](04-index-concentration.md) from simple first-symbol zeros to an arbitrary divisor of such zeros. It uses the symbolic defects of [03](03-contact-index.md) and the variance comparison and low-degree extraction method of 04. All estimates below have absolute constants. No classification of the local surface germs or assumption of normality is required.

## Statement

Let \(F_a,G_b\) have a proper intersection in projective three-space with reduced support the fixed quartic over an algebraically closed field of characteristic zero, \(5\le a\le b\). Assume \(F\) is regular at the generic point of the quartic. It is integral because a product of positive-degree factors would have order at least two there. Assume it has no mate of degree below \(a\). Put \(m=ab/4\). For each local period \(r_p\) take the periodic defect \(w_{i,p}\), \(c_p=w_{-1,p}\) and \(q_p=w_{1,p}\) of 03. Set
\[
 I_p=c_p+q_p,\qquad U=\sum_p I_p r_p,\qquad L=1+U/a^2.
\]
These \(I_p\) are precisely the multiplicities of the first-symbol zeros of \(F\), as verified below. The formulas in 03 and 04 give
\[
 s=\sum I_p=4a-14+\ell,\qquad Q=\sum q_p=\ell-16/a,\qquad 0\le Q\le7.
\]
In particular \(s\) is the degree of the first-symbol divisor, and for a reduced divisor this definition of \(U\) agrees with that in 04.

For all positive integers \(p,q\) with \(qb\ge pa\),
\[
 \boxed{\quad L^2(pL+qb-pa)\gg a.\quad}                                  \tag{1}
\]
Thus along any sequence with fixed rational ratio of degrees the weighted sum is \(\gg a^{7/3}\). An additional conclusion is available even without any ratio condition. If \(L^3/a\) is sufficiently small and \(a\) sufficiently large, there exists a positive integer \(r\mid m\) such that \(a\ll r\ll La\) and
\[
 \sum_{p:r\mid r_p} I_p\gg a.
\]
There is an integral surface \(H\) of degree \(D\ll L\) having order **exactly** \(r\) on \(F\) along the quartic, with
\[
 0<k=aD-4r\ll DL,\qquad H^{m/r}=JG+KF,
 \qquad \deg J=bk/(4r).
\]
The form \(J\) does not contain the quartic. This statement has weaker concentration than the all-but-\(O(L)\) count for simple zeros in 04, but it permits arbitrary first-symbol multiplicities.

## Why the local weight is precisely the zero multiplicity

This identification is the determinant identity of [Djaljapayan, Proposition 2.4](https://hexagonmath.org/pdf/2612.05475v1#page=3), with the length denoted there by \(a\) and the symbol multiplicity by \(r_p\). We include the closed-fiber form of its Koszul argument to make the translation to the local periods explicit.

At a closed point complete in ambient coordinates \(t,u,v\), where \(t\) is the curve parameter and \(u,v\) generate its ideal. Choose the conormal basis so \(u\) generates \(\mathcal E_1\) and the equation of \(F\) has linear part \(t^jv\), where \(j\) is the symbol zero order. Indeed the saturated relation of the two normal generators is the primitive part of this linear term. Put \(R=k[[t]]\) and \(K=\operatorname{Frac}R\). At the generic point solve \(F=0\) for \(v=\phi(u)\) in \(K[[u]]\), with \(\phi\) of order at least two. Write \(G(u,\phi(u))=g_m u^m+\cdots\). The vanishing number \(d_{m,p}^{\rm loc}\) of 03 is \(-\operatorname{ord}_t g_m\), since \(G\) generates the symbolic ideal of order \(m\).

Write \(F=uA+vB,\ G=uC+vD\), and put \(\Delta=AD-BC\). Its image in the local complete intersection is killed by \(u,v\), and is nonzero modulo \(t\). For the latter assertion, over \(k[[u,v]]\) the closed fiber surjects onto \(k\). The induced map on second Ext into the regular ring is injective, since first Ext of the finite-length kernel vanishes by a composition series. Comparing the two Koszul resolutions, this map sends the class of one to the class of the displayed determinant, up to sign. Both sequences are regular since the closed fiber has finite positive length by purity and the sole-support hypothesis.

The complete intersection is free of rank \(m\) over \(R\). Its top symbolic subline \(\mathcal E_{m-1}\) is saturated and contains \(\Delta\), by its generic order. The nonzero reduction just proved makes \(\Delta\) a basis of that subline. As \(u\Delta=DF-BG\), after setting \(v=\phi(u)\) its coefficient of \(u^{m-1}\) is \(-t^j g_m\). It follows that
\[
 d_{m-1,p}^{\rm loc}=d_{m,p}^{\rm loc}-j,\qquad
 I_p=c_p+q_p=mq_p-d_{m-1,p}^{\rm loc}=j.
\]
Here \(d_{m,p}^{\rm loc}=mq_p\) by periodicity. This comparison uses the actual second equation, including its closed fiber. The rest of the proof would also work with the intrinsic weights and their sum alone.

## The exact variance gap

Work on \(\mathbf Z/m\), using uniform averages. At a single point or for the sum over any set of points, abbreviate
\[
 w_i=\sum w_{i,p},\quad c=w_{-1},\quad q=w_1,\quad I=c+q .
\]
The sequence is nonnegative and subadditive with \(w_i+w_{-1-i}=c\). In particular its mean is \(c/2\). Define
\[
 D(i,v)=w_i+w_v-w_{i+v},\quad B_v=w_v+w_{-v},\quad d_v=q+w_{v-1}-w_v .
\]
Then \(0\le D(i,v)\le B_v=I-d_v\le I\) and \(0\le d_v\le I\), by subadditivity and symmetry. The integrality of the local \(I_p\) follows from \(w_{i,p}=i q_p-d_{i,p}^{\rm loc}\) in the notation of 03, since \(r_pq_p=d_{r_p,p}^{\rm loc}\) is integral. The increment \(d_v\) here is distinct from 03's local vanishing order.

For independent uniform indices \(i,v\), the increment \(w_{i+v}-w_i\) has conditional mean zero given \(v\). Expanding the product yields
\[
 2\operatorname{Var}w+\mathbf E D(i,v)(B_v-D(i,v))=\mathbf E w_v w_{-v}.
\]
The expression on the right is \(c^2/4-\operatorname{Var}w+\mathbf E(w_i-w_{i-1})^2/2\) by symmetry. For the last increment use
\(\mathbf E(w_i-w_{i-1})^2=cq-\mathbf E d_i(I-d_i)\).
We obtain the exact identity
\[
 \boxed{I^2-q^2-12\operatorname{Var}w
   =4\mathbf E D(i,v)(B_v-D(i,v))+2\mathbf E d_i(I-d_i)\ge0.}       \tag{2}
\]

From now on take the global sum, so \(I=s\), \(q=Q\). By (6) of 03 the shifts are determined by \(A_i=16i/a+w_i\), \(0\le i<m\). The global complete-intersection splitting estimate (5) of 04, valid without simplicity, gives
\[
 16(a^2+b^2-2)\le12\operatorname{Var} A_i+48.
\]
For each local defect, conditioning on \(i\bmod r_p\), its covariance with \(i\) is its covariance with the uniform residue in \([0,r_p-1]\). By (2) and Cauchy–Schwarz this is at most \(I_p r_p/12\). Hence
\[
 12\operatorname{Var}A_i\le 16b^2+32U/a+12\operatorname{Var}w,
 \qquad 0\le s^2-Q^2-12\operatorname{Var}w\ll aL.                   \tag{3}
\]
In the second inequality we used \(s\le4a\). In proving (1) we can throughout take \(L^3/a\) sufficiently small, as otherwise (1) follows from \(p\ge1\). We work for large \(a\). Write \(\eta=L/a\).

## A character from the defects

Let \(W_i=w_i/s\), \(f_i=\exp(2\pi\mathrm i W_i)\), where the complex exponential is applied only to these rational numbers. Equation (2), (3) and \(\mathbf E d_v=Q\) imply
\[
 \mathbf E D(i,v)(s-D(i,v))
 \le \mathbf E D(i,v)(B_v-D(i,v))+sQ\ll aL.
\]
Since \(0\le D\le s\), this implies \(\mathbf E|f_i f_v-f_{i+v}|\ll\eta\), by \(|e^{2\pi\mathrm i x}-1|\le4\pi x(1-x)\) on the unit interval.

For completeness, use the orthonormal characters \(\chi_j(i)=\exp(2\pi\mathrm i ji/m)\) and coefficients \(z_j=\mathbf E f_i\overline{\chi_j(i)}\). Independence and Fourier expansion give
\[
 \sum_j |z_j|^2 z_j=\mathbf E f_i f_v\overline{f_{i+v}},\qquad
 \sum_j |z_j|^2=1 .
\]
Thus some \(z=z_\lambda\) has real part at least \(1-O(\eta)\). Writing \(\chi=\chi_\lambda\), average the approximate multiplication identity first against \(\overline{\chi(v)}\) in \(v\). This gives the useful first-power estimate
\[
 |z|\,\mathbf E_i|f_i-\chi(i)|\ll\eta.                              \tag{4}
\]
The character is nontrivial, since otherwise \(\mathbf E W_i(1-W_i)\ll\eta\), whereas its mean and (2) give a lower bound tending to \(1/6\). Choose the integer representative with \(0<|\lambda|\le m/2\). Put
\[
 r_* = m/|\lambda|,\qquad N=m/\gcd(m,\lambda).
\]
Here \(r_*\) is allowed to be rational and \(N\) is the character order. By subadditivity the positive part of \(w_{i+1}-w_i\) is at most \(Q\) and the mean of this increment is zero. Therefore
\[
 |z|\,|1-\chi(1)|\le\mathbf E|f_{i+1}-f_i|\le4\pi Q/s\ll1/a,
 \qquad N\ge r_*\gg a.                                               \tag{5}
\]

We also have \(N\ll La\). Indeed \(Z_i=\{\lambda i/m\}\) is uniform on the mesh of size \(1/N\) in \([0,1)\). By (4), \(\mathbf E|W_i-Z_i|=o(1)\). To see this choose a small fixed \(\delta>0\), discard the indices with \(Z_i\) within \(\delta\) of the endpoints or \(|f_i-\chi(i)|>\delta\), and then let \(\delta\) decrease. The discarded fraction is \(O(\delta+1/N+\eta/\delta)\), and on the rest the real difference is \(O(\delta)\). The absolute Fourier coefficient of \(Z_i\) at \(\chi\) is \(1/(2N\sin(\pi/N))\ge1/(2\pi)\), by summing a differentiated geometric series. Thus the coefficient of \(w\) there has absolute value \(\gg s\). Only terms \(w_{i,p}\) with \(N\mid r_p\) can contribute, by periodicity. Each such coefficient has absolute value at most \(I_p\), so
\[
 \sum_{p:N\mid r_p} I_p\gg a,\qquad N\ll U/a\le La.                 \tag{6}
\]
For the last comparison the implied constant is retained in \(\ll\).

## A uniform lower bound for individual weights

The key to the extraction is a bound for every \(v\), even if \(v\) lies in the exceptional set of the mean estimate (4). Write \(\|x\|\) for distance to the nearest integer. We claim
\[
 \boxed{\quad w_v\ge(1-O(\eta))s\,\|v/r_*\|.\quad}                    \tag{7}
\]
First suppose \(1/4\le\|v/r_*\|\le1/2\). The phase \(z'=\{\lambda v/m\}\) then lies in \([1/4,3/4]\). Choose \(i\) with \(Z_i\in[1/16,1/8]\) and \(|f_i-\chi(i)|+|f_{i+v}-\chi(i+v)|\ll\eta\). Such an index exists by (4) and the positive fraction in that interval, by (5). Both real phases are bounded away from the endpoints and \(Z_{i+v}=Z_i+z'\), so
\[
 w_v/s\ge W_{i+v}-W_i\ge z'-O(\eta)\ge\|v/r_*\|-O(\eta).
\]
For \(0<\|v/r_*\|<1/4\), multiply \(v\) by the least positive integer \(j\) with \(j\|v/r_*\|\ge1/4\). Then \(\|jv/r_*\|=j\|v/r_*\|\le1/2\). Apply the first case to \(jv\) and use \(jw_v\ge w_{jv}\). This proves (7) with a relative error, independent of the sign of \(\lambda\). Distance zero is immediate.

## Recovering the actual surface

Let \(t=\lceil r_*/2\rceil\), \(d_*=4r_*/a\). By (5) and (6) we have \(1\ll d_*\ll L\). From (7),
\[
 A_i\ge\gamma i\quad(0\le i<t),\qquad
 \gamma=(16/d_*)(1-O(\eta))>0.
\]
Here choose an absolute constant in the error large enough for a lower bound, using \(s=4a+O(1)\). The restriction to the symbolic scheme \(Z_t\) of 03 therefore satisfies, for \(z\ge0\),
\[
 h^0(\mathcal O_{Z_t}(z))
 \le\sum_{i\ge0}(4z+1-\gamma i)_+
 \le 4z+1+(4z+1)^2/(2\gamma).                                     \tag{8}
\]
Take \(z=\lceil C d_*\rceil\) with \(C\) a sufficiently large absolute constant. The bound is strictly less than \(\binom{z+3}3\), so there is a nonzero form of degree \(z\) with order at least \(t\) on the carrier. Since \(z\ll L=o(a)\), it cannot contain \(F\). If all its irreducible factors had order \(i<t\), then each would have degree at least \(\gamma i/4\) by its leading section on the corresponding symbolic quotient. Addition would give \(z\ge\gamma t/4\gg a\), impossible. Take one integral factor \(H\) of degree \(D\ll d_*\) and order \(v\ge t\).

Fix \(z=\lfloor c_0 a\rfloor\) with \(c_0>0\) a sufficiently small absolute constant, so \(zD<4t\) and \(z\ge D\). Every degree-\(z\) form vanishing on \(Z_t\) must be a multiple of \(H\), by Bézout since \(\deg Z_t=4t\). The converse holds by order. Thus (8) gives
\[
 \binom{z+3}3-\binom{z-D+3}3\le4z+1+(4z+1)^2/(2\gamma).
\]
Expansion yields \(D\le16/\gamma+O(d_*^2/a)\le d_*(1+O(\eta))\). On the other hand Bézout and absence of a smaller mate give \(4v<aD\). Consequently \(r_*/2\le v\le r_*(1+O(\eta))<3r_*/2\), and (7) gives
\[
 4(D-d_*)\ge w_v+16(v-r_*)/a
           \ge \big((1-O(\eta))s-16r_*/a\big)\,|1-v/r_*|.
\]
The coefficient in parentheses is \(\gg a\). If \(v=r_*\), the strict degree inequality gives \(D>d_*\) all the same. We obtain
\[
 0<D-d_*\ll d_* L/a,\qquad
 |v-r_*|\ll d_*^2 L/a.
\]
The reduced denominator \(h\) of \(r_*\) satisfies \(h r_*=N\ll La\) by (6). Hence \(h|v-r_*|\ll d_*L^2/a\ll L^3/a\). Since this is an integer, it is zero when \(L^3/a\) is sufficiently small. **The recovered order is the exact integer \(r=r_*=v\), with \(r\mid m\) and \(N=r\).** This proves the asserted degree, order and weighted concentration conclusions.

As in 04, symbolic saturation on \(F\) gives \(H^{m/r}\in\mathcal J_m=(G)\). The quotient is a global section on the hypersurface and lifts to a homogeneous \(J\) of degree \(bk/(4r)\), where \(k=aD-4r>0\). Its order on the carrier is zero, so \(J\) does not contain the curve. Reducing \(qD^2 ab\) modulo \(4r\) yields
\[
 4r\mid k(pk+D(qb-pa)).
\]
The right side is positive. Since \(k\ll DL\), \(D\ll L\) and \(4r\gg aD\), this proves (1). All bounds were uniform when \(L^3/a\) was sufficiently small. In the complementary range (1) follows as noted previously. Adjusting the absolute constant handles bounded \(a\).

## A residual that survives the numerical argument

For the extracted order, \(w_r\le4D-16r/a=4k/a\ll L^2/a<1\) for large \(a\) in the stated small-\(L\) regime. As \(16r/a+w_r\) is an integer, equality is forced, so the leading coefficient of \(H\) in \(\mathcal E_r(D)\) is a nowhere-zero section. Nevertheless \(w_r>0\), and hence some local index does not divide \(r\). The leading section alone does not make this a smaller mate. The residual degree \(k\) and the actual equation \(J\) are necessary. In particular a short local period extracted by the Fourier argument has not been silently identified with a global Cartier order.
