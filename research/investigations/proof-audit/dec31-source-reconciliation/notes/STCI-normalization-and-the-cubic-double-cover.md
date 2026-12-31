# Recovering the pencil from its contacts on the exceptional section

## Conclusions and scope

Fix the coprime ordered binary pair $W=(U,V)$ of degree $e$ over a characteristic-zero field containing an algebraically closed field $k$. The arithmetic base is $K=k(t)$. All component statements are geometric unless a field is specified. This note continues *STCI-pencils-on-the-ruled-surface.md* and *STCI-boundary-and-moving-sections.md*. It uses their general-top statements that the affine solution locus at depth at most $n$ is pure of dimension $n$ and projection to the first pair is finite and geometrically injective. These were arguments in the earlier notes, not external theorems. The calculation of exact cubic completions below can also be used without the projection theorem.

* For every depth one can reconstruct the exact pencil from a finite scheme on the exceptional section with its transverse structure. Even certain proper truncations suffice. The cycle loses parameters in the deeper stages.
* First-stage simple ramification choices give independent points in the first-term space. Distinct such choices cannot be joined there by a line or irreducible conic in the solution locus.
* The proposed general rational-connectedness mechanism fails already at the first possible multidegree stage. For general $(e,n)=(3,2)$ data there is **one** geometric component. Its normalization is a genus-one double cover of the direction line. All the first-stage choices occur on it. The square class of this cover matters for descent.
* For very general polynomial cubic pairs of any positive coefficient degree bounds, there is no rational completion of exact depth two over $k(t)$. The qualification “very general” means outside a countable union of proper closed subsets. We do not claim a single Zariski open for this last result.

These are research arguments. They concern the first-scale model in [R-0226](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/rescaling_and_descent_of_normal_forms.md). There is no deduction about arbitrary homogeneous STCI pairs.

## 1. The reconstruction in every degree

Set $X=\mathbb F_1=\operatorname{Bl}_o\mathbf P^2$, with exceptional section $S$ and a line $T$ missing $o$. Write

$$
 d=e-n,\quad D=eT-dS,\quad N=D^2=n(2e-n),\quad D\cdot T=e,\quad D\cdot S=d.
$$

Here $1\le n\le e-1$. A completion is $P(z)=W+\sum_{i=1}^n B_i z^i$, with $B_i$ a pair of degree $e-i$ and no common finite root on any direction. Use the exact-depth locus $B_n\ne0$. Let $Z$ be the base scheme on $X$ after removal of multiplicity $d$ at $o$.

### What the cycle forgets

The length-$N$ cycle lies on at most $d$ distinct directions, the common zeros of $B_n$. Scaling the radial coordinate fixes this cycle. The cycle map on the projective exact locus has image of dimension at most $d$ since the possible multiplicities are discrete. Thus at a general point of a component its fiber has dimension at least

$$
 n-1-d=2n-e-1.
$$

In particular, when $2n>e+1$ a cycle cannot recover the normalized component birationally. This count concerns the cycle of a completion. A whole arc with a specified moving cycle can contain additional information. For a fixed old cycle the signed separation divisor in the preceding note just gives the limiting new cycle.

### Interpolation with a length cutoff

Take any subscheme $Z'\subset Z$ of length $r>N-e$. Then

