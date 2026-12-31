# One sextic family seen from the carriers, the curve and the residual

**Working calculation for the STCI plan · 31 December 2026**

The same quadratic normal terms can give two different intersection multiplicities along the quartic. In the example below, the degree of the residual falls by four. Its intersection with the reduced quartic gets shorter while its intersection with the primary thickening gets longer. This gives several parts of the program a common example in which to compare what their measurements mean.

| Quantity for the fixed quartic $C$ | General $t$ | $t=0$ |
|---|---:|---:|
| Generic length $m$ along $C$ | 5 | 6 |
| Degree left outside $C$ | 16 | 12 |
| Length $A$ of the residual on reduced $C$ | 32 | 30 |
| Length $H$ of the residual on the full primary scheme $Z$ | 130 | 156 |
| Canonical degree $mA-H$ | 30 | 24 |
| Largest socle degree on $\mathbf P^1$ | $-2$ | $-4$ |
| Least equation degree of $Z$ | 6 | 6 |
| Discrepancy in R-0209 | $64/3$ | $22$ |

**Status.** This is a worked application of existing methods, prepared for this review. It has not been accepted into the project catalog. The two ruling lines survive throughout. A sole-support sextic intersection would need $m=9$, and [the project’s normal replacement discussion, §4.7](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/carriers/normal_carrier_divisor_geometry.md) places such a hypothetical pair in the generic order-one case. This example tests simultaneous singular carriers, partial absorption and measurement of loss. It cannot serve as a model for the final step in degree six.

## 1. Choice of the two surfaces

Work over an algebraically closed field of characteristic zero. Write $C=[s^4:s^3r:sr^3:r^4]$, $q=X_0X_3-X_1X_2$ and $Q=V(q)$. Choose a general cubic $U$ through $C$ and a general linear form $L$. Put

$$
D=V(q,U),\qquad F=U^2+LUq+q^3,\qquad
G_t=2U^2+LUq+(1+t)q^3,\qquad W_t=V(F,G_t).
$$

On $Q$, $C$ has class $(1,3)$ up to exchanging rulings. Restriction of cubics is onto, so the residual divisor of $U$ on $Q$ is a general pair of disjoint ruling lines. They meet $C$ transversely at six points. Adding $q$ times a linear form to $U$ makes $dU$ nonzero at those points, where it is proportional to $dq$. Elsewhere along $C$, $dU,dq$ are independent. Choose $L$ so its six zeros on $D$ are distinct and avoid the crossings. At a crossing require $dU\ne -L\,dq$ as well.

