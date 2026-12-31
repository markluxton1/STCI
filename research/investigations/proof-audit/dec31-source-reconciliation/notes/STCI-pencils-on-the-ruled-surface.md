# Pencils on the ruled surface and descent of the first lower term

Research note for the [December 28 roadmap](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/proof-audit/unrestricted-roadmap.md) and [R-0226](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/rescaling_and_descent_of_normal_forms.md). Characteristic zero throughout. All statements about dimensions, points and closures use reduced spaces.

## Main conclusions

Fix a coprime ordered pair $W=(U,V)$ of binary forms of the same degree $e\ge2$. The ruled surface construction and the description by base points work for every such pair. The following conclusions are derived here on a nonempty Zariski open of the space of top pairs for each $e$.

* Every nontrivial punctual completion has a nonzero term in degree $e-1$. In particular the first slope in R-0226 is integral.
* Allow the lower terms down through degree $e-n$, with gaps permitted. The affine solution space is pure of dimension $n$. Every solution at the previous stage is a specialization of solutions reaching the new degree. The earlier coefficients must move.
* Projection to the pair of degree $e-1$ is finite and geometrically injective. Hence the first pair of a geometrically realizable solution determines its entire field of definition. In a varying family one can recover successive terms by linear equations using derivatives with respect to the top coefficients.
* A rational solution for the top pair extends to an order-lowering formal deformation of any given pair of formal germs having these top forms. This assertion is local at the generic point of the curve.

For a general moving pencil, existence of a nonzero rational point of the resulting projective variety of first terms is unresolved here when $n\ge2$. The one-term locus has no such point by R-0226. No assertion of novelty or unconditional STCI exclusion is intended.

## 1. The two sections and the pencil

Put $B=\mathbf P^1$ for the directions. Under replacement of a representative $\xi$ by $c\xi$ the radius in $(x,y)=\rho\xi$ becomes $\rho/c$. Thus $z=\rho^{-q}$ transforms as $c^q z$. With this convention $z$ is a fiber coordinate on $\operatorname{Tot}\mathcal O_B(q)$. Complete it to $X=\mathbb F_q$. Write $S$ for infinity, $T$ for zero, and $f$ for a ruling fiber. Then

$$
 S^2=-q,\qquad T=S+qf,\qquad S\cdot T=0,\qquad S\cdot f=1,\quad f^2=0.
$$

Write $W_0=W$ and $W_j$ for pairs of degree $e-jq$. Here $n$ is the **largest index** with $W_n\ne0$, so $e-nq\ge1$. Homogenizing $\sum_{j=0}^n W_jz^j$ gives two sections with fiber degree $n$ and restriction $W$ to $T$. Their class is therefore $D_n=nS+ef$, and

$$
 D_n^2=n(2e-nq),\qquad D_n\cdot S=e-nq.
$$

Near $S$ the pair is $W_n+wW_{n-1}+\cdots+w^nW$ with $w=1/z$. A member may contain $S$, but it is never fixed at exact index $n$. There are no base points on $T$. Over a geometric field every nonzero $z$ occurs, so the origin is the only common zero of the affine normal pair precisely when the base scheme is supported on $S$. Here $S$ corresponds to radius zero.

On a successful pencil the resultant is the pushforward of its intersection cycle under $X\to B$. That pushforward cannot distinguish two points on one ruling fiber. Likewise, the common divisor of $W_n$ measures intersection of the base scheme with $S$, not its full length. For example $(u,w^L)$ has trace length one on $w=0$ and length $L$ in the surface.

### Recovering a pencil from its base points

Over a geometric field blow up the proper and infinitely near base points. Write $m_i$ for the successive multiplicities of the moving pencil, $E_i^*$ for total exceptional transforms and $\pi$ for the composite. The free pencil has nef class

$$
 L=\pi^*D_n-\sum_i m_i E_i^*,\qquad
 L^2=0,\qquad \sum_i m_i^2=n(2e-nq).
$$

