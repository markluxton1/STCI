# Multiplication and the last layer of a supported complete intersection

Work over an algebraically closed field of characteristic zero. Fix $C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3$ and $4\le a\le b$ with $m=ab/4$ integral. Set $\sigma=a+b-4$. Twists $(d)$ use the ambient hyperplane bundle. A degree on $C$ means degree on its parametrizing $\mathbf P^1$, so $\deg\mathcal O_C(d)=4d$.

**Main point.** On the locus of embedded locally complete intersection thickenings with the right socle, two multiplication maps on the penultimate curve characterize the complete intersections. This works in every bidegree above and with any generic transverse algebra. For generically curvilinear curves the test gives restrictions directly on the multiplication defects. It also has a formulation using the least possible defect of one further layer.

## 1. What existing theory supplies

[Bănică–Forster, §§3.7–3.8](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf#page=11) describe embedded quasiprimitive extensions by quotients of the restricted ideal. [Manolache, §2](https://arxiv.org/pdf/0706.2204) gives the complementary pairings for Gorenstein multiple structures. [Djaljapayan, Proposition 2.1](https://hexagonmath.org/pdf/2612.05475v1#page=2) gives the symbolic divisor identities for a generically smooth carrier. The argument below uses the entire embedded thickening, including the gluing between the layers.

Our [penultimate equation bundle calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md) reconstructs the last quotient given a proper pair of equations. The question here is how to recognize the pair from a proposed flag before finding either equation. The deductions below use classical results and make no priority claim.

## 2. Two ranks on the penultimate curve

Let $X\subset\mathbf P^3$ be a locally complete intersection curve of generic length $m$ with reduced support $C$. Write $I=\mathcal I_C$, $J=\mathcal I_X$. Its relative socle is $T=\operatorname{Ann}_{\mathcal O_X}(I\mathcal O_X)$. Assume the necessary top-layer condition

$$
T\simeq\omega_C(-\sigma)=\mathcal O_{\mathbf P^1}(14-4(a+b)).
$$

Let $\mathcal O_Y=\mathcal O_X/T$, so $Y$ is the residual $X:C$ of length $m-1$. Put $A=\mathcal O_Y(1)$ and let $V$ be the four-dimensional series of ambient coordinates. The curve $Y$ is pure since $\mathcal O_X/T$ injects into $\mathcal O_X^{\oplus 2}$ locally by multiplication by two local generators of $I$. On the moduli of embedded flags the relevant maps are

$$
\mu_d:\operatorname{Sym}^d V\longrightarrow H^0(Y,A^d).
$$

They are just multiplication of the marked sections. Keeping $V$ matters for the projected rational quartic.

**Criterion.** Under the assumptions above,

$$
X\ \text{is a CI of type }(a,b)
\quad\Longleftrightarrow\quad
\ker\mu_{a-1}=0\quad\text{and}\quad\operatorname{coker}\mu_\sigma=0.
\tag{1}
$$

One can replace the second test by the weaker-looking requirement that the connecting map
$$
\partial_X:H^0(Y,A^\sigma)\longrightarrow H^1(C,\omega_C)\simeq k
\tag{2}
$$
vanish identically. This is a functional with a one-dimensional target. Its vanishing can impose many equations.

### Proof of the global adjunction test

The relevant exact sequence is
$$
0\longrightarrow\omega_C\longrightarrow\mathcal O_X(\sigma)
\longrightarrow\mathcal O_Y(\sigma)\longrightarrow0.
$$
By [duality for proper curves](https://stacks.math.columbia.edu/tag/0E31), the dual of the map following $\partial_X$ is restriction of a homomorphism $\mathcal O_X(\sigma)\to\omega_X$ to the displayed copy of $\omega_C$. Its target is $k$ by finite duality. Locally, after trivializing the two line bundles on $X$, this restriction is multiplication on the socle by the residue of the local coefficient on $C$. A nonzero scalar gives a unit at every point. Consequently
$$
\partial_X=0 \quad\Longleftrightarrow\quad
\omega_X\simeq\mathcal O_X(\sigma).
\tag{3}
$$

Every product of ambient coordinates lifts to $X$. Thus $\partial_X\mu_\sigma=0$. Surjectivity of $\mu_\sigma$ gives (3). In the opposite direction a CI satisfies (3) by adjunction, and all sections on $X$ at this twist come from ambient forms by Koszul. They lift every section on $Y$ by (2).

This map can be computed before forming the two equations. Write $q:\mathcal I_Y/I\mathcal I_Y\twoheadrightarrow T$ for the last quotient. Up to a common sign, $\partial_X$ factors through
$$
\operatorname{coker}\mu_\sigma
=H^1(\mathbf P^3,\mathcal I_Y(\sigma))
\xrightarrow{H^1(q(\sigma))} H^1(C,\omega_C).
$$
Here $q$ on the ideal means composition with its restriction to $C$. This follows by pushing out the ideal sequence of $Y$. At a fixed $Y$ the test is linear in the last quotient.

### Why the low-degree test forces the whole pair after adjunction

Since $\deg T(a-1)=10-4b<0$, the degree-$(a-1)$ ideals of $X$ and $Y$ coincide. A CI has no equation in this degree.

Conversely, assume (3) and the low-degree condition. Apply [Hartshorne–Serre in the form of Arrondo, Theorem 1](https://arxiv.org/pdf/math/0610015#page=3) with determinant $\mathcal O(a+b)$. The codimension-two lci hypothesis and (3) trivialize $\det N_X(-a-b)$, and $H^2(\mathbf P^3,\mathcal O(-a-b))=0$. We obtain a rank-two bundle $E$ with
$$
0\to\mathcal O\to E\to J(a+b)\to0,\qquad
c_1(E)=a+b,\qquad c_2(E)=ab.
$$

A stable rank-two bundle on $\mathbf P^3$ has $c_1^2-4c_2<0$ in characteristic zero, by the [discriminant property recalled by Valabrega–Valenzano, §2, pp. 5–6](https://riviste.unime.it/index.php/AAPP/it/article/download/C1A0901002/264#page=6). Here $c_1^2-4c_2$ is $(b-a)^2$. Hence there is a saturated line $\mathcal O(t)\subset E$ with $t\ge(a+b)/2$. Equivalently take the largest $t$ admitting a section of $E(-t)$. Its zero locus has no divisor and is empty or has pure codimension two. Its degree is
$$
c_2(E(-t))=(t-a)(t-b)\ge0.
$$
So $t\ge b$, including when $a=b$. If $t>b$, the sequence gives a nonzero equation of $X$ of degree $a+b-t\le a-1$, impossible. Thus $t=b$, the section has no zeros and $E$ is an extension of $\mathcal O(a)$ by $\mathcal O(b)$. It splits since $H^1(\mathbf P^3,\mathcal O(b-a))=0$. The original section cuts out $X$ by the required pair. This proves (1) without a smoothness or irreducibility assumption on either surface.

In particular on the locus $\ker\mu_{a-1}=0$, **one nonambient section on $Y$ in degree $\sigma$ rules out a CI**. If there is such a section, some section must also have nonzero obstruction (2). On a stratum with constant dimensions and base change, the two full-rank conditions are open. They do not supply a dimension or an emptiness argument on their own.

## 3. What the ranks say about multiplication defects

Assume the generic transverse algebra is curvilinear. Let $X_i$ be the saturated length-$i$ truncation, $X_m=X$, $X_{m-1}=Y$. In the filtration of $\mathcal O_X$ by the ideals of $X_i$ the successive lines are
$$
L_i=L^i(D_i),\qquad L=\mathcal O_{\mathbf P^1}(-w),\qquad
\lambda_i=iw-\deg D_i,\qquad 0\le i<m.
$$
Here $L_0=\mathcal O_C$, $D_0=D_1=0$, and $D_i$ is the zero divisor of actual multiplication $L^i\to L_i$. Complementarity gives $D_i+D_{m-1-i}=D_{m-1}$ and $\lambda_{m-1}=4(a+b)-14$.

Let $W_{i,d}\subset H^0(C,L_i(d))$ be the leading sections of degree-$d$ forms vanishing on $X_i$, taking $X_0$ empty. Here $X_i$ is obtained by contraction from the ideal of order $i$ in the generic transverse algebra, so the inclusions $X_i\subset X_{i+1}$ are canonical. These spaces result from filtering the **same** polynomial ring by the ideals of the embedded flag. Thus for $i+j<m$ their products land in $W_{i+j,d+e}$ and vanish along $D_{i+j}-D_i-D_j$. More precisely, multiplication of the binary sections is followed by multiplication by the section of this effective divisor.

For a CI the dimensions must satisfy, with $S(n)=\binom{n+3}{3}$ for $n\ge0$ and zero otherwise,
$$
S(d)-S(d-a)-S(d-b)+S(d-a-b)
=\sum_{i=0}^{m-1}\dim W_{i,d}
\le\sum_{i=0}^{m-1}(4d+1-\lambda_i)_+ .
\tag{4}
$$
The equality follows by telescoping the successive homogeneous ideal spaces. The inequality forgets their gluing. At $d=a-1$ the last summand vanishes, so this is already a test on $Y$. In the other direction, if $H^1(C,L_j(\sigma))=0$ for $i<j\le m-2$, every section of $L_i(\sigma)$ lifts to a section on $Y$ vanishing on $X_i$. Then (1) forces $W_{i,\sigma}=H^0(C,L_i(\sigma))$. In particular this holds for **every** $0\le i\le m-2$ if $\lambda_j\ge1$ for $1\le j\le m-2$, by complementarity. In this case those equalities together are equivalent to surjectivity in (1).

### A locally realizable profile that fails globally

Set $(a,b)=(6,8)$, $m=12$, $w=6$. Let $P,Q$ be disjoint reduced divisors of degree eight each on the parametrizing line. Take
$$
D_i=\lfloor i/4\rfloor P+\lfloor i/6\rfloor Q.
$$
These are superadditive. Since $4,6\mid12$, they satisfy all complementary equalities, with $\deg D_{11}=24=11\cdot6+14-4(6+8)$. At a point of $P$ or $Q$, use $r=4$ or $6$ respectively and local parameter $t$. The local flat complete intersection
$$
k[[t,x,y]]/(x^{12/r},\,y^r-tx)
$$
has basis $x^h y^j$ for $0\le h<12/r$, $0\le j<r$. Generically $x=y^r/t$. Thus multiplication in degree $i$ loses exactly $\lfloor i/r\rfloor$ powers of $t$. The local models fit together as an abstract graded algebra $\bigoplus_i L^i(D_i)$ with the divisor inclusions as products and truncation at 12. No global embedding in $\mathbf P^3$ is assumed.

| $i$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $\lambda_i$ | 0 | 6 | 12 | 18 | 16 | 22 | 20 | 26 | 24 | 30 | 36 | 42 |
| $h^0(L_i(5))$ | 21 | 15 | 9 | 3 | 5 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |

There are 56 quintics and at most 54 independent restrictions. Every embedding with this filtration would have at least two independent quintic equations. A $(6,8)$ CI cannot have even one. The contradiction is independent of extension classes, locations of the marked points, and surface singularity classifications.

## 4. Reading the same obstruction by adding a layer

Here is a second geometric version of the low-degree test, applicable after (3). It extends our [primitive next-layer calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/complete_intersection_next_layer.md) to quasiprimitive curves with arbitrary multiplication defects.

Put $B_X=J/IJ$. This is a rank-two bundle on $C$. A pure length-$(m+1)$ extension $X^+\supset X$ on the same support gives a line quotient
$$
B_X\twoheadrightarrow M=J/\mathcal I_{X^+}.
$$
Indeed $M$ is killed by $I$ generically and hence everywhere by purity. Conversely the kernel in $J$ of any line quotient defines a pure extension by the exact sequence with end terms $M$ and $\mathcal O_X$. There is no lci requirement on $X^+$.

By Hartshorne–Serre, $B_X^\vee=E|_C$. If $X$ is a CI, $B_X=\mathcal O_{\mathbf P^1}(-4a)\oplus\mathcal O_{\mathbf P^1}(-4b)$. Otherwise the proof in §2 gives $t\ge b+1$. The larger splitting degree of $E|_C$ is at least $4t$. Indeed, if the original section first appears in order $j$, its leading term is a nonzero section of
$$
E|_C(-t)\otimes\operatorname{Sym}^j N_C^\vee
\simeq E|_C(-t)\otimes\mathcal O_{\mathbf P^1}(-7j)^{\oplus(j+1)}.
$$
Such a finite order exists by the Krull intersection theorem. Hence the larger splitting degree of $E|_C$ is at least $4b+4$. With the determinant fixed, the two possibilities are
$$
B_X=\mathcal O_{\mathbf P^1}(-4a+\epsilon)\oplus
\mathcal O_{\mathbf P^1}(-4b-\epsilon),
\qquad
\epsilon=0\ \text{for a CI},\quad \epsilon\ge4\ \text{otherwise}.
$$
This already works in both generic transverse types. Among **all** pure next layers, the smallest possible degree of $M$ is $-4b-\epsilon$.

### The jump of the multiplication divisor

Now take $X$ generically curvilinear and consider only generically curvilinear $X^+$. The lower saturated flag is unchanged. Define
$$
\Delta(X^+)=D_m(X^+)-D_{m-1}(X),\qquad
\mu(X)=\min_{X^+}\deg\Delta(X^+).
$$
The divisor is the zero divisor of $L\otimes T\to M$. Therefore
$$
\deg\Delta(X^+)=\deg M+w+4(a+b)-14.
$$

In generic parameters with $J=(x,y^m)$, a quotient gives a curvilinear extension exactly when it is nonzero on the line generated by $y^m$. For a bundle $\mathcal O(-u)\oplus\mathcal O(-v)$, $u\le v$, a line quotient of degree $d<-u$ must be projection to the second summand with $d=-v$. A single positive-degree section would vanish somewhere. If this projection kills $y^m$, the other projection works. When $u=v$ at least one projection works. Applying this to the two splitting degrees gives, **assuming full subcanonicity**,
$$
\boxed{\quad
X\text{ is CI}(a,b)
\iff
\mu(X)\in\{4a+w-14,\ 4b+w-14\}.
\quad}
$$
For a non-CI the minimum is at most $4a+w-18$ or at least $4b+w-10$. For a CI the first minimum occurs if a degree-$a$ generator has nonzero generic first normal symbol. If only the degree-$b$ generator does, the second occurs.

The divisor itself has a direct meaning. Locally write $I=(x,y)$ with $y$ lifting $L$ and the class of $x$ spanning the conormal kernel. For generators $F=\alpha x+\beta y$ and $G=\gamma x+\delta y$, the socle frame is the class of $\alpha\delta-\beta\gamma$ by the Koszul comparison for linkage. Then
$$
y(\alpha\delta-\beta\gamma)=-\gamma F+\alpha G.
$$
Consequently the extension keeping $F$ and projecting onto the class of $G$ has jump equal to the zero divisor of the first normal symbol of $F$. This includes the common zeros of both symbols. It recovers a divisor belonging to the equation from multiplication in the nested flag.

## 5. What remains open

The ranks in (1) involve the marked series and the actual extension data. The divisor degrees alone give bounds such as (4). On the generic curvilinear locus, (2) and the minimum jump in §4 give an equivalent test of how those layers glue. These criteria exclude some profiles uniformly. They do not show that every characteristic-zero flag fails a test. In particular a general exclusion still requires separating the actual embedded flags from the simultaneous full-rank locus. For generic embedding dimension two one retains (1) and the unrestricted quotient test, without identifying the layers with lines.

