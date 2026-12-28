# Three colliding marks on the quartic parameter surface

*December 25, 2026 · Research note*

Work over an algebraically closed field of characteristic zero. Write $S=S_{12}$ near a smooth point and $T=\mathbf G_m^2$ for the open parameter torus. All closures of graphs below have their reduced structure. The surface calculation is local at the collision. The embedded calculations use $T$ and the fixed coordinates of $\mathbf P^3$.

## 1. The two arcs

For the ordered points $(0,0),(h,k),(2h,4k)$ the three secant slopes are $k/h,2k/h,3k/h$. For $(h,k)=(t,ct^2)$ and $(t^2,t^3)$ they all tend to zero. Translating by the first point and dividing by $h$ leaves three distinct marks $0,1,2$ on the horizontal line. They give the identical Fulton–MacPherson (FM) screen, with no further cluster. Every pair has limit $D=(y,x^2)$ in ideal notation.

For finite $c$, a flat family is
$$
(y-cx^2,\ x(x-t)(x-2t)).
$$
The quotient is free on $1,x,x^2$. For the second arc use
$$
x^2=ty,\qquad xy=3t^2y-2t^3x,\qquad y^2=7t^3y-6t^4x.
$$
These relations hold on the three sections and reduce all monomials to $1,x,y$. Their evaluation determinant is $2t^5$, which proves independence over $k[[t]]$. Specialization therefore gives $(x,y)^2$. The finite triples are distinct embedded schemes, all abstractly $k[x]/x^3$. Only the last triple changes the abstract algebra.

## 2. Two independent lines and the blowup

**Established geometry.** The all-subsets space for three ordered points is Le Barz's space of complete triples, reviewed by [Evain, §1.2 and §6](https://arxiv.org/pdf/math/0107041). For the plane it is the Schubert–Semple triangle space. [Van der Kallen and Magyar, §§3–4, especially the end of §4.3](https://users.math.msu.edu/users/magyarp/papers/triangle.pdf) describe its comparison with FM. The two spaces give the two small resolutions of the singular space of triangles. Their fiber product is the blowup of its singular locus. The following coordinates exhibit the local model on a smooth surface and specify which parameters the two maps keep.

Write the points relative to the first as $(0,0),(h,mh),(k,nk)$, and let $\ell$ be the slope from the second to the third. In the space of positions and pair directions the equation is
$$
 h(\ell-m)=k(\ell-n),\qquad
 M=\begin{pmatrix} h&k\\ \ell-n&\ell-m\end{pmatrix}.
$$
This is the ordinary threefold node $\det M=0$ times the smooth coordinates of the first point and $m$. The singular locus is $M=0$. The FM resolution records the common row direction $[h:k]$. The Hilbert resolution records the common column direction
$$
[A:B]=[h:\ell-n]=[k:\ell-m].
$$
Indeed the interpolating parabola is $y=mx+(B/A)x(x-h)$. Equivalently $B/A=(n-m)/(k-h)$, the second divided difference. On the chart $k=\lambda h$ of FM the coordinate $\ell-m=\lambda(\ell-n)$, so the joint graph is the ordinary blowup of $(h,\ell-n)$. Permuting labels or changing the projection covers the other charts. The center consists of total collisions for which all three pair directions agree, including the compatible nested screens. It has codimension two. It is a proper sublocus of the total collision divisor.

Fix a support and a common double $D$. The possible triples through $D$ are kernels of one-dimensional quotients of
$$
 I_D/\mathfrak m I_D=\langle x^2,y\rangle .
$$
Indeed $I_D/I_Z$ has length one and is killed by $\mathfrak m$. Conversely each such quotient adds precisely one to the length. In quotient coordinates $x^2\mapsto A,\ y\mapsto B$ the family is
$$
 I_{[A:B]}=(x^3,xy,y^2,Ay-Bx^2).