Both $V(F)$ and $V(G_0)$ are integral for general $L$. Indeed, the systems spanned by $cU^2+q^3$ and $Uq$ times all linear forms, for $c=1,2$, have no fixed divisor and recover the projective coordinates on $Uq\ne0$. They are not composed with a pencil. Apply [Bertini's irreducibility theorem, Kleiman §5](https://arxiv.org/pdf/alg-geom/9704018) and generic smoothness away from the base. Integrality persists on an open neighborhood of $0$. The equations are independent, hence give proper, flat complete intersections there. Shrink to $1-t\ne0$ and $1+t\ne0$.

## 2. What the two neighborhoods see together

The actual sextic sections agree with their respective specializations modulo $\mathcal I_C^3$. The full ambiguity in a sextic given that truncation is the line $kq^3$. Indeed its difference restricts on $Q$ to a section of $\mathcal O_Q(6,6)(-3C)$, which vanishes for lack of sections. Divide by $q$ and repeat for degree four and order two, then degree two and order one. These are actual homogeneous lifts.

At the generic point of $C$, use $x=U/L^3,\ y=q/L^2$. These are transverse parameters. After dividing by $L^6$, the equations become

$$
f=x^2+xy+y^3,\qquad g_t=2x^2+xy+(1+t)y^3.
$$

Retain the ordered equations through degree three, but allow **separate** formal changes of variables inducing the identity on the linear frame and multiplication by units with constant term one. Each individual cubic correction can be removed. The two derivatives of each nondegenerate quadratic generate the linear forms, so their products with quadratic changes span all cubics.

Under a **common** change $x\mapsto x+A_2,\ y\mapsto y+B_2$, both cubic coefficients on the common tangent $x=0$ shift by the coefficient of $y^2$ in $A_2$. The units contribute zero on that tangent. Thus the difference $t$ survives. This comparison is local at the generic point, with the indicated ordered presentation. It claims no global formal equivalence and no invariance under arbitrary changes of generators.

On $f=0$ the two branches have $x=-y^2-2y^3+\cdots$ and $x=-y+y^2+\cdots$. Modulo $f$, $g_t=x^2+t y^3$. Its two orders are $(3,2)$ for nonzero $t$ and $(4,2)$ at zero. Their sum is the intersection length, by additivity on the normalization. This is the usual [contact of plane branches](https://www.cambridge.org/core/books/abs/singular-points-of-plane-curves/contact-of-two-branches/64F9A7C54E11146D06E98B0246838B9C).

**A finer comparison at fixed length.** For nonzero $s,t$, $g_t/g_s$ is a normalization unit with branch residues $(t/s,1)$. If $t\ne s$ it cannot be a unit of the original local ring. Apply the project's [seven-point construction] to the fixed integral surface $V(F)$. Under the general-pencil hypotheses of [the recognition note, §§4–5], the normalization-unit quotient injects into the Picard group of the affine cut. Therefore the classes of the residual Cartier divisors after removing the marked point differ, even at equal branch orders. These divisors include contributions from the ruling lines. The assertion concerns the full divisor away from the mark, and relies on that project note.

## 3. Follow the residual in projective space

Write $c=1-t$. Subtracting the equations gives

$$
I_{W_t}=(U^2+tq^3,\ LUq+cq^3).
$$

On $q\ne0$ the equations for $t\ne0$ give the residual sextic

$$
B_t=V(q+tL^2/c^2,\ U+t^2L^3/c^3).
$$

It extends flatly to $B_0=D$, since the special equations form a regular sequence. The intersection with $D$ for $t\ne0$ has support $L=0$ and contains no whole component of $B_t$. The generic transverse calculation applies along each component of $D$. Thus

$$
[W_t]=5[D]+[B_t]\quad(t\ne0),\qquad [W_0]=6[D].
$$

Both sides have degree $36$. The multiplicity gain of one occurs on **all three** components of $D$. The actual residual to $C$ includes the two thickened lines as well as $B_t$ on the general fiber.

Near a zero of $L$ on $D$, use local coordinates $x=U,y=q,z=L$ after trivializing degrees by a common affine chart. The ideal of the part supported on $D$ for $t\ne0$ is

$$
J=(x^2+t y^3,\ zxy+c y^3,\ xy^2).
$$

Indeed, $y^4=0$ modulo $J$, and the quotient is free over the parameter ring in $z,t$ near the origin on $1,x,y,y^2,xy$. Reduction by $y^3=-zxy/c$, $x^2=tzxy/c$ and $xy^2=0$ gives a spanning set. The multiplication rules on these five symbols commute and satisfy the relations, giving independence. The quotient is pure in each fiber. At the generic point of $D$ it has the full length five for $t\ne0$, proving the identification by pure closure.

Restricting $xy^2$ to $B_t$ gives $-t^4z^7/c^7$. The intersection with this flat part has length seven at each of the six points for $t\ne0$. Its flat limit is cut by $z^7$ on $D$. Intersecting the two special schemes instead gives the whole local $D$. The flat length-five part at zero is smaller than the full length-six part. This behavior is compatible with [flatness of the once-link](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/residual_liaison.md), which is a different operation.

## 4. Isolate $C$ and compute both attachments

Let $Z_t$ denote the isolated primary part on $C$ alone and $R_t$ its complementary residual in $W_t$. The four points $C\cap V(L)$ each contribute $2$ to $A=\operatorname{length}(C\cap R_t)$ and $7$ to $H=\operatorname{length}(Z_t\cap R_t)$ when $t\ne0$. Indeed $B_t$ there cuts $(z^2)$ on $C$ and the preceding computation gives the full intersection. The two zeros on the lines do not lie on $C$. At zero there is no detached $B_t$.

It remains to count the six crossings of $C$ with the lines. Scale $L=1$ again. On $y=0$ there is a transverse crossing $x=uv$. In the completed ambient ring we can write

$$
x=uv+h(y),\qquad h(0)=0,\qquad h'(0)\ne0,-1.
$$

This is the [formal Morse lemma with parameters, Kollár, Lemma 10.43](https://web.math.princeton.edu/~kollar/book/modbook20170720-hyper.pdf#page=288). Translate the critical point over $k[[y]]$ first. The quadratic part in $u,v$ is nondegenerate, and the two inequalities follow from the choices of $U,L$.

Write $T_t=k[[x,y]]/(x^2+t y^3,xy+c y^3)$ and $w=x-h(y)$. The completed local algebra of $W_t$ is $T_t[[u,v]]/(uv-w)$. For $t\ne0$ the relations give $y^4(t+c^2y)=0$, hence $y^4=xy^2=0$ and $w^3=-h'(0)^3y^3\ne0$, $w^4=0$. At zero, $x^2=0,\ xy=-y^3$ give $y^5=0$, $w^4=h'(0)^4y^4\ne0$, $w^5=0$. The nonvanishings also follow from the lengths five and six and the spanning sets $1,x,y,y^2,y^3$ and $1,x,y,y^2,y^3,y^4$. The Jordan block sizes for multiplication by $w$ are $(4,1)$ and $(5,1)$.

Here the two lengths have a simple interpretation. A block of size $n$ contributes the module $k[[u,v]]/(u^nv^n)$. Inverting $u$ and $v$ separately gives the two localization kernels $(v^n)$ and $(u^n)$ in this summand. These are the contributions to the primary ideals, since the two branches are the only components and the complete intersection is pure. Quotienting by their sum contributes $n^2$ to the full attachment. To restrict instead to the reduced branch, take the unit as the generator of the longest block. The one-dimensional complementary block is killed by $w$ and maps to zero in the residue field of $T_t$. Thus the reduced count is the size of the longest block. No multiplicative splitting is required.

| Contribution along $C$ | $A$ general | $H$ general | $A$ special | $H$ special |
|---|---:|---:|---:|---:|
| Six crossings with the lines | $6\cdot4$ | $6\cdot17$ | $6\cdot5$ | $6\cdot26$ |
| Four intersections with the moving sextic | $4\cdot2$ | $4\cdot7$ | 0 | 0 |
| **Total** | **32** | **130** | **30** | **156** |

By [R-0223, (1)](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/canonical_degree_and_attachment.md), $mA-H$ gives $30$ and $24$. Its fixed-rank specialization law cannot compare these two primary parts. Even replacing the special part by the flat length-five limit does not fix the hypotheses. The same formula for $J$ gives the flat closure at the generic point of $C$ by taking $z=1$. There the quotient by $J_0$ has independent socle elements $y^3,x+y^2$, so it is no longer Gorenstein there.

## 5. Identify what changes in the least-surface bound

The least degree through $Z_t$ is six. A quintic through it would vanish to order at least two along $C$ on $Q$, since setting $y=0$ gives $x^2=0$ generically. The class $(5,5)-2C$ has a negative entry. Thus the quintic is $qB$ for a cubic $B$. At the generic point $yB=0$ forces $B$ through $C$ with linear normal part proportional to $x$, since $y^2$ survives modulo the third power and $xy$ does not. As the normal derivative of $U$ is nowhere zero, the proportionality factor extends to a regular function on $C$, hence is constant. A cubic vanishing twice along $C$ is zero by the same restriction and division argument as in §2. Therefore $B$ is a scalar multiple of $U$. But $xy=-c y^3$ is nonzero for the parameters considered.

The socle is a line bundle by generic complete intersection and purity. On the integral sextic $V(F)$, [R-0211, (1)](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/residual_attachment_and_socle.md) gives $s=A-34$. Apply [R-0209, (8)](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/least_surface_socle_bound.md) with actual least degree six. At the generic point the ideal on the surface is generated by $G_t$, so a dual multiplier attaining all pole orders is a unit times its inverse. Both local length losses vanish.

For the other terms, write $b=U/q$ as a fifth homogeneous coordinate. Near the inverse image of $C$ the normalization is given in $\mathbf P^4$ by

$$
b^2+Lb+q=0,\qquad U-bq=0.
$$

The projection is finite by the monic equation and birational off $q=0$. The inverse image of $D$ is finite over a curve, so there is no additional surface component there. Above $C$ the Jacobian has rank two. When $L\ne0$ use $2b+L\ne0$ and $dU-b\,dq\ne0$. At $L=0$ use independence of $dU,dq$. Hence this model is normal near the two lifts $\Gamma_0,\Gamma_1$ defined over $C$ by $b=0,-L$. They meet transversely at the four simple zeros of $L$ on $C$. Complete-intersection adjunction gives trivial canonical bundle there, so both rational curves have self-intersection $-2$. Smoothness elsewhere is unnecessary.

With $N=3\Gamma_0+2\Gamma_1$ generally and $N=4\Gamma_0+2\Gamma_1$ at zero, the squares are $22,24$. Put $d=14-24-s$. In the notation of R-0209,

$$
\Theta=16m^2/6-N^2,\qquad \Xi=N^2-dm,\qquad
s-14+24+16m/6=(\Theta+\Xi)/m.
$$

| Term | General | Special |
|---|---:|---:|
| Normalized intersection loss $\Theta$ | $134/3$ | $72$ |
| Weighted zeros of leading restrictions $\Xi$ | $62$ | $60$ |
| Total divided by $m$ | $64/3$ | $22$ |

The first loss grows and the second falls. The discrepancy, on this integral least carrier, is also $A-4\deg(R_t)/6$. Counting that attachment bound again would duplicate the same information. The informative comparison is how the two terms move and what the full attachment retains.

## 6. What remains to be learned

This family splits two questions. For different nonzero parameters even the branch orders and both attachment totals stay fixed while the marked Cartier classes vary. At the special parameter a change in joint contact is visible in the attachment modules and the socle. Neither comparison proves a uniform obstruction. In particular, the total intersection contains ruling lines, and the carrier is singular along them. It fails the hypotheses of [the unrestricted replacement test](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/unrestricted_pencil_test.md).

The next comparison should hold generic length fixed, retain the actual images of both degree spaces, and test whether the relative unit or a change of embedded predecessor controls an attainable **additional** section. The rank-two socle in the flat limit gives a separate target for the specialization problem in the plan.

**Verification and scope.** The proof uses the displayed algebra, the cited project results and standard geometry. Symbolic checks on the transverse equations gave resultant $y^5((1-t)^2 y+t z^2)$ in $x$, the residual after inverting $y$, the ideal of the part over $D$ by saturation at a generic parameter, and the attachment substitution. These checks concern this example. The literature review was targeted and no originality claim is intended.
