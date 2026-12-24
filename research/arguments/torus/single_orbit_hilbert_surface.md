# The single-orbit toric Hilbert surface and its equation bundles

Work over an algebraically closed field of characteristic zero, and write
`[z:x:y:w]` for the ambient coordinates in order. This concerns the
**multigraded** toric Hilbert scheme of a single orbit, not the whole ordinary
Hilbert scheme of quartic curves, nor a moduli space of arbitrary embedded
multiples or pairs of defining surfaces. The [Chow surface and its quotient
graph](chow_quotient_fan_and_blowup_comparison.md) already identify the
single-orbit cycle closure; the following lifts that surface to flat
graded ideals and describes equation spaces on the lift.

Source: corrected `STCI-orbit-quartics.md` (December 19, 2026), §§1–8.
External inputs are the rank-two theorem of [Maclagan–Thomas, Theorem 1.1
and Lemma 3.10](https://arxiv.org/abs/math/0208031) (smooth irreducible
lattice Hilbert scheme and the Hilbert refinement of the Gale chamber fan),
[Stillman–Sturmfels–Thomas, Theorem 4.1](https://www.macaulay2.com/Book/ComputationsBook/chapters/toricHilbertScheme/chapter-wrapper.pdf)
(the normalization of the coherent component has the Gröbner fan;
the semigroup chart argument applies over any characteristic-zero field), and
[Haiman–Sturmfels, Proposition 5.2 and Theorem 3.16](https://arxiv.org/abs/math/0201271)
(Graver degrees are supportive and the corresponding quotient spaces obey
ideal compatibility equations). These apply to the positive grading and
rank-two kernel below. The new calculations specialize the established
theorems to the actual six equation systems.

## The six systems and the Hilbert fan

Put $R=k[z,x,y,w]$, with bidegrees $(1,0),(1,1),(1,3),(1,4)$, and let
$\operatorname{Hilb}_A$ parametrize homogeneous ideals with quotient
dimension one in each occupied bidegree and zero elsewhere, for
$A=\left(\begin{smallmatrix}1&1&1&1\\0&1&3&4\end{smallmatrix}\right)$.
On the dense orbit torus use
$$
U=z^2y/x^3,\quad V=z^3w/x^4,\quad q=U/V,\quad\eta=U^2/V,
\qquad U=\eta/q,\quad V=\eta/q^2 .
$$
The reversed coordinates are $U'=1/(q\eta)$, $V'=1/(q^2\eta)$.
Endpoint reversal sends $(q,\eta)$ to $(q,\eta^{-1})$. These are local
characters of the already defined Chow torus, not additional independent
cycle coordinates. The quotient lines of the six systems are:

| Name | Bidegree | Ordered basis | Evaluation point |
| --- | --- | --- | --- |
| $F_q$ | $(2,4)$ | $zw,xy$ | $[1:q]$ |
| $P_+$ | $(3,3)$ | $x^3,z^2y$ | $[1:U]$ |
| $M$ | $(3,6)$ | $x^2w,zy^2$ | $[1:\eta]$ |
| $P_-$ | $(3,9)$ | $y^3,xw^2$ | $[1:U']$ |
| $N_+$ | $(4,4)$ | $x^4,z^2xy,z^3w$ | $[1:U:V]$ |
| $N_-$ | $(4,12)$ | $y^4,w^2xy,w^3z$ | $[1:U':V']$ |

The two invariant equations $Q_q:xy=qzw$ and
$K_\eta:zy^2=\eta x^2w$ select one mark on the open torus.
Their projective intersection is larger. For $q,\eta\ne0$, write
$Q_q$ as $[ac:bc:qad:bd]$ on $\mathbf P^1_{[a:b]}\times\mathbf P^1_{[c:d]}$.
The restriction of the latter equation is
$cd(q^2a^3d-\eta b^3c)=0$. Its three distinct factors are two rulings
and the orbit graph of $[a^3:b^3]$ followed by scaling.
Thus scheme-theoretically
$$ Q_q\cap K_\eta=C_{q,\eta}\cup L_{01}\cup L_{23}. $$
Indeed the divisor on the smooth quadric is reduced. The two residual
lines are absent on the torus. This is not a two-equation realization
of the single orbit in projective space.

The character lattice has basis the exponent vectors of $U,V$, so its
Gale rows are $(2,3),(-3,-4),(1,0),(0,1)$. They generate the four
rays of the [normal Chow surface](chow_quotient_fan_and_blowup_comparison.md#2-explicit-complete-fan-of-the-chow-quotient).
Maclagan–Thomas gives the Gröbner fan by taking Hilbert bases of the
four adjacent cones. In valuation coordinates $(\operatorname{ord} U,
\operatorname{ord} V)$ the cyclic ray list is
$$
(1,0), (1,1), (2,3), (1,2), (0,1),
(-1,-1),(-3,-4),(-2,-3),(-1,-2),(0,-1).
\tag{1}
$$
Each adjacent determinant is one. For completeness, the new vectors in
each cone are indecomposable lattice points: in the cone from $(1,0)$
to $(2,3)$ the point $(1,1)$ has minimal positive first coordinate;
in the cone from $(2,3)$ to $(0,1)$ the point $(1,2)$ could only split
off $(0,1)$, leaving $(1,1)$ outside. In the cone from $(0,1)$ to
$(-3,-4)$ the point $(-1,-1)$ could only split off $(0,1)$, leaving
$(-1,-2)$ outside. In the last cone all points have second coordinate
nonpositive; the three nonboundary vectors $(-2,-3),(-1,-2),(0,-1)$
have the value one for the integral linear function $(p,v)\mapsto p-v$,
which is strictly positive on the nonzero lattice points of this cone.
The primitive boundary rays are indecomposable. The determinant-one
subcones then generate every lattice point, proving the Hilbert bases,
not just a smooth candidate refinement.

Write $S_{10}$ for the resulting toric surface. The coherent component
is all of $\operatorname{Hilb}_A$ by the rank-two theorem, hence smooth
and normal; the fan theorem identifies it with $S_{10}$.
The common refinement morphism to the Chow surface is its cycle
morphism (projectivizing the universal graded flat family and taking
fundamental cycles agrees with the quotient on the dense torus;
separatedness gives equality). The exceptional curves over the Chow
surface have self-intersection $-3$ for the inserted rays
$\pm(1,1)$ and $-2$ for the other inserted rays. Indeed the self-intersection
of a ray in the smooth surface is minus the determinant of its two
neighbors. Therefore this is the minimal toric resolution. In contrast,
the [twelve-ray relative fan](marked_ambient_quotient_fans.md#3-why-twelve-rays-occur)
uses two transverse labels, not one orbit.

The common refinement resolving the two quartic nets gives the subfan
with the original four rays and $\pm(1,1)$: their fans have rays
$(1,0),(0,1),(-1,-1)$ and $(-3,-4),(2,3),(1,1)$. Adjoining the outer
cubic pencils adds $(0,-1),(-2,-3)$; adjoining the middle cubic pencil
adds $\pm(1,2)$. This intermediate eight-ray fan is **not** the
four-pencil surface $S_8$ in [the marked comparison](marked_ambient_quotient_fans.md).
The final ten-ray fan is also the common refinement of the original
Chow fan and that four-pencil $S_8$.

There is a direct finite ideal reason for these six systems. A difference
of two exponent vectors in a bidegree is
$(2i+3j,-3i-4j,i,j)$, with $i,j\in\mathbf Z$.
Conformal indecomposability (no cancellation of signs in any coordinate)
reduces to Hilbert bases in the chambers of the four coordinate sign
lines. In the right half-plane the ordered rays after subdivision are
$(0,-1),(1,-1),(4,-3),(3,-2),(2,-1),(1,0),(0,1)$, with negatives
for the other half. Adjacent determinants are one, and the two inserted
vectors $(1,-1),(2,-1)$ are indecomposable in their sign chambers:
subtracting $(0,-1)$ from the first leaves its chamber, while a split
of the second would have to use two vectors of first coordinate one,
which both have second coordinate zero in that chamber.
Thus up to sign the six Graver moves are
$$(1,-1),(1,0),(2,-1),(3,-2),(0,1),(4,-3).$$
Their degrees are exactly the six listed above. By the supportive-degree
theorem the collection of quotient lines determines the entire
multigraded ideal; arbitrary selections of lines do not satisfy the
necessary multiplication equations. This supplies a scheme
interpretation of the six maps, rather than only a coordinate system.

## The middle cubic detects what the Chow cycle forgets

Fix $\eta=\lambda\ne0$. For the two limits along the quadric line, the
graded flat limits are
$$
\begin{split}
 q\to0:&\qquad I_0=(xy,x^3,y^3,zy^2-\lambda x^2w),\\
 q\to\infty:&\qquad I_\infty=(zw,z^2y,xw^2,zy^2-\lambda x^2w).
\end{split}
\tag{2}
$$
For $q\to0$ specialize
$xy-qzw$, $qz^2y-\lambda x^3$, $q\lambda xw^2-y^3$,
and the middle cubic. For $q\to\infty$ multiply the first by $q^{-1}$
and use the last three appropriate regular representatives. This proves
containment of the displayed ideals in the flat specializations.
With $zy^2$ leading (lexicographic order $z>x>y>w$), both displayed
generating sets are Gröbner bases: the only non-coprime overlaps of
the binomial with the other leading terms reduce to multiples of
$x^3w, x^2yw$ for $I_0$, and $x^2w^2,zx^2w$ for $I_\infty$.
The monomial lcm formula gives both Hilbert series
$$\frac{1-t^2-3t^3+4t^4-t^5}{(1-t)^4}
 =\frac{1+2t+2t^2-t^3}{(1-t)^2}.$$
This has coefficients $1,4,4d+1$ for $d\ge2$ as appropriate.
They equal the ordinary Hilbert function of the orbit: sums of $d$
terms from $\{0,1,3,4\}$ cover $0,\ldots,4d$ for $d\ge2$
(the case $d=2$ and adding $d=1$ prove this by induction).
Equality in every ordinary degree and containment prove equality in
the full multigraded flat limit. An actual orbit ideal thus retains
$\lambda$ at each of these boundary points although its Chow point
and five other equation systems are fixed.

To match the Chow boundaries explicitly, use its six characters
$[1:q:q^2:q^3:q^2/\eta:q^2\eta]$, already computed from the resultant.
For the four fixed Chow points $e_4,e_5,e_0,e_3$ respectively, the
local models are cones over the rational normal cubic (two points),
$ab=q^4$, and $ab=(1/q)^2$. At $e_4$, for instance, the coordinates
relative to $q^2/\eta$ are
$V(1,q,q^2,q^3)$ and $(q^2 V)^2$; the latter is the square of the
third among the first four coordinates. The semigroup is the twisted
cubic cone; reversal treats $e_5$. At $e_0$ put
$a=q^2/\eta,b=q^2\eta$; the first blowup has two exceptional lines
and a residual $A_1$ point since $(a/q)(b/q)=q^2$. The second blowup
inserts the middle conic. At $e_3$ put $a=1/(q\eta)$,
$b=\eta/q$; one blowup resolves the $A_1$. The exceptional curves
have degree zero for Chow hyperplanes. Their cubic/conic descriptions
refer to the tangent-cone embeddings, not the pullback Chow map.
The multiplicity cycles at these points are given by the
[existing computation](chow_quotient_fan_and_blowup_comparison.md#3-four-torus-fixed-chow-limit-cycles).
The middle cubic detects limits over both $q=0$ and $q=\infty$ even
when the cycle remains unchanged.

There is also a length test at the exceptional section over \(e_4\).
Near \(V=0\) with \(q\ne0\), the coordinates \((q,V)\) are a smooth
chart of the resolved surface. Scaling the two transverse coordinates
together replaces \(V_i\) by \(\epsilon V_i\) at a fixed \(q_0\).
For two distinct \(V_i\) the flat ideal
\[
 (q-q_0,(V-\epsilon V_1)(V-\epsilon V_2))
\]
specializes to \((q-q_0,V^2)\). The quotient is free of rank two
over the \(\epsilon\)-line by monicity, and retains length two in the
direction transverse to the exceptional section \(V=0\). Projection
to the spectral line gives scheme image \([q_0]\) of length one,
whereas its pushforward cycle is \(2[q_0]\). This fixed two-mark
collision concerns the orbit Hilbert surface, not a flat embedded
union of actual complete intersections.

## Quadric ruling and tautological bundles

Write $f:S_{10}\to\mathbf P^1_q$ for the quadric pencil. Under the
unimodular change of valuation coordinates $(p,v)\mapsto(p-v,2p-v)$,
(1) consists of the four axes, $(\pm1,\pm1)$ and $(1,\pm2)$.
Hence $S_{10}$ is the blowup of $\mathbf P^1_q\times\mathbf P^1_\eta$
at its four corners followed by the two points over $q=0$ on the
strict transforms of $\eta=0,\infty$. In the total-transform
basis let $F_q,M$ be the two fiber classes, $E_{ij}$ the four first
exceptional classes ($i,j\in\{0,\infty\}$), and $J_0,J_\infty$ the
last two. The two special fibers of $f$ have respective chains of
self-intersection numbers
$$(-1,-2,-2,-2,-1),\qquad (-1,-2,-1).$$
The first coordinates of their primitive vertical rays have absolute
value one; thus the fibers are reduced. The boundary sections have
self-intersection $-3$ and reversal exchanges the sections and reverses
each chain. The fixed sections $\eta=\pm1$ meet their middle
components at distinct points.

The outer cubics have pencils with classes
$$
P_+=F_q+M-E_{00}-E_{\infty\infty},\qquad
P_-=F_q+M-E_{0\infty}-E_{\infty0}.
$$
The first quartic net is represented by $[q^2:q\eta:\eta]$;
its base ideal at $(0,0)$ is $(q^2,\eta)$, and the opposite corner
is a simple point. Inversion of $\eta$ treats the other net. Hence
$N_+=P_++F_q-J_0$, $N_-=P_-+F_q-J_\infty$.
For the Chow hyperplane the six-character map has bidegree $(3,2)$
after clearing denominators and exactly the same four simple corner
base points and two infinitely near points. Consequently
$$
H=3F_q+2M-\sum E_{ij}-J_0-J_\infty
=N_++N_--F_q=-K_{S_{10}}+F_q .
$$
Intersect in the orthogonal total-exceptional basis of square $-1$,
with $F_q^2=M^2=0$, $F_q M=1$, to obtain
$H^2=6$, $H F_q=2$, $H M=3$, explaining the respective conic fiber and
cubic section in the Chow surface.

For an occupied bidegree $(d,\ell)$ let $L_{d,\ell}$ be the tautological
line bundle of the quotient. Trivialize on the torus by
$z^{d-\ell}x^\ell$ (a Laurent monomial), so evaluation of the ambient
bidegree space consists of the characters $U^jV^k$ for
$$
j,k\ge0,\qquad 3j+4k\le\ell,\qquad 2j+3k\ge\ell-d.
\tag{3}
$$
The quotient line is generated by these monomials. Its toric support
polytope is their convex hull, since it is generated by these global
sections; all lattice points of this hull satisfy (3) and so are
already in this list. The toric section-space formula proves
$R_{d,\ell}\cong H^0(S_{10},L_{d,\ell})$.
The Chow character support identifies $H=L_{6,12}$ up to
the toric trivializing character.

There is an explicit split bundle on the quadric parameter line:
$$
\boxed{ f_*L_{d,\ell}
 \cong\bigoplus_{\max(0,\lceil(\ell-d)/3\rceil)\le n
 \le\min(d,\lfloor\ell/3\rfloor)}\mathcal O_{\mathbf P^1}(w_n),\quad
 w_n=\min(n,d-n,\ell-3n,d+3n-\ell). }
\tag{4}
$$
Indeed write the ambient monomial as
$z^{d-\ell+2n+k}x^{\ell-3n-k}y^{n-k}w^k$, where $n=j+k$.
Nonnegativity gives
$\max(0,\ell-d-2n)\le k\le\min(n,\ell-3n)$.
Increasing $k$ replaces $xy$ by $zw$; the interval width is $w_n$.
Scaling $y,w$ simultaneously induces the $\eta$-action on each fiber.
The pushforward is torsion-free (a nonzero regular function on the
base pulls back to a nonzerodivisor on the integral surface) and hence
locally free. This torus splits it by characters, each generic
weight line occurring once: on the general fiber the generated line
bundle has the interval of consecutive $\eta$-weights
$n_{\min},\ldots,n_{\max}$ (for the chosen trivializing character).
All these weights occur in (3). Each weight subsheaf therefore has
rank one and precisely $w_n+1$ global sections by the preceding
section-space formula. Since $w_n\ge0$, its degree is $w_n$.
This specializes the complexity-one invariant-divisor viewpoint of
[Petersen–Süß, Proposition 3.23](https://arxiv.org/abs/0811.0517)
by direct character computation. For the six systems (4) yields
$(1)$ for the quadric, $(0,0)$ for each cubic, $(0,1)$ for each
quartic net; for $H$ the degrees are $(0,3,0)$ and for $(8,16)$
they are $(1,4,1)$.

For a finite scheme $Z\subset T$ the scheme closure $C_Z$ of its
inverse image in the ambient dense torus is invariant. In each
bidegree,
$$
I(C_Z)_{d,\ell}
=H^0(S_{10},\mathcal I_Z L_{d,\ell})
=H^0(\mathbf P^1_q,f_*(\mathcal I_Z L_{d,\ell})).
$$
This is evaluation on the fixed finite scheme $Z$ under (3), or the
kernel of the pushforward restriction map. At $q=q_0\ne0$ the
section restricts up to a unit to a polynomial in $\eta$ of degree
at most $n_{\max}-n_{\min}$. A scheme-theoretic trace
$Z\cap\{q=q_0\}$ of length exceeding that degree forces it to
vanish on the quadric fiber. Thus the actual bihomogeneous form has
the factor $xy-q_0zw$, since the dense torus part of that irreducible
quadric is dense. A scheme crossing the fiber can have greater total
length than its trace. The description for a fixed invariant closure
does not replace the longitudinal family of a moving transverse
ideal.

## Two plane charts and multiplication of weight spaces

For the corresponding affine images of $Z$ in the two quartic
planes, the two trivializations of a form are
$$
D=z^{d-\ell}x^\ell p_+(U,V)
  =y^{4d-\ell}w^{\ell-3d}p_-(U',V'),\qquad
p_-=\eta^{-d}q^{\ell-2d}p_+ .
$$
The identity follows on the ambient dense torus by substituting
$[1:t:Ut^3:Vt^4]$. Polynomiality of the two expressions tests the
four coordinate-divisor regularities; $(U',V')$ is an integral
torus coordinate change. Membership in the respective ideals of
the images of $Z$ tests the same vanishing after multiplying by a
unit. For an actual homogeneous form either vanishing test suffices.

The identity $N_++N_-=H+F_q$ in the Picard group does not imply
equal multiplication images. In a fixed split of a bidegree the
rank is exactly the number of distinct products of basis monomials.

| Factors | Target | Rank / dimension | Missing monomial |
| --- | --- | --- | --- |
| $N_+,N_-$ | $(8,16)$ | $8/9$ | $(xy)^3zw$ |
| $H,F_q$ | $(8,16)$ | $9/9$ | None |
| $P_-,N_+$ | $(7,13)$ | $6/7$ | $zx^3y^2w$ |

The products in the table are obtained by adding pairs $(j,k)$ in
(3), so ranks here do not require a generic-position hypothesis.
In the final row the omitted exponent is the midpoint of the
exponents of $x^4y^3$ and $z^2x^2yw^2$; the convex hull still agrees
with the full polygon.

The late December 23 chat also reported a central weight-space gap
filled by the square of the middle cubic. A literal comparison with
the basis in (3) distinguishes multiplication maps from their sum.
At $(6,12)$ the six monomials are
$x^3y^3,x^4w^2,zx^2y^2w,z^2y^4,z^2xyw^2,z^3w^3$.
Products from $P_+P_-$ miss $zx^2y^2w,z^3w^3$; $M^2$ products supply
the first but not the second. The products from $F_q^3$ supply both.
Thus the entire homogeneous weight space is spanned already by
$P_+P_-+F_q^3$ (sum of images), despite the atomic single-split
phenomenon below. The literal basis products were checked by finite
monomial enumeration. The precise scope of the chat's gap claim was
not recovered; in particular it cannot be taken as a failure of the
sum of all lower-system multiplication images at $(6,12)$.

Call an occupied positive bidegree atomic if **no single fixed split**
into two positive degrees gives surjective multiplication. This is
the lattice-point (not just convex hull) notion in [Maclagan,
Definition 3.4 and Corollary 3.6](https://arxiv.org/abs/math/9909168),
with the zero monomial ideal; the general result gives finiteness.
For this grading there are exactly 39, as follows.

For $d\ge32$, reflect endpoints if necessary to suppose $\ell\le2d$.
Write a monomial $z^a x^b y^c w^e$, with $n=c+e$ and
$s=\ell-d=2c+3e-a$. If $s<0$, every monomial contains $z$.
If $s\ge16$ then $n\ge6$; also $3(a+b)\ge3d-\ell\ge d$,
so $a+b\ge6$. If $a\ge3$, at least one of $c\ge4$ or $e\ge3$
holds, giving respectively $z^2y^4$ or $z^3w^3$ as divisor.
Otherwise $b\ge4$ and at least one of $c\ge3,e\ge2$ holds, giving
$x^3y^3$ or $x^4w^2$. All have bidegree $(6,12)$.
If $0\le s\le15$, use $x^{12}$ when $b\ge12$. Otherwise
$4n\ge\ell-b\ge21$, and $a\ge9$ follows from $a\ge2n-15$
for $n\ge12$, or $a=d-b-n$ for $n\le11$. Thus either $z^8y^4$
or $z^9w^3$ divides. All three choices have bidegree $(12,12)$.
In every case the divisor can depend on the target monomial but
its bidegree is fixed. This proves surjectivity for a single split
in every degree $d\ge32$.

For $1\le d\le31$, enumerate (3) and remove a bidegree if its
set equals a sum of two nonempty lower sets of matching total
bidegree. The complete finite output (unlisted rows are empty) is:

| $d$ | Atomic weights $\ell$ |
| --- | --- |
| 1 | 0,1,3,4 |
| 2 | 4 |
| 3 | 3,6,9 |
| 4 | 4,6,7,9,10,12 |
| 5 | 8,9,11,12 |
| 6 | 6,9,12,15,18 |
| 7 | 9,12,13,15,16,19 |
| 8 | 12,20 |
| 9 | 9,12,24,27 |
| 10 | 12,28 |
| 12 | 12,36 |

Here is a compact exhaustive reproduction of the finite part:

```python
from collections import defaultdict
polys = defaultdict(set)
for d in range(1, 32):
    for j in range(d + 1):
        for k in range(d - j + 1):
            for x in range(d - j - k + 1):
                ell = x + 3*j + 4*k
                polys[d, ell].add((j, k))
atomic = defaultdict(list)
for (d, ell), target in sorted(polys.items()):
    if not any(
        target == {(j+u, k+v) for j, k in polys[d1, ell1]
                               for u, v in polys[d-d1, ell-ell1]}
        for d1 in range(1, d)
        for ell1 in range(4*d1+1)
        if (d1, ell1) in polys and (d-d1, ell-ell1) in polys
    ):
        atomic[d].append(ell)
assert sum(map(len, atomic.values())) == 39
assert max(atomic) == 12
print(dict(atomic))
```

This is a classification of individual multiplication maps. It does not
count generators of the polynomial ring (there are four), of a section
ring with independently chosen line bundles, or of the sum of all
multiplication images. Nor does it give a degree bound on a general
noninvariant pair of homogeneous defining surfaces. The representation
provides all finite weight spaces, restrictions to quadric fibers and
multiplication maps, with the full toric Hilbert parameters distinguishing
the middle boundary ideal. The source's §9 asks whether one extreme
pair necessarily contains the vertical quadric fiber through the
singleton. Neither the Hilbert surface nor its bundle splitting
resolves this simultaneous endpoint question.

The [linked horizontal quadric trace comparison](horizontal_quadric_trace_lattices.md) retains the actual two endpoint ideal lattices and torsion-residual extension, with normal jet ranks from the same coefficient intervals. It does not imply that one extreme must be vertical.
