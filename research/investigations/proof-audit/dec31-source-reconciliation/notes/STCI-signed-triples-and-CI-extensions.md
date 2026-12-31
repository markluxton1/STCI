# What a collision has to remember for complete intersections

**28 December 2026 · Translated rational quartics · Characteristic zero**

Work over an algebraically closed field in a fixed $\mathbf P^3$. The two signed limits first differ in degree five. Neither triple alone is a CI. But the sign can decide whether a specified larger scheme is a CI, even with its cycle and all the other components fixed. Section 1 gives an example in every cluster length $n\ge3$. Sections 2–5 verify the pair map, the determinant coordinate, its exceptions and the actual equations. Section 6 explains which information to retain.

### Prior results and scope

I used the [December 28 reconciliation](https://github.com/markluxton1/STCI/tree/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/proof-audit/dec28-source-reconciliation), especially the [working agreement](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-moduli-working-agreement.md), the [finite collision calculation](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-S12-flatness-counterexample.md), [three colliding marks, §§2–6](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-three-colliding-marks.md) and [the moduli paper, sections 06–09](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/proof-audit/dec28-source-reconciliation/moduli/paper/STCI-moduli.tex). The reconciliation preserves claims for review. In particular the earlier numerical quartic table uses a different tangent.

* For ordered triples on a smooth surface the complete-triple construction retains the length-three scheme as well as the doublets. See [Evain, §§1.2 and 6](https://arxiv.org/pdf/math/0107041). At one extension of a finite scheme on a smooth surface the adjacent nested Hilbert scheme is the projectivization of the universal ideal. See [Addington, §3.1](https://content.algebraicgeometry.nl/2016-2/2016-2-011.pdf). The elementary fixed-fiber argument is below.
* [Haiman–Sturmfels, Theorem 3.6](https://arxiv.org/pdf/math/0201271) gives reconstruction from a very supportive set of degrees for a fixed multigraded Hilbert function. It does not say that any chosen pair of determinants is sufficient. The project already has an [exact invariant CI test](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/endpoint_torus_weight_relations.md) and a [last-step test for a fixed singleton predecessor](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/penultimate_coordinate_sections.md).
* The gap addressed here is the effect of this particular refinement on the equations, including after adjoining other components. The normalized ratio and quintic detection also appear in the earlier December 28 discussion. No priority claim is intended.

## 1. A CI test that genuinely depends on the missing coefficient

Use $[z:X:Y:w]=[1:s:us^3:vs^4]$ and put $q=u/v$, $x=q-1$, $y=u-1$. For $n\ge3$ take
$$
 P=z^2X^5Y-X^8-5z^4(XY-zw)^2,\qquad
 H_c=Y^4-cXYw^2+(c-1)zw^3,\qquad
 G=\prod_{j=1}^n H_{c_j}.
$$
Choose distinct general scalars $c_j$. The equations $P,G$ restrict to $-X^8,Y^{4n}$ on the disjoint line $z=w=0$, so form a proper CI. On the torus, up to units, their factors are
$$
 f=u-1-5(u-v)^2,\qquad
 g_c=1-c\alpha+(c-1)\beta,\qquad
 \alpha=q^{-2}/u,\quad \beta=q^{-3}/u .
$$
The common zero set has only the endpoints outside the torus. Indeed on $z=0$ or $w=0$ the equations give the corresponding endpoint. For $zw\ne0$ the equation $P$ excludes $X=0$ and each $H_c$ excludes $Y=0$ for $c\ne1$.

On $g_c=0$ we have $u=(1+cx)/q^3$. At $c=0$ substitution into $q^8 f$ gives
$$
 q^5-q^8-5(q-1)^2=-(q-1)(q^7+q^6+q^5+5q-5).
$$
It has eight simple nonzero roots (the gcd with its derivative is 1). Thus the same holds for general $c$, with $u\ne0$. For $n=3$ one can take $c_j=0,-1,-2$ explicitly. To check this, put $h_c=1+c(q-1)$. The three polynomials
$$
 (q^5 h_c-q^8-5h_c^2(q-1)^2)/(q-1)
$$
have degree seven, are squarefree by the Euclidean algorithm, and have respective values $5,20,45$ at zero and $-3,-4,-5$ at one. Two different $g_c$ meet on the torus only at $q=u=1$. Hence there are $7n$ other reduced translates. At $e=(1,1)$ the smooth equation $f=0$ has graph
$$
 y=\phi(x)=5x^2+O(x^3).
$$
Each $g_c$ on the graph begins with $(3-c)x$, so the local transverse ideal is $(x^n,y-\phi(x))$. This accounts for the cycle of total multiplicity $8n$. The CI is pure, hence is the pure closure of these transverse schemes.

Keep all $7n$ other translates fixed and replace the cluster by
$$
 Z_\lambda=(x^n,\ y-\phi(x)-\lambda x^{n-1}).
$$
Here and below a displayed ideal denotes its closed subscheme. Call the resulting pure embedded curve $X_\lambda$. Every proper subscheme of the curvilinear cluster is the unique truncation of its length, independent of $\lambda$. All choices have the same cycle.

**Claim.** $X_\lambda$ is a homogeneous CI exactly at $\lambda=0$. For $n=3$, $\lambda=0,-10$ give the two triples in the question.

**Proof.** Truncate the cluster once and keep all the other components, giving the same pure predecessor $W$ for every $\lambda$. Inside $X_0$ the ideal of $W$ is generically the socle on the distinguished component and zero elsewhere. It equals the annihilator of the ideal of that reduced quartic $C$. Indeed both agree generically, and both quotients are pure (for the annihilator, embed the quotient locally into a sum of copies of $\mathcal O_{X_0}$ by multiplication). Adjunction for the CI gives
$$
 \mathcal I_W/\mathcal I_{X_0}
 =\mathcal Hom_{X_0}(\mathcal O_C,\mathcal O_{X_0})
 =\omega_C(4-8-4n).
$$
Its degree after ambient twist $d\le 4n$ is $-2+4(d-4-4n)<0$. Thus through degree $4n$ every equation of $W$ is an equation of $X_0$. In particular below $4n$ they are all multiples of $P$, with nothing below degree eight. Yet $P$ fails on every altered cluster, since $f$ there equals $\lambda x^{n-1}$ modulo $x^n$.

If $X_\lambda$ were a CI of ordered degrees $a\le b$, then $ab=32n$. We have $a\ge8$, hence $b\le4n$. For $b<4n$ both equations would be multiples of $P$. For $b=4n$ the degree-eight generator would be $P$ up to scale. Both are impossible for $\lambda\ne0$. $\square$

This is a statement about **specified lifts** of a cycle. The cycle itself admits $X_0$ for every comparison. It is also a statement about proper deletions **within the cluster**. A global deletion of an outside mark still sees the whole cluster. For $n>3$ the schemes agree on every proper subcluster, including every triple. They can be approached on the surface by $x_i=s_i t$ for distinct general $s_i$ on the respective graphs. Every refined pair value agrees since the difference of the graph terms has order $n-1>2$. Every triple has curvature 5. These are assertions about transverse and pure embedded schemes. No common embedded flat smoothing from a generic configuration stratum is assumed.

## 2. The finite pair map and its branch

Use ordered differences $A,B,C$ as in the question. For the third pair the torus ratio replaces $(y_3-y_2)/(x_3-x_2)^2$ by that expression times $q_2^2/u_2$, a unit tending to 1. The interpolation family is
$$
 \big(x(x-t)(x-rt),\ y-(A-\kappa)tx-\kappa x^2\big).
$$
It is free on $1,x,x^2$ over the arc. Its special fiber is $Z_\kappa=(x^3,y-\kappa x^2)$, using $\kappa$ as the actual curvature in this section. For $r\ne0,1$ elimination gives
$$
 p(r)=(B-C)r^2+2Cr-(A+C)=0,\qquad
 \kappa=\frac{Br-A}{r-1}=(C-B)r-C=-p'(r)/2 .
$$
Consequently $\kappa^2=D=AB+(B-A)C$. At $(1,3,11)$ the polynomial is $-2(4r-3)(r-2)$. The roots $2,3/4$ give $M=12,27/16$ and $\kappa=5,-5$ respectively.

The finite double cover $\kappa^2=D$ and the allowed screen chart are different. The cover is étale away from the quadratic cone $D=0$. Over its smooth part there is one double point in each scheme fiber. The total cover has an ordinary node at the origin. The screen equation homogenizes to a binary quadratic with discriminant $4D$. Away from the origin each point on the cover determines a unique projective screen $[R:S]$, $r=R/S$, via
$$
 (B-C)R=-(\kappa+C)S,\qquad
 (\kappa-B)R=(\kappa-A)S .
$$
The two linear equations have rank one there. This gives an inverse even when one formula for the ratio is indeterminate.

| Excluded screen | Condition | Sheet removed from the ordinary chart |
|---|---|---|
| $0$ | $A+C=0$ | $\kappa=A$ |
| $1$ | $A=B$ | $\kappa=-B$ |
| $\infty$ | $B=C$ | $\kappa=B$ |

Delete the listed roots, counting a double root only once as a point. For example two different excluded roots leave no ordinary screen. The nonzero coordinate axes are precisely the branch values with the repeated root excluded. At $A=B=C=0$ every ordinary screen works with $\kappa=0$. There is no recovery of spacing there. The literal arcs with a zero comparison violate the prescribed open whenever two $u_i$ coincide identically. Higher-order perturbations realize the same limiting coefficients in the open. Nested screens at $0,1,\infty$ require a second scale. For finite pair limits the squared identity still holds by applying it to ordinary differences on the punctured arc and taking limits. In particular the divided difference stays bounded and the interpolating linear coefficient tends to zero.

On the branch the two sheets coincide set-theoretically. Infinitesimally the cover still has the direction $d\kappa$ over the fixed base, visible in the determinant below. Over a general point of each refined pair divisor a further fixed proper birational modification of a smooth pair surface is an isomorphism. Since $A,B,C$ are independently general on the double-covered open, such pair modifications cannot separate the generic sheets.

## 3. Why the ratio is intrinsic, and where that stops

Normalize the support to the identity. Take the two determinants in the row frames of the counterexample
$$
 F=\det(1,q,q/u),\qquad G=\det(1,q,q^3u),\qquad
 V=\det(1,q,q^2).
$$
In the notation of that note $F=-D_0/\prod v_i$ and $G=-D_\infty/\prod\beta_i$. For a finite triple evaluated in the basis $1,x,x^2$ the last columns are
$$
 1+x-\kappa x^2,\qquad 1+3x+(3+\kappa)x^2 .
$$
Thus $F/V\to-\kappa$, $G/V\to3+\kappa$. These are ordinary divided differences, equivalently determinants of sections in the same determinant line of the length-three algebra. In particular
$$
 [F:G]=[-\kappa:3+\kappa],\qquad
 \kappa=-3F/(F+G)
$$
on the limiting chart, with projective ratio taken before specialization. For the two arcs $V=r(r-1)t^3$ and the answers are $[-5:8]$ and $[5:-2]$. Neither the order of vanishing nor the two binary nonvanishing tests distinguish them.

**Independence of choices.** Reordering rows multiplies both determinants by the same sign. A change of basis of the algebra multiplies both by the same unit. A simultaneous translation scaling $(q,u)$ by $(Q,U)$ scales $F/G$ by $(QU)^{-2}$. Thus use the normalized frame, or multiply $F/G$ by $(q_i u_i)^2$ before taking the limit, with any one marked anchor $i$. All anchors have the same limit. This corrects the character of the raw ratio. The coordinate is intrinsic to the marked torus with the two specified endpoint frames. The scalar $\kappa$ changes if one replaces $y$ by $y+cx^2$. There is no absolute curvature for an unframed smooth surface. Interchanging the two ends swaps the two determinants in the normalized frame.

**On the intrinsic torus orbit.** In the open of the counterexample these normalized determinants and $V$ are units. For $\kappa\ne0,-3$ the initial relation $F^{\rm in}+G^{\rm in}=3V^{\rm in}$ has no proper vanishing subsum. This relation is an initial equation in the normalized chart. Indeed, after subtracting the constant and linear terms the sum of the last columns is $3x^2$ plus terms of weighted order at least three for weights $(1,2)$ on $(x,y)$. The remaining determinant terms have order at least four on an ordinary screen. The orbit argument in the [source calculation](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-S12-flatness-counterexample.md), using smooth multiplication for a schön compactification in the intrinsic torus, forces the three terms to have equal character on the cone subtorus. The ratio survives on that orbit. This uses the leading coefficients and the specified open. It gives no global regularity assertion on an arbitrary compactification.

**Entire extension line for this double.** For $D_2=(x^2,y)$ the length-three extensions at the origin are one-dimensional quotients of $\langle x^2,y\rangle=I_{D_2}/\mathfrak m I_{D_2}$. Write their values $[S:T]$. In the corresponding determinant line the ratio is
$$
 [S:T]\ \longmapsto\ [-T:3S+T].
$$
This projective isomorphism includes $\kappa=0$ and $-3$, where exactly one determinant vanishes. At $S=0$ the triple is $\mathfrak m^2$ and the ratio is $[-1:1]$. This point cannot arise with all three refined pair values finite. Infinite pair values alone need not force it. For instance $x_i=0,t^2,2t^2$ and $y_i=t x_i+\kappa x_i^2$ give three infinite pair values for every finite $\kappa$.

**Other tangents.** With $y=sx+\kappa x^2$ the ratio becomes
$$
 [s^2-s-\kappa:3+3s+\kappa].
$$
It recovers the extension line exactly when $s^2+2s+3\ne0$. At either exceptional slope it is constant off one common zero. For the vertical tangent $x=\kappa y^2$ the two determinants are proportional with values $[\kappa:-\kappa]$ in the basis $1,y,y^2$. These exceptions explain why the pencil should not be used blindly on every double.

## 4. Homogeneous equation spaces of the two triples

A degree-$d$ monomial $z^iX^jY^a w^b$ of weight $h=j+3a+4b$ restricts to $s^h u^av^b$. Since $v=u/q$, the column in the basis $1,x,x^2$ is
$$
 (1,-b,(a+b)\kappa+\tbinom{b+1}{2})^{\mathsf t}.
$$
Use every $a,b\ge0$ with $3a+4b\le h$ and $2a+3b\ge h-d$. Separate the powers of $s$ and take the direct sum of the kernels. This gives the actual ideal of the pure closure by contraction from the open orbit.

For $\kappa=\pm5$ every block with at most two columns is injective. In degree four the larger blocks all have three columns. Up to nonzero scalar their determinants are

| Weight | 4 | 6 | 7 | 8 | 9 | 10 | 12 |
|---|---|---|---|---|---|---|---|
| Determinant | $\kappa$ | $\kappa$ | $\kappa$ | $1$ | $\kappa+1$ | $1-\kappa$ | $\kappa+3$ |

In degree five, weight eight, the columns are $v,v^2,uv,u^2$. The last three span the algebra since they are $v^2$ times $1,q,q^2$. Put
$$
 R=Xw(z^2Y-X^3),\qquad
 P_5=z(XY-zw)^2.
$$
Their weight-eight restrictions after removing $s^8$ are $v(u-1)=\kappa x^2$ and $(u-v)^2=x^2$. Thus the line is $\langle R-\kappa P_5\rangle$. The positive triple’s equation $R-5P_5$ restricts to $-10x^2$ on the negative triple.

Exact ranks from the displayed columns give the following check. For the intersection stack the two evaluation matrices vertically before taking each kernel.

| $d$ | $\dim I_{+,d}$ | $\dim I_{-,d}$ | $\dim(I_{+,d}\cap I_{-,d})$ |
|---:|---:|---:|---:|
| 1–4 | 0 | 0 | 0 |
| 5 | 7 | 7 | 1 |
| 6 | 23 | 23 | 12 |

Multiplication by $z^{d-5}$ preserves the distinction for every $d\ge5$. No triple here can be a CI since its degree is 12 and both least equation degrees are five. Section 1 uses a degree-eight equation of a larger arrangement to make the difference decisive.

## 5. Which flat limits are pure?

The first independent coefficient weights of the endpoint algebra at zero are $0,3,4$ if $\kappa\ne0$, and $0,4,8$ if $\kappa=0$ because $u=1$ on the latter triple. At infinity they are $0,3,4$ unless $\kappa=-3$, when they are $0,3,6$ since $\alpha$ has nonzero derivative. The endpoint colength is the sum of these weights. This follows by comparing the coefficient space in each power of the longitudinal parameter with the full length-three algebra, as in [three colliding marks, §4](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/proof-audit/dec28-source-reconciliation/moduli/STCI-three-colliding-marks.md).

| Curvature | Endpoint colengths | Pure polynomial | Added length from the general stratum |
|---|---|---|---|
| $0$ | $12,7$ | $12d-16$ | 5 at zero |
| $-3$ | $7,9$ | $12d-13$ | 2 at infinity |
| All other finite values | $7,7$ | $12d-11$ | 0 |

The general stratum has both endpoint determinants nonzero. Every such arc with the given transverse limit has the prescribed product on the interior. The discrepancy from its pure hull can only be finite at the endpoints, and where the coefficient ranks stay constant there is none. This proves that the two examples in the question give the actual pure flat limits and justifies using their homogeneous ideals in §4.

**A limitation even with the ratio.** Take $x_i=0,t,2t$ and $y_i=t x_i+h t x_i^2$ for $h=0,1$. Both have $(A,B,C)=(1,1/2,1)$, curvature zero and ratio $[0:1]$. Both lie in the open on the punctured arc. Write $U=u-1$, $V'=v-1$. At the first endpoint, weight seven has basis $1,V',U,U^2,UV'$. Evaluate in the basis $1,V',(V')^2$ on the three moving points. Modulo the first two rows the coefficients on the last three columns are
$$
 t(1+h,\ 0,\ -1)+O(t^2).
$$
Indeed at $t=0$ one has $x=-V'+(V')^2$ modulo $(V')^3$, and $U/t=x+hx^2$. The limiting kernel on these three columns is therefore cut by $(1+h,0,-1)$, different for the two arcs. The other two coefficients in a limiting relation vanish since $U$ tends to zero. This gives different embedded flat limits over the same transverse triple. For a pure CI test the pure hull is the relevant object. For the Hilbert graph from that open the limiting kernels matter.

## 6. A test for deciding which refinements to keep

**One more point, in arbitrary length.** Fix a finite scheme $Z$ on the parameter torus and a residual point $p$. Set $E=I_{Z,p}/\mathfrak m_p I_{Z,p}$. Every length-one extension gives a line quotient $\ell$ of $E$ since $I_Z/I_{Z'}$ has length one. Conversely the kernel of such a quotient is an ideal with the required colength. This uses no curvilinearity. If two distinct maximal deletions are already known as subschemes, their scheme union recovers the top, because the two different one-dimensional kernels in its algebra have zero intersection. The ambiguity arises when the maximal deletions coincide.

For a tested system $V$ of regular functions in a fixed local frame, let $K_V$ be its kernel on $Z$, and $U_V$ the image of $K_V$ in $E$. Then
$$
 K_V(Z')=\ker\big(K_V\xrightarrow{\rho_V} U_V\xrightarrow{\ell} k\big).
$$
Consequently two quotients have precisely the same tested kernels if for each $V$ the restrictions to $U_V$ are both zero or nonzero and proportional. This test works block by block after imposing all outside components. Using the sum of the $U_V$ without preserving the blocks can introduce spurious comparisons of scales. On fixed-rank strata the projective restrictions also give maps of schemes. At a nonzero restriction an infinitesimal variation $\dot\ell$ is invisible precisely if its restriction is proportional to $\ell$ there. To remain on a zero-restriction stratum it must vanish on that subspace.

This also explains the two determinants. Choose lifts of a basis of $H^0(\mathcal O_Z)$ and append one column in $I_Z$. In the extension its determinant, up to a common basis factor, is the evaluation of $\ell$ on that column. More generally subtract the old interpolation from a new column first. The two endpoint columns in §3 share $1,q$, a basis of the retained double. They give two independent linear forms on its extension line. For more general $E$ use only the restrictions actually needed by the tested systems. For an arbitrary arrangement one must still impose simultaneous compatibility of the subsets.

**All homogeneous equations through a chosen degree.** For a constant transverse finite algebra, let $V^0_h$ be spanned by $u^i v^j$ with $3i+4j\le h$, and $V^\infty_h$ by $\alpha^i\beta^j$ with the same bound. The weight-$h$ block of degree $d$ is a subspace of $V^0_h$. Reversing the four coordinates puts that same block, up to a common invertible monomial, in $V^\infty_{4d-h}$. Thus use the nearer end and restrict its actual kernel to the block. The two kernel systems through weight $2b$ suffice for every degree $d\le b$. This is a sufficient bound for equations. It exceeds what one needs to decide CI membership for an invariant pure scheme.

**Just the invariant CI decision.** At each end retain the first weight $e$ where the constant function 1 belongs, on the finite scheme, to the span of the nonconstant monomials of that weight or lower. The [two least weights theorem](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/endpoint_torus_weight_relations.md) gives
$$
 e_0 e_\infty\ge4m,\qquad
 e_0 e_\infty=4m\quad\Longleftrightarrow\quad
 \text{the pure invariant lift is a CI}.
$$
Indeed the relations homogenize to forms restricting to the pure powers $X^{e_0},Y^{e_\infty}$ on the disjoint line. Bézout gives the bound and purity gives equality of schemes in the extremal case. Conversely a torus-stable CI ideal admits eigenform generators, whose restrictions must be coprime monomials, hence opposite pure powers. For type $(a,b)$ with $ab=4m$ it suffices to test weights $(a,b)$ and $(b,a)$ at the two ends.

Here is the corresponding test **on the extension fiber**. For one of those weights let $K$ be the endpoint kernel on the retained scheme and $c$ the constant-coefficient functional on $K$. If $c=0$, no extension works at that weight. Otherwise choose $f\in K$ with $c(f)=1$ and set $U=\rho(\ker c)\subset E$. The relation survives exactly when
$$
 \ell|_U\ne0\quad\text{or}\quad\ell(\rho(f))=0 .
$$
This is just solvability of $\ell(\rho(f+g))=0$ with $g\in\ker c$. It cuts the decision into explicit linear incidence conditions, without any modification of the pair surfaces. Section 1 shows why high orders cannot in general be discarded before testing the outside equations.

**Moving thickenings and the final deletion.** A constant transverse algebra covers only longitudinally invariant pure closures. In the general pure problem the generic quotient varies along the support and equations can mix weights. For a pure degree-$4m$ CI of type $4\le a\le b$, deleting one copy leaves a pure predecessor $W$ with
$$
 \mathcal I_W/\mathcal I_{\rm CI}=\omega_C(4-a-b).
$$
The argument of §1 applies to any single deletion with this smooth quartic residual. The right side after twist $b$ has degree $14-4a<0$. All equations in the two generating degrees therefore already occur unchanged on the actual predecessor. They determine the only possible CI top of that type. Given the predecessor, generate the ideal from those spaces and test the resulting candidate for properness, cycle and containment, or use the equivalent generic rank test in the cited predecessor result. Knowing just the predecessor cycle does not suffice.

**Recommendation.** Use the triple ratio on the indicated extension line. For higher clusters compare projective restrictions to the images of the required equation spaces. If the goal is only invariant CI recognition, use the two constant-term tests. For a flat embedded family retain limiting endpoint kernels where ranks drop. This calculation settles neither simultaneous flatness of the forgetful maps nor unrestricted CI existence over a singleton cycle.