$$
 H^0(X,\mathcal I_{Z'}(D-T))=0.
$$

Indeed, a nonzero member of this space would intersect a general member of the pencil properly since the pencil has no fixed component. The intersection would have length $D\cdot(D-T)=N-e$ and contain $Z'$. This contradiction works for nonreduced schemes as well.

Consequently each top form has at most one lift vanishing on $Z'$. In the affine completion coordinates the evaluation matrix is

$$
 H^0(X,\mathcal O(D-T)) \longrightarrow H^0(Z',\mathcal O_{Z'}(D)),
$$

using the section cutting out $T$. Solve for the two lower corrections by asking that their evaluations cancel those of chosen lifts of $U,V$. On the full-rank locus this inverse is regular by minors. For the full $Z$, if the resulting pair has no common component it cuts out exactly $Z$ by length. For a proper truncation one must verify the remaining intersection. Up to $e-1$ units of length may thus be omitted **for uniqueness**. No canonical selection of the truncation is required or asserted.

At a point where one member cuts $S$ transversely, a local coordinate $u$ on $S$ and local equation $w$ of $S$ give the model

$$
 (u-a_0-a_1w-\cdots-a_{m-1}w^{m-1},w^m).
$$

The cycle remembers $a_0$ and $m$. The other coefficients specify the successive infinitely near points in these coordinates. In general one can use the embedded finite scheme without any transversality assumption. For the related construction of complete ideals from fixed weighted clusters, see [Kleiman–Piene–Tyomkin, Theorem 5.7](https://arxiv.org/abs/0905.2169). A complete ideal associated with a cluster and the two-generator base ideal should be distinguished.

### Normalizations and common components

Inside the length-$N$ Hilbert scheme on $X$ supported set-theoretically on $S$, take the locus on which the evaluation is injective, the two lifts exist, and the resulting pair has exact depth and no common component. This recovers the affine exact locus on reduced spaces. Conversely the base schemes of the proper intersections are flat in this family by the relative complete-intersection criterion. The coordinate scaling acts on the finite schemes. On charts normalize a nonzero coordinate of $B_1$ to one.

To compactify this reconstruction take the closure of the graph of the resulting normalized-scale pencil and its projective first term, keeping the Hilbert data. One precise way to avoid chart dependence is to use the projective completion space in weighted coordinates $B_i$ of weight $i$, covered by the charts $B_{1,j}\ne0$. Glue the products of these charts with the projective Hilbert scheme using the change of radial scale on overlaps. The relative Hilbert space is proper by descent. Take the reduced graph closure in this bundle, then normalize its components. Their proper projections to the corresponding first-term components are birational in characteristic zero by the finite injectivity result. Their Stein factors give exactly the normalizations of those components by [Stacks, Theorem 37.53.5](https://stacks.math.columbia.edu/tag/03H2).

This separates two questions. A distinguished direction in a blowup of the boundary may still be contracted in the normalization. And two boundary points lying on a connected union of components need not lie on one irreducible component. The interpolation construction provides a model on which to test that incidence. It does not prove the answer is uniform across all components.

## 2. The geometry of the conjugate ramification choices

Assume the degree-$e$ direction map $f=U/V$ has $2e-2$ simple ramification points with distinct branch values. Use coordinates avoiding infinity for these points and values. Put $a_i$ for the points, $b_i=f(a_i)$, and

$$
 H_i=(U-b_i V)/(x-a_i),\qquad v_i=(b_i,1)H_i
$$

in dehomogenized notation. Each $[v_i]$ is a first-stage choice. These vectors are independent. In fact a dependence with coefficients $c_i$ gives, for $R_j=\sum_i c_i b_i^j/(x-a_i)$,

$$
 fR_0=R_1,\qquad fR_1=R_2.
$$

With a common denominator $\prod(x-a_i)$, the numerator of $R_0$ is divisible by $V^2$ since $f^2 R_0=R_2$ and $U,V$ are coprime. Choose infinity also away from the zeros of $V$. The numerator has degree at most $2e-3$, so it vanishes, and all residues $c_i$ vanish.

There is more structure than independence. With $\lambda$ the socle residue of $k[x,y]/(U,V)$, let $\omega(B,C)=\lambda(\det(B,C))$. The affine first-term cone over a general fixed top pair is isotropic on smooth test families. Indeed apply the Hilbert trace two-form of the first note to two variations of a scaled completion and take the coefficient of the square of the scale. The same holds on smooth curves in the projective image using local lifts on a dense open and characteristic zero. For $i\ne j$,

$$
 \omega(v_i,v_j)=(b_i-b_j)\lambda(H_iH_j)\ne0.
$$

To see this, multiplication by $H_i$ on the degree-$(e-1)$ forms followed by $\lambda$ kills multiples of $x-a_i$, since $(x-a_i)H_i=U-b_iV$. It is a nonzero functional by the perfect pairing, hence a nonzero multiple of evaluation at $a_i$. Now $H_j(a_i)\ne0$.

A line in the image has isotropic span. So does an irreducible conic, by writing its affine parametrization as $A+tB+t^2C$ and setting its pairing with the derivative equal to zero. Thus no such line or conic joins two distinct ramification choices. This does not rule out higher-degree rational curves. A component containing the full orbit must span at least $\mathbf P^{2e-3}$.

## 3. Computing the entire first multidegree example

Take $e=3$, $n=2$. The new base scheme has length eight supported on a single direction $L=0$. Capital letters $L,M$ denote linear forms up to scalar. Denote the fixed top pencil by $\langle U,V\rangle$. We assume generality, including no pure cube in this pencil.

### Two choices over a general cycle

The last coefficient pair is a nonzero constant vector times $L$. In a basis of the pencil adapted to this vector write

$$
 F=U'+Az,\qquad G=V'+Bz+cLz^2,\quad c\ne0.
$$

Here $U',V'$ are the corresponding top forms and $A,B$ are quadratics. The fiber resultant is

$$
 A^2V'-ABU'+cL(U')^2=k_0 L^7,\qquad k_0\ne0. \tag{1}
$$

This is the degree-one versus degree-two resultant. The full $(2,2)$ resultant has the additional factor $cL$. The form $A$ cannot be zero by (1).

First, $L$ cannot divide $U'$. Otherwise (1) forces $L\mid A$. On this direction the first equation vanishes identically and the second must be a nonzero constant in $z$, so $L\mid B$. In the plane the first cubic contains the line $L=0$. The other cubic is smooth at $o$, with tangent this line and contact exactly three with it. The residual conic of the first cubic must meet the smooth cubic only at $o$, with contact six. This is impossible. If the conic splits, both lines would have to be the tangent, giving a pure cube. An irreducible conic is smooth and has contact at most two with this cubic at $o$, as their orders of contact with the tangent would be two and three if tangent.

Now (1) forces $A=LM$ with $M$ not proportional to $L$, since the term $cL(U')^2$ has order one there. Reducing after division by $L$ shows that

$$
 k_0 L^5=M^2 V'+U'D \tag{2}
$$

for some quadratic $D$. Conversely, given (2) with $M\ne L$, one has $U'$ nonzero at the root of $M$. Actual reconstruction, when $U'$ is also nonzero at the root of $L$, is by the unique solution

$$
 cU'-MB=LD.
$$

Evaluating at the root of $M$ gives $c\ne0$, then determines $B$. This gives (1) and no finite common root. The possible rescaling of $M$ is absorbed by the radial scaling. Changes of complementary generator $V'$ merely change basis in the recovered pencil.

The map $(P,Q)\mapsto UP+VQ$ on pairs of quadratics is an isomorphism onto the binary quintics by coprimality. Write

$$
 L^5=U P_L+V Q_L .
$$

The quadratics $P_L,Q_L$ are independent for every $L$ since otherwise the pencil contains a cube. Equation (2) asks for a square in the projective line $\langle P_L,Q_L\rangle$. A chosen square determines the line of $U'$ as the kernel of the linear functional on the top pencil that contracts this tensor to the square. The line of quadratics meets the conic of squares in length two.

For general $L$ both intersections work. Indeed if $M=L$, (2) forces $U'$ to have a root there, since otherwise it would divide $k_0 L^3-V'$ and give a cube in the pencil. If $U'$ has a double root there the direction is ramified. If it has a simple root, $D$ is divisible by $L$ and $L^4\in(U,V)$. Both conditions cut out finite sets for general top data. If $U'$ has a root at $L$ in (2) then necessarily $M=L$. This proves the generic correspondence and shows that every exact cubic completion belongs to this same incidence, with finite fibers over $L$.

### The branch polynomial and its square class

For any $e$ write $S_j$ for binary forms of degree $j$. Using ordered monomial bases define

$$
 \Delta_W(L)=\det[\,U S_{e-2},\ V S_{e-2},\ L^{2e-2}\,].
$$

This is the Macaulay associated form with a specific scalar, since it evaluates the socle quotient on a pure power. For background see [Fedorchuk–Isaev, on associated forms](https://arxiv.org/abs/1703.00438), §2. In this paragraph $P_L,Q_L$ have degree $e-1$ and satisfy $L^{2e-1}=UP_L+VQ_L$. Put $R=\operatorname{Res}(U,V)$. The following identity keeps track of the twisting scalar, up to a fixed nonzero constant in $k$:

$$
 \operatorname{Res}(P_L,Q_L)=\text{const}\cdot
 \frac{\Delta_W(L)^{2e-1}}{R^{2e-2}}. \tag{3}
$$

To prove it, take $L=x$ in determinant-one coordinates. Cramer's rule for the coefficient of $y^{e-1}$ in $P_L$ gives $P_L(0,1)=\pm V(0,1)\Delta_W(x)/R$ by expanding the replaced determinant along the $y^{2e-1}$ row. On taking resultants of $L^{2e-1}=UP_L+VQ_L$ with $P_L$ and with $V$, respectively, one gets up to signs

$$
 \operatorname{Res}(P_L,L)^{2e-1}=\operatorname{Res}(P_L,V)\operatorname{Res}(P_L,Q_L),
 \qquad
 \operatorname{Res}(V,L)^{2e-1}=R\operatorname{Res}(V,P_L).
$$

Cancel generically and extend to all $L$. Determinant-one changes preserve the binary determinants, so the formula is intrinsic with the stated scalar convention.

For $e=3$ the discriminant in the pencil variable of the discriminant of a binary quadratic $aP_L+bQ_L$ is a nonzero constant times $\operatorname{Res}(P_L,Q_L)$. This follows by expanding the two quadratic discriminants. Thus the two-valued choice has square class $\Delta_W(L)$ by (3). The normalized curve is

$$
 \boxed{\quad y^2=\Delta_W(u x+v y_0),\qquad [u:v:y]\in\mathbf P(1,1,2).\quad}
$$

Here $x,y_0$ are the binary variables and $y$ is the covering coordinate. In particular, the four branch directions are precisely the four roots of the associated form that also indexes the primitive-degree-one first-stage solutions. A constant in $k^*$ is a square. A factor depending on $t$ cannot be discarded in this way.

For general $W$ the quartic has four simple roots, as also witnessed by the explicit example in §4. Hence the degree-two incidence is geometrically irreducible and its normalization has genus one by Riemann–Hurwitz. There are no vertical curve components because each line of quadratics meets the conic in length two. The square-choice incidence itself is finite flat of degree two over the direction line, since the square condition cuts a nonzero binary quadratic on every coefficient pencil. The valid exact completions form a dense open of this incidence up to the displayed reconstruction. Every first-stage point is in the closure by the fixed-top dimension result, and the first-term map is birational by the companion note. Thus the projective first-term variety has a single geometric component, and its normalization is this curve over the top field.

One can also count what is missing from the exact locus. At a zero of $\Delta_W$ the two quadratics are both divisible by $L$, so the only square is $L^2$. At a simple ramification direction, $U'=L^2M_0$ for some linear $M_0$ different from $L$. Interpolating $k_0 L^3-V'$ at the root of $M_0$ gives (2) with $M=L$. These two sets are disjoint. Indeed if $L^4\in(U',V')$ there, the coefficient of $V'$ in degree one would be divisible by $L^2$, forcing a cube in the pencil. Away from the two sets both sheets work. There are four branch points and four further excluded points, one on each of four unbranched fibers. The eight first-stage choices in R-0226 consist of the four ramification choices and the four pure fourth-power choices. Indeed, in primitive degree one the determinant must be a pure fourth power $L^4\in(U,V)$, and its representation in $US_1+VS_1$ is unique. The representing linear pair is coprime since otherwise a member would be a pure cube. They all have preimages among those eight excluded points. In particular each has one point above it on the normalized curve.

## 4. Descent for very general moving cubics

Write the binary variables as $x,y_0$ again. Take

$$
 U_t=x^3+txy_0^2,\qquad V_t=x^2y_0+2t y_0^3.
$$

A five-column determinant gives, up to a constant sign,

$$
 \Delta_{W_t}(ux+vy_0)=t(2t^2u^4-12tu^2v^2+v^4).
$$

After $t=s^2$ the substitution $[u:v:y]\mapsto[su:v:y/s]$ identifies the curve with the constant smooth genus-one curve

$$
 Y^2=2X^4-12X^2V^2+V^4.
$$

Descent acts on it by $[X:V:Y]\mapsto[-X:V:-Y]$. This involution has no fixed point. A fixed base direction would require $X=0$ or $V=0$, and in either fiber the two nonzero square roots are exchanged. Any $k(s)$-point of the constant smooth curve is constant, since a rational map from the projective line extends and cannot be nonconstant by Riemann–Hurwitz. Consequently the original double cover has no $k(t)$-point.

The example only tests the determinant equation. It need not meet every open condition used for the general fixed-top reconstruction. To pass to general coefficients fix bounds $\alpha,\beta\ge1$ for $U,V$. For each $m\ge0$ allow $u(t),v(t)$ of degrees at most $m$ and $y(t)$ of degree at most $2m+\alpha+\beta$. Impose $y^2=\Delta_W(u x+v y_0)$ coefficient by coefficient in the weighted projective space of these polynomial coefficients with weights $1,1,2$, respectively. The bound follows from bidegree $(2,2)$ in the two cubics. There is no point with both $u,v$ identically zero. Common polynomial factors are allowed. The image in the top coefficient space is closed by properness. Any rational point is included for some $m$ by clearing denominators with weights. The displayed example avoids every image, so each is proper. This is the countable-union assertion.

A rational exact completion gives a rational square choice in the incidence. On the exact locus the determinant is nonzero, so this gives a rational point of the smooth double cover. This last implication does not rely on every rational singular point of a curve lifting to its normalization. For very general polynomial cubics there is therefore no exact-depth-two solution. R-0226 excludes the one-term choices for a general moving pair.

## 5. What the calculation settles

It is possible for all the conjugate first-stage choices to lie on a common component over $K$ and for that component to have no nonconstant rational curves after normalization. The cubic example realizes this over a general top field, and very general polynomial motion even excludes a rational point on the normalization. A rationally connected component in higher order would require a separate argument. If found over $K$ with a smooth projective geometrically rationally connected model, [Graber–Harris–Starr](https://arxiv.org/abs/math/0109220) and [Hassett–Tschinkel](https://arxiv.org/abs/math/0411367) would supply rational points meeting the required open over a function field of a curve in characteristic zero.

In higher degrees the full jet interpolation space is available uniformly. A natural invariant to compute there is the relative algebraic closure of the function field of the cycle image in a component's function field. This is the finite cover in the Stein factorization of a proper model of the cycle map. In the cubic calculation it is exactly the quadratic extension above. A positive-genus curve dominated by such a component would disprove rational connectedness. When the cycle fibers have positive dimension, their own geometry remains essential. No general conclusion on rational connectedness or rational sections for $e>3$ follows here.
