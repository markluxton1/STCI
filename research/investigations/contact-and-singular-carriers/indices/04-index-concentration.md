# When the local indices concentrate

This note gives a second, independent use of all the symbolic layers. It is a restriction on the simple first-symbol case, with a consequence for actual homogeneous equations. The ambient curve is the fixed smooth rational quartic over an algebraically closed field of characteristic zero.

## Conclusions

Let \(F_a,G_b\) meet properly with sole reduced support \(C\), \(5\le a\le b\). Suppose the first normal symbol of \(F\) is nonzero and its divisor of zeros in its saturated line is reduced. This is a condition on the smaller equation itself, stronger than asking that the two symbols have a reduced common divisor. Let \(r_1,\ldots,r_s\) be the local Cartier indices of \(C\) on \(F\) at those zeros, with repetitions in the list when indices agree. Write
\[
 U=\sum_{j=1}^s r_j,\qquad L=1+U/a^2.
\]
Suppose no positive-degree form of degree less than \(a\) is a mate to \(F\).

* If \(p,q\) are positive integers and \(q b\ge p a\), then with an absolute constant \(c>0\)
\[
           L^2(pL+qb-pa)\ \ge\ c a.                                    \tag{1}
\]
For equal degrees, \(U\gg a^{7/3}\) as \(a\to\infty\). The same conclusion holds with a constant depending on the ratio for sequences of pairs with fixed rational degree ratio. In particular at these ratios a bound of order \(a^2\) on the **sum** of the indices is incompatible with existence, even if a point of quadratic index is present.
* There is also a structural conclusion for arbitrary ratios. Along any sequence with \(a\to\infty\) and \(L=o(a)\), all but \(O(L)\) of the \(s=4a+O(1)\) indices are equal to a single \(r\). There is an integral surface \(H\) of degree \(D=O(L)\) having order at least \(r\) on \(F\) along \(C\), and
\[
        0<aD-4r=O(DL),\qquad D=(4r/a)(1+O(L/a)).                         \tag{2}
\]
In degree \((ab/(4r))D\) there is an exact identity
\[
       H^{ab/(4r)}=J G+K F,\qquad
       \deg J=\frac{b(aD-4r)}{4r}.
                                                                         \tag{3}
\]
Here \(J\) can be chosen nonzero modulo \(F\). For \(L=O(1)\) and bounded \(b/a\), both \(H\) and \(J\) have bounded degrees. In this last range \(H\) has order exactly \(r\), so \(J\) does not contain \(C\).

All constants in the estimates of (2) can be taken independent of the sequence. We prove uniform estimates when \(L/a\) is sufficiently small. We make no existence assertion in either regime. An order at least \(r\) could leave a residual curve even when the order is large. It is essential to retain the difference \(aD-4r\).

## The symbolic weights and a variance inequality

The smaller surface is integral by factor reduction. Put \(m=ab/4\) and write \(\mathcal L=\mathcal O_{\mathbf P^1}(-\ell)\) for its first symbolic line quotient as in [the contact theorem](03-contact-index.md). The conormal splitting \(\mathcal O(-7)^2\) gives \(\ell\le7\). Positivity follows from (6) of that note with \(i=1\). The first-symbol divisor has degree \(s=4a-14+\ell\) by the kernel of the quotient map.

At every simple zero the completed germ has form \(tu=y^{r_j}\), with the curve \(u=y=0\). Indeed choose normal coordinates \(u,y\) aligned with the saturated relation so the equation has form \(u A(t,u,y)+B(t,y)y^2\) with \(A(t,0,0)\) a uniformizer and no linear \(y\) term. One can replace \(A\) by a coordinate \(x\), keeping \(u,y\). The formal Morse lemma with parameter \(y\) splits the \(u,x\) variables and yields \(u'x'+f(y)\), with both substitutions preserving the axis \(u=y=0\). For clarity, first translate to the unique critical section of the \(u,x\) partials, which is zero when \(y=0\). Diagonalize the nonsingular binary form over the power series ring in \(y\), using the original split coordinates at \(y=0\). Higher changes can be taken to be the identity modulo \(y\) since the original restriction there is exactly \(ux\). The possibility \(f=0\) would give a second surface component locally, on which the mate, vanishing at the mark, would have a positive-dimensional zero set outside \(C\). Thus \(f\) has finite order at least two, and a unit change gives the indicated equation. The local power computation after (8) of the contact theorem shows the index equals \(r_j\). This argument is also the local form used for simple first-symbol zeros in [the normal-carrier analysis, MV1 and RG1](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/normal_carrier_divisor_geometry.md).

