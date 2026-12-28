# The sextic eigenfunctionals by a rational parameter and conductor matching

Provisional argument. Coordinates $[z:x:y:w]$, torus weights $(0,1,3,4)$, algebraically closed field of characteristic zero. This classifies the surviving **individual** extremal data. It does not integrate two ends into a pair.

Take the hypotheses and conclusions of the endpoint calculation in [the boundary proof](biliaison.tex) for $(a,b)=(6,6)$. In particular the eigenclass $0\ne\alpha\in H^2_I(S)_{-12}$ has cyclic length $l\le9$ and least annihilator $H$ of degree $e<6$. The residual degree gives $e\le4$, and the factor inequality forbids a quadric factor. Thus $H$ is irreducible of degree three or four. From $4l\ge e(12-e)+2$ one has $l=8,9$ in degree three and $l=9$ in degree four. Up to reversal and scalar the list, by grouping monomials of equal weight, is
$$
\begin{array}{c|l|c}
 & H & x w^2/y^3 \\
\hline
U & z^2y-x^3 & r^2\\
B & zy^2-x^2w & r\\
4 & x^4-a z^3w-b z^2xy & r^2D\\
6 & z^2y^2-a zx^2w-b x^3y & r^2/D\\
7 & x^3w-a z^2yw-b zxy^2 & rD
\end{array}
\qquad
r=\frac{zw}{xy},\quad D=b+ar,\quad b=1-a,\quad ab\ne0.
$$
Here $I=I_C$ and $M=H^2_I(S)$. For the quartics the labels are the weights. The binomial $x^4-z^3w$ at weight four needs separate mention. Its length-nine graph has $V=1$ in the coordinates of [the two-flag proof](biliaison.tex). Its opposite flag fills by cost twelve and the two possible missing coefficients at $a=1$ are $9,45$, both nonzero. Thus $H^1(\mathcal O_X(8))=0$, excluding a critical eigenclass. This justifies omitting this binomial before using the chart with $ab\ne0$. Here $a,b$ are coefficients, no longer degrees. At weight eight a quartic is a binary quadratic in $zw,xy$ and factors. At the other omitted weights any form vanishing on $C$ has a coordinate factor.

**Conclusion.** In this orientation the only possibilities are
$$
\begin{array}{c|c|c}
H&l&\rho\\
\hline
U&8&26,\ldots,31\\
U&9&25,\ldots,35\\
4&9&27\quad(a^9=1)\\
4&9&26\quad(a^{10}-10a+9=0).
\end{array}
$$
The opposite orientation replaces $\rho$ by $40-\rho$. The list is exact for single functionals with these cyclic lengths and annihilator degrees, without assertions that they occur as limits.

## Proof

The hypersurface exact sequence identifies $(0:_M H)(-e)$ with $H^1_I(S/H)$. In degree $e-12<0$ this gives a unique rational section $\varphi$ on $V(H)$ regular away from $C$ (the punctured affine cone is the multiplicative-group bundle over the projective surface). Its pole order on $C$ is $l$, since the surface is smooth at the generic point of $C$. This is also the lift in the biliaison proof. The invariant field is $k(r)$ by the displayed parameterizations, with $z=rxy/w$, so
$$
 \varphi=w^d y^{-c-d}f(r),\qquad c=12-e,\quad f\in k(r).
$$
Indeed $w/y$ has torus weight one. The weight convention of R-0155 gives
$$
 -\rho=\mathrm{wt}(\alpha)+4=\mathrm{wt}(\varphi)-\mathrm{wt}(H)+4
 = d-3c-\mathrm{wt}(H)+4.
$$
For instance represent $\alpha$ using the auxiliary pair $(x^4-z^3w)^9,(y^4-zw^3)^9$. The connecting maps add $16\cdot9$ to its numerator weight. The perfect pairing over $k[z,w]$ extracts the coefficient of $x^{35}y^{35}$ modulo these monic powers, subtracting $16\cdot9-4$. This is the dualizing pairing up to scalar, as follows also from the complementary monomial basis. Reversing the coordinates exchanges the weights of longitudinal functions of degree $-10$ by $\rho\mapsto40-\rho$.

On the open torus $r=1$ is the marked curve and $f$ has order $-l$ there. All other possible contributions to its divisor are at $0,\infty$ and, for the quartics, $r_0=-b/a$. Thus the sum of the orders at these exceptional values is at most $l$, allowing arbitrary zeros elsewhere. Write $n_0,n_\infty,n_*$ for these orders. Negative orders are allowed. The following bounds are valuations along generic boundary curves. The surfaces are hypersurfaces, hence $S_2$, so extension in codimension one suffices. At singular lines one must also descend from the branches.

### Two cubics

On $U$, the line $x=z=0$ is an ordinary cusp transversely. With $y,w$ units its local parametrization is $X=r^2,Z=r^3$, where $X=xw^2/y^3,Z=zw^3/y^4$. Hence $f$ is regular at zero with $f'(0)=0$. The boundary with $w=0$ and the other coordinates nonzero gives $n_0\ge-d$. At $x=y=0$ with $z,w$ units, $y$ has order three in $x$ so $r$ has order $-4$. Thus
$$
 n_0\ge\max(0,-d),\qquad n_\infty\ge3(d+9)/4.
