# Large local indices from low-degree contact

This argument is for smooth space curves over an algebraically closed field of characteristic zero. The carrier can be nonnormal. The only regularity required of the carrier is smoothness at the generic point of the marked curve. All degree assertions concern actual homogeneous equations. The comparison with STCI main uses commit 1132587e7c8522d30556664d9b88dfd2c5e3aec1.

## The statement and its use

Let \(S=V(F)\subset\mathbf P^3\) be integral of degree \(a\). Let \(C\) be a smooth integral curve of degree \(n\) and genus \(g\) on \(S\), generically in its smooth locus. Suppose **some** positive-degree homogeneous equation \(G\) intersects \(S\) with reduced support precisely \(C\). For \(p\in C\), let \(r_p\) be the least positive integer for which the symbolic ideal of that multiple of \(C\) is principal at \(p\). Set \(R=\max r_p\). We use the symbolic ideal defined by order at the generic point of \(C\), including on a nonnormal surface. These are the local indices downstairs. They can differ from the indices on a normalization.

**Contact theorem.** Let \(H\) be an irreducible form of degree \(d<a\) containing \(C\). Write \(v=\operatorname{ord}_C(H|_S)>0\). Either \(H\) is itself a mate, or
\[
       \boxed{\quad (a-d)v/d\ \le\
        \max_{p:\,r_p\nmid v}\big(r_p-(v\bmod r_p)\big)
                 \ \le\ R-1.\quad}                                      \tag{1}
\]
In particular the indexing set in (1) is nonempty in the latter case. There is a stronger weighted version in (9) below.

**Consequence.** If there is no mate of degree less than \(a\), then for \(1\le d<a\) put
\[
 h=\begin{cases}
 \lfloor dR/a\rfloor,& 2d\le a,\\
 \lfloor d(R-1)/(a-d)\rfloor,&2d>a .
 \end{cases}
\] Necessarily
\[
 \boxed{\quad
 \binom{d+3}{3}\le \sum_{i=0}^h
         \max(0,nd+1-n^2i/a).
 \quad}                                                                  \tag{2}
\]
In particular, if \(2d\le a\),
\[
 R\ge \frac{a}{d}
      \left(\left\lceil\frac{\binom{d+3}3}{nd+1}\right\rceil-1\right).
                                                                         \tag{3}
\]
Taking \(d\) near \(a/2\) gives \(R\ge a^2/(12n)-O_n(a)\). In fact for \(n=4\) the right side of (3) with \(d=\lfloor a/2\rfloor\) exceeds \(a^2/48\) for \(a\ge5\), since at \(a=5\) the ceiling gives \(R\ge5/2\), and for \(d\ge3\) even dropping it suffices by \(8(d^2+6d-13)-a(4d+1)\ge42d-105>0\).

For the fixed quartic, consider a solution with the least possible smaller degree \(a\). Whenever the smaller surface is generically regular along \(C\), **one point must have index greater than \(a^2/48\)**. This applies to arbitrary common singularities, including a nonreduced common first-symbol divisor. The smaller form is automatically integral, since each of its factors would have to contain the whole curve. In particular, a sequence of integral carriers generically regular along this quartic, each admitting a mate, with largest local index \(o(a^2)\) and \(a\to\infty\) must eventually admit a mate of smaller degree. This conclusion uses the maximum of the local indices. A large least common multiple of many small indices does not suffice. The result leaves the possibility of a large local index and leaves the case of two generically singular equations.

The [cumulative argument](../review/indices/cumulative-bound.md) strengthens the quartic bound to \(R>a^2/24\) under the same hypotheses. See its [independent check](../review/further/cumulative.md).

