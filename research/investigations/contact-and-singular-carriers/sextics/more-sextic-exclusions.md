# Three more length-nine exclusions

These are provisional deductions from the main-branch proofs at 1132587e7c8522d30556664d9b88dfd2c5e3aec1. Throughout the field is algebraically closed of characteristic zero. Let two homogeneous sextics meet properly with sole reduced support \(C=[s^4:s^3t:st^3:t^4]\). By the [all-pair reduction](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/sextic_pair_reduction.md) the generic algebra is curvilinear of length nine. Write \(L=\mathcal O(-\ell)\), \(A=D_2,\ B=D_3,\ T=D_4\). The profile is
\[
 0\le A\le B\le T,\quad 2A\le T,\quad A+2B\le 2T,\quad
 \deg T=4\ell-17,\quad D_5=2T-B.
\]

## The row \(\ell=5\) is impossible even with positive \(D_2\)

Replace the generators by two independent general members of the pencil so both have normal order one. The saturated first relation is \(M=\mathcal O(\ell-14)\) and the common first-symbol zeros give the divisor \(\alpha\) in \(M(24)\). Write \(\Theta\) for the divisor of the nonzero quadric symbol in \(L(2)=\mathcal O(8-\ell)\), using the ambient twist in parentheses on \(L\). On the quadric remove one copy of \(C\) from each equation and restrict the cofactors to \(C\). Their common divisor equals \(\Theta+\alpha\). Indeed the projection of \(M\) to the conormal of \(C\) in the quadric vanishes to exactly the same orders as the projection of the quadric subline to \(L\), by the determinant of the two included sublines. This is the first normal comparison on the [fixed quadric](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/sextic_pair_reduction.md#the-normal-profile-from-cuts-by-powers-of-the-occupied-quadric). The [actual gcd theorem R-0130](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/results/singleton_sextic_residual_gcd_ten.md) implies
\[
 \deg\alpha\ge 10-(8-\ell)=\ell+2.
\]

On the blowup of \(C\) divide both equations by the exceptional equation. Their intersection is proper, is supported on the exceptional surface and has cycle \(8\Gamma+\sum w_p P_p\). Here \(\Gamma\) is the kernel direction graph of degree \(7-\ell\), and \(P_p\) is the exceptional fiber. In the completed local ring at the generic point of \(P_p\) the ideal is contained in \((t^{\alpha_p},u)\) with \(u\) an exceptional equation and \(t\) a parameter at \(p\). Hence \(w_p\ge\alpha_p\), directly the lower bound of [R-0159, §§1–2](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/normal-geometry/vertical_comparison_layers.md). Its cycle formula gives
\[
 8(7-\ell)+\sum w_p=7\cdot9+7-4(6+6)=22.
\]
Indeed the intersection number with the exceptional divisor is \(4(6+6)-14=34\), and its restriction has class \((7,-1)\). Equivalently the [paired cut formula](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/torus/paired_secant_resultants.md#the-sextic-eighth-power-and-parity-tests) gives \(\sum w_pp=2T\) by comparing two computations of the proper quadric cut, without needing the secant cut to be proper. At \(\ell=5\) this allows six vertical units and requires at least seven.

## Constant directions and the first three graph coefficients

Now \(\ell=7\), so \(\deg T=11\). The degree of \(A\) is between two and five. The [fixed-curve triple calculation](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/sextic_pair_reduction.md#the-constant-direction-triple-and-its-actual-defects) gives the only possibilities for degrees two and three. In the two balanced charts of [the previous note](sextic-principal-parts.md), set \(y=V_0,\ q=U_0+\theta V_0,\ y_*=v_*,\ q_*=u_*+\theta v_*\). The two possibilities up to the ambient torus and reversal are
\[
 \theta=0,\quad A=2[0],\quad f=\frac3{8z^2},
 \qquad
 \theta=1,\quad A=\Delta=[0]+[-2]+[\infty],\quad f=\frac3{8z(z+2)}.
\]
Here the generic graph reads \(q=fy^2+gy^3+hy^4+jy^5+\cdots\); all formulas at infinity are in the starred regular frame. This argument adapts [Djaljapayan, Lemma 2.7, Theorem 2.9 and §§2.4.4–5](https://hexagonmath.org/pdf/2612.05475v1#page=5) without using any computational quintic theorem.

Let \(\rho\) denote pole order truncated at zero, writing inequalities of divisors in both charts. The row determinant principle gives
\[
 A=\rho(f),\qquad A+B=\max(2A,\rho(g)),\qquad
 A+B+T=\max(3A+B,\rho(h),\rho(g^2-fh)).
 \tag{1}
\]
Indeed in rows \(2,3,4\) use the three unit columns and \((f,g,h),(0,f,g),(0,0,f),(0,0,f^2)\). Their maximal determinant poles have precisely the displayed maximum. In particular \(\rho(h)\le\max(B+T,A+2B)\), since at a pole of \(f\) one can divide \(g^2-(g^2-fh)\) by \(f\). At a point off \(A\) the bound follows directly from (1) and \(B\le T\).

Two graphs agreeing through degree \(n-1\) have degree-\(n\) difference a rational section of \(\mathcal O(-7(n-1))\), by the regular chart transitions \(y_*=z^{-7}y+\cdots,\ q_*=z^{-7}q+\cdots\). Hence agreement follows if the union of the pole bounds has smaller degree than \(7(n-1)\).

### Degree two

The cone \(x_2^3-x_1x_3^2=0\) gives a reference with the stated \(f\),
\[
 g_0=-1/(16z^5),\qquad h_0=3/(128z^8).
\]
Both starred reference coefficients are zero. This follows either by substitution or by expanding \(x_3=z^4(1+y/z^3)^{3/2}\). Since \(B\ge2[0]\) and \(\deg B\le10\), the union \(\max(A+B,5[0])\) has degree at most thirteen. Thus \(g=g_0\) and \(B=3[0]\). Since \(T\ge4[0]\), \(A+B+T\) covers the reference fourth poles and has degree sixteen, less than 21. Thus \(h=h_0\) and (1) gives \(T=5[0]\), contradicting degree eleven.

### Degree three and the reference graph

Write \(\delta=z(z+2)\) as a dehomogenized binary cubic cutting out \(\Delta\). Use the following reference in the two charts
\[
 g_0=-\frac{z+4}{16\delta^3},\qquad h_0=\frac{3(z+4)^2}{128\delta^5},
\]
\[
 z^{-14}g_{0*}(1/z)=\frac{8(z^2-8z-18)}{z^{10}(z+2)^3},\qquad
 z^{-21}h_{0*}(1/z)=\frac{24(z^4-8z^3+16z^2+160z+180)}{z^{15}(z+2)^5}.
\]
The chart formulas below verify this by substitution. The pole divisors of \(g_0,h_0\) are \(3\Delta,5\Delta\). If \(g=g_0\), (1) forces \(B=2\Delta\), then \(T\ge3\Delta\). The fourth union is bounded by \(B+T\) of degree seventeen. Thus \(h=h_0\), and (1) gives \(T\le3\Delta\), again impossible.

Otherwise \(\deg\max(3\Delta,\Delta+B)\ge14\). But this degree is at most \(6+\deg B\), and \(T\ge B+\Delta\) by \(A+2B\le2T\), so \(\deg B\le8\). Equality throughout forces
\[
 B=\Delta+R,\quad T=2\Delta+R,\quad\deg R=5,\quad R\cap\Delta=\varnothing,
 \qquad g=g_0+1/(\delta^3 R).
\]
Here and below we also write \(R\) for the binary quintic scaled to absorb the nonzero constant in the unique section with that degree-fourteen pole bound. The cancellation needed to have \(\rho(g)\le2\Delta+R\) fixes \(R(0)=4,\ R(-2)=8,\ [z^5]R=-1/8\), by the three leading terms including \(g_{0*}\). Thus with scalar parameters \(x,v,u\),
\[
 R=4+(2x-4v+8u)z+xz^2+vz^3+uz^4-z^5/8 .
 \tag{2}
\]

### The remaining two coefficients

By (1) the poles of \(h\) are bounded by \(3\Delta+2R\). The determinants in rows \(2,\ldots,5\) have pole divisor bounded by \(A+B+T+D_5=A+3T=7\Delta+3R\). Two of them are \(j\) and \(f^3 j-3f^2gh+2fg^3\), using respectively columns \((y^2,y^3,y^4,q)\) and \((y^2,q,yq,q^2)\). At \(\Delta\), since \(f,g,h\) have poles bounded by \(1,2,3\) and \(f\) has an actual simple pole, this bounds the pole of \(j\) by four. Off \(\Delta\), \(j\) has pole bound \(3R\). A third determinant \(h^2-gj\) uses \(y^2,y^3,q,yq\). Consequently
\[
 G=\delta^2 Rg,\qquad H=\delta^3 R^2h,\qquad J=\delta^4 R^3j
\]
are polynomial and \(R\mid H^2-GJ\) as \(R\) is disjoint from \(\Delta\). In particular the divisibility is necessary for multiple roots of \(R\) as well.

Here are precise formulas for the short computation of that divisibility. Let \(\bar f,\bar g,\bar h,\bar j\) denote the starred coefficients evaluated at \(1/z\) and multiplied by \(z^{-7},z^{-14},z^{-21},z^{-28}\) respectively. Expand the actual change of coordinates as
\[
 W=z^{-1}+a y+b y^2+b_3 y^3+\cdots,\quad
 y_*=z^{-7}y(1+cy+dy^2+ey^3+\cdots),
\]
\[
 z^7q_*=(f+i_2)y^2+(g+i_3)y^3+(h+i_4)y^4+(j+i_5)y^5+\cdots.
\]
With \(D_n=-z^2\partial_z-nz\), coefficient comparison gives
\[
\begin{aligned}
 \bar f-f={}&i_2,\\
 \bar g-g={}&i_3-2c\bar f-aD_7\bar f,\\
 \bar h-h={}&i_4-(c^2+2d)\bar f-(2ca+b)D_7\bar f-\tfrac12a^2D_7^2\bar f
              -3c\bar g-a D_{14}\bar g,\\
 \bar j-j={}&i_5-(2e+2cd)\bar f-((2d+c^2)a+2cb+b_3)D_7\bar f\\
 &-a(b+ca)D_7^2\bar f-\tfrac16a^3D_7^3\bar f-3(c^2+d)\bar g\\
 &-(3ca+b)D_{14}\bar g-\tfrac12a^2D_{14}^2\bar g-4c\bar h-aD_{21}\bar h .
\end{aligned} \tag{3}
\]
Multiply the fourth difference by \(\delta^3R^2\). Its nonnegative part is \(-H\), and its coefficient at \(z^{-1}\) must vanish, since the allowed pole divisor has degree nineteen while the transition has exponent 21. That coefficient is \(3v-6u\). Set \(v=2u\). Similarly the nonnegative part of \(\delta^4 R^3(\bar j-j)\) gives \(-J\), since the degree is 27 versus 28. These are Laurent polynomials after multiplication, by the product rule. No choices of regular terms remain.

Let \(P_i=[z^i]\big((H^2-GJ)\bmod R\big)\). The two resultants \(\operatorname{Res}_u(P_0,P_4),\operatorname{Res}_u(P_1,P_4)\) have respective \(x\)-degrees 12 and 9 and gcd one over \(\mathbf Q\). For convenient verification the three polynomials after multiplying by nonzero rational scalars are
\[
\begin{aligned}
 -1024P_0={}&-192u^3-(144x+1904)u^2+(-292x^2+680x-244)u\\
 &+48x^4+45x^3-15x^2+23x+63,\\
 -2048P_1={}&(192-192x)u^3+(-144x^2+288x+976)u^2\\
 &+(-36x^3-628x^2+532x+564)u+45x^4+36x^3-100x^2+63,\\
 16384P_4={}&-192u^3+(240-144x)u^2+(-36x^2-424x+604)u\\
 &+45x^3+39x^2-61x+1 .
\end{aligned}
\]
Thus no parameters give the requisite divisibility. This excludes the last degree-three possibility. These exact checks involve two scalar parameters after the fourth equation.

Reproduce with Python and SymPy 1.14 from a scratch copy of [the source directory](large-check/) by running [constant.py](large-check/constant.py) then [mixed.py](large-check/mixed.py) using Python's -B option, with [transitions.py](large-check/transitions.py) and [determinant.py](large-check/determinant.py) available. The coefficient variable \(v\) in (2) is named y in the code. The optional Macaulay2 script mixed.m2 reproduces the unit-ideal check before substituting \(v=2u\).