This follows at each step by subtracting the common exceptional multiplicity. Only centers on the current strict transform of $S$ consume the intersection with that section. In fact, writing $h=\gcd(W_n)$ for the gcd of its entries,

$$
 \sum_{i\text{ on the current }S} m_i=\deg h,\qquad
 L\cdot\widetilde S=e-nq-\deg h .
$$

Indeed the map on the resolved section is defined by the last pair after cancellation. Further centers can lie off the strict transform while still lying over $S$. This explains how a small trace can carry a large intersection. These are standard blowup formulas, with no genericity assumption.

Conversely prescribe centers above $S$ with the displayed square sum. Impose the multiplicities successively by linear equations on the sections, subtracting the prescribed exceptional factors. If two lifts of $U,V$ on $T$ exist and have no common component upstairs, they are disjoint since $L^2=0$. They give the desired pencil. In this situation the lifts are unique. Indeed $L$ is now nef, and a nonzero section vanishing on $T$ would make $L-T$ effective, impossible since $L\cdot(L-T)=-e$. Thus a Galois-stable weighted cluster that works geometrically gives the lifts over the ground field. Individual centers may be conjugate. Conversely the full base cluster of a rational pencil is Galois-stable.

The section sequence

$$
 0\to\mathcal O_X(D_{n-1})\to\mathcal O_X(D_n)
 \to\mathcal O_S(e-nq)\to0
$$

allows arbitrary new last coefficients, as is also clear from the polynomial expansion. The change in the intersection number is

$$
 D_n^2-D_{n-1}^2=2(e-nq)+q.
$$

The old pair acquires $S$ as a fixed component at this boundary. Removing it while keeping all base points above $S$ is the nonlinear part.

## 2. What Granger gives and how to hold the top forms fixed

Put $N=e^2$. In the punctual Hilbert scheme of length $N$ at the plane origin let $E_d$ denote the closed locus of ideals contained in $\mathfrak m^d$, where $\mathfrak m=(x,y)$. Granger's Theorem II.1 gives density of exact order $d$ in $E_d$. The stronger input for this problem is **Proposition II.6**, pp. 36–38. At a complete intersection in $E_d$ the local dimension is $N-d$, pure on the complete-intersection open. This last qualification matters, as explained in Remark VII.3. These results over the complex numbers apply to the geometric dimension statements here by finite type and extension of algebraically closed fields in characteristic zero. See [Granger, 1983](https://www.numdam.org/item/10.24033/msmf.293.pdf#page=37) and the [Briançon–Iarrobino dimension formula, Bayer–Chen–Jiang, Theorem 2.4](https://www.maths.ed.ac.uk/~abayer/Hilbn-Brill-Noether.pdf#page=3).

Define $X_d(W)$ to be the space of lower pairs of degrees $d$ through $e-1$ for which the two polynomials, with top pair $W$, meet only at zero. Thus $X_e=\{0\}$. For now all intermediate degrees are allowed. There are no roots at infinity, and the length is always $N$ by Bézout. Equivalently the graded algebra for the increasing degree filtration on the quotient is

$$
 A_0=k[x,y]/(U,V).
$$

Indeed the leading ideal contains $(U,V)$ and both quotients have length $N$. In particular all monomials of degree below $e$ are independent, and homogeneous lifts of a graded basis of $A_0$ give a filtered basis at every completion.

**Lower bound for every coprime pair.** Allow constants and all degrees below $e$, an affine space of dimension $b=e(e+1)$. Its map to the smooth Hilbert scheme of dimension $2N$ is locally an immersion. In the complete-intersection tangent coordinates $\operatorname{Hom}(I,A)=A^2$, the differential is the two lower polynomials modulo $I$, up to sign, and hence injective. One can also recover these coefficients by expressing $U,V$ in the filtered basis. The preimage of $E_d$ is exactly $X_d$. The local intersection bound gives every component dimension at least

$$
 b+(N-d)-2N=e-d.
$$

