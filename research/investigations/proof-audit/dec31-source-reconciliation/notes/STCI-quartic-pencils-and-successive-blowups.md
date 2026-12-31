# Two quartic pencils, the normalization kernel and successive blowups

## Results and scope

Fix the seven-point construction over \(K=k(C)=k(u)\), with \(k\) algebraically closed of characteristic zero. We use the notation of *STCI-pointed-curves-and-residual-classes.md*. Take an integral carrier \(S\subset\mathbf P^3_k\) containing \(C=[s^4:s^3t:st^3:t^4]\). Choose a general binary septic \(D\) and general quadrics \(A_0,B_0\) restricting to \(sD,tD\). Intersect \(S_K\) with \(B_0-uA_0=0\) and delete the seven fixed points over the roots of \(D\). Call the result \(Y\), its marked point \(P=[1:u:u^3:u^4]\), and its hyperplane class \(H\). We use the generality hypotheses of the preceding note, in particular reduced integral pencil members on \(S\) and simple smooth remaining base points. The local computations only require the transverse ambient slice.

Let \(R=\mathcal O_{Y,P}\), with maximal ideal \(\mathfrak m\), multiplicity \(r\), semilocal normalization \(\bar R\) and \(\delta=\dim_K\bar R/R\). Completion at \(P\) does not change the finite quotients below. We work with the resulting reduced plane germ, retaining all branches. For \(r=1\) the local kernel is zero. Assume \(r\ge2\) in the dimension statements.

* The transverse quartic comparisons generate an algebraic subgroup \(G\) of the first blowup kernel. Its dimension lies between \(2r-3\) and \(\binom r2\). There is an exact finite rank formula. Equality with the first kernel holds through multiplicity three and for every ordinary multiple point. It can fail at every multiplicity from four on.
* Tangent members can add information beyond that kernel. A finite list of relations on the partial normalization accounts for all such additions. Even with these members, two degree-46 examples have identical labelled residual classes in the group they generate together with the hyperplane class and the local normalization kernel. The second transforms have different multiplicities.
* The three ratios of the four actual quartic sections, with their joint multiplication on the normalized branches, recover the completed first transform for a general auxiliary pencil. There is also a version with explicit monomial frames valid for every transverse auxiliary slice. With \(\delta\) known, jets modulo the \(2\delta\)-th powers of the branch parameters suffice.

The first two statements refer to line-bundle classes. The last uses functions. “Generate algebraically” means the smallest Zariski-closed algebraic subgroup of the finite-dimensional local unit group. Literal generation by \(k\)-parameter values inside its \(K\)-points can be smaller. We give the literal generators as well.

### Existing theory

