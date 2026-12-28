# What controls the binary residue rank?

Let $C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3_{z,x,y,w}$ over an algebraically closed field of characteristic zero. Write $4\le a\le b$, $p=a+b$, $d=p-4$, $e=p-2$, $n=ab/4\in\mathbf Z$. Let $Y$ be a pure predecessor of cycle $(n-1)[C]$, with the prescribed simple minimum quotient
$$
q:I_Y\twoheadrightarrow T=\omega_C(-d),\qquad I_X=\ker q .
$$
Thus $\deg X=ab$ and $X$ is pure. In this note $\alpha(Y)$ is the least degree of an ambient surface containing the **scheme** $Y$.

**Conclusion.** Once the generic cyclicity and residue compatibility tests below pass, the general-line rank equals $\alpha(Y)$. The full-rank question is independent of the disjoint projection line, even though smaller ranks can depend on it. In particular
$$
\boxed{\quad
\operatorname{rank} H_{q,\ell}<a
\ \Longleftrightarrow\
H^0(I_Y(a-1))\ne0 .
\quad} \tag{1}
$$
The right side is a single moment kernel. Forcing it to be nonzero universally is open. The reduction describes the rank strata and leaves the universal exclusion unresolved.

## 1. Established inputs and hypotheses

* The [marked apolar realization criterion](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/marked_apolar_realization.md) gives the full-rank equivalence for a dualizing functional of the appropriate degree and bounded generic cyclic length. The [penultimate quotient](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md) identifies the lift and its low-degree equations.
* The Hankel minors are the classical equations of the secants of a rational normal curve. See [Conca–Mostafazadehfard–Singh–Varbaro, §2](https://arxiv.org/pdf/1709.05685#page=3). [Hartshorne's rank-two reflexive correspondence, as reviewed by Nollet–Roggero–Valabrega, §3](https://faculty.tcu.edu/snollet/research/NRV00.pdf#page=7), applies to a locally Cohen–Macaulay curve with a twisted canonical section generating away from finitely many points. We use the characteristic-zero [Grauert–Mülich theorem and descent argument, Huybrechts–Lehn, §3.1](https://ncatlab.org/nlab/files/HuybrechtsLehn.pdf#page=69) on general lines in projective space.
* [Djaljapayan, Theorem 1.1](https://hexagonmath.org/pdf/2612.05475v1#page=1), reports a computer-assisted exclusion for smooth rational quartics when $a\le5$. It does not decide arbitrary degrees. We make no claim of priority for the combination below.

The two preliminary tests are as follows.

1. The embedded representative of $q$ generates the full old generic moment space by its two sets of shifts. Equivalently $X$ is generically Gorenstein. Indeed the added line is in its generic socle, and any functional nonzero on it is cyclic precisely when the socle is one-dimensional. If this test fails a CI is already impossible.
2. For the residue-one class let $\tau$ be its image under $H^1(\omega_C)\to H^1(\mathcal O_X(d))$. Require $\tau\ne0$. This is exactly the zero-input ambiguity test for the earlier residue calculation. If it fails the normalized pairing is undefined. For the original graph construction on a chosen line, the classes $[h/(zw)]$ must also lie in $k\tau$. This last condition will be automatic if the rank is full.

Choose a linear functional $\theta$ on $H^1(\mathcal O_X(d))$ with $\theta(\tau)=1$. By curve duality it is a section of $\omega_X(-d)$. Its restriction by duality to the added line is the constant one. Hence it generates generically by test 1, and the reflexive correspondence applies. For any line $\ell=V(z,w)$ missing $C$, use binary coordinates $x,y$ on $\ell$ and put
$$
 L_{\theta,\ell}(h)=\theta([h/(zw)]),\quad
 H_{\theta,\ell}(f,g)=L_{\theta,\ell}(fg),\quad
 (\deg f,\deg g)=(a-1,b-1).
$$
When the graph construction is defined this is exactly $H_{q,\ell}$, independent of the extension $\theta$. Else it is a pairing for the chosen extension. The full-rank conclusion and general-line rank below hold for **each** normalized extension.

## 2. The geometric meaning of the rank

Use the Serre extension corresponding to $\theta$,
$$
0\longrightarrow\mathcal O\longrightarrow\mathcal E
 \longrightarrow I_X(p)\longrightarrow0,\qquad
 c_1(\mathcal E)=p,\quad c_2(\mathcal E)=ab .
$$
This rank-two reflexive sheaf is locally free off $C$. On $\ell$ let its splitting be $(r_\ell,p-r_\ell)$ with $r_\ell\le p/2$. Both degrees are nonnegative, since the injected section has no zero on $\ell$ and the determinant is positive.

Restriction to $\ell$ and twist by $-b-1$ give a connecting map
$$
 H^0(\mathcal O_\ell(a-1))\longrightarrow
 H^1(\mathcal O_\ell(-b-1))=H^0(\mathcal O_\ell(b-1))^\vee .
$$
This is precisely the residue matrix up to orientation. To check the identification, dualize restriction of extension classes
$\operatorname{Ext}^1(I_X(p),\mathcal O)\to
\operatorname{Ext}^1(I_X(p),\mathcal O_\ell)$
by Serre duality on $\mathbf P^3$. The dual map sends
$\operatorname{Ext}^2(\mathcal O_\ell,I_X(d))=H^0(\mathcal O_\ell(e))$
to $H^2(I_X(d))=H^1(\mathcal O_X(d))$. The Koszul resolution for $z,w$ gives the fraction $h/(zw)$ under this map. Explicitly, the Koszul boundary on $X$ for $z,w$ from $\mathcal O_X(e)$ to $\mathcal O_X(d)$ compares the local lifts using $1/z$ and $1/w$ and gives that same fraction. The line connecting map pairs by multiplication with this extension class.

Its kernel has dimension $h^0(\mathcal E|_\ell(-b-1))=(a-r_\ell)_+$. Thus
$$
 \operatorname{rank}H_{\theta,\ell}=\min(a,r_\ell).                 \tag{2}
$$
So the rank is a splitting measurement on a second projective line, the projection center.

For clarity about the full-rank input, let $A_L$ be the binary apolar algebra of $L$. For $L\ne0$ its generator degrees are $c,p-c$ with $c\le p/2$. Full row rank gives $c\ge a$, whence $\dim A_L=c(p-c)\ge ab$. On the saturated graded coordinate ring $R$ of $X$ define
$$
\lambda(f)=\sum_{i+j=\deg f-e,\,i,j\ge0}
\theta\left(\left[\frac{f}{z^{i+1}w^{j+1}}\right]\right)z^iw^j.
$$
This is $k[z,w]$-linear by shifting indices, since regular terms vanish in Čech cohomology. Projection from $\ell$ is finite, so $R$ is a finite module of rank $ab$ over $k[z,w]$. Purity makes it torsion-free. The pairing $\lambda(fg)$ reduces modulo $(z,w)$ to the binary pairing on binary lifts. Homogeneous lifts of a basis of $A_L$ have Gram determinant nonzero at the origin. Thus equality holds and $c=a$. The determinant is constant by complementary degrees in $A_L$. These lifts give a free direct summand of full rank, with zero complement by torsion-freeness. The binary generators lift by graded Nakayama to equations of $X$. This is the marked apolar proof. Conversely a CI has its usual split Koszul extension and normalized trace unique up to the chosen orientation. It gives full rank on every disjoint line.

## 3. General lines recover the least surface degree

Let $h$ denote the rank on a general line. If $h=a$, the previous paragraph gives a CI and $\alpha(X)=a$. Suppose $h<a$. Then the general splitting is $(h,p-h)$ and its gap is at least two. Grauert–Mülich implies that $\mathcal E$ is unstable. Its saturated maximal destabilizing rank-one subsheaf is reflexive and hence a line bundle. Write
$$
 0\to\mathcal O(k)\to\mathcal E\to I_D(p-k)\to0,\qquad k>p/2 .
$$
A general line misses the codimension-at-least-two defect $D$. The restricted sequence splits since $H^1(\mathcal O_\ell(2k-p))=0$. Therefore $k=p-h$.

Geometrically, the descent in this argument comes from the unique larger summand on every general line. On the incidence variety, varying the line through a fixed point gives a differential from $\mathcal O_\ell(-1)^2$ to $\mathcal O_\ell(2h-p)$, which vanishes by the gap. Characteristic zero makes the direction constant along general fibers of the point projection. It therefore descends to a line subsheaf after saturation.

Twisting both presentations of $\mathcal E$ by $j-p$ shows that for $j<p-h$,
$$
 H^0(I_X(j))=F_h\, S_{j-h},                                      \tag{3}
$$
where $S$ is the homogeneous coordinate ring, negative pieces are zero and $F_h$ is the image of the maximal line. In fact $H^1(\mathcal O(j-p))=0$ and $H^0(I_D(j+h-p))=0$ in this range. In particular $\alpha(X)=h$. The predecessor has exactly the same equations as $X$ through degree $b$ since $H^0(T(b))=0$. This proves (1) and
$$
 \boxed{\operatorname{rank} H_{\theta,\mathrm{general\ line}}
        =\alpha(Y)\le a.}
$$
For every deficient candidate, the least surface is unique up to scalar and **all** degree-$b$ equations through $Y$ are multiples of it. No separate search for a common factor is needed. The center-independent result uses no division into transverse Hilbert functions.

**Family interpretation.** For a flat family on the test locus, at each $j<a$ the general-line rank is at most $j$ precisely where the degree-$j$ evaluation on the predecessor has a kernel. This is a closed condition, determinantal on charts with vector bundle targets. It can be tested with the old embedded moments alone, equating longitudinal coefficients over $k$. For the fixed line, where the normalized functional varies algebraically, rank at most $j$ is the pullback of the affine cone over the length-$j$ secant locus of the degree-$e$ rational normal curve. Its ambient codimension is $e+1-2j$ for $1\le j<a$. No such codimension is asserted after pullback. At $j=0$ the locus is the zero functional.

## 4. Extra loss at the fixed center

In the deficient case the maximal line gives a section of $\mathcal E(h-p)$ with zero scheme $D$. Its curve degree is
$$
 \deg D=ab-h(p-h)=(a-h)(b-h).
$$
If $\ell$ misses $C$ and is not contained in $D$, this section restricts to a nonzero map $\mathcal O_\ell(p-h)\to\mathcal E|_\ell$. Saturating its image adds the sum of its local zero orders, precisely $\operatorname{length}(D\cap\ell)$. The resulting large line has degree greater than $p/2$ and is the large summand. Consequently
$$
 \boxed{\operatorname{rank}H_{\theta,\ell}
 =h-\operatorname{length}(D\cap\ell).}                           \tag{4}
$$
When $\ell\subset D$ use (2) directly. Formula (1) is unchanged.

**Which binary relation survives?** If $\ell$ is not contained in the least surface, let $u$ cut out $D\cap\ell$ on $\ell$. The saturated large summand maps to $\mathcal O_\ell(p)$ by the binary form $v=F_h|_\ell/u$ up to scalar. Indeed the unsaturated map is multiplication by $F_h|_\ell$, and saturation removes exactly $u$. After twisting by $-b-1$, only the large summand has sections. Exactness therefore gives
$$
\ker_{\rm left} H_{\theta,\ell}=v\,k[x,y]_{a-1-\deg v}.
$$
More generally twisting by $j-p$ identifies the degree-$j$ apolar relations for $0\le j\le a-1$ with $v\,k[x,y]_{j-\deg v}$. Thus the shortest binary relation cuts out the residual divisor of $D\cap\ell$ in the divisor of $F_h|_\ell$, with multiplicities. If $v$ is constant the functional vanishes.

**A gap for equal degrees.** If $X$ has the CI Hilbert polynomial then the generically generating map $\mathcal O_X\to\omega_X(-d)$ is an isomorphism. Its finite cokernel has length zero by equality of Euler characteristics. Thus $\mathcal E$ is a vector bundle. If $a=b$ and $h=a-1$, its section above would cut out a degree-one curve with dualizing sheaf $\mathcal O_D(-6)$ by adjunction. A nonempty codimension-two zero locus of a regular section here is pure, so this would be a line, whose dualizing sheaf is $\mathcal O_D(-2)$. This is impossible. Hence on this locus a deficient rank is at most $a-2$ on every disjoint line. This does not rule out full rank.

## 5. An actual jump with fixed predecessor degrees

For the type $(12,18)$ example let
$$
S_c=V(z^2y-x^3+y^3-xw^2+c z(xy-zw)),\quad
Y_c=53C\subset S_c,\quad X_c=54C\subset S_c.
$$
Work on the smooth locus in the cubic pencil. It includes $c=0,1$ as checked by the four partials. Set $H$ equal to the hyperplane class on $S_c$. By adjunction $C^2=2$. The equation bundle of $Y_c$ fits into the split sequence with subline $\mathcal O(-12)$ from the cubic and quotient $\mathcal O(-106)$ from the 53rd power of a local equation of $C$ on $S_c$. These are the same simple minimum and second degree throughout. The minimum gives $X_c$.

Write $D_0=2C-H$ on the smooth cubic, where this subscript denotes a divisor class, independent of the pencil parameter. It has square $-5$, degree five and intersection zero with $C$. Surface Riemann–Roch gives $\chi(\mathcal O(D_0))=1$ and $h^2=0$. An effective representative cannot contain $C$, since $C-H$ has degree one and square $-3$, impossible on a smooth cubic. Thus it misses $C$. Every irreducible component perpendicular to $C$ has negative square by the Hodge index theorem, so adjunction forces it to be a line of square $-1$. Such lines are mutually disjoint by negative definiteness. Since $D_0^2=-5$ and $H.D_0=5$, the representative consists of five distinct disjoint lines. It contains every line missing $C$ on this surface, because $D_0$ has intersection $-1$ with each. The effective representative of $27D_0$ is uniquely the same lines with multiplicity 27.

Now $\omega_{X_c}=\mathcal O_{X_c}(26)$ since $54C-27H=27D_0$ misses $X_c$. The negative successive layers give $H^0(\mathcal O_{X_c})=k$. The graph test passes by duality. The least surface has degree three and is $S_c$, since a surface of degree at most three not containing it cannot cut out $53C$ on it. So $h=3$. The section of $\mathcal E(-27)$ lifting the cubic vanishes on the divisor $27D_0$ on $S_c$. Indeed the defining section of $\mathcal E$ on $S_c$ has Cartier zero $X_c$, giving the subbundle $\mathcal O_{S_c}(X_c)$. The other section lies in it after twisting because their determinant is the cubic. Its divisor is thus $X_c-27H$, and its ambient ideal contains the cubic. This identifies $D$ scheme-theoretically.

The fixed center $\ell=V(z,w)$ meets $S_c$ in the three simple points $[0:1:k:0]$, $k^3=1$. At $c=0$ each is on the line $y=kx,\ w=-k^2z$ disjoint from $C$. Hence $\ell$ meets $D$ in length three. At $c=1$ no line on $S_c$ passes through any of those points. To see this, the tangent plane is $y=kx-ck^2z/3$. Substitution into the cubic gives
$$
x(kz^2-w^2)-cz^2(w+k^2z/3+c^2z/27).
$$
A line through the point would require $w=\pm k^2z$. Neither sign makes the second term vanish identically at $c=1$. Formula (4) gives

| Cubic parameter | Predecessor degrees | General-line rank | Fixed-line rank |
|---|---|---:|---:|
| $0$ | $(-106,-12)$ | 3 | 0 |
| $1$ | $(-106,-12)$ | 3 | 3 |

The earlier rank bound of three for $S_0$ was an upper bound. This computes the actual pairing there. Neither member gives a homogeneous CI of the proposed type.

## 6. The precise outstanding question

The singleton rank-drop conjecture on the surviving locus becomes the following statement. Every such predecessor must admit a nonzero homogeneous relation of degree $a-1$. With the original moment space $W$ and the physical coordinates $G,F$, this means the following map has nonzero kernel over the ground field:
$$
S_{a-1}\longrightarrow W^\vee,\qquad
P\longmapsto\left[\lambda\mapsto
\lambda\big(P(1,r,r^3+G,r^4+F)\big)\right].
$$
A universal affirmative answer would exclude every singleton CI because every actual one has a linked predecessor passing the tests and no equation below degree $a$. Conversely, an injective map for even one surviving predecessor would give an actual CI by (1). The degree bound and rank-gap argument do not prove universal noninjectivity.
