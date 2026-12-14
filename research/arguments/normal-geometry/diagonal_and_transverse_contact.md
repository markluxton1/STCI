# The diagonal, the cubic graph and transverse contact on the quartic

Work over an algebraically closed field of characteristic zero. Write
\(i:C=\mathbf P^1\hookrightarrow P=\mathbf P^3\) for the embedding
\([s^4:s^3t:st^3:t^4]\), \(I=\mathcal I_{C/P}\), and \(E=I/I^2\).
A plane section has degree four on \(C\). Here \(\mathcal O_C(k)\)
denotes the line bundle of degree \(k\) on \(\mathbf P^1\).

## Transporting contact along the curve

On the diagonal \(\Delta\subset C\times C\) the conormal line is
\(\Omega_C=\mathcal O_C(-2)\). The two projections give the sheaf of
principal parts \(P^{j}(L)=p_{1*}(p_2^*L|_{(j+1)\Delta})\).
The successive kernels are \(L\otimes\Omega_C^{\otimes j}\).
The relation to ambient transverse contact depends on the embedding.
For instance the map from the four coordinate sections to
\(P^1(\mathcal O_C(4))\) takes their value and first derivative.
Its kernel is \(E\otimes\mathcal O_C(4)=\mathcal O_C(-3)^2\).
This follows from the Euler and conormal sequences and the
[conormal computation](../curve/quartic_conormal_and_contact.md#2-the-conormal-incidence-is-a-surface-inside-the-flag-threefold).

There is a comparison at **every** order on the unique quadric
\(Q=V(q)\), \(q=x_0x_3-x_1x_2\). Order its factors as the curve
parameter and the cubic-map value. The Segre coordinates are
\([s u:t u:s v:t v]\) and \(C\) is the graph of
\(f([s:t])=[s^3:t^3]\), of class \((3,1)\) in this ordering.
The map \((f,\mathrm{id}):Q\to\mathbf P^1\times\mathbf P^1\)
pulls the diagonal back to \(C\) scheme-theoretically. Consequently
\(W_j=jC\subset Q\) is the base change of \(j\Delta\) by \(f\)
on the first projection. Its conormal layers are \(\mathcal O_C(-6i)\).
For \(\pi:W_j\to C\) the first ruling, finite base change gives
\[
 \pi_*\mathcal O_{W_j}(d,d)=
 \mathcal O_C(d)\otimes f^*P^{j-1}(\mathcal O_{\mathbf P^1}(d)).
\]
For \(d\ge j-1\) the bundle is \(\mathcal O_C(4d-3j+3)^j\).
Here the module structure on principal parts is that of the first
projection. [Maakestad, Theorems 5.2–5.3](https://arxiv.org/pdf/math/0402279).

For example, take \(d=3\). The four graded pieces on \(4C\subset Q\)
have degrees \(12,6,0,-6\), giving 21 sections if counted separately.
The actual bundle on the first ruling is \(\mathcal O_C(3)^4\), with
16 sections. All 21 sections exist on \(3C\). The boundary map for the
fourth layer surjects onto \(H^1(\mathcal O_C(-6))\), removing five.
This loss is a consequence of the actual gluing at the next order.

For a proper mate to \(Q\) in degree \(d\), vanishing to order \(j\)
leaves a biform of degree \((d-3j,d-j)\). Consequently the maximum
is \(\lfloor d/3\rfloor\), achieved by lifting any residual biform
of that degree whose restriction to the graph is nonzero. This falls
short of the Bézout value \(d/2\). At \(d=3j\) its leading divisor
is a sum of full fibers of the cubic map.

The map in the other direction, \(\beta(u,v)=(u,f(v))\) from
\(C\times C\) to \(Q\), identifies \(\Delta\) with \(C\) on reduction.
On affine charts the graph equation pulls back to
\((u+\epsilon)^3-u^3=3u^2\epsilon+3u\epsilon^2+\epsilon^3\).
Thus an equation of exact order \(j\) on the graph with leading
coefficient \(B\) has diagonal leading divisor
\(\operatorname{div}(B)+j(2p_0+2p_\infty)\).
The contribution at the two endpoints comes from \(df\). It occurs
even when the residual divisor on \(Q\) misses both points.

A smooth cubic containing the quartic identifies an actual open neighborhood
of \(C\) with one of \(\Delta\),
with hyperplane bundle \(\mathcal O(2,2)\) there. Its five contracted lines
determine exactly which formal sections come from homogeneous equations.
[Cubic diagonal model](../carriers/smooth_cubic_diagonal_sections.md).

## Which first normal symbols are actual equations?

Put \(V_{d,r}=H^0(P,I^r(d))\) for ideal *sheaf* powers. For \(r\ge1\)
an order-\(r\) symbol is a section of
\(T_{d,r}=\operatorname{Sym}^rE\otimes\mathcal O_C(4d)\).
Projection to the direction in \(Q\) gives a section of
\(\mathcal O_C(4d-6r)\). On \(x_0=1\) put \(z=x_1\),
\(h=x_2-z^3\), \(q=x_3-zx_2\). Write a *global* candidate symbol as
\(A(z)h^r+B(z)qh^{r-1}\) modulo terms divisible by \(q^2\).
With binary forms represented on this chart, the tests below are necessary
and sufficient for that symbol to come from a degree-\(d\) polynomial.

| Degree | Conditions on the given global symbol |
| --- | --- |
| \(3r\) | \(A\in\langle z^{3j}:0\le j\le2r\rangle\), and \(B+A'/3\in\langle z^{3j},z^{3j+1}:0\le j\le2r-1\rangle\). |
| \(3r+1\) | \(A\in\langle z^{3j},z^{3j+1}:0\le j\le2r+1\rangle\). |
| \(d\ge3r+2\) | Every global symbol occurs. |

Indeed the quadric flag gives an exact sheaf sequence with terms
\(I^{r-1}(d-2), I^r(d), \mathcal O_Q(d-3r,d-r)\), the first map being
multiplication by \(q\). The section map onto the residual biforms is
surjective for \(d\ge3r\). Restricting a residual to the graph gives
exponents \(i+3j\) with \(0\le i\le d-3r\), \(0\le j\le d-r\).
At \(d=3r,3r+1\) the biform is uniquely determined by its restriction,
since subtracting \(C\) leaves a negative first degree.
The kernel of the projection of \(T_{d,r}\) is \(\bar q T_{d-2,r-1}\),
where \(\bar q\) denotes the first symbol of \(q\).
At \(3r+1\) that lower row is already surjective. At \(3r\) one subtracts
a lift of the prescribed residual and divides the difference by \(\bar q\).
The remaining test has order \(r-1\), degree \(3(r-1)+1\).
For \(r=1\) this last test is ordinary linear restriction, with exponents
\(0,1,3,4\). The flag vanishing and the unrestricted upper row follow from
the [actual source calculation](../equations/global_equation_jets.md#exact-global-freedom).

The derivative in the first row records the coupling of the two
coefficients. The three homogeneous cubics
\(x_0^2x_2-x_1^3,\ x_0x_2^2-x_1^2x_3,\ x_2^3-x_1x_3^2\)
have first symbols \(h,\ z^3h-z^2q,\ z^6h-2z^5q\). Products of \(r\)
of them lift every monomial \(z^{3j}h^r\) in the first row.
Their next coefficient is \(-jz^{3j-1}\).
This proves the stated correction and its independence of the product
chosen. Bundles and the flag give the global criterion through infinity.
The projection on full symbol sections is surjective in both boundary
degrees, by \(H^1(T_{d-2,r-1})=0\). Thus at \(3r\) there are \(4r\)
independent restrictions on \(A\) and \(2r-1\) on the corrected
coefficient, and at \(3r+1\) there are \(2r+1\) restrictions.
For sextics of order two this describes the eight and three missing
directions inside the [eleven-dimensional symbol defect](../equations/global_equation_jets.md#natural-comparison-with-the-actual-symbol-defect).

## Two restricted symbols and the sextic kernel

For sole support put \(i=a-3r,\ j=b-3s\). The nonnegative
[direction degree](../../results/connected_normal_directions.md#statement)
gives
\[
 5rs-5rj-5si-7ij\le0.
\]
If \(i,j\le1\) and \(r,s\ge2\), both margins must be one and
\((r-1)(s-1)\le12/5\). Up to exchange only orders \((2,2),(2,3)\)
remain, with products 49 and 70, neither divisible by four. Thus for
degrees at least five one symbol space is unrestricted, since order one
already has margin at least two.

The excluded double-order sextic row still illustrates the symbol test.
On the exceptional product take independent direction coordinates \(u,v\).
Ask for both \(Lu,Lv\) to lift, with \(L\) of type \((10,1)\).
On the quadric section of type \((1,1)\), their ratio has degree one
unless \(L\) vanishes there. Yet both restrictions come from the cubic
ruling by the first row above, so a nonconstant ratio has degree divisible
by three. Hence \(L=\bar q B\) for a binary nonic \(B\).
Injectivity of graph restriction on \((0,4)\) forces both lifts to
contain the quadric. Choose coordinates so \(u,v\) restrict to \(s,t\).
The residual quartic test asks that \(sB,tB\) come from biforms
\(A_0,A_1\) of type \((1,3)\). Then \(tA_0-sA_1\) vanishes on the
graph of type \((3,1)\), hence vanishes identically by bidegree.
Thus \(A_0=sP,A_1=tP\) for a cubic on the second ruling. Conversely
every such cubic works by the second row. This explains the four
kernel dimensions without a determinant.

## A whole diagonal multiple as a proposed intersection

Even an *abstract* isomorphism between \(m\Delta\) and a complete
intersection supported on this embedded quartic is impossible. Suppose
that \(Z=V(F_a,G_b)\simeq m\Delta\), and transport the hyperplane bundle
to \(L\) on \(m\Delta\). Here \(L|_\Delta\) has degree four.
Adjunction on the two ambient spaces gives, for \(n=a+b-4\),
\[
 L^n=\mathcal O(m-2,m-2)|_{m\Delta},\qquad 4n=2(m-2).
\]
Both degrees are at least two since \(C\) is nonplanar. If \(a=b=2\),
both equations are multiples of the unique quadric. Properness therefore
gives \(n>0\) and the degree equality implies \(m\ge3\).
The Picard group of \(m\Delta\) is torsion-free in characteristic zero.
Indeed each successive restriction has kernel
\(H^1(\Delta,\mathcal O(-2j))\), since the only units at the preceding
stage are constants and lift. Induct from \(\operatorname{Pic}(\Delta)=\mathbf Z\).
Hence \(L=\mathcal O(2,2)|_{m\Delta}\). Its nine sections follow from
the divisor sequence on the product, since
\(H^0(\mathcal O(2-m,2-m))=H^1(\mathcal O(2-m,2-m))=0\).
A nondegenerate projective complete intersection of these degrees has
exactly four linear sections by its Koszul resolution. This rules out
the stated isomorphism in every degree. It leaves other primitive curves
with the same graded layers to be tested with their actual extensions.
The [smooth-surface obstruction](../../results/smooth_surface_model_obstruction.md)
covers every smooth projective surface model and every single smooth
formal surface embedded along the whole curve.

## The common embedded neighborhood of two surfaces

Locally along \(C\), complete the ambient ring in \(I\). Quotienting by
\(F\), by \(G\), and by \((F,G)\) gives the two surface neighborhoods
and their intersection. At the generic point the ambient ring is
\(k(C)[[u,v]]\) in normal parameters. The local intersection formula sums
the products of the two multiplicities at every common infinitely near
point after passing to an algebraic closure of \(k(C)\). Only centers
over that generic point enter this sum. Special fibers of the directions
can record zeros, poles or changes of surface singularity as one follows
the same equations over \(C\). [Generic contact formula](../residuals/generic_contact_depth.md#1-generic-normal-contact-tree).

For any ambient degree \(d\), a section on one infinitesimal
neighborhood lifts to the next precisely when its connecting class in
\(H^1(C,\operatorname{Sym}^{j}E\otimes\mathcal O_C(4d))\) vanishes
at the new order \(j\). The actual transition and the chosen lift enter
that class. For this quartic the homogeneous degree-\(d\) sections are
already recovered on \(V(I^{d+1})\).
[Filtered gluing and the finite bound](../equations/global_equation_jets.md#an-explicit-family-bound-from-a-quadric-flag).
On a carrier smooth along \(C\), the
[restriction theorem for two equations](smooth_carrier_equation_sections.md)
turns these sources into exact contact spaces for a mate of no larger degree
and at sufficiently high order in a larger degree.
At five points where a quartic carrier is singular, changing its quadratic
terms changes the available contact in every mate degree divisible by five. The
[quartic-pencil calculation](../carriers/quartic_pencil_contact_slopes.md)
compares actual homogeneous mates including arbitrary residual curves.
