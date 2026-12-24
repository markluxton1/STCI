# Quartics through a generic triple: interpolation and the fivefold layer degrees

Work in characteristic zero over an algebraically closed field with
fixed quartic \(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3_{[z:x:y:w]}\).
Write \(Y\) for the pure closure of a generic curvilinear length-three
structure on \(C\) having \(h=xy/(zw)-1\) as a parameter; over the
longitudinal function field its ideal in the transverse slice is
\[
 h^3=0,\qquad \eta-1=c_1(r)h+c_2(r)h^2,\qquad
 \eta=zy^2/(x^2w),\quad r=x/z.
\]
This is an explicit local scheme-coordinate presentation, not another
coordinate system for arbitrary Chow cycles. No complete-intersection
realization is assumed in this classification. The special layer degrees
below are necessary for a hypothetical \((4,5)\) singleton, not a
description of arbitrary-degree multiple curves. The general
quartic-carrier exclusion is [R-0001](../../results/quartic_carrier_exclusion.md)
and Djaljapayan's [2026 preprint, Theorem 1.1](https://arxiv.org/abs/2612.26121)
excludes either degree at most four for a smooth rational quartic in
characteristic zero. The [common-quartic ancestor incidence R-0071](../../results/quartic_ancestor_direction_reduction.md)
has different hypotheses; the present classification is not a solution of it.

## All containing quartics by two normal coefficients

On \(z=1\) put \(v=y-r^3\), \(u=w-r^4-3rv/2\), and set \(Q=xy-zw\).
The chart identities \(y=r^3\eta/(1+h)\), \(w=r^4\eta/(1+h)^2\)
give
\[
 Q=-u-rv/2,\qquad
 v=\frac{c_1-1}{r}Q+\frac{c_2-(c_1-1)^2}{r^5}Q^2
 \pmod{Q^3}.
\]
To first order write \((u,v)=(R,S)e\) with coprime binary forms
\(R,S\) of common degree \(\nu\) (evaluated at \((1,r)\)).
They have no simultaneous zero at either endpoint. Define
\(W=R+rS/2\), \(T=R+3rS/2\), \(m=Rv-Su=Wv+SQ\).
The assumption on \(h\) is exactly \(W\ne0\) as a rational function.
On the generic triple \(m=\phi e^2\); here choose \(e\) by a local
complement to \(m\) with the indicated first normal direction.
Then
\[
 \boxed{c_1=1-rS/W,\qquad c_2=(c_1-1)^2+r^5\phi/W^3},\qquad
 [R:S]=[(1+c_1)/2:(1-c_1)/r].
 \tag{1}
\]
Scaling the direction simultaneously rescales \(\phi\) cubically, so
the pair \(c_1,c_2\) is unchanged.

Let \(H=z^2y-x^3,\ J=y^3-xw^2\). All quartics through \(C\) have a
unique expression
\[
 F=LH+MJ+B_2Q,\qquad \deg L=\deg M=1,\quad \deg B_2=2.
 \tag{2}
\]
Indeed on \(Q\simeq\mathbf P^1\times\mathbf P^1\), remove the curve
of ruling class \((3,1)\) from \(H,J\). In the affine Segre chart
the residual sections are \(1,y^2\); their products with
\(1,x,y,xy\) span the residual \((1,3)\) sections of a quartic.
The restriction kernel is \(Q\) times the quadratics; this gives
the asserted independent space of dimension \(8+10=18\).

Write the subscript \(0\) for evaluation on \((1,r,r^3,r^4)\).
Since \(J=r^6v+2r^5Q\bmod I_C^2\), the first normal part of a
quartic through the double is \(fm\), where
\[
 Wf=L_0+r^6M_0,\qquad Sf=(B_2)_0+2r^5M_0.
 \tag{3}
\]
The two first normal coefficients in \(u,v\) have degree at most
nine; the coprime pair of degree \(\nu\) therefore gives
\(\deg f\le9-\nu\), in the binary form convention including the
order at infinity. The admissible first normal coefficients form the linear
space
\[
 \mathcal V=\{f\in k[r]_{\le 9-\nu}:
              [r^j]Wf=0\ (j=2,5,8)\}.
 \tag{4}
\]
In fact these gaps are exactly the complement to the exponents
in \(L_0+r^6M_0\). Recover \(L,M\) uniquely from that polynomial.
The possible degree-nine term of \(Sf-2r^5M_0\) cancels, since
\([r^{10}]Wf=[r^9]Sf/2\). Lift the remaining degrees \(0,\ldots,8\)
in order by
\[
 z^2,zx,x^2,zy,zw,xw,y^2,yw,w^2 .
\]
This specifies \(B_2\) up to a multiple \(\lambda Q\), or \(F\) up
to \(\lambda Q^2\). If the first part \(f\) is zero, the only
remaining quartics are multiples of \(Q^2\), which do not contain
the triple because \(Q\) is a generic parameter. For nonzero \(f\),
the restricted gradient's common-zero divisor is exactly the zero
divisor of its binary form of degree \(9-\nu\): the coefficient
vector of \(m\) has no common zero.