**A substitution principle.** In the reduced incidence of solutions with $W$ varying, the universal pair generates an ideal containing $\mathfrak m^N$. Indeed multiplication by each monomial of degree $N$ vanishes fiberwise in a locally free quotient over a reduced base. Thus one may replace varying parameters by power series in $x,y$ near their given values and keep these ideal memberships. The resulting local pair has length $N$ in formal families through a length-$N$ point. The quotient is finite by the containment, and flat by the complete-intersection criterion over the regular parameter ring. Equivalently its parameters form a system of parameters in a Cohen–Macaulay ring of the same dimension as the base. Order at least $d$ is preserved if every member has that property.

**Upper bound for general top forms.** Stratify the reduced incidence by finitely many smooth locally closed pieces smooth over the top space after shrinking that space. This follows by generic smoothness and Noetherian induction, discarding nondominant pieces. At a point of a piece of relative dimension $s$, take formal parameters $(u,v)$ with $u$ all top coefficient increments and $v$ the $s$ fiber coordinates. Denote its pair by $P(u,v)$. The top part is $W+u$.

The key is to vary $u$ by polynomials in $x,y$. For each degree $j\ge e$ choose representatives of a basis of $(A_0)_j$ in each entry. Each representative is a sum of degree-$e$ monomials times forms of degree $j-e$. Use those multipliers for the corresponding top increments $u$, with an independent scalar parameter per basis vector. Do so simultaneously, keeping $v$ independent. At the central pair the resulting variations have the prescribed highest terms, since differentiating the lower coefficients contributes only degrees below $j$. By the filtered basis they are independent modulo all lower variations. There are $2N-b$ such parameters, and the $s$ fiber variations are independent in the lower space.

Substitution therefore gives a formal family in $E_d$ of differential rank $2N-b+s$. This is a dimension bound because the source is a smooth formal disk of that dimension with injective differential, hence a formal immersion. Granger gives $2N-b+s\le N-d$. Combining bounds for the finitely many $d$ yields

$$
 \boxed{\dim X_d(W)=e-d\quad\text{purely, for general }W.}
$$

Consequently $X_{d+1}\subset X_d$ has pure codimension one, and every point of $X_{d+1}$ can be reached by specialization from exact order $d$ with $W$ fixed. Over an algebraic closure take a curve through the point escaping $X_{d+1}$ and normalize. This proves an inductive deformation statement. It does not give a rational arc through a prescribed point over a nonclosed field.

## 3. Why the first term determines all later terms

Use the trace form from the repository's [Hilbert-scheme symplectic calculation, §§1 and 4](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/chow_hilbert_symplectic_form.md). We give the weighted argument to make clear which parameter directions it requires.

On the space of degree-$e$ pairs with coprime top, including arbitrary lower constants, let $X,Y$ be the commuting multiplication matrices. For $h=x^a y^b$ put

$$
 \Omega_h=\frac{d\operatorname{Tr}(X^{a+1}d(Y^{b+1}))}{(a+1)(b+1)} .
$$

The trace primitive is independent of the frame by commutativity. Extend linearly in $h$. On a reduced root configuration this form is $\sum_i h(x_i,y_i)\,dx_i\wedge dy_i$. On every smooth family supported at zero it vanishes, by simultaneous strict triangularization over the function field and regularity. This uses genuine families, without asserting vanishing on the entire Zariski tangent space of a singular punctual fiber.

At the homogeneous pair $W$, for variations $B,C$, one has

$$
 \Omega_{h,W}(B,C)=\lambda_W\!\left(h\det(B,C)\right),
$$

