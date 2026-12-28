# When both normal quadratics vanish

*Embedded complete intersections on the rational quartic · 26 December 2026*

Work in characteristic zero over an algebraically closed field. Let \(C=[s^4:s^3t:st^3:t^4]\), \(Z=(F_a,G_b)\) a proper complete intersection supported on \(C\), \(a\le b\), \(ab=4m\), and \(Y=Z:C\). Write \(I=I_C,\ J=I_Y,\ E=I/I^2=\mathcal O(-7)^2\). Degrees of bundles are on \(\mathbf P^1\). Adjunction gives the marked quotient
\[
  J/I_Z=T=\mathcal O(14-4(a+b)).
\]

Suppose the generic normal plane has a nodal equation. After splitting and straightening it the pair has the form
\[
  XY,\qquad X^r+cY^s,\qquad r\ge s\ge2,\quad r+s=m,\quad c\ne0 .
\]
This is the two-line case of the preceding note. The present question is what happens when **neither equation retains a quadratic term**. There are three different issues.

* The Hilbert function records how the dimensions change. Two moving branches with their higher coefficients and the identification of their last powers determines the entire embedded limit.
* At the least possible vertical multiplicity, a cubic tells us exactly which of two changes occurs when the tangent directions stay apart and \(r>s\ge4\).
* In a whole range of degrees those least possible losses cannot suffice, even allowing simultaneous collisions of the directions. In fact, if \(16\le a\le b\) and \(s<r\le5s/4\), the total excess over the least multiplicities is at least \((m-4b+2)/3\).

The last two statements are deductions below. The constants in the last statement were chosen for a simple proof. The general inequality in §5 is sharper. There is no claim of a list of all globally realizable types.

## 1. How large a boundary is this?

Fix a transverse parameter and write \(h_i=\dim\mathfrak n^i/\mathfrak n^{i+1}\) in the plane algebra. The generic sequence is
\[
 (1,\underbrace{2,\ldots,2}_{s-1},\underbrace{1,\ldots,1}_{r-s+1}).
\]
The two quadratic terms disappear precisely when \(h_2=3\). There is one extra independent quadratic product for \(s\ge3\), two for \(s=2\). The total length stays fixed.

Macaulay's plane complete intersection criterion, recalled in [Jelisiejew–Masuti–Rossi, (3.2)](https://arxiv.org/pdf/2202.04021#page=7), says a finite plane O-sequence beginning \(1,2\) and ending in 1 occurs exactly when successive values differ by at most one. Thus at order three the possibilities for a single fiber are
\[
               (1,2,3^{[i]},2^{[j]},1^{[l]}),
      \qquad i,j,l\ge1,\quad 3+3i+2j+l=m ,
\]
where brackets denote repetition. At order \(p\ge3\) the sequence rises to \(p\), then descends one level at a time with repetitions. Consequently \(m\ge p^2\) and its last degree \(d\) satisfies
\[
          d\le\min\{r,\ m-1-(p-1)^2\}.
\]
Indeed the shortest sequence has length \(p^2\) and last degree \(2p-2\). Each extra entry adds one degree. Also every product of \(r+1\) generators vanishes generically, hence everywhere by flatness. More generally the initial partial sums of the special sequence dominate those of the generic one by matrix rank. These tests alone do not give a specialization theorem.