For the fixed lift \(B_2\), define
\(\partial D=(S D_y+T D_w)|_C\). The quadratic coefficient on the
straight normal displacement \((u,v)=(R,S)e\) is
\[
 \mathcal E(f)=
 S\partial L-2r^5R\partial M+
 M_0(3r^3S^2-rT^2)-W\partial B_2 .
\]
This follows by expanding \(J=(r^3+Se)^3-r(r^4+Te)^2\) and
\(Q=-We\). Bending to the actual triple adds \(f\phi\); the
remaining quartic \(\lambda Q^2\) adds \(\lambda W^2\). Thus all
generic triples on quartics subject to \(W\ne0\) are parametrized by
\[
 R,S,\ f\in\mathcal V\setminus\{0\},\ \lambda\in k,\qquad
 \phi=-\frac{\mathcal E(f)+\lambda W^2}{f},
 \tag{5}
\]
using (1). For a fixed pair \(c_1,c_2\), the vector dimension of
quartics is the nullity on \(\mathcal V\) of
\(f\mapsto f\phi+\mathcal E(f)\) modulo \(kW^2\) in \(k(r)\);
\(\lambda\) is uniquely determined. Generic containment is actual
containment in the stated pure closure. This formula does not
presuppose endpoint smoothness or a longer extension.

## The numerical specialization and its two-chart gluing

For a hypothetical proper \((4,5)\) CI \(Z\) on \(C\), the quartic is
irreducible: the degree \(j\) of any factor times five must be divisible
by four. Its restriction to the unique \(Q\) contains \(C\) exactly
once (ruling classes \((4,4)\), \((3,1)\)). Thus \(Q\) is a generic
parameter on the quartic, and the generic local algebra of \(Z\) is
curvilinear of length five.

