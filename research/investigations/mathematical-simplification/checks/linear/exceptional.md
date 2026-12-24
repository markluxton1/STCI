# The degree-one interior triple at the exceptional parameter

In the [defective-triple setup](defects.md), take
\(a=1,\ (a_0,b,c,d)=(1/2,1/4,1/2,1)\), the case
\(\rho=0\) of R-0198. Put \(g=t-1\). Here
\(\beta=3t(t+1)/(8g)\). The cubic from R-0199 is
\[
 K=(z^2y-x^3)+(y^3-xw^2)-2(zy^2-x^2w)+(z+x-y-w)(xy-zw).
\]
On \(z=1\) its terms through weight two in \((e,m)\)
of weights \((1,2)\) are \(-2(t^3-1)g(m-\beta e^2)\).
Consequently \(K\) has generic order at least three on the CI.

Write \(B_3=D_3\) and \(T_4=D_4\). Since \(A_2=D_2=[1]\)
is reduced and \(A_2+2B_3\le2T_4\), one has
\(A_2+B_3\le T_4\) and \(\deg B_3\le6\). On twisting by three,
the fourth and later layers all have negative degree. The actual
cubic restricts nontrivially, so \(E_3(3)\) has a section and its
degree \(\deg B_3-6\) must be zero. Thus \(K\) frames this layer
and \(T_4=A_2+B_3\).

At \(t=1\), put \(b_3=(B_3)_1\). The order-three coefficient
of \(m\) on the generic graph has pole order at most \(1+b_3\),
by applying the saturated layer to \(g(m-\beta e^2)\).
The first coefficient of \(K\) vanishes twice at the point.
The coefficient of \(e^3\) in \(K\) after substitution therefore
has pole order at most \(\max(b_3-1,1)\), including the contribution
from the mixed term \(me\). It must have pole order exactly \(b_3\),
since \(K\) frames the layer. Hence \(b_3=1\) and locally
\((D_2,D_3,D_4,D_8)=(1,1,2,4)\).

The section \(eK^2/g\) is regular. For this assertion absorb the affine
trivialization of \(K\) into the notation. Locally write
\[
 K=gP+q em+R,\qquad P\in P_3,\quad q\text{ regular},\quad R\in P_4.
\]
Indeed the first two normal terms are a multiple of
\(g^2(m-\beta e^2)\), while \(e^3=\beta^{-1}em\bmod P_4\).
Products \(e\cdot(em)R\) in the socle are divisible by \(g\)
from \((D_8-D_3-D_4)_1=1\). Also
\[
 e^3m^2=\beta^{-1}em^3+em^2(e^2-\beta^{-1}m).
\]
The second term belongs to \(gP_8\) because
\(e^2-\beta^{-1}m\in P_3\) and \((D_8-2D_2-D_3)_1=1\).
This proves the assertion, including when the point is nonprimitive.
The opposite chart has the same argument. Its kernel coordinate is
again adapted to the triple with a simple pole. The first normal
coefficient of this same homogeneous cubic has order two in any
regular adapted frame.

The local sections of \(\omega_Z\)
\[
 z^2 e K^2/g,\qquad w^2 T^3 E K^2/(1-T)
\]
agree modulo the socle. A frame for the latter is
\(z^2 e^2 K^2/g^2\) on the finite chart, since
\(D_8-2D_3=2A_2\). Only the triple substitution \(m=\beta e^2\)
is needed in the coefficient multiplying \(K^2\). The difference
(opposite minus finite) in the socle frame is
\[
 g^2[e^2]\frac{w^2 T^3 E}{1-T}
 =-\frac{2t^7+t^6+t^5+t^4+t^3-2t^2+t+2}{2t^6}.
\]
The [exact expansion](exceptional.py) checks the cubic and overlap.
The residue \(-1/2\) is nonzero, contradicting the socle injection
on first cohomology as in the primitive proof.