Completion preserves the primary symbolic ideals here. The quotients stay pure with smooth reduced support, and localization at its prime still gives the prescribed powers. Principality descends by faithful flatness. Any singular curve on \(F\) would meet \(G\), contradicting the isolated singularities along \(C\). Thus \(F\) is normal by the hypersurface property and Serre’s criterion.

Write \(A_i=-\deg\mathcal E_i\) for the successive symbolic line degrees with sign reversed. Then \(r_j\mid m\), and
\[
  \sum_j\frac1{r_j}=\ell-\frac{16}a,\qquad
  A_i=\ell i-\sum_j\lfloor i/r_j\rfloor
     =16i/a+\sum_j\{i/r_j\}.                                              \tag{4}
\]
Braces denote fractional part. They are indexed over \(0\le i<m\) unless otherwise stated.

Project the actual complete intersection \(X\) finitely to \(\mathbf P^1\) by a pencil with center disjoint from \(C\). The direct image of \(\mathcal O_X\) has splitting shifts
\[
       j+k,\qquad 0\le j<a,\quad0\le k<b
\]
where shift \(t\) means \(\mathcal O(-t)\). This follows by homogeneous freeness over the two pencil coordinates. They are parameters on the Cohen–Macaulay coordinate ring, and the Artin reduction is a binary complete intersection of degrees \(a,b\). Equivalently, lift a homogeneous basis of the reduction, compare Hilbert series and sheafify. On the other hand the saturated flag has successive direct images those of \(\mathcal O_{\mathbf P^1}(-A_i)\) by the degree-four projection of the quartic. The four shifts for each such image are
\[
       \lfloor(A_i+j)/4\rfloor \quad (j=3,4,5,6).
\]

Indeed the four shifts give \(\max(0,4t+1-A_i)\) sections at every twist \(t\), which characterizes the splitting by second differences. Their mean is \((A_i+3)/4\), and their variance is \(u_i(4-u_i)/16\) with \(u_i=(A_i+3)\bmod4\).

The actual shifts have the same mean as the collection from the flag, and their variance is at most its variance. To see the inequality, sections of every twist of a filtered bundle have dimension at most the sum on the quotients. For lists of integer shifts of the same size and sum this implies the sum-of-squares bound by summing \((t+1-j)_+\) over an interval of \(t\) containing all the shifts. Thus, with uniform averaging over the \(m\) indices,
\[
              16(a^2+b^2-2)
 \le 12\operatorname{Var}(A_i)+12\,\operatorname{avg}_i u_i(4-u_i).
                                                                         \tag{5}
\]
This step is valid for every generically curvilinear actual pair in the given embedding, with \(A_i\) the actual symbolic weights for a regular-at-the-generic-point carrier. Simplicity of its zeros enters the next calculation.

For \(r,t\mid m\), elementary averages of residues yield
\[
 12\operatorname{Cov}(i,\{i/r\})=r-1/r,\qquad
 12\operatorname{Cov}(\{i/t\},\{i/r\})=(\gcd(t,r)^2-1)/(tr).
\]
For the first formula condition on the residue modulo \(r\). For the second, the two residues are conditionally independent given their common residue modulo \(\gcd(t,r)\), by the Chinese remainder theorem. Therefore
\[
 12\operatorname{Var}(A_i)=
 \frac{256}{a^2}(m^2-1)+\frac{32}{a}\sum_j(r_j-1/r_j)
       +\sum_{j,k}\frac{\gcd(r_j,r_k)^2-1}{r_jr_k}.                       \tag{6}
\]
Equations (5) and (6) are an exact test for any proposed list, without asymptotics or minimality. The left side of (5) comes from actual global generators. Keeping just the successive line bundles would miss it.

## Concentration and extraction of a surface