Use the saturation of the generic maximal-ideal powers in \(\mathcal
O_Z\); its successive quotients \(E_i\) are the locally free layers
on \(C\) (the quasiprimitive case of [Bănică–Forster, §3.5](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf)).
This is the numerical setup of the
[existing multiplicity-five classification](quasiprimitive_multiplicity_five.md).
Write \(L=E_1\), \(E_2=L^2(\Delta)\) with \(\Delta\) effective.
Adjunction and closed-immersion duality (equivalently the
[Noether linkage sequence, Franco–Kleiman–Lascu, Prop. 2.3](https://arxiv.org/pdf/math/0003075)) give
\(E_4=\omega_C(-5)=\mathcal O_{\mathbf P^1}(-22)\). The middle
layer has a perfect multiplication pairing \(E_2^{\otimes2}\simeq E_4\):
over a completed tangent parameter DVR the curve algebra is finite
free, with perfect relative CI multiplication pairing, and the
orthogonal of a saturated generic power \(P_i\) is \(P_{5-i}\).
The equality holds generically and integrally by saturation and
perfectness, and hence induces the perfect paired quotients.
The conormal is \(\mathcal O(-7)^2\) by the explicit frame below;
see also [R-0020](../../results/quartic_conormal_characteristic_jump.md).
Consequently
\[
 L=\mathcal O_{\mathbf P^1}(-7+\nu),\quad E_2=\mathcal O_{\mathbf P^1}(-11),
 \quad \deg\Delta=3-2\nu,\quad \nu=0,1 .
 \tag{6}
\]
From here on impose (6) on the pure triple \(Y\) only. This does not
assert existence of either of the last two extensions to \(Z\).
For \(\nu=0,1\) each condition in (4) uses a disjoint nonempty
group of coefficients of \(f\), because \(\deg W\le2\) and
\(\deg f\le9-\nu\). With \(Q^2\) there are \(8-\nu\) quartics
through the double. Restriction to the triple lands in
\(H^0(E_2(4))=H^0(\mathbf P^1,\mathcal O(5))\), where the
parentheses on \(E_2\) denote the ambient twist. Thus
\(h^0(\mathcal I_Y(4))\ge2-\nu\).

At \(w=1\) choose the **moving** opposite coordinate \(X=y/w\)
and normal frame
\[
 u'=(x/w-X^3)/2,\qquad v'=2z/w+X^4-3(x/w)X.
\]
Modulo \(I_C^2\) the transition is
\((u',v')=r^{-7}(u,v)\); this checks the balanced conormal frame.
For \(\nu=1\), put \(R=a+br,\ S=c+dr\) with \(ad-bc\ne0\).
Then \(m'=(b+aX)v'-(d+cX)u'\); for \(\nu=0\), \(m'=av'-cu'\).
Define \(P(r)\) as the coefficient
\[
 P=r^{7+\nu}[e^2]m'\big|_{z=1,x=r,y=r^3+Se,w=r^4+Te}.
 \tag{7}
\]
The first normal form of \(e'\) on the double is \(r^{\nu-7}e\);
the first normal form of \(m'\) in the ambient frame is
\(r^{-7-\nu}m\). The straight section correction (7) gives
\[
 \boxed{\phi_\infty(1/r)=r^{7-3\nu}(\phi+P)} .
 \tag{8}
\]
In (7), \(X\) varies, including inside \(b+aX\) and \(d+cX\).
For explicit coefficient evaluation, set \(\alpha=S/r^3,\ \beta=T/r^4\).
Then \(X^i\) has second coefficient
\[
 r^{-i}\left(\binom i2\alpha^2-i^2\alpha\beta+
 \binom{i+1}2\beta^2\right)=r^{-i}x_2(i).
\]
Hence
\[
 u_2=(\beta^2-x_2(3))/(2r^3),\qquad
 v_2=(2\beta^2+x_2(4)-3(3\beta^2-2\alpha\beta))/r^4.
\]
For constant direction \(P=r^7(Rv_2-Su_2)\); for moving
direction the added term inside the parentheses is
\((\alpha-\beta)(aS-cR)/r^7\). These expansions avoid freezing \(X\)
and will also be used in the independent early trace test.

The local defect divisor of the triple is exactly the polar divisor
of \(\phi\) in each chart. Indeed the kernel defining the pure
closure is the contraction from \(k(r)[e]/e^3\), with \(I_C=(e,m)\)
in a local complement and \(m=\phi e^2\). The second layer is the
fractional ideal generated by \(1,\phi\) times \(e^2\); this is free
over the local curve parameter ring, and its saturated degree is (6)
precisely when the total polar degree is \(3-2\nu\).
Use (8) for the same construction at infinity.

### Constant direction

For \(R=a,\ S=c\), (7) gives
\[
 P=\frac{3(2a+cr)(4a^2+c^2r^2)}{8r^5}.
\]
If \(g\) is the affine representative of the binary cubic of
\(\Delta\) (zeros at infinity included), the two charts require
\(g\phi\) polynomial and \(g(\phi+P)=O(r^{-4})\).
So \(g\phi=-(gP)_{\ge0}\) and
\[
 [r^i]g(2a+cr)(4a^2+c^2r^2)=0,\qquad i=2,3,4 .
\]
Multiplying by \(2a-cr\) gives \(a^4[r^3]g=c^4g(0)=0\).
If \(c=0\), these conditions give \(\phi=0\), with actual polar
degree two at the other chart; if \(a=0\), \(\phi=-P\) has actual
pole degree two at zero. Neither matches (6). If \(ac\ne0\)
the equations force \(g\) proportional to \(r(2a-cr)\).
A scaling of the direction and the parameter torus
\(\operatorname{diag}(1,\lambda,\lambda^3,\lambda^4)\)
normalize \((a,c)=(1,2)\). Thus
\[
 \Delta=[0]+[1]+[\infty],\quad g=r(1-r),\quad
 \phi=3/g,\quad c_1=(1-r)/(1+r).
 \tag{9}
\]
These expressions indeed have exactly the required poles in the two
charts, including a simple pole at infinity of the transformed
coefficient. A containing smooth surface at either endpoint would
force its layer products to be onto there, so this branch requires
singularities at both ends on each containing carrier.

### Linear direction

Write \(A=2ad,\ B=2b+c,\ t_*=2b-c\). The polynomial part of \(P\)
is \(3d^2(dr+2B-t_*)/8\). Define \(L_i=[r^{-i}]P\); (7) yields
\[
 \begin{split}
 8L_1&=d(A+t_*^2-3Bt_*+5B^2),\\
 8L_2&=B(4A+t_*^2+2B^2),\\
 8L_3&=2a(A+t_*^2+3Bt_*+5B^2).
 \end{split}
 \tag{10}
\]
The necessary and sufficient condition for exact polar degree
one under (8) is
\[
 (L_1,L_2,L_3)\ne(0,0,0),\qquad L_2^2=L_1L_3 .
\]
If \(L_1\ne0\), the sole defect is \(p=L_2/L_1\) and
\(\phi=-P_{\ge0}-L_1/(r-p)\); matching the first three Laurent
coefficients precisely says \(\phi+P=O(r^{-4})\).
If \(L_1=0\), the conditions force \(L_2=0,L_3\ne0\);
the defect is infinity and \(\phi=-P_{\ge0}\).
Thus in every admitted case the first coefficient \(c_1\)
determines \(c_2\) by (1), including the boundary charts.

For \(p\ne0,\infty\), the three Laurent coefficients are nonzero,
so \(a,d,B\ne0\). The parameter torus acts on the four coefficients
of \(R,S\) by the weights \(4,3,3,2\), up to common scaling.
Normalize \(B=d=1\); then \(a=A/2,\ b=(1+t_*)/4,\ c=(1-t_*)/2\).
Set \(Z_*=A+t_*^2\). Equations (10) give
\[
 p(Z_*+5-3t_*)=3A+Z_*+2,\qquad
 p(3A+Z_*+2)=A(Z_*+5+3t_*).
\]
Eliminating \(p\) gives \(A(Z_*^2-5Z_*+13)=(Z_*+2)^2\).
With \(\rho=(Z_*-1)/3\), \(D_0=\rho^2-\rho+1,\ E_0=\rho^2+2\),
\[
 \boxed{A=\frac{(\rho+1)^2}{D_0},\quad
 t_*^2=\frac{3\rho^2(\rho-1)}{D_0},\quad
 p=\frac{(\rho+1)(\rho+2+t_*)}{E_0}.}
 \tag{11}
\]
Here the formula for \(p\) also follows directly by multiplying
the first equation by the second-direction conjugate. Retain
\(D_0E_0\ne0\), \(ad-bc\ne0\), \(A\ne0\), \(L_1L_2L_3\ne0\).
No allowed point is lost: \(D_0=0\) would force \(\rho=-1\),
and \(3A+Z_*+2=3(\rho+1)E_0/D_0\).
In these coordinates
\[
 c_1=\frac{A+t_*r-r^2}{A+r+r^2},\qquad
 \phi=-3(r+2-t_*)/8-\frac{A+t_*^2-3t_*+5}{8(r-p)} .
\]
For \(p=0\), equivalently \(L_2=L_3=0,\ L_1\ne0\), \(d\ne0\);
if \(B=0\) then \(a=0\) (otherwise \(A+t_*^2=0\) would force
\(L_1=0\)). Normalize \(b=d=1\), \(c=-2\) by the same torus
and scaling. If \(B\ne0\) normalize \(B=d=1\): \(4A+t_*^2+2=0\)
and either \(A=0\) or \(A+t_*^2+3t_*+5=0\). This yields precisely
the two indicated endpoint rows below. Reverse coordinates for
the case \(p=\infty\) (the ambient projective involution
\([z:x:y:w]\mapsto[w:y:x:z]\) preserves the defect degrees).

## Exact spaces of quartics under the numerical specialization

The following dimensions are vector dimensions, not a count of
quintic mates. Reversing the endpoints gives the \(p=\infty\) rows.

| Direction and defect | Normalized parameters | \(\dim I_Y(4)\) |
|---|---|---:|
| Constant | \((a,c)=(1,2)\) | 2 |
| Linear, interior | (11), \(\rho\ne0\) | 1 |
| Linear, interior | \((A,t_*,p)=(1,0,1)\) | 4 |
| Linear, \(p=0\) | \(B=d=1,\ A=0,\ t_*^2=-2\) | 1 |
| Linear, \(p=0\) | \(B=d=1,\ A=1+t_*,\ t_*^2+4t_*+6=0\) | 1 |
| Linear, \(p=0\) | \(B=0,\ (a,b,c,d)=(0,1,-2,1)\) | 4 |

The constant pencil has basis given in the lift (2)–(5) by
\[
 (f_1,\lambda_1)=(r(r-1)(2r^6+r^4+2r^3+r^2+2),0),
 \qquad (f_2,\lambda_2)=(r^3(r-1)^3,2).
\]
Both gradients vanish at the three defects, the second to order
three at each including infinity. As an example of the interior
one-dimensional space take \(\rho=1,\ (A,t_*,p)=(4,0,2)\);
\(c_1=(4-r^2)/(4+r+r^2)\), \(\phi=-3(r^2-1)/(8(r-2))\), and its
quartic is given by \((f,\lambda)=((r-2)^3(r+2)^5,176)\).
The gradient vanishes to order three at the defect and order
five at its opposite; only \(r=2\) is a defect of the triple.

In the four-dimensional interior row, putting \(K_0=zy^2-x^2w\),
every containing quartic is a linear multiple of
\(H+J-2K_0+(z+x-y-w)Q\). In the four-dimensional endpoint row it
is a linear multiple of \(J-4wQ\). These assertions, the remaining
ranks, and the sample quartic can be verified exactly as follows.

For \(B=d=1\), (4) has basis
\(r^{3i}(1-r),r^{3i}(r^2-Ar)\), \(0\le i\le2\).
Form the coefficient matrix, through degree five, of
\[
 8(r-p)\big(f\phi+\mathcal E(f)+\lambda W^2\big).
\]
These six rows and seven columns give the entire interpolation
condition; the higher-degree coefficients vanish by the two
gluing identities displayed before (11). Multiply its entries
by \(D_0^5E_0\), then take the norms of the two maximal minors
omitting respectively the first and last columns, using the
quadratic algebra \(t_*^2=3\rho^2(\rho-1)/D_0\).
The monic gcd of the norms is exactly
\[
 \rho^{22}(\rho+1)^{10}D_0^{34}E_0^6 .
\]
For allowed \(\rho\ne0\) at least one minor is nonzero, at
either choice of \(t_*\), since simultaneous vanishing would
force the vanishing of both norms. At \(\rho=0\) the matrix
has rank three. For the two \(B=d=1,p=0\) cases the checker
finds a maximal minor nonzero modulo the defining irreducible
quadratic over \(\mathbf Q\), hence at every root in
characteristic zero. For \(B=0,p=0\) use
\(f\in\langle r,r^2,r^4,r^5,r^7,r^8\rangle\); the rank is three.
In the constant case the three gap conditions on \((1+r)f\)
leave seven columns for \(f\) and one for \(Q^2\);
the matrix has rank six. The checker also tests all kernel
vectors for divisibility by the displayed cubics in the
rank-three cases and the displayed basis for the constant pencil.

These are exact finite identities, not ranks at sample points.
The replay [verify_triple_quartics.py](../../computations/verify_triple_quartics.py)
constructs (2)–(5) and (7), the matrices, and the two norms in
\(\mathbf Q[\rho][v]/(v^2-D_0\,3\rho^2(\rho-1))\) with \(v=D_0t_*\);
run `python3 research/computations/verify_triple_quartics.py`.
The checker uses SymPy exact arithmetic in characteristic zero.
Its output confirms dimensions two in the constant case, one
and four in the interior cases, one, one and four at the three
finite-endpoint types, and the displayed norm gcd. Reversal
covers the other endpoint.

Every nonzero quartic in the other rows is irreducible: if
reducible, no linear factor contains \(C\), and a quadric
factor containing \(C\) must be \(Q\). A product of factors
of degree at most two has total transverse order at most two
on the triple with \(Q\) a parameter. A cubic factor must
therefore itself contain the triple, forcing at least four
independent linear multiples. This contradicts the dimensions
one or two. The exceptional cubic rows therefore cannot come
from an irreducible quartic in a singleton CI. This is an
intermediate-layer statement. The other rows are actual
embedded triples on quartics but do not exhibit associated
higher extensions or quintic mates; in particular (6) alone
does not imply the [independent early weighted trace obstruction](fivefold_weighted_trace.md).

Source: STCI-triple-quartics.tex, "What does the triple determine?".