$$
The added line is $\mathcal O(1)$ on the quotient projective line. This gives the Hilbert factor above, including $[0:1]$. Over the fixed pair data the joint fiber is
$$
  \mathbf P^1_{\rm FM}\times\mathbf P^1_{\rm Hilb}.
$$
Over the screen in §1 the first coordinate is $[1:2]$. The second is $[1:c]$ or $[0:1]$. The three nested screens are $[1:0],[0:1],[1:1]$ on the first factor. The finite coordinate $c$ depends on a second-order coordinate choice, as $y\mapsto y+ax^2$ already shows.

**Induction.** For a smooth surface, the adjacent nested Hilbert scheme $S^{[n,n+1]}$ is the blowup of $S^{[n]}\times S$ along the universal scheme, also the projectivization of its ideal (Ellingsrud–Strømme, see [Addington, §3.1](https://content.algebraicgeometry.nl/2016-2/2016-2-011.pdf)). After fixing the retained scheme $Z$ and residual point $p$, its fiber is the space of line quotients of $I_{Z,p}/\mathfrak m_p I_{Z,p}$. Thus adding to a curvilinear triple at its support gives a $\mathbf P^1$, and adding to $\mathfrak m^2$ gives a $\mathbf P^2$ in this one nested correspondence.

To retain **every** subset, start with the previous joint graph and the new FM space over the previous FM space, taking the closure of the distinct configurations there. For each nonempty old subset pull back its universal ideal along the new position, taking the image ideal in the structure sheaf. Blow up these ideals successively using their total pullbacks, or blow up their product. Locally this is the simultaneous graph of the ratios of their generators by the Segre embedding. The nested theorem identifies those graphs with the missing subset schemes on the component dominating the distinct locus. This uses strict transforms under base change ([Stacks, Lemma 31.34.2](https://stacks.math.columbia.edu/tag/080E)). It gives a graph presentation with deletion maps. The individual projective fibers need not be independently selectable, and no general smoothness claim follows.

## 3. What a linear system sees

Write $f=f_0+f_x x+f_y y+f_{20}x^2+\cdots$, where $f_{20}$ is the coefficient, half the second derivative. In a local frame the universal restriction is
$$
 f\longmapsto (f_0,f_x,A f_{20}+B f_y)
 \quad\text{in}\quad \mathcal O^2\oplus\mathcal O(1).
$$
For a linear system $V$, first impose vanishing on $D$, and take the image of the surviving sections under $(f_{20},f_y)$. Dimension zero means the entire kernel persists. Dimension one gives a single point where the extra condition disappears. Dimension two gives a pencil of distinct hyperplanes and recovers the Hilbert parameter everywhere. This applies after imposing any fixed disjoint subscheme as well. More generally, at an add-one step replace the two coefficients by the image of the surviving sections in $I_{Z,p}/\mathfrak m_p I_{Z,p}$, twisted by the line bundle fiber.

### The quartic family in every homogeneous degree

Use $C_{u,v}=[s^4:s^3t:u st^3:v t^4]$, $r=t/s$, and choose **affine** coordinates $x=u-1,\ y=v-1$. This choice fixes the tangent and the numerical values of $c$. A degree $d$ monomial of weight $w$ restricts to $s^{4d-w}t^w u^a v^b$, with
$$
 a,b\ge0,\qquad 3a+4b\le w,\qquad 2a+3b\ge w-d .
$$
Indeed its exponents in the four ambient coordinates are $(d-w+2a+3b,w-3a-4b,a,b)$. Hence the columns in the weight block are exactly
$$
 \left(1,\ a,\ A\binom a2+B b\right)^{\!t}.
$$
The direct sum of the kernels computes the degree $d$ ideal of the **pure closure** of the product on the open orbit. This follows by separating powers of $r$ and contracting the generic ideal. There is no dependence on the FM spacing coordinate.

In degrees two and three each occupied block has at most two columns, independent where there are two. In degree four the only blocks with three columns are as follows. Determinants are up to a nonzero scalar.

| $w$ | Restricted monomials | Determinant | $c$ giving a quartic |
|---:|---|---|---:|
| 4 | $1,u,v$ | $B$ | $0$ |
| 6 | $v,u,u^2$ | $A+B$ | $-1$ |
| 7 | $v,uv,u^2$ | $A-B$ | $1$ |
| 8 | $v^2,uv,u^2$ | $A$ | $\infty$ |
| 9 | $v^2,uv,u^3$ | $3A+B$ | $-3$ |
| 10 | $v^2,u^2v,u^3$ | $3A-B$ | $3$ |
| 12 | $v^3,uv^2,u^4$ | $6A+B$ | $-6$ |

All other quartic blocks are injective. Thus each marked value has precisely one quartic up to scale. At infinity it is the square of the quadric, since the transverse ideal is $\mathfrak m^2$.

Degree five, weight seven, has basis $v,u,uv,u^2$. Two sections through $D$ are
$$
 P=v-u-uv+u^2=x^2-xy,\qquad R=uv-u=y+xy.
$$
They map to the two generators $x^2,y$ modulo $\mathfrak m I_D$. The kernel is exactly $\langle B P-A R\rangle$. In particular the varying quintic line extends through infinity. Multiplying by a fixed monomial preserves this detection in larger degrees.

There is also a uniform bound for **every** tangent in $T$. Translate the support to $(1,1)$ by diagonal scaling of the ambient coordinates. Degree six, weight six, has $1,u,v,u^2$. If $du$ is nonzero on the tangent, these give both a linear equation of the tangent and $(u-1)^2$. Otherwise reverse the ambient coordinates, using $\alpha=v^2/u^3,\ \beta=v^3/u^4$. Then $d\alpha$ is nonzero on the tangent, and the opposite block of weight 18 works. Degree five cannot work uniformly. For the diagonal direction use $x=u-1,\ y=v-u$. In a fixed weight of degree $d\le5$, $a+b$ ranges between $\lceil(w-d)/3\rceil$ and $\lfloor w/3\rfloor$, hence takes at most two consecutive values. On $v=u$ every section through the double vanishes identically, since those powers have independent first jets. Only the transverse linear coefficient remains, so all nonzero finite curvatures give identical kernels.

## 4. The two endpoints and the two exceptional values

Write $Y_Z$ for the pure closure attached to a finite $Z\subset T$ of length $m$, and $H=H^0(\mathcal O_Z)$. At the first endpoint the completed image ring is
$$
 \prod_{n\ge0}r^n W_n,\qquad
 W_n=\langle u^av^b:3a+4b\le n\rangle\subset H.
$$
This follows by substituting $(r,r^3u,r^4v)$ and collecting coefficients. At the other endpoint use the parameter $x_2/x_3$ and replace $(u,v)$ by $(\alpha,\beta)$. The map from $\mathbf P^1\times Z$ is finite onto its image and an isomorphism over the open orbit. Each chart image embeds in a free power series module, so has no point torsion. Comparing with this finite source gives
$$
 P_{Y_Z}(d)=4md+m-\delta_0-\delta_\infty,\qquad
 \delta_p=\sum_{n\ge0}(m-\dim W_n^{(p)}).
$$
This extends the [reduced endpoint calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/arrangement_endpoint_delta.md) to these constant transverse algebras. For a nonreduced source the calculation uses the finite source, without calling it a normalization.

For $Z_c$, the first basis weights at zero are $0,3,4$ except at $c=0$, where they are $0,3,6$. For finite $c$,
$$
 \alpha=1-3x+(6+2c)x^2,\qquad
 \beta=1-4x+(10+3c)x^2.
$$
The determinant of the last two coefficient vectors is $-6-c$. At $c=-6$ the opposite tangent line has triple contact. Its basis weights become $0,3,6$ instead of $0,3,4$. The square-zero case has independent first derivatives at both ends. Hence

| Parameter | $\delta_0$ | $\delta_\infty$ | Pure polynomial |
|---|---:|---:|---|
| $0$ | 9 | 7 | $12d-13$ |
| $-6$ | 7 | 9 | $12d-13$ |
| all others, including $\infty$ | 7 | 7 | $12d-11$ |

Only the two outside weights 4 and 12 in the table of quartics detect a polynomial jump. The other five special quartic equations appear without changing the polynomial.

**The arcs matter.** For the finite-$c$ arc of §1 the two determinants of the three rows $(1,u_i,v_i)$ and $(1,\alpha_i,\beta_i)$ start with $2ct^3$ (exact) and $-2(c+6)t^3+O(t^4)$. For $c=-6$ the latter starts with $-312t^4$. For the second arc they start with $2t^5$ and $-2t^5$. Thus the stated $c=0$ arc is already collinear in the first plane, so its flat limit is pure of polynomial $12d-13$. Replacing $c$ there by $t$ gives the very same joint surface limit from the stratum $12d-11$. The latter limit has length two of embedded structure at zero. The given $c=-6$ arc acquires length two at infinity. All other stated arcs have pure limits. In fact any flat limit agrees on the open orbit with the transverse product by flatness there. The difference from its pure hull is supported at the endpoints and measured by the polynomial difference. The local calculation below locates it.

At zero put $U=x_2/x_0-r^3,\ V=x_3/x_0-r^4$ with $r=x_1/x_0$. Their restrictions are $r^3x,r^4y$. Over the finite parameter line the flat family extending the general pure member has equations
$$
 r^2 V-c U^2=UV=V^2=U^3=0 .
$$
Indeed reduction leaves $1,U,V,U^2$ over $k[c,r]$ subject only to $r^2V=cU^2$. The last two generators span a module isomorphic to the ideal $(c,r^2)$, torsion-free over $k[c]$. For $c=0$ the pure ideal is $(V,U^3)$ and the extra module is $k[[r]]/(r^2)$ generated by $V$. At infinity take $x'=\alpha-1,\ y'=\beta-1-\frac43(\alpha-1)$. Then $y'=(c+6)(x')^2/27$ and the same calculation applies. The uniqueness of these limits also for arcs of moving distinct marks follows from §6.

## 5. Passing from a point to a whole embedded quartic

The relevant general theorem is [Bănică–Forster, §§3.5–3.7](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf). For a smooth curve in a smooth threefold and a quasi-primitive multiple structure, the next Cohen–Macaulay layer is a line quotient of the preceding conormal sheaf restricted to the support, compatible with multiplication from the first layer. The direct argument below also covers the square-zero triple. It implements the [generic-ideal and pure-contraction description](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/full_chow_scheme_fibers.md).

Let $C=C_{1,1}$, and let $\mathcal D$ be the pure embedded double from $D$. Set
$$
 L=I_C/I_{\mathcal D},\qquad E=I_{\mathcal D}/I_C I_{\mathcal D}.
$$
Every pure triple $Y$ on $C$ containing $\mathcal D$ is specified by a line quotient $E\twoheadrightarrow M$, up to target isomorphism. Indeed $I_{\mathcal D}/I_Y$ has generic length one, is killed by $I_C$ by purity, and is torsion-free on $C$. Conversely the kernel gives a pure triple by extension of $\mathcal O_{\mathcal D}$ by $M$. Every homogeneous form through the double gives a section of $E(4d)$, using twists on $\mathbf P^1$, and it contains the triple precisely when the projected section vanishes.

**The splitting in this example.** The double has endpoint defects $3,3$, so $P_{\mathcal D}=8d-4$ and $L=\mathcal O(-6)$. Locally the double has ideal $(b,a^2)$ in transverse parameters $(a,b)$, giving
$$
 0\to L^2\to E\to\ker(N^*_{C/\mathbf P^3}\to L)\to0.
$$
The outer terms are $\mathcal O(-12),\mathcal O(-8)$ since the conormal has degree $-14$. Thus $\deg E=-20$. The pure triples at $0,-6$ both give quotients to $\mathcal O(-10)$ by subtracting the double polynomial. These quotients are independent at the generic point. Their determinant is therefore a nonzero section of a degree-zero line bundle. It never vanishes, proving
$$
 \boxed{E\simeq\mathcal O(-10)\oplus\mathcal O(-10).}
$$

All pure triples through this double are consequently parametrized, for each $e\ge0$, by relatively prime binary forms $[P:Q]$ of degree $e$, modulo common scalar. Their polynomials are $12d+e-13$. They are sections of the projective bundle of quotients of $E$ over $C$. This is how a single transverse projective line becomes a family of choices along the curve. It classifies extensions of this particular double, with the embedding fixed.

In the two quotient frames at $0,-6$, the constant transverse family of §1 has the particularly simple expression
$$
 [P:Q]=[(6A+B)t^2:-B s^2]\qquad ([s:t]\in C).
$$
To verify it, work on $s=1$. In the first quotient use $r^6x^2$ as generator, in the second $r^4x^2$. These are frames over the affine chart by the endpoint description. Up to constants they agree with the standard frames of $\mathcal O(-10)$, since units on the affine line are constant. On the interior the corresponding functionals on the ordered generators $(x^2,y)$ are $r^{-6}(1,0)$ and $r^{-4}(1,-6)$. The displayed combination is $6r^{-4}(A,B)$. At $B=0$ cancel the common factor $t^2$ for the pure hull, and at $6A+B=0$ cancel $s^2$. For the flat limit retain the relation between the two generators before cancellation. Its cokernel has precisely the length-two torsion of §4. At $A=0$ the triple is the first infinitesimal neighborhood $I_C^2$.

**Evaluation for moving triples.** Write $F$ through $\mathcal D$ as $\sum_w r^w f_w(u,v)$ on the orbit, and let $a_w,b_w$ be the $x^2,y$ coefficients of $f_w$. With the frames just chosen it contains the triple $[P:Q]$ exactly when
$$
 P(1,r)\sum_w a_w r^{w-6}
 + Q(1,r)\sum_w (a_w-6b_w)r^{w-4}=0 .
$$
The sums are regular in the stated frames and homogenize in degree $4d-10$. This is a binary-form identity. For the constant pencil it reduces to $Aa_w+Bb_w=0$ weight by weight. For other pairs, different longitudinal weights can cancel. This is precisely the extra freedom invisible to a single finite scheme in $T$. For the more general moving-direction quartic calculation see the repository's [triple interpolation result](https://github.com/markluxton1/STCI/blob/main/research/results/triple_quartic_interpolation.md).

## 6. Which further modifications does a flat embedded family require?

The [marked-arrangement note, §7](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/torus/marked_arrangement_forgetful_geometry.md) separates the flat source from its embedded image. The following graph calculation addresses that gap over the parameter torus. The general representability background is [Haiman–Sturmfels, multigraded Hilbert schemes, §§1–3](https://arxiv.org/pdf/math/0201271). Here the explicit cutoff comes directly from the two affine charts.

**A finite graph in any length.** Start with an integral reduced base carrying a finite flat $Z\subset T$ of length $m$ in each fiber. Work from a dense open on which the endpoint ranks are constant, or use an irreducible stratum and its closure. For each endpoint take the space of weighted homogeneous polynomials of weight $n$ in three variables of weights $1,3,4$. Map it to $H$ by setting the variables to $1,u,v$ or $1,\alpha,\beta$. Record the **limiting kernels** as Grassmannian points for
$$
 0\le n<4(m-1).
$$
The closure of their simultaneous graph gives the embedded Hilbert graph over this base.

Here are details of both directions. Monomials of total degree at most $m-1$ span every length-$m$ algebra generated by two elements. The degree filtration starts at dimension one and cannot stop growing before it is the algebra. Thus from weight $4(m-1)$ onward restriction is surjective everywhere, so the remaining kernels already form bundles. On the graph the resulting graded subbundles form ideals, since multiplication compatibility is closed and holds on the dense open. Each chart quotient is flat as a direct sum of locally free pieces. The limiting kernels are contained in the actual kernels, with equality in high weights. After inverting the weight-one variable the two agree. The charts therefore glue to the prescribed product on the orbit. Their support closes inside the two charts, since the finite source is proper over the base and any extra structure is at the endpoints. This defines the flat embedded family in $\mathbf P^3$.

Conversely take a sufficiently large projective Hilbert embedding degree $d$ above the cutoff. On the embedded graph the degree $d$ ideal is a subbundle, invariant for the longitudinal torus by closedness. Its weight $n$ part near zero and weight $4d-n$ part near infinity recover the weighted kernels by homogenizing with $x_0$ and $x_3$ respectively. For $d\ge n$ every chart monomial of weight $n$ occurs. On the dense pure locus vanishing on either chart suffices, and the identifications extend on the graphs by closure. This supplies an inverse morphism. The construction works for any finite list of subsets simultaneously on the chosen common stratum.

**The general three-mark stratum.** Start from triples noncollinear in both parameter planes, with polynomial $12d-11$. At either end the generic weight dimensions through weight 7 are $1,1,1,2,3,3,3,3$. Through weight 5 the kernel is zero and extends uniquely even when the actual kernel jumps. From weight 8 onward it already varies regularly. The only choices left are the kernels on
$$
 \langle 1,u,v,u^2\rangle,\qquad \langle 1,u,v,u^2,uv\rangle
$$
in weights 6 and 7, and their reversals. They have rank-three evaluation unless $u$ is constant on the scheme. Indeed any dependence of $1,u,v$ when $u$ is nonconstant makes $v$ affine in $u$, so $1,u,u^2$ is a basis. The same argument applies to $\alpha$. The two exceptional centers are disjoint, because constant $u,\alpha$ forces $v^2$ constant, which allows length at most two. The horizontal family in this note misses both centers. Thus its limits from this stratum are unique, even at the two polynomial jumps.

**A further fiber for vertical triples.** On $\operatorname{Hilb}^3(T)$ near $u$ constant, $1,v,v^2$ are a basis. Write
$$
 u=a+bv+cv^2,\qquad v^3=d_0+d_1v+d_2v^2
$$
with fresh local coefficients here only. The six coefficients give ordinary chart coordinates by monic division. After eliminating $1,v$, the remaining entries in the last row are
$$
 c,\quad [v^2]\,(u^2)=b^2+c\,g,\quad [v^2]\,(uv)=b+cd_2
$$
for a regular $g$. Thus the two graph ideals are $(c,b^2)$ and $(c,b)$. First blow up $(b,c)$. Only the chart $c=bz$ has a residual base ideal, namely $(z,b)$ after removing the common factor. Blow it up once. The fiber over a fixed vertical triple is two projective lines meeting in one point, the strict transform of the first exceptional line and the second exceptional line. The opposite center gives the same picture. On ordered charts with $v$ generating the algebra the labels are roots of the monic cubic. Their FM spacings depend on the root differences, with the $u$ differences divisible by the same differences. Thus $b,c$ are free transverse coordinates there as well. Equivalently one can use the simultaneous graph prescription directly on the joint base.

These last modifications concern the closure **from the general embedded stratum**. They need not describe limits starting on another Hilbert polynomial stratum. For a pair of marks no further choices arise from the general stratum, since the kernels below the cutoff 4 are zero. The three-mark calculation leaves open the classification of higher simultaneous fibers, degenerations across the boundary of $S_{12}$, and which moving quotients admit two global defining equations. No unrestricted STCI obstruction follows from the collision calculation.