The [Briançon–Iarrobino dimension formula, Bayer–Chen–Jiang, Theorem 2.4](https://doi.org/10.1093/imrn/rnad263) gives dimension \(m-\sum e_i(e_i+1)/2\) for each punctual Hilbert function stratum, where \(e_i\) are the successive drops starting at order \(p\), including the final drop to zero. On a stratum admitting plane complete intersections there are \(p\) drops of one, so its open complete intersection part has dimension \(m-p\). The nodal condition is open and nonempty for each order-two type above. In particular order two has dimension \(m-2\), order three \(m-3\), and order four \(m-4\). This counts ideals in a fixed plane. It gives neither adjacency of particular strata nor dimensions in the space of homogeneous equations on the quartic.

## 2. An exact elementary description of the embedded limit

Keep a fixed lift of the base parameter \(t\), put \(D=k[[t]], K=k((t))\), and choose a general linear projection \(y\) in the normal plane. Write the two generic branches as \(x=yL(y), x=yS(y)\), with coefficients in \(K\) after splitting. The tangent slopes \(L_0,S_0\) are integral for a general projection. Higher coefficients can have poles.

Take the pairs in
\[
 K[y]/y^{r+1}\ \oplus\ K[y]/y^{s+1}
\]
with equal constants and divide by the line spanned by \((y^r,c' y^s)\), where \(c'\ne0\) records the actual leading coefficients of the second equation along the branches. In this quotient evaluate the monomials
\[
 x^i y^j\ \longmapsto\
 (y^{i+j}L(y)^i,\ y^{i+j}S(y)^i),\qquad i+j\le r.
\]
Take their **\(D\)-span** \(B\), including 1. Compute the special algebra as \(B/tB\), retaining the two distinguished elements \(x,y\). One can do this by ordinary column reduction over a discrete valuation ring. Reducing the individual Laurent coefficients before taking the span gives the wrong operation.

Indeed on two transverse branches every pair of series with equal constants is the restriction of an ambient series. Multiplying the second equation by functions vanishing on either branch kills all powers above its two leading powers and leaves just the indicated one-dimensional relation. Thus the generic quotient has dimension \(m\). The span is closed under multiplication and is free of rank \(m\). Its kernel consists of exactly the integral equations which vanish generically, since a flat quotient has no \(t\)-torsion. This proves uniqueness and exhaustiveness for fixed generic embedded data. In the equal-chain nonsplit case one can extend the parameter to split the branches and retain data descending to the original field. Flat base change preserves the construction.

Retain a limit precisely when its special ideal needs two generators and has no quadratic part. The generator count is \(\dim I_0/(x,y)I_0\) for the special plane ideal \(I_0\). Jets through degree \(r+1\) suffice since every monomial of that degree is a relation. The two generators lift by flatness and Nakayama. The generic line of last powers intersected with \(B\) gives a primitive line, the local adjunction line. Indeed the determinant obtained by writing the two equations against \(x,y\) generates it and stays nonzero on the complete intersection special slice. Removing this line gives the predecessor. On each slice this deletes the final one in its Hilbert function.

For \(r>s\), write \(y^r=t^f\cdot\text{unit}\cdot\tau\) for a frame \(\tau\) of that line, choosing \(y\) nonvanishing on the limiting long direction. Then \(d=r\) exactly when \(f=0\). All degree-\(r\) products are integral multiples of \(y^r\), as follows by restriction to the long tangent. The number \(f\) is a vanishing order on the base, and need not equal \(r-d\).

This describes the local embedded algebra, including all higher losses. The following smaller tests avoid constructing it in many cases.

## 3. The cubic at a simultaneous zero

Suppose \(s\ge3\). There is a single generic quadratic up to scale. By an invertible change of the two local generators write
\[
 F_2=t^\alpha Q,\qquad G_2=0,\qquad Q\text{ primitive},\quad \alpha>0 .
\]
Subscripts indicate homogeneous pieces in \(x,y\). Thus \(G\) is the combination obtained by cancelling the quadratic after first removing its common coefficient factor. All row operations are local.

Put \(x=uz,\ y=u\), and let
\[
       A=F/u^2,\qquad H=G/u^3 .
\]
Write \(v\) for the intersection length of \(A,uH\) in \(t,u\) at a general slope \(z\) over the point. Equivalently, take \(z\) indeterminate. This is the number of copies of the vertical direction line in the intersection after dividing both equations by \(u^2\). Additivity of intersection length gives
\[
 v=\alpha+\operatorname{length}(A,H)_{\rm general\ slope}.
\]
The last length is zero exactly when \(G_3(0)\ne0\) as a binary cubic. This is the rank-one case of [R-0159, §2](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/vertical_comparison_layers.md). Call \(v=\alpha\) a minimal loss. Vanishing of this cancelled cubic is independent of the adapted choices. It allows the other equation to have a cubic.

### Distinct limiting directions and minimal loss

All roots of the cancelled cubic lie at the limiting directions. In fact a component of \(A=H=0\) is contained in \(u=0\) because the original intersection is supported on \(C\). At a minimal loss there is no vertical component left in this pair. Two equations in the smooth threefold cannot have an isolated point. So every zero of \(H(0,0,z)\) is a limit of a horizontal branch. A branch of exponent \(n\) occurs with length \(n-3\), by dividing its second equation by \(u^3\).

For \(r>s\ge4\) both directions occur, so the cubic has a double and a simple root. The following table is exact. Let \(X\) vanish on the long direction and \(Y\) on the short direction.

| Cancelled cubic up to scale | Order \(f\) of the long power in \(T\) | Last degree on the slice |
|---|---:|---:|
| \(X^2Y\) | \(\alpha\) | \(<r\) |
| \(XY^2\) | \(0\) | \(r\) |

If \(r>s=3\), the short branch is absent from \(A=H=0\), the cubic is \(X^3\), and \(f=2\alpha\). For equal exponents there is no distinguished long power. Each limiting direction of exponent greater than three still occurs. If the two limiting directions coincide the nonzero cubic has a triple root. The table does not apply there.

**Two examples with the same \(txy\) and \((r,s)=(13,11)\).** Take the long tangent to be \(x=0\).

\[
\begin{array}{c|c|c|c}
 F&G&f& d\\ \hline
 txy+x^{10}+y^7&x^2y&1&11\\
 txy+x^6+y^{12}&xy^2&0&13
\end{array}
\]

For \(F=txy+x^i+y^j,\ G=x^p y^q\) the length is \(pj+qi\) on every slice by intersecting with the two axes. The generic orders along the branches are \(p(j-1)+q\) and \(p+q(i-1)\). In the first example \(y^{13}=t x^{11}\) in the algebra. On the special slice \(x^{11}=-xy^7\ne0\) and all degree-twelve products vanish. In the second \(y^{13}=-x^6y\ne0\) on the special slice. These assertions also follow by counting the remaining monomials against length 24. These are flat local examples only.

## 4. Proof and a bound including arbitrary excess

Assume \(r>s\ge3\). Write \(\ell=r-s,\ k=\operatorname{ord}_t(S_0-L_0)\), the contact of the **primitive** directions. Let \(g_L,g_S\) be the first nonzero coefficients of the restrictions of \(G\) to the two branches of \(F\), in degrees \(r,s\). We use two elementary identities
\[
 \operatorname{ord}_t(g_Lg_S)=-2\alpha-v,\qquad
 f=-\alpha-k-\operatorname{ord}_t g_L
   =\alpha+v+\operatorname{ord}_t g_S-k .                   \tag{1}
\]

For the first identity take \(y=0\) to be a general direction. Prepare \(F\) as a monic polynomial in \(x\) over \(D[[y]]\) times a unit. This is the usual power series division, obtained recursively by dividing the error at each step by the initial power of \(x\) modulo \((t,y)\). The determinant of multiplication by \(G\) modulo this polynomial is \(y^m\) times a unit. Its \(y\)-order on each of the generic and special slices is the intersection length by row reduction. First reduce \(G\) modulo the monic polynomial over \(D[[y]]\). Over \(K[[y]]\) split off the two linear factors through the origin. They contribute \(g_Lg_S\) to the coefficient of \(y^m\).

For the remaining factor set \(y=0\) and write \(F=x^2a(t,x), G=x^2b(t,x)\) there. The remaining factor is the monic preparation of \(a\), since \(a(t,0)\) has order \(\alpha\). On this factor the determinant for \(x^2\) has order \(2\alpha\), and the determinant for \(b\) has order \(\operatorname{length}D[[x]]/(a,b)=v\) by the general direction choice. Determinants multiply, proving the assertion.

For the second identity take \(x'=x-yL(y)\) over \(K\). Then \(F=U x'(x-yS(y))\), with \(U(0,0)\) of \(t\)-order \(\alpha\), and \(G=x' B+y^r(g_L+\cdots)\). Writing these against \(x',y\) gives the adjunction determinant \(U(x-yS(y))y^{r-1}(g_L+\cdots)\). As \(r>s\), only the long branch contributes in degree \(r\), giving the factor \(L_0-S_0\) times \(y^r\). This determinant represents the original frame because the coordinate change has determinant one. This proves (1).

**Proof of the table.** At a separated direction \(i\) of exponent \(n_i>3\), let \(b_i\) be its multiplicity in the nonzero special cubic. Prepare \(H\) there in \(z\) as a monic polynomial of degree \(b_i\) times a unit. The determinant of multiplication by \(A\) on this factor is \(u^{n_i-3}\) times a unit of \(D[[u]]\). Indeed its zeros are confined to \(u=0\) and the generic length is \(n_i-3\). Over \(K[[u]]\) split off the simple local branch \(z=Z_i(u)\) of \(A\). The factor \(z-Z_i(u)\) in this determinant contributes \(H(t,u,Z_i(u))\) up to a unit of order zero in \(t\) at \(u=0\), by monic division. The remaining factor of \(A\) at \(u=0\) is \(t^\alpha\) times a unit near this separated root, giving order \(\alpha b_i\) in the determinant. Hence \(\operatorname{ord}_t g_i=-\alpha b_i\). For an absent direction \(n_i=3\) this holds with \(b_i=0\) by evaluation. Substitution into (1) gives \(f=(2-b_S)\alpha\).

**Arbitrary losses, including simultaneous root contact.** For \(s\ge4\) one has
\[
             \boxed{f\le(\ell-1)k+2v-\alpha.}             \tag{2}
\]
For \(s=3\) the same argument gives \(f\le(\ell-1)k+2v\).

Here is a divisibility proof. Write \(h=s-3,\ w=v-\alpha\). At a general slope on the vertical line let \(N\) be the least nonnegative integer killing \(u^h\) by multiplication by \(t^N\) modulo \(A,H\), with \(N=0\) if that ring is zero. Set
\[
 b_0=\min\{\alpha,\operatorname{ord}_t G_3(t)\},
\]
using the minimum coefficient order and allowing infinity for the zero cubic. Modulo \(u\) the length there is \(b_0\). For \(h\ge1\) the ideal generated by \(u^h\) has length at most \(w-b_0\), hence \(N\le w-b_0\). For \(h=0\) use \(N\le w\).

Near the limiting short direction one can write, with integral coefficients,
\[
     t^N u^h(z-L_0)^{\ell+1}=C_1 A+B_1 H .              \tag{3}
\]
Indeed it vanishes on the vertical component at its generic point by construction. On the generic short branch it vanishes to order at least \(h\), and on the long one to order at least \(h+\ell+1\). These suffice since the lengths there are \(h,h+\ell\). The only fact about complete intersections needed for this passage is that a curve cut properly by two equations in a smooth threefold has no embedded points. Thus vanishing at every generic point gives membership. If the ideal is the unit ideal, the assertion is immediate.

On the short branch (3) gives
\[
 B_1(t,0,S_0)=t^N(S_0-L_0)^{\ell+1}/g_S .
\]
When \(k>0\) the long branch lies in the same neighborhood, and the extra exponent in (3) gives \(B_1(t,0,L_0)=0\). Thus evaluation at \(S_0\) gains at least \(k\) orders. For \(h\ge1\) setting \(u=0\) in (3) also gives \(t^{\alpha-b_0}\mid B_1(t,0,z)\), since \(A(t,0,z)=t^\alpha Q\) and \(H(t,0,z)=G_3(t,z,1)\). The two gains add because after division by this power of \(t\) the evaluation at \(L_0\) still vanishes when \(k>0\). Consequently
\[
 \operatorname{ord}_t g_S\le N+\ell k-\alpha+b_0 .
\]
Insert this in (1) and use \(N+b_0\le w\). For \(h=0\) omit the gain \(\alpha-b_0\). This proves both bounds. At a point with a surviving quadratic the same calculation uses \(\alpha=v=0\) and recovers \(f\le(\ell-1)k\).

When \(s=2\) the quadratic pencil is independent generically. The two quadratics have one common primitive linear factor. The elementary predecessor note §5 gives \(f=e+v\) where \(e\) is the determinant order after removing that factor. The single-quadratic cancellation used in (2) does not apply.

## 5. One pair of homogeneous equations

Let \(r>s\ge4\). Write \(d_1,d_2\) for the degrees of the maps to the direction line, long first. The vanishing linear forms give sublines \(R_i=\mathcal O(-7-d_i)\) of \(E\). Put
\[
 D_0=d_1+d_2=\sum k,\quad A_0=\sum\alpha,\quad V=\sum v,
 \quad W=V-A_0,\quad P=\sum f,\qquad \sigma=a+b.
\]
The first equality of degrees is the determinant of the two directions. The global constraints are
\[
\begin{aligned}
 P&=(7-d_1)r-4\sigma+14,\qquad d_1\le6,\\
 V&=7m+28-8\sigma-(r-2)d_1-(s-2)d_2,\\
 A_0+D_0&\le4b-14 .
\end{aligned}                                                    \tag{4}
\]
The first comes from the nonzero product \((E/R_1)^r\to T\), as in the merging-lines note. The second is the [exceptional intersection formula, §1](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/vertical_comparison_layers.md). For a quick check, intersect the two divided divisors \(aH-2E_{\rm exc}, bH-2E_{\rm exc}\) with the exceptional surface. Their restrictions there have types \((4a-14,2),(4b-14,2)\). The curve on that surface has cycle of type \((V+(r-2)d_1+(s-2)d_2,m-4)\). The exceptional normal bundle has type \((7,-1)\). Equating the two intersection numbers gives the formula. The last constraint follows because at least one actual degree-\(e\) equation has a nonzero coefficient of the primitive quadratic, a section of \(\mathcal O(4e-14-D_0)\) vanishing at least along the common zero divisor. Replace \(b\) by \(a\) if the lower-degree equation has a quadratic.

Summing (2) gives \(P\le(\ell-1)D_0+V+W\). Eliminate \(P\) using
\[
 2P=\ell(7-d_1)+(s-2)D_0-4d_1+V .
\]
With \(R=\ell(7-d_1)+(3s-2r)D_0-4d_1\) we obtain
\[
 \boxed{R\le A_0+3W,\qquad 3W\ge R+D_0-4b+14 .}          \tag{5}
\]
This separates the contribution of actual quadratic coefficients from the excess requiring a vanishing cancelled cubic.

**No simultaneous loss.** With \(A_0=W=0\), the condition
\[
                       \boxed{3s\ge2r+4}
\]
makes \(R\ge\ell(7-d_1)+4d_2>0\), impossible. This is precisely the earlier inequality \(s\ge2(r-s)+4\). It is a sufficient threshold. For fixed \(m\), it reads \(5s\ge2m+4\), selecting asymptotically one fifth of the unequal integer splits \(r+s=m,\ r>s\ge2\). This is a count of labels only.

**Even allowing simultaneous losses.** Suppose \(a\ge16\) and \(0<\ell\le s/4\). Then
\[
                     \boxed{3W\ge m-4b+2>0 .}               \tag{6}
\]
Indeed \(s\ge4m/9\) and \(m\ge4b\), so \(s-2\ell-3>0\). If \(D_0\ge4\), then
\[
 R+D_0\ge\ell+(s-2\ell-3)D_0
        \ge4s-7\ell-12\ge m-12 .
\]
Apply (5). If \(D_0\le3\), (4) gives directly
\[
 W\ge7m+42-20b-(r-3)D_0
   \ge 16m/3+51-20b
   \ge (m-4b+2)/3 ,
\]
using \(r\le5m/9\) and \(m\ge4b\). This proves (6). Consequently at some simultaneous zero the cancelled equation must start in degree at least four on the slice. The other equation may still start in degree three. The excess counts length, not distinct points.

### The exact source condition

The inequalities use the degrees and leading coefficients of genuine forms. To test an entire proposed embedded family one needs the full spaces of forms. Given a pure embedded predecessor \(Y\) and a marked surjection \(J/IJ\to T\), let \(\mathcal K\subset J\) be the kernel of the composite on \(J\). Require the local limits of §2 to be the ideals of \(\mathcal K\) in the chosen charts. Set \(U=\mathcal K/I\mathcal K\) and require
\[
 U\simeq\mathcal O(-4a)\oplus\mathcal O(-4b).
\]
Take the images of the complete spaces \(H^0(\mathbf P^3,J(a)),H^0(\mathbf P^3,J(b))\) in the corresponding twists of \(U\). They land there since the two twists of \(T\) have degrees \(14-4b,14-4a<0\). Here \(a,b\ge6\) follows by restricting order-two forms to the unique quadric, as in the preceding note. The determinant of two images is a scalar. It must be nonzero for some pair.

This is necessary and sufficient. The two lifts then generate \(\mathcal K\) along \(C\) by Nakayama. Any common surface would meet \(C\), and the degree \(4m=ab\) exhausts the proper intersection. Conversely an actual pair gives exactly this frame. See the repository's [penultimate equation bundle](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md). Without a specified family one can impose the same equations directly on the two global coefficient vectors as in §6 of the preceding note. Local changes of rows supply no extra global sections.

## 6. Scope

The classical Hilbert function theorem classifies single fibers. The repository already gives the vertical multiplicity, its cubic test, and the homogeneous generation test. The additional calculations here track the top product through the cubic and higher losses and bound the total excess forced by homogeneous degrees. I found no matching statement of the table or (5)–(6) in the sources checked.

The two-line case is open dense in each order-two plane complete intersection Hilbert function stratum, by irreducibility and the explicit nodal examples. It misses curvilinear generic algebras, generic order at least three, and order-two types with no nodal member in their quadratic system. The order-three strata are one dimension smaller in the punctual plane. The homogeneous locus can concentrate on exceptional strata. These counts give no estimate of the fraction of STCI candidates eliminated. What remains open here is which higher losses can occur **together** for a single homogeneous pair, even in the range of (6).