$$
The sum bound yields $-5\le d\le1$ for $l=8$, $-9\le d\le3$ for $l=9$. If $n_\infty\ge l$, the only possible function is a scalar multiple of $(1-r)^{-l}$, violating the cusp derivative. This removes $d=1$ for $l=8$, $d=2,3$ for $l=9$. Every remaining case descends. Use numerator $r^{-d}$ above $(1-r)^l$ for $d\le-2$, numerator $r^2$ for $d=-1$, and $1-lr$ for $d=0,1$. The three boundary curves checked are all components of the coordinate boundary. These are the first two rows since $\rho=26-d$.

On $B$ the boundary $x=z=0$ gives $n_0\ge0$. At $y=w=0$ one has $w$ of order two in $y$ and $r$ of order one, so $n_0\ge9-d$. At $x=y=0$ both coordinates have order one on each branch and $r$ has order $-2$, giving $n_\infty\ge(d+9)/2$. Thus $l=d=9$ is necessary, with $f$ proportional to $(1-r)^{-9}$. But then $\varphi=w^9(x/y)^9/(xy-zw)^9$ up to scalar. The two branches $x/y=\pm\sqrt{z/w}$ give opposite nonzero constants. This does not descend.

### Three quartics

Put $q=d+3$, so $\varphi=w^{q-3}y^{-q-5} f(r)$. In each case $x=z=0$ with $y,w$ units has a branch with $r=0$, so $n_0\ge0$. For weight four it also has a branch at $r_0$, so $n_*\ge0$.

For weight six use the following additional bounds.
* At $x=y=0$, $z,w$ units, the two branches have $x,y$ of order one and $r$ of order $-2$. Thus $n_\infty\ge(q+5)/2$.
* At $w=0$ with the other coordinates units, $n_0\ge3-q$.
* At $y=w=0$ with $z,x$ units, $y,w$ have order one and $D=z^2y/x^3$ has order one. Thus $n_*\ge8$.

The sum is at least $(q+5)/2+\max(0,3-q)+8\ge12>9$.

For weight seven the line $x=z=0$ also has a branch at $r_0$, so $n_*\ge0$. At $x=y=0$ with $z,w$ units, $y$ has order three in $x$ and $r$ order $-4$, forcing $n_\infty\ge3(q+5)/4$. At $y=w=0$ with $z,x$ units, $w$ has order two in $y$ and $r$ order one, forcing $n_0\ge11-q$. The sum is at least $3(q+5)/4+\max(0,11-q)\ge12>9$.

For weight four, $y=0$ and $w=0$ with the remaining coordinates units give $n_\infty\ge q+5$ and $n_0\ge3-q$, respectively. At $x=w=0$ with $y,z$ units, $x,w$ have order one and $D=x^3/(z^2y)$ order three, forcing $n_*\ge(3-q)/3$. Thus
$$
 q+5+\max(0,3-q)+\max(0,(3-q)/3)\le9.
$$
This gives $0\le q\le4$. For $q=0,1,2$ the rounded bounds sum to nine, forcing
$$
 f=r^{3-q}D/(1-r)^9
$$
up to scalar. For $q=3,4$ one has $f=(A+Br)/(1-r)^9$.

**Descent at $x=z=0$.** With units $y,w$ and $X,Z$ as above, the two branches are parameterized by $X=r^2D,\ Z=r^3D$ at $0,r_0$. The first is a cusp and the second is smooth. A function of $r$ on these branches descends exactly when
$$
 f'(0)=0,\quad f(0)=f(r_0),\quad
 f'(r_0)=a r_0^2(u+r_0v),\qquad
 bu=[r^2]f,\quad au+bv=[r^3]f.
$$
Indeed the cusp ring is $K+r^2K[[r]]$ over the residue field $K$. Its linear part $uX+vZ$ is determined by the two displayed coefficients. The two branches have intersection length two, since the smooth tangent is distinct from the cusp tangent. Thus the gluing condition is equality modulo the square of the smooth parameter, by the ordinary exact sequence of the union of two branches. Equivalently the smooth derivative of the linear part must be the one displayed.

For $q=0,1$ the linear parts are $Z$ and $X+9Z$ respectively, so descent is exactly $a^9=1$ and $a^9=1+9r_0$, respectively. For $q=2$ the cusp derivative is nonzero. For $q=3,4$ the cusp derivative forces $f=(1-9r)/(1-r)^9$ up to scalar. Here $[r^2]f=-36,[r^3]f=-240$. The constant and derivative constraints give
$$
 a^8(9-8a)=1,\qquad 3a^{11}+13a-10=0.
$$
These are incompatible already by coprimality modulo five, where the second polynomial is $3a(a^2+1)^5$ and the first minus one is nonzero at $0,2,-2$. The leading coefficients remain nonzero modulo five. Thus only the two stated roots survive. All boundary components were checked, since the coordinate boundary of this quartic consists of the two lines $x=z=0$, $x=w=0$ and the noncoordinate components in $y=0$ and $w=0$. Here $\rho=27-q$.

The surviving rational functions give actual homogeneous cohomology classes by the hypersurface sequence. They have precisely the indicated lengths since their order at $r=1$ is $-l$. A lower degree annihilator would be coprime to the indicated irreducible $H$ and impossible by Bézout, since the product of the two degrees would be less than $4l$. This proves exactness for individual eigenfunctionals. No simultaneous endpoint realization follows.