The comparison exploits the genus of a particular truncation on a second integral surface. The full CI has a fixed genus irrespective of its support. The usual genus comparison for that full scheme has strict slack, as explained in [the program's genus and threshold analysis](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/genus_and_threshold_limits.md).

## An integral containing surface

If \(Z\) is any nonempty locally Cohen–Macaulay projective curve of degree \(N\) on an integral surface of degree \(d\) in \(\mathbf P^3\), then
\[
        2p_a(Z)-2\le N(d-4)+N^2/d-\epsilon(N,d),\qquad
        \epsilon(N,d)=(d-1)f(d-f)/d,\quad f=N\bmod d.                                        \tag{4}
\]
This is [Zhiyu Liu, Lemma 4.1 and (8)](https://arxiv.org/pdf/2407.20161#page=15) in twice-genus notation. It includes multiple curves and allows a singular or nonnormal surface. Here is an elementary splitting proof at that generality.

Project the surface finitely to a plane from a point outside it. Write \(E\) for the direct image of the ideal of \(Z\) on the surface and \(E_0=\bigoplus_{j=0}^{d-1}\mathcal O(-j)\) for the direct image of the structure sheaf. The second formula follows from the monic equation of the surface. Take a general line in the target whose inverse plane section is integral by Bertini. The restriction of \(E\) embeds into \(E_0\) there, with cokernel of length \(N\), since the line cuts the projected curve properly and its equation is regular on the direct image of \(\mathcal O_Z\). Thus the restriction is a vector bundle \(\bigoplus \mathcal O(b_i)\) of rank \(d\), with \(b_1\ge\cdots\ge b_d\). Consecutive differences are at most one. Indeed multiplication by the remaining linear coordinate maps this bundle to its twist by one. A gap of at least two would make the high-degree summands invariant at the generic point. But there the coordinate generates the degree-\(d\) field extension of the integral plane section, acting on itself.

The line sequence bounds \(h^0(E(t))\) by \(\sum_i h^0(\mathcal O_{\mathbf P^2}(t+b_i))\) by summation from sufficiently negative twists. The sheaf embeds into \(E_0\), so there are no negative tails to add. For large \(t\) compare Euler characteristics. The sum of the \(b_i\) is \(-d(d-1)/2-N\), and their sum of squared deviations from the mean is at most that for \(0,-1,\ldots,1-d\), by the pairwise-difference formula and the gap bound. Hence
\[
 \sum b_i^2-\sum_{j=0}^{d-1}j^2\ \le\ (d-1)N+N^2/d.
\]
Now \(\chi(E(t))-\chi(E_0(t))=-Nt+p_a(Z)-1\). Expanding the split upper bound with \(\chi(\mathcal O_{\mathbf P^2}(x))=(x^2+3x+2)/2\) gives (4) without the remainder.

For the correction, \(b_i+i-1\) form a weakly increasing integer list of sum \(-N\). Each of its initial sums is at most that of the increasing list consisting of \(f\) copies of \(-\lfloor N/d\rfloor-1\) followed by \(d-f\) copies of \(-\lfloor N/d\rfloor\). Indeed replacing the two most distant entries by one step toward each other and sorting can only increase sums of the smallest entries. Undo the addition of \(i-1\). The resulting balanced list majorizes the original decreasing \(b_i\), so has at least as large a sum of squares by convexity. Its sum of squares improves the preceding upper bound by exactly \(\epsilon(N,d)\). This proves (4).

## The local comparison on the first surface

Let \(\mathcal J_i\) be the symbolic ideal of order \(i\) on \(S\), \(\mathcal J_0=\mathcal O_S\), and \(Z_i\) its subscheme for \(i>0\). The quotients \(\mathcal E_i=\mathcal J_i/\mathcal J_{i+1}\) are line bundles on \(C\). Indeed they are killed by the curve ideal, torsion free by definition and generically of rank one. Each \(Z_i\) is a pure curve, since a subsheaf supported at finitely many points would vanish generically and thus vanish by symbolic saturation. Write \(\mathcal L=\mathcal E_1\), \(\deg\mathcal L=-\ell\). Fix \(p\). Let \(d_i\) be the vanishing order of \(\mathcal L^i\to\mathcal E_i\) at \(p\). Thus \(d_0=d_1=0\), and \(d_{i+j}\ge d_i+d_j\) by multiplication.

Let the mate have degree \(b\), and \(m=ab/n\). Its local equation generates \(\mathcal J_m\) by purity of a Cartier section on a hypersurface. For any locally principal \(\mathcal J_r=(h)\) one has
\[
 \mathcal J_{r+i}=h\mathcal J_i,\qquad d_{r+i}=d_r+d_i .
\]
Indeed a section in the left ideal first lies in \((h)\), then division gives exactly the generic order test for \(i\). Multiplication by \(h\) is an isomorphism on the corresponding layers. Division with remainder shows that \(r=r_p\) divides \(m\) and every principal order there. With \(q_p=d_r/r\), set
\[
 w_{i,p}=i q_p-d_i .
\]
This sequence is periodic of period \(r\), subadditive and nonnegative. For the last fact use \(d_{ir}\ge r d_i\). At a smooth point it vanishes identically. Furthermore \(w_{i,p}=0\) precisely when \(r_p\mid i\). To check the nontrivial direction lift a local basis of \(\mathcal E_i\) to \(u\in\mathcal J_i\). The multiplication \(\mathcal E_i^r\to\mathcal E_{ir}\) has vanishing \(d_{ir}-r d_i=0\), so \(u^r/h^i\) is a local unit. If \(x\in\mathcal J_i\), then \(xu^{r-1}\in\mathcal J_{ir}=(u^r)\), so \(u\) generates.

The complementary multiplication for the pure local CI \((F,h)\) gives
\[
 d_i+d_{r-1-i}=d_{r-1}\ (0\le i<r),
 \qquad w_{i,p}+w_{-1-i,p}=c_p:=w_{r-1,p}.                                \tag{5}
\]
To see perfection directly, complete and choose a lift of a parameter on \(C\). The algebra of the multiple is free of rank \(r\) over the parameter DVR by purity. It has a perfect multiplication pairing to the DVR by lifting a functional nonzero on the socle of the Artin complete intersection in the closed fiber. The saturated order-\(i\) submodule has orthogonal complement the order-\((r-i)\) submodule, since the claim holds generically in the truncated one-variable algebra and both submodules are saturated. Perfection on the complementary line quotients follows by extending linear functionals from a saturated submodule over a DVR. The top quotient is identified with the DVR by the chosen functional. The equality of the vanishing orders follows. For \(r=1\) the identity is immediate.

Globally \(\mathcal E_m=\mathcal O_C(-b)\), so \(\sum q_p=\ell-n^2/a\). In particular
\[
 \deg\mathcal E_i=-n^2 i/a-\sum_p w_{i,p}.                                \tag{6}
\]
This uses only the actual mate and the local orders. The [symbolic flag criterion IX1 and IX2](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/symbolic_flag_cartier_index.md) gives the equivalent period and increment tests. The standard power and complementary-layer calculations may also be compared with [the intrinsic index and socle analysis](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/normal_index_socle_and_torsion.md) and [saturated curvilinear duality](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/normal-geometry/curvilinear_genus_and_defects.md). The definition of \(d_i\) here always uses the order-\(i\) line quotient, including when \(i=r\).


## The genus correction and its bound

Add the Euler characteristics of the layers in (6). Using (5) over full periods and complete intersection adjunction on \(Z_m\), of degree \(nm=ab\), gives
\[
 \sum c_p=n(a-4)+n^2/a+2-2g.
\]
Indeed \(2p_a(Z_m)-2=m(2g-2)+n^2m(m-1)/a+m\sum c_p\) equals \(nm(a+b-4)\). For every \(v\ge1\), not necessarily a Cartier order, the same summation gives
\[
 2p_a(Z_v)-2= nv(a-4)+n^2v^2/a-\sum_p\Delta_p(v),
 \qquad \Delta_p(v)=v c_p-2\sum_{i=0}^{v-1} w_{i,p}.                       \tag{7}
\]
For the quartic the local genus correction also appears in [Djaljapayan, Proposition 2.4, formula (2.5)](https://hexagonmath.org/pdf/2612.05475v1#page=3), with gradient order \(c_p+q_p\). The use of a second integral surface here is independent of the quintic exclusion.


Locally set \(u=v\bmod r_p\), \(r=r_p\), and suppress \(p\). Full periods cancel in \(\Delta\). The symmetry and subadditivity give
\[
 \Delta(v)=\sum_{i=0}^{u-1}(w_{i-u}-w_i)
           =\sum_{i=u}^{r-1}(w_i-w_{i-u})
           \le (r-u)w_u .                                                \tag{8}
\]
In particular \(\Delta=0\) for \(u=0\). This is a local estimate regardless of the behavior of the normalization. On an end-marked \(A_{r-1}\) surface \(tx=y^r,\ C=(x,y)\), the order-\(i\) class of \(y^i\) has vanishing \(\lfloor i/r\rfloor\). Indeed reduce to the basis \(1,y,\ldots,y^{r-1}\) over the power series ring in \(t,x\). Thus \(w_i=\{i/r\}\) and (8) is an equality. Braces denote fractional part.

The actual equation \(H\) gives a nonzero section of \(\mathcal E_v(d)\), and its integral surface contains the whole \(Z_v\) by symbolic saturation. Let \(k=ad-nv\), the degree remaining outside \(C\). Equation (6) and the comparison between (7) and (4) now give
\[
 \boxed{\quad
 \sum_p w_{v,p}\le nk/a,\qquad
 \frac{nv(a-d)k}{ad}+\epsilon(nv,d)\ \le\ \sum_p\Delta_p(v)
    \ \le\ \sum_{p:\,r_p\nmid v}(r_p-(v\bmod r_p))\,w_{v,p}.
 \quad}                                                                  \tag{9}
\]
If \(k=0\), the original proper intersection is pure with cycle \(v[C]\), so \(H\) is a mate. If \(k>0\) division gives (1).

## From contact to the existence of a smaller mate

In the absence of a mate of degree below \(a\), apply (1) to every irreducible factor of an arbitrary nonzero form \(J\) of degree \(d<a\). Factors not containing \(C\) have order zero. Additivity of order and the common bound \(a-\deg H\ge a-d\) give
\[
 \operatorname{ord}_C(J|_S)\le d(R-1)/(a-d).
\]
For \(2d\le a\) use the point attaining the maximum in (1) for each factor of degree \(e\le d\) and positive order \(v\). Its index must satisfy \(r_p>v\), since \(r_p-(v\bmod r_p)\ge (a-e)v/e\ge v\) and \(r_p\nmid v\). Thus \(r_p-v\ge(a-e)v/e\), or \(v\le eR/a\). Summing gives the sharper cutoff in (2). Consequently restriction to \(Z_{h+1}\) is injective in degree \(d\). Its successive twisted line bundles have degrees at most \(nd-n^2i/a\) by (6). A line bundle of degree \(j\) on a smooth curve has at most \(\max(0,j+1)\) independent sections. This proves (2) and (3). The contrapositive produces an actual smaller mate. In fact if (2) fails, every nonzero vector in the kernel of restriction to \(Z_{h+1}\) has a factor giving one. The argument does not use global generation of the symbolic ideal in a prescribed degree.

For a second numerical form, the right side of (2) is at most
\[
 (h+1)(nd+1)-n^2 h(h+1)/(2a)
\]
when \(h\le ad/n\). In this range solving the quadratic, or just comparing leading terms at \(d=\lfloor xa\rfloor\), gives
\[
 \liminf R/a^2\ \ge\
 \frac{1}{n}\left(1-\sqrt{1-x/3}\right),\qquad 0<x\le1/2,
\]
along unbounded carrier degrees with no smaller mate, for a curve of fixed degree. If the cutoff exceeds \(ad/n\) the estimate is already stronger. At \(x=1/2,n=4\) this is approximately \(0.02178\). These constants are lower bounds and carry no existence assertion.

## Further reading

The proof separates two issues that a finite local index does not settle by itself. The [normalized and downstairs criterion](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/normalized_hodge_almost_cartier_monoid.md) uses the existence of a numerical ray and the descent of an almost-Cartier class. Here the given mate supplies the ray and the local periods, and low-degree restriction on the same carrier gives a new obstruction. Neither an arbitrary collection of local integers nor a homogeneous expression over the function field is such a mate.
