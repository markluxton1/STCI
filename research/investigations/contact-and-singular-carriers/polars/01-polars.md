# Singular curves of the smaller surface and the primitive case

This is a standalone argument for the investigation based on STCI main `1132587e`. All fields in the geometry are algebraically closed of characteristic zero. Degrees of line bundles on a rational curve use its parameter line. Proof checks and the scope of the external inputs are recorded separately.

## Statement

**Theorem 1.** Suppose two homogeneous forms of positive degrees in four variables have common reduced zero set the smooth rational quartic
\[
 C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3.
\]
Then there is a point of \(C\) at which **both** surfaces are singular. The same argument works for any smooth rational quartic given the exclusion of equations of degree at most four for that embedding.

A primitive multiple curve is locally contained in a smooth surface at every point. For a codimension-two complete intersection in a smooth threefold, the tangent-space criterion says this is equivalent to one of its equations having nonzero differential at each point. The choice of equation can vary with the point. Thus the theorem eliminates the primitive case. It allows intersections which are curvilinear generically but fail to be primitive at finitely many points, as well as ones with transverse embedding dimension two generically.

The reason to look at the smaller surface is numerical. Primitivity forces a large finite intersection of its singular scheme with the other surface. The singular scheme can have a curve part. A plane section limits the degree of this part, and residual duality limits the remaining finite contribution. The calculation must count the finite contribution even when the curve accounts for most of the length.

## A bound for three forms

Let \(h_1,h_2,h_3\) be forms of degree \(d\ge2\) in \(\mathbf P^3\), where \(P=V(h_1,h_2)\) is a proper complete intersection. Let \(T\) be the maximal pure curve in \(V_P(h_3)\), obtained by quotienting its structure sheaf by the maximal finite-support subsheaf. Allow \(T\) empty. Put \(L=d^2-\deg T\). For a degree-\(b\) form \(G\) containing no component of \(T\),
\[
 \operatorname{length} V_P(h_3,G)\ \le\ b(d^2-L)+L^2/d. \tag{1}
\]
The argument works over any algebraically closed field.