[Greuel, Lossen and Shustin, *Introduction to Singularities and Deformations*, I, §3.3, Lemma 3.24 and Proposition 3.26](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/greuel.pdf#page=206) describe the first neighborhood ring of a reduced complex plane germ and iteration to normalization. Their [formula (3.4.5)](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/greuel.pdf#page=219) gives the length \(\binom r2\). The formal Weierstrass argument is included below over \(K\). The [Stacks Project on the delta invariant](https://stacks.math.columbia.edu/tag/0C3Q) gives the normalization-length framework. For unit groups of finite algebras see [Achet, §3.1](https://arxiv.org/pdf/1610.02240#page=15). The quotient on the direction line is the usual generalized Jacobian with modulus, as in Serre, *Algebraic Groups and Class Fields*, Chapter V. These descriptions do not calculate the subgroup for the two specific pencils. The comparison below makes no literature priority claim.

## 1. A first blowup and two coordinates on it

Write the ambient coordinates as \([z:X:Y_0:w_0]\) and put
\[
 q=\frac{XY_0}{zw_0},\quad \eta=\frac{zY_0^2}{X^2w_0},
 \quad x=q-1,\quad y=\eta-1.
\]
Here \(x,y\) are local parameters in the smooth auxiliary quadric at \(P\). On the torus define
\[
 f=1+2x-q^2/\eta,\qquad g=q^2\eta-1-2x .
\]
Their linear parts both equal \(y\). Up to units the quartic pencils through \(C\) have equations \(f-\lambda x,\ g-\lambda x\), with \(x\) at infinity. This is the same tangent convention as in the previous note. Their key identity is
\[
             g-f=\frac{f^2+x^2(2+4x+x^2)}{1+2x-f}.             \tag{1}
\]

Take a finite slope \(\alpha\in k\) avoiding all geometric tangents and with \(\alpha^2+2\ne0\). Write
\[
 t=f-\alpha x,\quad W=x/t,\quad
 c=(g-\alpha x)/t,\quad W'=W/c .
\]
Thus the first blowup is covered over the marked point by \(R_1=R[W]=R[W']\). The exceptional parameter is \(t\), and the tangent scheme is \(\Delta=\operatorname{Spec}(R_1/tR_1)\). Equation (1) gives
\[
 J(W)=(1+\alpha W)^2+2W^2,\qquad
 c=1+tJ(W)+O(t^2),\qquad W'=W-tWJ(W)+O(t^2).              \tag{2}
\]
The variable \(t\) is a local equation on the blowup, distinct from the parameter \(u\) of the base field.

Let \(G_P\) denote the kernel of pullback on \(\operatorname{Pic}(Y)\) when normalizing only \(P\). For the seven-point construction,
\[
            G_1=R_1^\times/R^\times
               \subset G_P=\bar R^\times/R^\times,\qquad
            \dim G_P=\delta .
\]
We identify these groups with their \(K\)-points when using local equations. The identification uses that the units of the normalization of \(Y\) are \(K^\times\). Indeed a unit gives a rational function on the normalized projective carrier with divisor supported only on vertical primes. Each such prime is the whole pullback of a reduced integral fiber cut, since the original generic local ring of the fiber is a DVR. Clearing those signed orders gives a divisor-free section of a pullback of \(\mathcal O(-2M)\), with \(M\) the sum of the orders. Ampleness gives \(M=0\), and projectivity makes the corrected function constant. Undoing the correction gives a function of \(u\). This also proves injectivity for the normalization at \(P\) alone by the units exact sequence. The kernel for normalizing other singular points simultaneously has their local factors too.

After completion, Weierstrass preparation in \(x\) over \(K[[t]]\) gives an equation of degree \(r\), since \(t\) is transverse. Substituting \(x=tW\) and dividing by \(t^r\) gives the monic equation of the strict transform. Thus
\[
 R_1=\bigoplus_{i=0}^{r-1}K[[t]] W^i,\qquad
 R=\bigoplus_{i=0}^{r-1}t^iK[[t]] W^i .
\]
In particular \(I=t^{r-1}R_1\subset R\). With \(B=R_1/I,\ A=R/I\),
\[
    G_1=B^\times/A^\times,\qquad
    \dim G_1=\dim_K(B/A)=\binom r2,\qquad
    \dim(G_P/G_1)=\delta-\binom r2 .
\]
The last number is the sum of the delta invariants still upstairs, weighted by residue degrees. Iteration gives the familiar filtration by successive blowups. All these dimension statements concern the algebraic groups over \(K\).

## 2. Exactly how much the transverse classes generate

For a quartic section \(T\) with nonzero restriction, write \(\rho_T\) for the class of its residual divisor away from \(P\). Thus
\[
                  \rho_T=4H-\partial_P(T),
\]
where \(\partial_P\) uses the indicated local Cartier equation at \(P\) and the unit equation elsewhere. For transverse members, all branch orders agree. Differences within the pencils, together with one cross comparison, have as literal generators in \(B^\times/A^\times\), up to inversion,
\[
       1+(\alpha-\lambda)W,\qquad
       1+(\alpha-\lambda)W',\qquad c .                         \tag{3}
\]
Include \(W,W'\) for the infinite member if transverse. The formulas use the same labels for both pencils and include all transverse \(k\)-members. Scalars and any original local units in \(R\) disappear.

After taking the Zariski closure of the generated subgroup, one gets the image in \(B^\times/A^\times\) of
\[
       K[W]^\times\, K[W']^\times\,\exp(K\log c).
\]
Indeed over \(\bar K\) every invertible polynomial in one variable factors into invertible linear factors up to a scalar. The allowed \(k\)-parameters are Zariski dense in the parameter line. Also \(c-1\) is nilpotent in \(B\), and integer multiples of a nonzero vector are Zariski dense in its line in characteristic zero. Taking Lie algebras now gives the exact answer
\[
 \boxed{\quad
 \dim G=\dim_K\big(A+K[W]+K[W']+K\log c\big)-\dim_K A .
 \quad}                                                       \tag{4}
\]
All sums on the right are **vector-space sums inside \(B\)**. Taking the algebra generated jointly by \(W,W'\) would incorrectly add mixed products. A useful refinement is that the matched comparisons alone generate a unipotent subgroup with Lie space spanned modulo \(A\) by
\[
              \log c,\qquad W'^j-W^j\quad(j\ge1).
\]
This follows by expanding the logarithm of \(c(1+sW')/(1+sW)\) in \(s\) at zero. The ratio is \(1\) modulo \(t\). A linear functional vanishing on every Taylor coefficient vanishes on the rational family and conversely.

### Two layers are always reached

Filter \(B\) by \(t\). The order-\(i\) layer of \(B/A\) is the algebra \(D=K[W]/(F_0(W))\) of \(\Delta\) modulo polynomials of degree at most \(i\), with dimension \(r-1-i\), for \(0\le i\le r-2\). Here \(F_0\) is the monic tangent polynomial of degree \(r\) in this chart.

Either pencil gives the entire order-zero layer, the generalized Jacobian quotient \(D^\times/K^\times\). The matched comparisons give the entire order-one layer when it exists. Indeed (2) gives, modulo \(t^2\),
\[
  W'^j-W^j=-j tW^jJ(W),\qquad \log c=tJ(W).
\]
Together these span \(tJ(W)K[W]\). The elements \(t,tW\) are in \(A\), and division by the quadratic \(J\) leaves precisely a linear remainder. This proves
\[
                 \boxed{2r-3\le\dim G\le\binom r2.}              \tag{5}
\]
For \(r=2\) only the first layer exists. For \(r=3\) these two layers exhaust \(G_1\).

### Ordinary multiple points

For a reduced tangent cone, \(G=G_1=G_P\). Over \(\bar K\) the first transform consists locally of \(r\) smooth branches with distinct exceptional points. Its truncated ring is a product of \(r\) copies of \(\bar K[t]/t^{r-1}\). Each slope algebra contains the separate idempotents by interpolation at its distinct residues. On each branch where \(WJ(W)\ne0\) at the exceptional point, (2) shows that at least one of \(W,W'\) has a nonzero derivative. Its powers generate that entire factor. Only the at most three roots of \(WJ(W)\) remain. Orders zero and one were handled above, and from order two on, \(t^i\) times polynomials of degree at most \(i\) in \(A\) can interpolate arbitrary values at those three points. This proves the claim after base change and hence over \(K\).

### The first kernel need not be filled

Here are two useful ways of seeing the failure. When \(x\) is transverse take \(p=f/x,\ m=g/x\) and denominator \(x\) for both pencils. Then the cross generator is trivial and (4) uses \(K[p]+K[m]\) modulo \(A\).

**Failure in every multiplicity \(r\ge4\).** Put \(d=p^2+2\) and
\[
 F_4(p,x)=d^2+4xd+x^2(16+4d(p-2)).
\]
In \(B_4=K[x,p]/(x^3,F_4)\), (1) gives
\[
 m=p+xd+x^2((p-2)d+4)=p-d^2/4,\qquad d^3=0 .
\]
Both slope algebras therefore lie in \(K[p]\) of dimension at most six. Constants are lost, leaving at most five dimensions in a six-dimensional first kernel. The lower bound gives exactly five. For arbitrary \(r\ge4\) use the closure of the torus equation
\[
   f^{r-4}x^4 F_4(f/x,x)+x^{r+3}v=0,\qquad v=X/z .
\]
It is polynomial in \(x,f,v\), primitive and linear in \(v\), and irreducible after restriction to the torus since \(x,f\) are birational coordinates there with the indicated denominators inverted. It contains the marked quartic. On the auxiliary slice \(v\) is a unit series in \(x,f\), and the first transform has equation \(p^{r-4}F_4+x^3v=0\). Its truncated ring surjects onto \(B_4\), carrying the subring \(A\) and the two slopes onto their preceding versions. Surjectivity of the span upstairs would imply surjectivity downstairs, a contradiction.

**The deficit can grow quadratically.** For \(f^r=x^{2r+1}\) the torus closure is integral and the first transform has \(p^r=x^{r+1}\). Thus \(B=K[x,p]/(x^{r-1},p^r)\), and \(m\in(x,p)\) has \(m^{2r-2}=0\). The two polynomial spaces give \(\dim G\le3r-4\). Even though the first kernel grows quadratically, this particular pair of pencils sees only a linear number of dimensions.

## 3. Including the tangent members

There is a distinction between the subgroup generated by residuals that happens to lie in the kernel and the comparisons one can make by cancelling equal branch orders. The following accounts for both.

Let \(Y'\) normalize just \(P\), and let \(P_b\) denote the points over it. Choose one transverse residual \(\rho_0\). List all the valid tangent members of the two pencils with parameters in \(k\), with residuals \(\rho_1,\ldots,\rho_s\). Omit any identically zero section. The shared class for the infinite slope, if tangent, need only be listed once. For \(d\) distinct geometric tangent directions, \(s\le 2d\). Set
\[
 L=\ker\left(\mathbf Z^{1+s}\longrightarrow\operatorname{Pic}(Y')\right),
 \qquad e_i\longmapsto 4H'-\sum_b\operatorname{ord}_{P_b}(T_i)[P_b].
                                                               \tag{6}
\]
Here each \(T_i\) is expressed in a local frame. With \(G_{\rm lit}\) the literal subgroup in (3), one has
\[
 \langle \rho_T\rangle\cap G_P(K)=
 G_{\rm lit}+\left\langle\sum_{i=0}^s n_i\rho_i:
                   n\text{ runs through a basis of }L\right\rangle .
\]
Indeed every other transverse member differs from \(\rho_0\) by a generator in (3), and (6) tests the remaining combination exactly. A principalization upstairs gives the local unit downstairs by taking the ratio of the principalizing section of \(4(\sum n_i)H'\) to \(\prod_i T_i^{n_i}\) at the branches. For comparisons requiring direct cancellation, impose instead \(\sum n_i=0\) and \(\sum n_i\operatorname{ord}_{P_b}(T_i)=0\) for each \(b\). To test membership in the full normalization kernel, use \(Y^\nu\) in (6).

Here is a useful uniform bound. Write \(h\) for the number of geometric branches. In the seven-point setup
\[
 \dim\overline{\langle\rho_T\rangle\cap G_P(K)}
    \ \le\ \min\{\delta,\ \dim G+(h-d)+\operatorname{rank}L\},
 \qquad \operatorname{rank}L\le s\le 2d .                         \tag{7}
\]
In fact the geometric torus ranks of \(G_P\) and \(G\) are \(h-1\) and \(d-1\). This follows from residues on the normalization and on the tangent scheme, using the surjection in §2. After splitting off the torus over \(\bar K\), the remaining group is a vector group by the logarithm. Each additional element contributes at most one dimension there. Thus (4) and (6) give an exact procedure as well. Take the vector span of the projected extra elements modulo \(G\) and add the dimension of the torus quotient minus the rank of the lattice of its characters taking torsion values on every extra element. These dimensions add since a connected subgroup of a torus times a vector group splits in characteristic zero.

For the bound on \(\operatorname{rank}L\), the transverse class has infinite order even on \(Y^\nu\). To see this, write \(a=\deg S\), let \(\Gamma_b\) be the primes above \(C\) on \(S^\nu\), and put \(e_b=\operatorname{ord}_{P_b}(T_0)\). The class on \(Y^\nu\) comes from
\[
                 4H-\sum_b e_b\Gamma_b\quad\text{on }S^\nu .
\]
The inclusion \(\operatorname{Cl}(S^\nu)\hookrightarrow\operatorname{Pic}(Y^\nu)\) follows by the argument of §4 of the preceding note. Delete the finitely many points over the seven fixed points, then blow up the remaining \(N=4a-7r>0\) simple smooth base points. This adds \(N\) free exceptional classes. Restricting to the generic fiber kills only the common fiber class \(2H-\sum E_j\), since each vertical prime is the whole reduced fiber. Thus the old class group injects. As \(\sum_b e_b[\kappa(P_b):K]=r\), intersection with \(H\) gives \(4a-4r>0\). Here \(a\ge3r\) for \(S\ne Q\) by restricting to the fixed quadric \(Q\) containing \(C\), and \(S=Q\) has \(r=1\). This proves (7). For a unibranch germ at most two extra dimensions are possible. In particular the last family of §2 gives at most \(3r-2\) dimensions even after including tangencies.

## 4. The same labelled classes with different blowups

Consider the following two germs over \(K\), with normalization parameter \(s\) and \(b=y-2x^2\).

| Germ | \(x\) | \(b\) | \(b/x\) | \(b/x^2\) |
|---|---|---|---|---|
| A | \(s^4\) | \(s^{10}+s^{19}\) | \(s^6+s^{15}\) | \(s^2+s^{11}\) |
| B | \(s^4\) | \(s^{13}+s^{19}\) | \(s^9+s^{15}\) | \(s^5+s^{11}\) |

**Realization by surfaces.** Use the torus equations
\[
 F_A=(b^2-x^5)^2-4b x^{12}-x^{19},\qquad
 F_B=b^4-4b^2x^8-x^{13}+2x^{16}-x^{19}.
\]
Substitution verifies the equations. The four conjugates under \(s\mapsto i s,\ i^4=1\), are distinct in both examples, so the equations are irreducible over \(k(x)\) and over \(K((x))\). The torus has coordinates \(v=X/z,q,\eta\). The equations are independent of \(v\), hence give exactly the displayed germs on every auxiliary slice transverse to \(C\) at the mark. Clearing with \((zw_0)^{19}X^8\) gives integral surfaces of degree 46 containing \(C\). Indeed \(q^i\eta^j\) has exponent vector \((-i+j,i-2j,i+2j,-i-j)\), and the componentwise minima in both equations are \((-19,-8,0,-19)\). These are attained using \(q^{19},\eta^4\) and the nonzero constant terms at \(q=\eta=0\), respectively 113 and 49. No coordinate factor remains. A common general auxiliary pencil works for both.

**Normalization and first transform.** Over \(K[[x]]\), bases for the two completed rings are
\[
 (1,b,b^2-x^5,b(b^2-x^5)),\qquad (1,b,b^2,b^3).
\]
Their respective sets of orders are \((0,10,29,39)\) and \((0,13,26,39)\), each distinct modulo four. Counting gaps in each residue class gives \(\delta=(78-6)/4=18\) in both cases. The two kernels are vector groups of dimension 18. Put \(w=b/x\). Substitution and division by \(x^4\) give in both cases
\[
 B=R_1/x^3R_1=K[x,w]/(x^3,w^4),\qquad A=K[x,xw]\subset B .
\]
Here \(A,B\) denote the finite algebras of §1. The two functions \(p=f/x,\ m=g/x\) have identical expressions in these algebras. All transverse comparisons therefore agree with their labels, and they fill the six-dimensional first kernel algebraically. Indeed
\[
 m=w+3x+2xw+4x^2+x^2w,\qquad
 p=w+x(1+2w-w^2)+O(x^2).
\]
Modulo \(x\), use \(m,m^2,m^3\). Modulo \(A\) and \(x^2\), the elements \(p-m,m^4\) give \(-xw^2,12xw^3\). Finally \(m^5=90x^2w^3\).

**Tangent members.** Each pencil has just one tangent parameter, \(\lambda=0\), of contact eight. After division by \(x^2\) their unit classes, up to factors from \(R^\times\), have logarithms
\[
             \log(1+a_\pm(x)b/x^2),\qquad
             a_+(0)=1,\quad a_-(0)=1/3.
\]
This follows by using \(f=((1+2x)y-x^2)/(1+y)\) and \(g=x^2+(1+x)^2 y\). The two logarithms are independent modulo \(R_1\) in both examples. In A, no element of \(K[[s^4,s^6+s^{15}]]\) has a nonzero coefficient at \(s^2\) or \(s^{13}\). These coefficients of the logarithms are \((a,-a^2)\) for \(a=a_\pm(0)\). In B use \(s^5,s^{10}\), absent from \(K[[s^4,s^9+s^{15}]]\), with coefficients \((a,-a^2/2)\). In either case the two vectors are independent.

**Which classes actually occur?** For these two carriers, \(H\) and \(\partial_P(x)\) are independent modulo \(G_P\). On the normalized surface the latter corresponds to \(4\Gamma\) for the unique prime over \(C\). If \(nH\sim m\Gamma\), intersection with \(H\) forces \(m=0\) when \(n=0\). Otherwise a rational section of \(\mathcal O(n)\) with this divisor is an eigenvector for the torus of weights \((0,1,3,4)\). Indeed the divisor is invariant and projectivity and normality make any two translates proportional. Both middle coordinate points lie on the surfaces, since their equations have weight 84 while the pure middle powers would have weights 46 and 138. All points over them are fixed by the connected torus and lie off \(\Gamma\). The section is a unit at those points, so its character would have to equal both fiber characters, of weights \(n\) and \(3n\) up to common sign. This is impossible. The class-group injection of §3 proves the asserted independence.

Consequently the two normalized residual values \(4H-\partial_P(x)\) and \(4H-2\partial_P(x)\) are independent. Only the difference of the two tangent residuals contributes beyond the transverse comparisons. Thus the algebraic closure of the intersection with \(G_P\) has dimension **seven**. If \(H\) is adjoined, the two separate corrections \(\rho_{\rm tan}-2\rho_{x}+4H\) become available and the dimension is **eight**. Identify the first kernels by the common truncated algebra, match the two corrected logarithms, and extend linearly to the full 18-dimensional kernels. Sending \(H,\partial_P(x)\) to their counterparts then identifies the groups generated by \(G_P(K),H\) and all labelled residual classes, respecting every label and the first kernel. This assertion concerns these marked groups, without an identification of the full Picard groups or a filtration by valuation.

**The next blowup distinguishes the germs.** The first transform has multiplicity four and tangent \(w=0\) in both. On blowing it up, the coordinates are \(x,b/x^2\). Their orders give multiplicities **two** and **four**. In particular, even the multiplicity sequence cannot be recovered from the two labelled families of classes with the specified group structure.

## 5. A recovery result for the actual pencil ratios

The missing information can be kept within the same two pencils. Retain their ratios as functions on the normalized branches with joint multiplication. There is a direct inverse in the smooth ambient blowup.

In the monomial frames obtained by dividing the first pencil by \(X^4\) and the other by \(Y_0^4\), choose sections
\[
 T_+(\lambda)=\frac{\eta}{q^2}(f-\lambda x),\qquad
 T_-(\lambda)=\frac{g-\lambda x}{q^2\eta}.
\]
At infinity take the corresponding multiples of \(x\). Two ratios within pencils and one across them give
\[
  \frac{T_+(\infty)}{T_+(\alpha)}=W,\qquad
  \frac{T_-(\infty)}{T_-(\alpha)}=W',\qquad
  E=\frac{T_-(\alpha)}{T_+(\alpha)}=\frac{c}{\eta^2}.
\]
The marks and choices of scalar in these formulas are part of the input. From (1) and \(\eta=q^2/(1+2x-f)\) it follows that
\[
 \begin{aligned}
 W'-W&=-tWJ(W)+O(t^2),\\
 E-1&=t\big((\alpha^2+2)W^2-1\big)+O(t^2).
 \end{aligned}                                                   \tag{8}
\]
The two coefficients have no common zero. At \(W=0\) the second is \(-1\), and at \(J(W)=0\) it is \(-2(1+\alpha W)\), which cannot vanish there.

At every geometric point of the exceptional divisor in this chart, \(W\) together with one of the two differences in (8) is a system of local coordinates on the smooth blown-up plane. More explicitly, at fixed \(W\) the difference with nonzero coefficient has a power-series inverse giving \(t\). Thus **the two within-pencil ratios alone suffice away from the three exceptional directions \(WJ(W)=0\)**. The ratio across pencils supplies the missing derivative at all three. This uses the first terms to check invertibility and the full functions to perform the inverse.

Since \(W\) separates the distinct exceptional points, the closed semilocal algebra generated by the three ratios inside the completed normalization is precisely the completed \(R_1\). One can work over \(\bar K\) and interpolate the idempotents at all finite orders, then descend the unique inverse. Alternatively, choose a \(K\)-linear combination of the two differences whose \(t\)-coefficient is a unit at every point of the finite tangent scheme. Invert that coefficient in the semilocal algebra and revert one series. This recovers \(t\), hence the original ring as the closed \(K\)-subalgebra generated by \(t,tW\). Iterating the ordinary operation of adjoining \(\mathfrak m_i/\ell_i\) at each singular point, with \(\ell_i\) transverse there, now gives every successive transform and the incidences of its points. The embedded coordinates also allow one to track the exceptional divisors.

### Using a common frame for the four sections

A common frame instead of two monomial frames leaves \(W,W'\) unchanged. Normalize the third ratio by its value on the exceptional divisor. It becomes
\[
 E_{\rm raw}=\frac{(Y_0/X)^4}{u^8}\,E
      =(v/u)^8\eta^2 c/q^4,\qquad v=X/z .
\]
For a known general auxiliary pencil this version works too. Write \(\dot v\) for the coefficient of \(t\) in \(v\) at fixed \(W\), obtained from the auxiliary equation by implicit differentiation. The coefficient of \(t\) in \(E_{\rm raw}-1\) is
\[
       8\dot v/u+J(W)+2(1+\alpha W)-4W .
\]
We need to check only the three zeros of \(WJ\). At \(J=0\) we have \(W\ne0\). Varying the lift of the second auxiliary quadric by a multiple of \(zw_0-XY_0\) changes \(\dot v\) by an arbitrary \(k\)-multiple of \(u^4W/D(1,u)\). Thus a general lift works at both roots. At \(W=0\), \(q=1\), so in the chart \(z=1\) we have \(Y_0=v^3\eta,\ w_0=vY_0\). Denote the auxiliary quadrics by \(A_0,B_0\), with restrictions \(sD,tD\) to the original parametrized quartic. Decompose
\[
 D(1,v)=D_0(v^3)+vD_1(v^3)+v^2D_2(v^3).
\]
On this quadric \(B_0-vA_0=(Y_0-v^3)D_2(Y_0)\), by expansion of the restrictions of the quadrics. Differentiating \(B_0-uA_0=0\) gives \(\dot v=-u^3D_2(u^3)/D(1,u)\). The coefficient in question is \(3-8u^2D_2(u^3)/D(1,u)\), nonzero for general \(D\). The same inversion applies. The monomial-frame version (8) needs no such generality.

### Finite input

When \(\delta\) is known, the normalized series in these formulas can all be taken modulo \(s_b^{2\delta}\) on each branch, using the *same* parameter per branch for all ratios. Indeed a reduced plane germ is Gorenstein. For the conductor \(\mathfrak c\), finite duality gives
\[
       \dim_K(R/\mathfrak c)=\delta,\qquad
       \dim_K(\bar R/\mathfrak c)=2\delta .
\]
For the first equality, dualize \(0\to R\to\bar R\to\bar R/R\to0\) over \(R\). The dual of \(\bar R\) is the conductor, \(\operatorname{Ext}^1_R(\bar R,R)=0\) by depth, and \(\operatorname{Ext}^1_R(\bar R/R,R)\) has length \(\delta\). See also [Greuel, Lossen and Shustin, I, (3.4.12)](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/greuel.pdf). Each branch exponent of the conductor is therefore at most \(2\delta\). The product of the indicated branch ideals lies inside \(R\). Perform (8) in the finite product of jet rings, form the subalgebra generated by the recovered \(t,tW\), and take its full inverse image in the normalization. This recovers the complete local ring exactly. A known upper bound on \(\delta\) works as well.

The reason this changes the answer is visible in (4) and (8). The Lie span in (4) adds separate spaces of powers. The inverse in (8) uses products of the series from the two pencils in one ring. The examples in §4 show precisely where passing to line-bundle classes can lose that information.
