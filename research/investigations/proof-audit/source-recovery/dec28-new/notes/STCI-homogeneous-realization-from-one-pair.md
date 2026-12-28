# Homogeneous realizability from a minimum compatible pair

Let $C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3_{z,x,y,w}$ over an algebraically closed field of characteristic zero. Write $4\le a\le b$, $n=ab/4\in\mathbf Z$, and $m=n-1$. Fix a pure predecessor $Y$ of cycle $m[C]$. Denote its ideal sheaf by $I$ and that of $C$ by $J$. Define
$$
d=a+b-4,\qquad e=d+2,\qquad
T=\omega_C(-d)=\mathcal O_{\mathbf P^1}(14-4(a+b)).
$$
Assume the smallest splitting degree of $(I/JI)_{\rm tf}$ is $\deg T$ and is simple. Its projection gives a surjection $q:I\to T$, unique up to scale. On a physical transverse chart with parameters $G,F$ it is given by a compatible pair of old moments, via
$$
q(GA+FB)=\alpha(A)+\beta(B).
$$
The formula is used on elements of $I$, in a local frame of $T$. Write $I_X=\ker q$. Then $X$ is pure with cycle $n[C]$, since its algebra is an extension of $\mathcal O_Y$ by $T$. All twists in parentheses are ambient twists.

**Answer.** For a fixed embedded minimum pair there is no further unknown transverse moment. Global generation can be tested either by one degree-$b$ moment matrix (§2) or by the action of $q$ on two-chart differences at the single twist $d$ (§3). In the second test we obtain a binary functional with $a+b-1$ values. Its $a\times b$ Hankel matrix must have full row rank. This reduces the question to a rank test without selecting equations. The example in §5 shows why subcanonicity and local generation together still leave a global obstruction.

## 1. What is already known