Indeed, let \(R\subset P\) have ideal in \(P\) equal to the annihilator of \(h_3\). Multiplication identifies \(\mathcal O_R(-d)\) with \(h_3\mathcal O_P\), a subsheaf of a pure curve. Hence \(R\) is locally Cohen–Macaulay if nonempty. At generic points the Artin rings of \(P\) are Gorenstein, so taking a double annihilator there recovers the original ideal. Globally the double annihilator has pure quotient, since the quotient embeds locally in a finite sum of copies of \(\mathcal O_P\) by multiplication by generators of the first annihilator. Consequently
\[
 \mathcal I_{T/P}=\mathcal H om_P(\mathcal O_R,\mathcal O_P)
                =\omega_R(4-2d).
\]
The last equality is [finite duality](https://stacks.math.columbia.edu/tag/0E31) on the Gorenstein curve \(P\). In particular \(\deg R=L\). The finite-support subsheaf \(K\) of \(\mathcal O_{V_P(h_3)}\) fits into
\[
 0\longrightarrow\mathcal O_R(-d)\longrightarrow\omega_R(4-2d)
 \longrightarrow K\longrightarrow0.
\]
If \(L=0\), \(K=0\). Otherwise, with \(p_a=1-\chi(\mathcal O_R)\),
\[
 z=\operatorname{length}K=(4-d)L+2p_a(R)-2. \tag{2}
\]
Cutting by \(G\) counts \(b\deg T\) on the pure curve and at most \(z\) on the finite part. No regularity of \(G\) on the finite part is being assumed.

**Genus estimate.** Take a general plane section \(Z\) of \(R\), then the Artin reduction of its saturated homogeneous coordinate ring by a general linear form. Its Hilbert vector \(h_i\) sums to \(L\), and its ideal \(J\subset k[x,y]\) contains a regular pair of degree \(d\) from \(P\). Indeed the last line misses \(P\). The first difference of the Hilbert function of \(R\) dominates the Hilbert function of \(Z\), because the plane equation is regular on the saturated ring of \(R\) and saturation of its plane quotient can only reduce dimensions. For \(n\) sufficiently large,
\[
 Ln+1-p_a(R)\ \ge\ \sum_{i=0}^n(n-i+1)h_i,\qquad
 z\le\sum_i (2i+2-d)h_i. \tag{3}
\]

Here is a short proof of the bound on the right. For a nonzero subspace \(V\subset k[x,y]_j\) of dimension \(r\), one has \(\dim(xV+yV)\ge r+1\), with equality only for \(V=f k[x,y]_{r-1}\). To see this, use \(xV\cap yV=xyU\) where \(U=\{q:xq,yq\in V\}\). Strict growth follows for instance from the extreme leading monomials. In the equality case \(\dim U=r-1\) and \(V=xU+yU\) for \(r>1\), so induction proves the assertion. Hence \(h_i\) is nonincreasing once it drops below \(i+1\). Moreover \(h_d<h_{d-1}\) when \(h_{d-1}>0\), and the strict decrease continues while positive. For the first strict drop, \(J_d\) is basepoint free, so it cannot equal a minimally growing space from a nonzero proper \(J_{d-1}\), which would have a common factor. If \(J_{d-1}=0\), the regular pair itself gives the claim. In later degrees use basepoint freeness of \(J_j\) for \(j\ge d\).

In the square \(0\le x,y<d\) of lattice points, take on diagonal \(x+y=i\) the \(h_i\) points with smallest \(x\). The preceding inequalities make this set \(D\) closed under decreasing either coordinate. In particular after \(i=d-1\) the left edge advances one step, and the strict drop leaves room for both predecessors. Write \(r_x,c_y\) for its row and column lengths. Summing the odd numbers in each initial interval gives
\[
 \sum_i(2i+2-d)h_i=\sum_x r_x^2+\sum_y c_y^2-dL\le L^2/d.
\]
For the last inequality expand the nonnegative sum
\(\sum_{x,y}(\mathbf 1_D(x,y)-r_x/d-c_y/d+L/d^2)^2\).
This proves (1). The proof allows nonreduced curves, disconnected curves and finite embedded components.


## Passing from a surface to its plane section

Let \(F\) be any integral degree-\(a\) surface, \(a\ge3\), let \(\Sigma_F\) be the projective scheme cut out by all four partial derivatives, and let \(G\) have degree \(b>0\) with \(\Sigma_F\cap V(G)\) finite or empty. Denote its length by \(W_F\). If \(g\) is the geometric genus of a general plane section and \(d=a-1\), there is an integer \(L\) such that
\[
 d+2g\le L\le d^2,\qquad W_F\le b(d^2-L)+L^2/d. \tag{4}
\]
The proof also retains (2)–(3) for this same \(L\).

Take a general plane \(H=(x_0=0)\). Use the partials in the three directions in its underlying vector space as \(h_1,h_2,h_3\). Outside \(\Sigma_F\) their common zeros form the fiber of the rational gradient map over the general dual point \([H]\). This fiber is finite or empty by dimension. The singular scheme has dimension at most one, so two general combinations form a regular pair. Changing basis among the three preserves their base scheme. The curve \(T\) in (1) lies set-theoretically in \(\Sigma_F\). On \(H\) the three partials give the full projective Jacobian of the integral plane section. Thus \(H\) cuts \(T\) properly, and
\[
 d^2-L=\deg T\le \sum_p\tau_p(F|_H)
       \le\sum_p\mu_p(F|_H)\le 2\sum_p\delta_p(F|_H)
       =(a-1)(a-2)-2g .
\]
Here \(\tau\) and \(\mu\) are the Tjurina and Milnor numbers, using the local equation with and without the function in the derivative ideal, respectively. The [reduced plane curve formula](https://arxiv.org/pdf/1505.07075#page=1) is \(\mu=2\delta-r+1\) for \(r\) analytic branches. These characteristic-zero computations may be made over \(\mathbf C\) by descent and extension of algebraically closed fields. The plane genus identity is adjunction and normalization. The full Jacobian cut is a closed subscheme of the cut in (1), giving (4).

## The length forced by local primitivity

Let \(C\) more generally be a smooth integral space curve of degree \(n\) and genus \(p\). Suppose \(F_a,G_b\) intersect with sole reduced support \(C\), with no common singular point, \(m=ab/n>1\), and write \(N=4n+2p-2\). In the application \(a\le b\). The actual scheme \(X\) is locally \(u=v^m=0\), where \(u\) is a smooth defining surface and \(C=(u,v)\). This follows by working on that smooth surface, where the remaining equation cuts the Cartier divisor \(mC\). For the nilradical \(J\) write \(\deg(J/J^2)=-\ell\). Its powers have successive quotients \((J/J^2)^{\otimes i}\) for \(0\le i<m\). Comparing their Euler characteristics with complete-intersection adjunction gives
\[
 (m-1)\ell=n(a+b)-N. \tag{5}
\]
The kernel of \(N^*_{C/\mathbf P^3}\twoheadrightarrow J/J^2\) is a line bundle of degree \(\ell-N\). The first normal equations are sections of its twists of degrees \(c_a=na-N+\ell\) and \(c_b=nb-N+\ell\), with no common zero. If both degrees are positive, both sections are nonzero. Then both equations are integral, since each positive-degree factor meets the other equation in a curve supported on \(C\) and a product of two such factors vanishes to order at least two there.

For the next calculation assume the first normal equation of \(F\) is nonzero, as holds under the positivity conditions above. At any zero of that section, choose local coordinates \(u=G,v,t\), with \(t\) a parameter along \(C\). After multiplying by a unit, \(F=uA+v^m\). The completed projective Jacobian ideal is generated by the function and its local derivatives by Euler's identity, so this change preserves the ideal. Modulo \(u\) it becomes \((A(t,0,v),v^{m-1})\). Its length is \((m-1)\operatorname{ord}_t A(t,0,0)\) by successive powers of \(v\) or the multiplication determinant. These are all the points of the Jacobian cut. Thus
\[
 W_F=(m-1)c_a=b(a^2-aN/n+n). \tag{6}
\]
The calculation only used smoothness of \(G\) at those points. It places no isolatedness condition on the singularities of \(F\).

## The normalization inequality

Assume \(F\) integral and regular at the generic point of \(C\), with \(G\) cutting out \(C\) set-theoretically. This step allows common singularities. Write \(H\) also for the hyperplane class pulled back to the normalization \(S\). The inverse Cartier divisor of \(G\) has pure codimension one and just one prime component, since the normalization is finite and is an isomorphism at the generic point of \(C\). Its reduced curve maps finitely and birationally to the smooth \(C\), so we again write \(C\) for it. On \(S\),
\(mC\sim bH,\ C^2=n^2/a\).
A general pulled-back plane section is smooth by Bertini, avoids the singular points and normalizes the integral plane section downstairs. Thus \(K_S H=2g-2-a\).

On the minimal resolution \(\pi:Y\to S\) let \(C'\) be the strict transform and \(K_{\rm rel}=K_Y-\pi^*K_S\), with numerical pullback. Adjunction on \(C'\simeq C\) gives
\[
 \frac{n(n-2+2g)}a-n-2p+2
   = \frac{n^2}a-(C')^2-K_{\rm rel}C'
   \ \ge\ \frac{n^2}a-\lfloor n^2/a\rfloor. \tag{7}
\]
Indeed \(K_Y\) intersects every exceptional curve nonnegatively by minimality and adjunction. The negative definite intersection matrix has nonpositive inverse entries, so \(K_{\rm rel}\le0\). The exceptional square also gives \((C')^2\le n^2/a\). This is [the normalized sectional genus argument, R-0133](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/normalization_sectional_genus_adjunction.md). It needs neither a Gorenstein normalization nor an assumption about singularities away from the mark.

## The quartic contradiction

For \(n=4,\ p=0\) use \(a,b\ge5\). For the fixed embedding this is [the quartic exclusion with factor reduction, R-0001](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/quartic_carrier_exclusion.md). For arbitrary smooth rational quartics the corresponding external input is [Djaljapayan, Theorem 1.1](https://arxiv.org/pdf/2612.26121#page=2). No quintic exclusion is used.

Equation (5) gives
\[
 \ell=\frac{16a+16b-56}{ab-4},\quad
 (\ell a-16)(\ell b-16)=4((\ell-7)^2+15).
\]
Both factors are positive since \(b(\ell a-16)=16a-56+4\ell\), and similarly on the other side. The fraction decreases in each variable for \(a,b\ge5\), so \(0<\ell\le104/21<5\). Also \(4\nmid\ell\) by (5). The two first-normal degrees are positive. Factoring the indicated three integers and imposing \(4\mid ab\) gives the following entire list. [Ellia, Corollary 16](https://arxiv.org/pdf/1409.3801#page=8) already removes \((13,16)\) and \((28,33)\). We include them to give an independent check using just the polar method.

Use
\[
 g_0=\left\lceil(2a+8-a\lfloor16/a\rfloor)/8\right\rceil,
 \quad L_0=d+2g_0,\quad
 E(L)=W_F-b(d^2-L)-L^2/d .
\]
By (4) and (7), \(E(L)\le0\) somewhere in \([L_0,d^2]\). The function is concave. The entries use (6).

| \(a\) | \(b\) | \(m\) | \(\ell\) | \(g_0\) | \(L_0\) | \(W_F\) | \(dE(L_0)\) | \(E(d^2)\) |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 6 | 26 | 39 | 3 | 1 | 7 | 494 | 81 | 369 |
| 9 | 48 | 108 | 2 | 3 | 14 | 2568 | 1148 | 2056 |
| 10 | 28 | 70 | 2 | 3 | 15 | 1932 | 531 | 1203 |
| 12 | 18 | 54 | 2 | 3 | 17 | 1908 | 107 | 577 |
| 13 | 16 | 52 | 2 | 3 | 18 | 2040 | -36 | 312 |
| 17 | 220 | 935 | 1 | 6 | 28 | 51370 | 18576 | 47274 |
| 18 | 118 | 531 | 1 | 6 | 29 | 31270 | 9189 | 26357 |
| 19 | 84 | 399 | 1 | 6 | 30 | 25074 | 5904 | 19242 |
| 20 | 67 | 335 | 1 | 6 | 31 | 22378 | 4131 | 15519 |
| 22 | 50 | 275 | 1 | 7 | 35 | 20550 | 4025 | 11289 |
| 28 | 33 | 231 | 1 | 8 | 43 | 22770 | 1715 | 3087 |

The only residual possibility is \(a=13,b=16,L=18\), since then \(E(19)=119/12>0\). Here \(d=12\) and (1) before the genus estimate requires \(z\ge24\). The diagram of area 18 from (3) actually gives \(z\le0\). Let \(w\le12\) be its longest row or column, transposing if necessary. If \(w\le6\) the sum of row and column squares is at most \(2wL\le216\). Otherwise remove a row of length \(w\). In the remaining \(t=18-w\) cells the sum of squares is at most \(t^2+t\), since distinct ordered cells share at most one row or column. Restoring the row adds at most \(w^2+w+2t\). The resulting upper bound \(w^2+w+(18-w)(21-w)\) is at most 210 on \(7\le w\le12\) by convexity. In both cases subtracting \(dL=216\) proves the claim. This completes the proof of Theorem 1.

## A uniform consequence for rational curves

**Theorem 2.** For a smooth rational curve of degree \(n\ge4\) in \(\mathbf P^3\), a primitive complete intersection supported on it cannot have smaller degree \(a>n^2\).

Indeed \(c_a,c_b>0\), and (7) gives \(L\ge L_*=(2-2/n)a+1\). Set \(\theta=L_*-n\). Then (6) gives \(E(L)=b(L-\theta)-L^2/(a-1)\). At \(L_*\) it is positive, since
\[
 L_*^2/(a(a-1)) < (2-1/n)^2/(1-1/n^2)<4\le n.
\]
At the other endpoint \(E((a-1)^2)>0\) for \(b\ge a+1\). In fact its value at \(b=a+1\) is \(2a^2/n+(n-7+2/n)a+n+1>0\), and it increases with \(b\). In equal degrees (5) gives \(0<\ell<2\), since \(a>n^2\), hence \(\ell=1\). Then \((a-n^2)^2=n^4-4n^2+3n\) lies strictly between \((n^2-2)^2\) and \((n^2-1)^2\). This proves the assertion. In particular the family \(a=n^2+1\) used in [Ellia, Remark 18](https://arxiv.org/pdf/1409.3801#page=8) to show the limits of his numerical tests is excluded for rational curves.

## What the method retains

Equation (4) concerns an actual singular scheme and a given proper cut of it. Even the isolated singular points need not account for all the length in (6). Conversely, bounding only the singular curve degree would omit the term \(z\). With common singularities, (4) and (7) still apply for an integral carrier generically smooth along \(C\), and (6) requires correction. If the carrier is singular generically on \(C\), its singular scheme has no proper mate cut there. The two failures are geometrically distinct.

An exact arithmetic replay is provided in [the supporting script](polar.py). The table is a convenience. The only searches in this proof are divisions of the displayed small integers.