where $\lambda_W$ is the socle residue on $A_0$ in degree $2e-2$. For clarity, the same formula at a nonhomogeneous pair uses its global complete-intersection residue. On simple roots it follows by implicit differentiation, since residue weights are inverse Jacobians. It extends by regularity on the universal pair space. One way to see regularity is to use the determinant of the two columns of divided differences in $x$ and $y$ of the defining pair, reduced in $A\otimes A$. On simple roots it is the diagonal tensor with Jacobian entries, so its inverse matrix is the residue pairing. In filtered bases its highest total degree part is the homogeneous diagonal tensor, nondegenerate by complete-intersection duality. For the latter assertion, the homogeneous tensor is annihilated by the differences of the two copies of each variable, by the adjugate identity. Via a graded Frobenius pairing it therefore corresponds to an $A_0$-linear endomorphism of $A_0$ of degree zero, hence a scalar. The scalar is nonzero since multiplying the tensor factors gives the Jacobian, a nonzero socle generator in characteristic zero. The filtered tensor is then invertible as a pairing matrix by its block anti-triangular form. Thus inversion is regular here. See also [Cattani–Dickenstein–Sturmfels, Computing Multidimensional Residues](https://arxiv.org/abs/alg-geom/9404011).

Write $P(t)=W+\sum_{i=1}^{e-1}t^i B_i$, where the pair $B_i$ has degree $e-i$. Scaling shows this is punctual for any solution. To compare completions with identical $B_1$, take the reduced incidence of **pairs of completions** with the same $W,B_1$. Apply the smooth stratification argument of §2 to this incidence over the top space. After one more shrinking, through any two such completions we can vary their common $W$ freely while preserving equality of their first terms. This use of the joint incidence is essential.

If $r\ge2$ is the first difference at the chosen point, work on the incidence where all terms before $r$ agree, stratifying separately for the finitely many $r$. Write $\delta$ for a tangent direction of the smooth piece and $H=\delta W$ for its arbitrary top variation. For both scaled pairs

$$
 \Omega_{h,P(t)}(t\partial_t P(t),\delta P(t))=0.
$$

Subtract and take the coefficient of $t^r$. Variation of the form itself from the difference in pairs is $O(t^r)$, multiplied by a radial argument of order at least one. The same holds for the difference of the second arguments. Thus only

$$
 r\lambda_W\!\left(h\det(B_r-B'_r,H)\right)=0,\qquad \deg h=r-2
$$

remains. Products of forms of degrees $r-2$ and $e$ span degree $e+r-2$. This is the perfect-pairing complement to degree $e-r$ in $A_0$. Varying one entry of $H$ at a time gives $B_r=B'_r$ already as polynomials, a contradiction.

**Consequences.** Compare with the zero completion. Every nonzero solution starts in degree $e-1$, so the denominator $q$ is one for a general pencil. This applies even over a geometric field. The numerator $p$ is unconstrained by this argument. The result concerns the first scale, with no assertion that every intermediate degree occurs.

For $q=1$, setting $d=e-n$ in §2 gives the dimension $n$. For $n\ge2$ one cannot append a new term while preserving a previously successful truncation. In fact if a truncation through any earlier positive index was already a solution, uniqueness would identify it with the full solution.

**Reconstruction in families.** With $B_1$ supplied as a realizable family over a smooth parameter space mapping submersively to the top space, and a local family of completions there, put $P_{<r}=W+\sum_{i<r}t^i B_i$. Solve

$$
 r\lambda_W(h\det(B_r,H))=
 -[t^r]\Omega_{h,P_{<r}}(t\partial_t P_{<r},\delta P_{<r})
$$

for $B_r$. The same pairing proves injectivity of this linear system. The right side uses derivatives of previous terms. A single pencil over $k(C)$ has only one curve direction, which cannot substitute for the independent top variations. The displayed recursion recovers the terms of a realizable family. Solvability at an isolated stage does not certify realizability.

## 4. Descent

For general $W$ write $Y_n(W)$ for the image of $X_{e-n}(W)$ under projection to $B_1$. This projection is finite. Indeed the coordinate ring is positively graded with the $B_i$ of weight $i$, and the fiber over zero has only the vertex. The quotient by the first coordinates is therefore finite dimensional. Lifting a homogeneous basis and inducting on weight gives a finite module over the subring generated by the first coordinates.

The projection is geometrically injective by §3. We need no scheme-theoretic isomorphism. In characteristic zero a geometric point over a rational first pair is fixed by Galois and is rational. In particular over $K=k(C)$, an exact index $n$ solution exists precisely when

$$
 \left(\mathbf P Y_n(W)\setminus\mathbf P Y_{n-1}(W)\right)(K)\ne\varnothing ,
$$

with empty projectivization at $n=0$. A rational line has a rational representative and scaling acts with weight one there. The projective varieties have pure dimensions $n-1$ for $n\ge1$. Over an integrally closed base where projection is finite, a generically rational completion of regular first data extends by integrality, provided the family stays in the good open. This says nothing about the missing fibers where the top forms acquire common roots.

A general polynomial curve of top pairs as in R-0226 meets the good open at its generic point, since evaluation at a fixed parameter is dominant. The single-degree exclusion of R-0226 applies to the finite first stage under its positive degree-bound hypotheses. At later stages rationality of the first direction is the entire field problem. Neither the dimension jump nor Granger supplies that direction. In particular geometric induction from a nonrational boundary point does not imply that the interior has no rational points.

Special pencils behave differently. For $W=(x^e,y^e)$ keep $x^e$ fixed and add to $y^e$ arbitrary lower forms divisible by $x$. This works over $K$ for any allowed $q,n$, even with gaps. It follows immediately by restricting to $x=0$.

## 5. Higher normal terms and the global boundary

Let $W$ belong to the good open and fix a $K$-rational solution. Smoothness of its chosen incidence piece over the top space gives a formal section through that rational point over the formal neighborhood of $W$, defined over $K$. Write its lower coefficients as $B_i(u)$ where $u$ varies the top. For arbitrary starting germs $F_0,G_0$ of leading forms $W$, write

$$
 (F_0,G_0)=(W+u(x,y))(x,y),
$$

meaning that the entries of the coefficient increments $u$ belong to $(x,y)K[[x,y]]$. This is possible since the degree-$e$ monomials generate $\mathfrak m^e$. Now take

$$
 (F_\tau,G_\tau)=(F_0,G_0)+
 \sum_{i=1}^n \tau^{pi} B_i(u(x,y))(x,y).
$$

Before substitution this is the universal scaled punctual family pulled back to the formal section. The membership $\mathfrak m^N\subset(F_\tau,G_\tau)$ survives substitution by §2. The special fiber has length $N$ by coprimality of its leading forms. Finiteness and the regular-sequence argument give flatness of rank $N$ over $K[[\tau]]$. Rescaling $x,y$ by $\tau^p$ recovers the given solution. Thus arbitrary higher normal terms can be retained at the generic point under precisely the generality and rational-solution hypotheses above. No prior choice of the higher corrections or of a global first-order tangent is imposed.

There is even a finite cutoff for this local construction. Alterations in $\mathfrak m^{N+1}$ lie in $\mathfrak m(F_\tau,G_\tau)$ and hence do not change the generated ideal by Nakayama. This does not give a bound on degrees of global representatives on space.

For the rational quartic the leading symbols at normal degree $i$ for surface degrees $a,b$ belong to the systems with longitudinal twists $4a-7i,4b-7i$. The selected formal coefficients can have poles, and higher jets must come from common homogeneous equations. For a single symbol the obstruction to a lift from $\operatorname{Sym}^i N_C^*(a)$ lies in $H^1(\mathcal I_C^{i+1}(a))$ by the ideal-power sequence. For a chosen marked flat ideal lift through a small extension the equation obstructions lie in $H^1(J(a))$ and $H^1(J(b))$ tensored with the extension kernel. These are distinct from constructing the marked ideal itself. See [R-0225](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/normal_order_and_first_trace.md) and [marked deformations, §4.3](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/marked_deformation_and_absorption.md).

At the residual attachments the top pair need not even be coprime. There is no proof here of simultaneous extension across them, preservation of the full residual attachment, or existence of prescribed-degree homogeneous lifts. The generic normal calculation retains length $e^2$ and does not absorb residual degree. No assumption that an arbitrary defining STCI pair occurs in such a family has been made.