* The [fixed-predecessor criterion](https://github.com/markluxton1/STCI/blob/main/research/results/penultimate_coordinate_sections.md#testing-a-fixed-predecessor) and [adjugate sequence](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md) give a necessary and sufficient condition using a nonzero map to $T$ and two coprime forms through the predecessor. The linkage input is [Franco–Kleiman–Lascu, Proposition 2.3](https://arxiv.org/pdf/math/0003075#page=4).
* The [marked apolar realization criterion](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/marked_apolar_realization.md) proves that a dualizing section with the prescribed generic length bounds and full binary rank produces a homogeneous CI. [The incoming coordinate calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/incoming_coordinate_sections.md) describes the boundary map for an actual link.
* The ingredients include [duality for projective curves](https://stacks.math.columbia.edu/tag/0E31), [Macaulay duality](https://arxiv.org/abs/2210.10934) and the [binary apolar complete intersection theorem](https://agates.mimuw.edu.pl/images/notes_and_reports/Oneto_Tensor_Decompositions_and_classical_algebraic_geometry.pdf#page=22).

The point here is to extract the binary functional directly from the minimum pair, including the test that its values are well-defined. No classification of transverse algebras or claim of priority is needed.

## 2. A short test with the old moments

Set $S=k[z,x,y,w]$, $B=k[x,y]$, and let $W$ be the full embedded generic inverse system of $Y$ over $K=k(r)$. Compute just
$$
H_b=\ker_k\left(S_b\longrightarrow W^\vee,\quad
P\longmapsto \left[\lambda\mapsto\lambda\big(P(1,r,r^3+G,r^4+F)\big)\right]\right).
$$
The kernel is over $k$, so clear denominators and equate longitudinal coefficients. Purity gives $H_b=H^0(I(b))$. Also
$$
H^0(I_X(j))=H^0(I(j))\qquad(j\le b)
$$
because $\deg T(b)=14-4a<0$. This is why the minimum quotient itself vanishes on every candidate equation in these degrees.

Let $U_b\subset B_b$ be the image under setting $z=w=0$. The answer is yes exactly when
$$
\boxed{H_b\cap z^{b-a}S_a\ne0,\qquad
             B_{a-1}U_b=B_{a+b-1}.} \tag{1}
$$
The first check is automatic from the second for equal degrees. The second is the rank $a+b$ test for binary multiplication. For a yes/no answer one can retain the first nonvanishing bit and the absence of a common projective zero of $U_b$.

**Proof.** Multiplication by $z$ is injective on $\mathcal O_Y$ since it is nonzero generically and $Y$ is pure. Thus the first test supplies a nonzero $F_a$ through $Y$. The second implies that the degree-$b$ system has no common zero on the fixed disjoint line $\ell=V(z,w)$. Any fixed surface would meet $\ell$. Hence for each prime factor of $F_a$ the sections divisible by that factor form a proper linear subspace of $H_b$. A finite union of these cannot cover $H_b$, giving a coprime mate. Their CI contains $X$, which already has the full degree $ab$. Equality follows by purity of the CI.

Conversely, for a realizing pair the binary restrictions $f,g$ of its equations have no common root since $\ell$ misses $C$. The map
$$
 B_{b-1}f+B_{a-1}g=B_{a+b-1}
$$
is surjective by the binary Koszul resolution, or by independence and dimension. Its left side lies in $B_{a-1}U_b$. This proves necessity. One may also prove sufficiency directly on the line by choosing $F_a$ with nonzero restriction when such a restriction is available. The fixed-surface argument does not require making this choice.

**Compression before computing a kernel.** If $M_b$ denotes the displayed evaluation map, the subspace $U_b$ is the kernel on $B_b$ after quotienting the target by $M_b((z,w)S_{b-1})$. For the first test restrict $M_b$ to $z^{b-a}S_a$. Hence it is unnecessary to store a basis of all homogeneous equations.

## 3. A direct residue calculation on the compatible pair

Use the two charts $z\ne0,w\ne0$. They cover the thickening because $\ell$ misses its support. Work in the ambient overlap, with homogeneous twists understood. For $h\in B_e$ solve the **linear** problem
$$
D_h=\frac{h(x,y)}{zw}-A_z+A_w\ \in I(d)
       \quad\text{on the overlap}, \tag{2}
$$
where $A_z,A_w$ are ambient sections of $\mathcal O(d)$ regular on the respective affine charts. The membership test is vanishing against the old moments. The ambient charts can be replaced by the finite transverse truncation modulo $J^{m+1}$, since $J^m\subset I$ and $J^{m+1}\subset JI$. Affineness guarantees local lifts. Endpoint coordinates must use the true transition $t=u/(vr)$ in the orbit chart.

For every solution record
$$
\left(h,\operatorname{res}_0 q(d)(D_h)\right)\in B_e\oplus k.
$$
Here $T(d)=\omega_C$, so this is the coefficient of $r^{-1}dr$ in the finite frame. Compute it by writing the discrepancy as $GA+FB$ and applying the compatible pair. The term from a boundary pair is zero on $I$, and compatibility makes the answer independent of this decomposition. Fix either consistent Čech sign convention.

The recorded pairs form a linear relation $\Gamma_q$. The precise criterion is
$$
\boxed{\begin{gathered}
\Gamma_q\longrightarrow B_e\text{ is an isomorphism},\\
\Gamma_q=\operatorname{graph}(L_q),\qquad
\operatorname{rank}\big(L_q(x^{e-i-j}y^{i+j})\big)_{
       0\le i<a,\ 0\le j<b}=a .
\end{gathered}} \tag{3}
$$
This is an alternative to (1). Only the $e+1=a+b-1$ monomials and the homogeneous problem $h=0$ are needed. A nonsolvable right-hand side or a nonzero residue for $h=0$ fails the first test. Scaling $q$ scales the whole matrix.

**Why the graph matters.** Twisting the candidate extension gives
$$
0\to\omega_C\to\mathcal O_X(d)\to\mathcal O_Y(d)\to0 .
$$
Let $\tau$ be the image of the residue-one class in $H^1(\omega_C)$ and $c_h=[h/(zw)]\in H^1(\mathcal O_X(d))$. Then
$$
 (h,s)\in\Gamma_q\quad\Longleftrightarrow\quad c_h=s\tau .
$$
Indeed (2) exactly expresses that the projection of the cocycle to $Y$ is a coboundary. Subtracting the local lifts leaves its class on $C$. Conversely any such equality can be represented by chart corrections, since the cover and its intersection are affine. Thus the graph test requires $\tau\ne0$ and $c_h\in k\tau$ for every $h$. In particular the zero-input test is the vanishing of the connecting map $H^0(\mathcal O_Y(d))\to H^1(\omega_C)$. Ignoring this ambiguity could assign arbitrary values to the proposed moments.

**Necessity.** For a CI, adjunction and duality give $H^1(\mathcal O_X(d))=k$, with the map from $H^1(\omega_C)$ dual to restriction of constants. Indeed $T$ is the socle along $C$ by linkage, so the map is this one up to a nonzero scalar. The functional on the binary forms is the socle trace of the binary CI obtained by reducing modulo $z,w$. Its pairing from degrees $a-1,b-1$ has rank $a$, because there is no relation in degree $a-1$.

**Sufficiency.** Extend the linear functional $\tau\mapsto1$ to $H^1(\mathcal O_X(d))$. No assumption on the dimension of this last group is necessary. Its binary functional is $L_q$. The generic cyclic length of the corresponding dualizing section is at most $n$, since it lives on $X$. The marked apolar criterion now forces the CI. Here is the rank argument to make the implication explicit.

Write $P=k[z,w]$ and $R=S/I_X^{\rm hom}$ for the saturated coordinate ring, finite of rank $ab$ over $P$. From the functional $\theta$ just chosen form the degree-$-e$ $P$-linear map
$$
\lambda(f)=\sum_{i+j=\deg f-e,\ i,j\ge0}
  \theta\left(\left[\frac{f}{z^{i+1}w^{j+1}}\right]\right)z^iw^j.
$$
Linearity over $P$ follows by shifting the indices, since regular Čech terms vanish. The pairing $\lambda(fg)$ reduces centrally to the pairing of $L_q$. The binary apolar algebra of $L_q$ has generator degrees $c,e+2-c$ with $c\le(e+2)/2$. Full row rank forces $c\ge a$. Its length is therefore at least $ab$. Lifts of a homogeneous basis have nonsingular Gram matrix modulo $(z,w)$, so their number is at most $\operatorname{rank}_P R=ab$. Equality forces $c=a$. The Gram determinant has degree zero by symmetry of the apolar Hilbert function, hence is a unit. The lifts give a free direct summand of full rank. The complement vanishes since $R$ is torsion-free over $P$ by purity and finite projection. The resulting free reduction has the two binary generators. They lift to generators of $I_X^{\rm hom}$ by exact reduction and graded Nakayama. Therefore $X$ itself is a CI of the prescribed type.

**Finite implementation of (2).** For a convenient reduction use $p=w/z$ and $p^{-1}$ as coordinates on the projection base. The two affine algebras of $Y$ are free of rank $4m$ over $k[p]$ and $k[p^{-1}]$ by finiteness and purity. Their bases can be obtained by ordinary polynomial module reduction from the moment kernels. In these bases (2) on $Y$ reads $v_h=A(p)-M(p)B(p^{-1})$, with $M$ the invertible Laurent transition including the twist. The degree of $A$ is bounded above by the larger of the highest exponents of $v_h$ and $M$. Applying $M^{-1}$ bounds the degree in $p^{-1}$ of $B$ by the negative of the smaller of the lowest exponents of $M^{-1}$ and $M^{-1}v_h$. Ignore zero terms and retain at least degree zero. This bounds the homogeneous problem too. Lift the resulting finite basis of solutions and evaluate the scalar residues. For an implementation with the smallest amount of algebraic setup, (1) avoids these base changes altogether.

## 4. What is needed if only one pair was kept?

Suppose a genuine representative $(\alpha,\beta)$ of the simple minimum survives as two embedded generic moment functionals in the fixed transverse coordinates, and $m$ is known. Let
$$
W' = K[G,F]\alpha+K[G,F]\beta,\qquad K=k(r).
$$
The actions are the two lowering shifts. Then
$$
\dim_K W'<m\ \Longrightarrow\ \text{no realization},\qquad
\dim_K W'=m\ \Longrightarrow\ W'=W.
$$
Thus even the single representative suffices for the decision with (1), subject to the standing hypothesis that it comes from the specified quotient. The statement does not apply to two abstract vectors with the shifts and embedding forgotten.

**Proof.** On the generic local algebra $A$ of $X$, extend the representative to a functional $\lambda$ by $\lambda(GH)=\alpha(H)$, $\lambda(FH)=\beta(H)$ and arbitrary value on $1$. It is well-defined by compatibility, annihilates $I_X$ and is nonzero on the added line $I/I_X$. This line lies in the socle of $A$. If $X$ is generically Gorenstein it is the entire socle. Every nonzero ideal of an Artin local ring meets its socle, so the pairing $\lambda(uv)$ is perfect in that case. Then $\mathfrak m_A\lambda$ has dimension $n-1=m$ and equals the predecessor dual, since its elements vanish on the added line. But this is precisely $W'$. Conversely $W'\subset W$ always, and dimension $m$ makes $A\lambda$ have dimension $m+1$, since $\lambda$ is outside $W$. Thus the rank test detects generic Gorensteinness exactly, independently of changing representatives by an old moment. It does not by itself detect global realization.

## 5. A simple minimum with a genuine global obstruction

Consider
$$
S_3=V(z^2y-x^3+y^3-xw^2),\qquad Y=53C\subset S_3,\quad X=54C\subset S_3
$$
as Cartier multiples, and propose $(a,b)=(12,18)$. The four partial derivatives have no common projective zero. The cubic contains $C$, has $K_{S_3}=-H$, and $C^2=2$ by adjunction. The predecessor equation bundle fits into
$$
0\to\mathcal O_{\mathbf P^1}(-12)\to I/JI\to
\mathcal O_{\mathbf P^1}(-106)\to0
$$
by the local equations of the surface and the 53rd power of a parameter for $C$ on it. The sequence splits by $H^1(\mathcal O(94))=0$. Thus the minimum is simple and has the required degree $14-4(12+18)=-106$. Its kernel is exactly $I_X$. The candidate is locally a complete intersection everywhere.

It even satisfies $\omega_X=\mathcal O_X(26)$. Indeed $D=2C-H$ has $D^2=-5$, $D.H=5$, $D.C=0$. Riemann–Roch on the cubic gives $\chi(\mathcal O(D))=1$, with $h^2=0$ by negative hyperplane degree of $K-D$. An effective representative cannot contain $C$, since $C-H$ would be an effective degree-one divisor of square $-3$, whereas a line on a smooth cubic has square $-1$. Thus $D$ has a representative disjoint from $C$, trivializing it on $X$. Now $54C-H=26H+27D$. In particular the Hilbert polynomial is the required one, $216t-2808$. Also $h^0(\mathcal O_X)=1$ by the negative successive layers $\mathcal O_C(-jC)$ for $j>0$. The top-layer inclusion identifies with the dual of restriction to $C$ up to scale, so the graph test passes.

Nevertheless every degree-12 or degree-18 form through $Y$ contains $S_3$, since $3j<4\cdot53$ for both degrees $j$. In (1) the binary restrictions all contain $y^3-x^3$. In (3) the same cubic annihilates $L_q$, since the other terms of its surface equation give regular Čech terms after division by $zw$. Thus the matrix has rank at most three, far below twelve. This example separates the global rank requirement from the minimum quotient, generic cyclicity, the Hilbert polynomial, and even subcanonicity. It does not exclude the degree pair for other predecessors.