Set \(s_j\) temporarily to be the multiplicity of a distinct value \(j\) among the indices. The first term of (6) is less than \(16b^2\), and the rounding term in (5) is at most 48. For distinct positive integers \(r,t\), \(\gcd(t,r)^2/(rt)\le1/2\). Thus
\[
 \tfrac12(s^2-\textstyle\sum_j s_j^2)
      \le s^2-16a^2+80+32U/a \le 80+32U/a.
\]
Since \(\sum_j s_j^2\le s\max s_j\), a most frequent value \(r\) has multiplicity \(s_0=s-O(L)=4a-O(L)\). Here and below \(s_0\) denotes this largest multiplicity. For \(L/a\) sufficiently small, (4) and \(s_0r\le U\) imply
\[
        c_1 a\le r\le c_2 La,\qquad
        A_i\ge\gamma i\ (0\le i<r),\qquad
        \gamma=\frac{16}a+\frac{s_0}r .                                 \tag{7}
\]
All constants are positive absolutes. Set \(d_*=4r/a\), bounded below by a positive constant. Then \(\gamma=(16/d_*)(1+O(L/a))\).

For degree \(z\) the total section capacity of the first \(r\) layers satisfies
\[
 h^0(\mathcal O_{Z_r}(z))
 \le \sum_{i\ge0}(4z+1-\gamma i)_+
 \le 4z+1+\frac{(4z+1)^2}{2\gamma}.
                                                                         \tag{8}
\]
The last estimate is the first term plus the integral of a decreasing function. Taking \(z=\lceil C_1d_*\rceil\) for a sufficiently large absolute constant gives strictly fewer than \(\binom{z+3}3\) sections. Thus a nonzero degree-\(z\) form has order at least \(r\) on \(S\). For small enough \(L/a\) its degree is below \(a\). If every irreducible factor had order \(i<r\), then the leading coefficient on \(\mathcal E_i\) would force its degree at least \(\gamma i/4\). Adding gives \(z\ge\gamma r/4\), impossible since \(\gamma r\ge s_0\) while \(z=O(L)\). Thus there is an irreducible \(H\) of degree \(D=O(d_*)\) with \(v=\operatorname{ord}_C H|_S\ge r\). Bézout and absence of a smaller mate give \(aD>4v\), in particular \(D>d_*\).

To sharpen its degree estimate, take \(z=\lfloor c_3 a\rfloor\) for a small fixed absolute \(c_3>0\) chosen so that \(zD<4r\), possible by \(D=O(d_*)\). We may assume \(D\le z\). Every degree-\(z\) form vanishing on \(Z_r\) must be divisible by \(H\). Otherwise a proper intersection with \(H\) would contain the degree-\(4r\) scheme \(Z_r\). Conversely every such multiple of \(H\) vanishes there. Hence (8) gives
\[
 \binom{z+3}3-\binom{z-D+3}3
           \le 4z+1+\frac{(4z+1)^2}{2\gamma}.
\]
Expanding the left side as \(Dz^2/2+O(D^2 z)\) and using \(1/\gamma=O(D)\) shows
\[
       D\le16/\gamma+O(D^2/a)
           =d_*(1+O(L/a)).
\]
This proves (2).

Put \(h=m/r\). The restriction of \(H^h\) to the carrier lies in \(\mathcal J_m=(G)\) in local frames. Thus the global section obtained by division lifts to a homogeneous form \(J\) since the carrier is a hypersurface. This proves (3) and the degree formula. If \(L=O(1)\), then \(v-r\le(aD-4r)/4=O(1)\). By (4), the \(s_0\) contributions to \(A_v\) and the bound \(A_v\le4D\) give
\[
     s_0 (v-r)/r\ \le\ 4D-16v/a=O(1/a).
\]
Since \(r=O(a)\) and \(s_0\) has order \(a\), integrality forces \(v=r\). In (3) the quotient then has generic order zero.

## The arithmetic constraint

Write \(k=aD-4r>0\). Since \(4r\mid ab\), for every \(p,q\) as in (1) we have
\[
  4r\mid k\big(pk+D(qb-pa)\big).
\]
This follows by reducing \(qD^2 ab\) modulo \(4r\). The product is strictly positive, so (2) gives
\[
  aD\ll 4r\le k\big(pk+D(qb-pa)\big)
      \ll D^2 L(pL+qb-pa).
\]
Cancel \(D\) and use \(D=O(L)\). This proves (1) when \(L/a\) is sufficiently small. In the complementary range (1) holds by reducing the absolute constant, since \(p\ge1\) and \(qb-pa\ge0\).

The comparison is asymptotic and the constants in (1) were not optimized. It does not rule out the cubic sum allowed by a surface's negative intersection index. Nor does it apply the simple-zero formula (4) at a multiple zero.
