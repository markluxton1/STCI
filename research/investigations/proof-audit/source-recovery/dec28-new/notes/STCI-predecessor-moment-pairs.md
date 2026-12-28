# The two predecessor degrees from pairs of existing moments

Let $C=[1:r:r^3:r^4]$ with its two endpoints, over an algebraically closed field of characteristic zero. Let $Y$ be a pure predecessor supported on $C$ of generic length $m$. Here $m$ is the length **before** an enlargement. Put $J=I_C$, $I=I_Y$ and
$$
E=(I/JI)_{\rm tf}=\bigoplus_{i=1}^\rho\mathcal O_{\mathbf P^1}(a_i),\qquad a_1\le \cdots\le a_\rho.
$$
The generic transverse ideal has height two, so $\rho\ge2$.

**Answer.** Given the embedded moving inverse system over $k(r)$, no new moment values are required. Use the two coordinate shifts on that same space. Their compatible pairs modulo pairs coming from one old moment give the dual equation bundle. The pole orders at which one, then two, independent classes appear recover $a_1,a_2$. The same rule works for every $m$ and every rank. In the worst case all old orders through $m-1$ matter. No fixed number of jets at the two ends can replace the moving space, even at length four.

## 1. What is already available

For two local equations of the smooth support forming a regular sequence, the [Koszul resolution](https://stacks.math.columbia.edu/tag/062D) computes
$$
\operatorname{Tor}_1^{\mathcal O_{\mathbf P^3}}(\mathcal O_Y,\mathcal O_C)=I/JI
$$
because $I\subset J$. [Kleiman–Kleppe](https://arxiv.org/abs/2210.10934) give relative Macaulay duality. The enlargement interpretation is [Vatne, Theorem 2.22](https://arxiv.org/pdf/math/0210042). For a polynomial lattice with a discrete length function [Bauch, §1](https://arxiv.org/pdf/1601.01361) gives the reduced-basis and successive-minima calculation. Our earlier calculation used the space of possible moments one order higher. The questions here concern what can be read *inside* the old space, what must be transported, and how much can be discarded. No claim of priority is intended.

## 2. A calculation that stays inside the predecessor

Use physical transverse coordinates $G=y-r^3,F=w-r^4$ on $[1:r:y:w]$. Thus in orbit coordinates they are $r^3(u-1),r^4(v-1)$. Take ordinary moments. If the input is the full rational $m$-plane $W$ in the dual of $k(r)[G,F]/(G,F)^m$, form
$$
R=k[r],\quad D=R[G,F]/(G,F)^m,\quad L=W\cap D^\vee .
$$
Convert coordinates before intersecting, by multiplying the $(i,j)$ moment by $r^{3i+4j}$ when starting from $u-1,v-1$. The intersection saturates at every finite point, also where a chosen rational basis degenerates. Purity gives $J^m\subset I$ and $D/I$ is free over $R$, writing $I$ also for its image. Thus $L=(D/I)^\vee$. On $L$ let $X,Y'$ denote the dual actions of $G,F$, respectively. For example $(X\lambda)(H)=\lambda(GH)$.

Form
$$
\boxed{\displaystyle
P_0=\frac{\{(\alpha,\beta)\in L^2:Y'\alpha=X\beta\}}
{\{(X\eta,Y'\eta):\eta\in L\}}.}
$$
Then $P_0=\Gamma(\mathbf A^1,E^\vee)$. The test involves maps of sizes $m,2m,m$ after computing $L$.

**Direct proof.** A pair acts on an equation $H=GA+FB\in I$ by $\alpha(A)+\beta(B)$. Compatibility kills the ambiguity $(FQ,-GQ)$. The two functionals annihilate $I$, so the result kills $JI$. A pair coming from $\eta$ gives zero on $I$.

Conversely an $R$-functional on $I/JI$ extends to $J/JI$, because the cokernel $J/I$ is free over $R$ as a submodule of the finite free algebra of $Y$. Evaluating this extension on $GA,FB$ gives a compatible pair in $L^2$. An extension zero on $I$ factors through $J/I$ and extends to the whole algebra by the augmentation splitting. This is exactly the ambiguity in the denominator. This proof uses the ambient ideal prior to truncation. It avoids dropping an equation of order $m$ by setting it equal to zero in $D$.

Equivalently, an admissible next moment $\lambda$ gives $(G\lambda,F\lambda)$. Its undetermined constant is already an old moment. One simultaneous compatibility test replaces an ambient enlargement. Neither a choice of lift nor a new coefficient of the predecessor is needed.

## 3. Identifying the same pair at infinity

In the other chart write
$$
q=u/v,\quad t=q/r,\quad U=t^3(v^2/u^3-1),\quad V=t^4(v^3/u^4-1).
$$
Only on the reduction is $t=1/r$. Construct $P_\infty$ by the same rule over $k[[t]]$ with $U,V$. The old duals at infinity and the change of representatives are computable from the original moments.

For clarity, expand the unweighted coordinates of an old Laurent functional as $\gamma=\sum_n r^n\gamma_n$. Put
$$
(T\gamma)(U^iV^j)=
\sum_n t^{3i+4j-n}
\gamma_n\!\left(q^n(v^2/u^3-1)^i(v^3/u^4-1)^j\right).
$$
Truncate the arguments at total degree $m-1$ in $u-1,v-1$. This is the transpose of substitution for the constant-coefficient pairing. Testing on $t^bU^iV^j$ proves the formula. It takes annihilators to annihilators since the ideals are closed under all longitudinal Laurent shifts. Transport the full Laurent module and saturate at infinity. With a finite basis one can close its transports under the two transverse shifts before saturation, since $T(r^b\gamma)=t^{-b}q^bT\gamma$ with dual multiplication on the right.

For $k=3,4$ put
$$
\gamma_k=u^{-k}\left(
 -\frac{1+u+\cdots+u^{k-1}}{r^3}\alpha+
 \frac{1+v+\cdots+v^{k-2}}{r^4}\beta\right).
$$
Coefficients act by dual multiplication. The opposite pair is
$$
\boxed{\quad(t^3 T\gamma_3,\ t^4 T\gamma_4).\quad}
$$
Indeed this just expresses $v^{k-1}/u^k-1$ as a combination of $G,F$ and applies the pair to that combination. The constant-coefficient pairing respects multiplication by functions under substitution. Boundaries transport to boundaries. On the quotient, multiplication by the transverse ideal is zero, so $r$ acts as $t^{-1}$ there. This is the gluing for the ordinary dual of $I/JI$ on $C$. The formula is useful precisely because applying $r=1/t$ directly to a representative can give the wrong answer.

## 4. The least numerical record and a finite computation

For each signed integer $d$ take
$$
V_d=\{\xi\in P_0:t^d T_{\rm pair}\xi\in P_\infty\},\qquad
R_2(d)=\min\big(2,\dim_k\operatorname{im}[V_d\to P_0/rP_0]\big).
$$
Then
$$
\boxed{\qquad a_j=\min\{d:R_2(d)\ge j\},\quad j=1,2.\qquad}
$$
Indeed $V_d=H^0(E^\vee(d))$. A summand of degree $d-a_i$ can take a nonzero value at $0$ exactly when $d\ge a_i$. Thus the image dimension before capping is $\#\{i:a_i\le d\}$. The same holds at any fixed finite point. This counts tied minima correctly and excludes polynomial multiples of one class. Equivalently use $\dim V_d-\dim V_{d-1}$. After computing compatibility, only the first two jumps of this rank function matter. This last record is equivalent to the desired pair of integers. It is not a claim of a unique minimal encoding of geometric input.

**A finite endpoint test.** Choose a polynomial basis of $P_0$ and express the lattice $P_\infty$ in this frame as $\Lambda\subset k((t))^\rho$. Write $A=k[[t]]$. Choose $b,c$ with
$$
 t^c A^\rho\subset\Lambda\subset t^{-b} A^\rho,\qquad N=b+c\ge0.
$$
For instance take pole bounds for a matrix of generators and its inverse. Keep the position of $M=t^b\Lambda/t^N A^\rho$ in $(A/t^N)^\rho$. For $0\le j<N$, intersect $M$ with vector polynomials of degree at most $j$ and take the rank of their coefficient of $t^j$, capped at two. This is $R_2(j-b)$, using the rank function above. At $j=N$ it is automatically two. In fact for a polynomial vector $p(r)$ the test reads $t^j p(1/t)\in t^b\Lambda$. This forces $\deg p\le j$, and its coefficient of $t^j$ is $p(0)$. Below $j=0$ the rank is zero. Only this relative position in the polynomial frame matters. The required precision is adapted to the lattice. It is not a bound on the Taylor order of the original moment plane.

## 5. What cannot be discarded

### Even one last transverse order can matter

Fix $m\ge3$. On the torus prescribe the generic quotient
$$
x=z,\qquad y=a(r)z^{m-1},\qquad z^m=0,\qquad x=u-1,\ y=v-1.
$$
Take the pure closure. In coefficient-extraction notation $e_{ij}$, the moment space is spanned by $e_{0,0},\ldots,e_{m-2,0}$ along the $x$ axis and $e_{m-1,0}+a(r)e_{0,1}$. For nonzero $a$, both the intersection with the subspace of orders through $m-2$ and the projection onto those coordinates are independent of $a$.

Choose $a_N=r^N/(r-1)^{2N}$. These maps agree to any prescribed finite jet order at both ends for all sufficiently large $N$, as orbit moment planes. In physical coordinates too the perturbation can be made arbitrarily small at both ends for fixed $m$ by increasing $N$. Indeed the chart changes use bounded weight shifts for fixed $m$, the nilpotent substitution preserves longitudinal order before those shifts, and factoring out the fixed leading Plücker power of the limit costs a fixed further order.

At $r=1$ take a uniformizer $s$ and absorb a unit into $y$. The relation is $s^{2N}y=x^{m-1}$. For any integral equation its $x$ linear coefficient is zero and its $y$ linear coefficient must be divisible by $s^{2N}$ by comparing the coefficient of $z^{m-1}$. The displayed equation attains this order. Therefore the image of $E\to J/J^2$ loses at least $2N$ degrees from a fixed saturated line, the generic relation $y=0$ in the conormal plane. As it is a quotient line of $E$, $a_1$ is bounded above by its degree and hence tends to $-\infty$. Thus through order $m-2$ is insufficient in the worst case, even supplemented by bounded endpoint jets. Order $m-1$ always suffices.

### Fixed length, fixed total degree, both minima change

Use the balanced frame of $J/J^2=\mathcal O(-7)^2$, with $e=F-\frac32rG$, $f=G$ on the finite chart. At infinity $e'=U/2$, $f'=-3tU+2V$ have transition $(e',f')=r^{-7}(e,f)$ modulo $J^2$. Choose $0<d<D/2$. Define $I$ as the inverse image in $J^2$ of the kernel of
$$
J^2/J^3=\mathcal O(-14)^3
 \xrightarrow{[s^D,\ s^{D-d}t^d,\ t^D]}
 \mathcal O(D-14)
$$
in the frame $e^2,ef,f^2$, using $[s:t]$ on the reduced line. This defines a pure length-four predecessor because the map is surjective and the lower layers are bundles. Its moment space retains the entire constant and linear parts and adds the indicated quadratic functional.

The generic quadratic functional has nonsingular pairing, since $r^D-r^{2d}\ne0$ in $k(r)$. The two quadrics in its kernel have no common linear factor, so their linear multiples span all cubics generically. Hence $J^3/JI$ is torsion and $E$ is exactly the kernel displayed above. The [adjacent monomial syzygies, Miller–Sturmfels, Proposition 3.1](https://pages.uoregon.edu/njp/MS.pdf#page=53) have degrees $d,D-d$. Directly, the columns $(-t^d,s^d,0)$ and $(0,-t^{D-d},s^{D-d})$ are independent at every point and lie in the kernel. Thus
$$
(a_1,a_2)=(-14-D+d,-14-d).
$$
For $D=10$, $d=3,4$ give $(-21,-17)$ and $(-20,-18)$. More generally for any jet order $N$, take $D=2N+10$ and $d=N+2,N+3$. The physical moment planes agree through order $N$ at both ends, since only the middle term changes, with orders $d,D-d$. The Hilbert polynomial and $\deg E$ coincide within the pair. Both minima differ. This is a counterexample in the space of pure predecessors, with no CI realization assumed.

## 6. Use for the last CI step

For a proposed singleton CI of type $(a,b)$ with $a,b\ge4$ and $ab=4(m+1)$, put $d_*=14-4(a+b)$. The [penultimate equation bundle argument](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md) forces $a_1=d_*<a_2$. Thus the two tests $R_2(d_*-1)=0$ and $R_2(d_*)=1$ detect exactly the required simple minimum. In this situation the unique class up to scale gives the candidate next quotient. Actual realization still requires the homogeneous equations. For this test there is no need to search for the second jump.

The accompanying Python reference implementation computes using compatible pairs only. It works over the rationals and is intended for small exact tests. It reproduces the earlier length-four jump, the two quadratic examples, varying rank and powers of the curve ideal.
