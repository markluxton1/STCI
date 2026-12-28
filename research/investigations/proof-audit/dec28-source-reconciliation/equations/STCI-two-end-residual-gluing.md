# Can the two torus limits come from one pair?

Research note • 25 December 2026 • Provisional arguments in arbitrary bidegree

## Answer in brief

There is a finite gluing criterion. One can lift the two critical dualizing classes independently. Their Taylor coefficients need not be equated. The **equations** must have the same coefficients on the overlap, up to the legitimate changes of generators. If the local tests below pass, degree on the parameter line forces the entire Chow form from just one leading coefficient.

Under the realization hypothesis, the two jets through orders $d_i-1$ already recover the equation ideal by linear algebra. A second test compares the endpoint jets without the equations. In addition, the two spaces of polynomials satisfying the respective contact conditions must be transverse in a precise sense. For equal degrees the resulting interpolation map is square and must be an isomorphism.

For fixed jets and adapted leading rows it suffices to check one solution of the common linear system. The quantifier over possible jets remains. The tests decide compatibility for specified lifts and give necessary and sufficient finite conditions on the existence of lifts. They do not prove an unrestricted STCI or a universal exclusion.

## 1. Inputs and prior work

Use the notation of *STCI-kernel-graph-and-boundary.md*. Work over an algebraically closed field of characteristic zero. Fix $C=[s^4:s^3t:st^3:t^4]$ in $\mathbf P^3$, $a\le b$, $4\mid ab$, $m=ab/4$, $g=a+b$, $S=k[z,x,y,w]$. Put
$$
T=H^1(\mathcal O_{W_m}(g-4))^\vee\subset H^2_{I_C}(S)_{-g},\qquad
W_m=V(\mathcal I_C^m).
$$
For $0\ne\alpha_i\in T$ at $i=0,\infty$, use the [rank proof](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/rank.tex). Write $X_i=V(\operatorname{Ann}\alpha_i)$, $\ell_i$ for its generic length on $C$, $H_i$ for its least equation of degree $e_i<a$ and $Z_i$ for the biliaison residual. Assume $\ell_i\le m$. The intended special equations are divisible by $H_i$. Let $h_i$ be the degree of their full gcd. Use the same ambient coordinates at both ends, undoing an endpoint reversal if needed.

The following inputs delimit the problem.

* [The repository's endpoint interpolation theorem](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/orbit_endpoint_interpolation.md) already recovers the algebra and the homogeneous ideal from the two full vertical primary schemes on the mark torus and the total width. [The two budgets](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/orbit_resultant_bounds.md) compute the degree and weight of vertical cycles. [Adapted generators](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/chow_matched_equation_layers.md) explain why the two local choices of a higher-degree mate can differ.
* [The first lifting failure](https://github.com/markluxton1/STCI/blob/33144f07/research/investigations/mathematical-simplification/proofs/firstlift.md) studies how long the smaller equation $H_i$ lifts against a moving class. The jets below lift the class against both actual equations. These are different orders.
* [Hering–Maclagan, Theorem 1.3](https://arxiv.org/pdf/1110.1861) give a necessary arrow-map test for monomial endpoints of a torus edge in the multigraded Hilbert scheme. The endpoints here can be nonmonomial and have a prescribed Chow cycle. [Noferini–Williams](https://arxiv.org/abs/1908.07331) treat Smith forms of multiplication modulo a monic polynomial over an elementary divisor domain. [Caruso, p. 9](https://xavier.caruso.ovh/papers/publis/euclide.pdf) gives the truncated Sylvester determinant. [Eisenbud–Schreyer](https://arxiv.org/abs/math/0111040) give Chow determinants for the cycles of sheaves. The global degree argument uses just [cohomology of line bundles on projective space](https://stacks.math.columbia.edu/tag/01XS).
* The known low-degree exclusions for the smooth rational quartic in characteristic zero do not address this matching problem in general. See [Djaljapayan, Theorem 1.1](https://arxiv.org/abs/2612.26121) through degree four and the [computer-assisted quintic manuscript, Theorem 1.1](https://hexagonmath.org/pdf/2612.05475v1). Neither exclusion enters the proof.

I found no exact version of the independent-jet criterion or the joint test below in the material checked. No priority claim is intended.

## 2. The equation frames and the degree that must be used up

Let $\tau_t$ act by substitution with weights $(0,1,3,4)$. For a displayed pair strip the minimum powers of $t$ in $\tau_t F,\tau_t G$, then homogenize in the parameter. Write $p,q$ for the respective weight widths. The moving equations have bidegrees $(a,p),(b,q)$ on $\mathbf P^3\times\mathbf P^1$. Write $F_i(u),G_i(u)$ for local frames, with $u=t$ at zero and $u=1/t$ at infinity.

More generally allow local frames related on the overlap by
$$
F_\infty=t^{-p}F_0,\qquad G_\infty=t^{-q}G_0+L(t)F_0
$$
where $L$ is Laurent in $t$ of ambient degree $b-a$. Units from constant choices of scale are harmless. The integer $q$ is then a transition exponent and need not be a displayed width. In equal degrees one may use any change of basis of determinant a constant times $t^{-P}$, where $P=p+q$. The local frames always have to describe the torus orbit of one homogeneous ideal. One can enforce this by using actual weight components and, if needed, adding local multiples of the first row. This proviso excludes arbitrary non-equivariant interpolations.

For a general framed line $L'\subset\mathbf P^3$ disjoint from $C$, the line resultant is a section on the parameter line of degree
$$
N=bp+aq.
$$
This follows from bihomogeneity, invariance under a shear and, for equal degrees, the determinant character. When $a=b=n$, $N=nP$. On a genuine orbit let $r_i$ be its endpoint orders. Let $d_i$ be the order of the scalar multiplying the ordered fraction $[1/(F_iG_i)]$ to give the primitive critical class. Thus
$$
r_0+r_\infty=N,\qquad A=d_0+d_\infty-P\ge0. \tag{1}
$$
Here $A$ is the weight width of the critical line orbit. Indeed the fraction in the opposite frame equals $t^P$ times the original fraction. Multiplying in the two charts by $t^{d_0}$ and $t^{-d_\infty}$ gives transition $t^{-A}$. Unit choices can be fixed globally on the punctured line. The normalized class is a $T$-valued polynomial section of $\mathcal O(A)$ nonzero at both ends. In the substitution frames its coordinates are weight components.

For each end require $d_i>0$ and set $\tau_i=r_i-e_i d_i$. The Smith bounds in the preceding note are
$$
h_i-e_i\le \tau_i\le (h_i-e_i)(d_i-1).
$$
In particular $\tau_i=0$ exactly when $h_i=e_i$.

## 3. A finite local test

Use a general framed line as a variable throughout. Equivalently work over its function field. Identities of Chow forms require equality as functions of the frame, up to a scalar in the ground field. One numerical line never certifies a Chow cycle.

At either end omit the subscript. Seek a jet
$$
\beta(u)=\alpha+u\beta_1+\cdots+u^d\beta_d
\quad\text{in }T[u]/u^{d+1}
$$
with the following properties.

1. Both $F(u)\beta(u)$ and $G(u)\beta(u)$ vanish modulo $u^{d+1}$ in the corresponding twists of the dualizing module. These are linear conditions on the two rows separately once the jet is fixed.
2. On a general line let $f,g'$ be the dehomogenized rows, $x$ the affine coordinate and $f_\infty$ the leading coefficient of $f$, a unit. Let $\lambda$ be the restricted functional of $\beta$ on polynomials of degree at most $a+b-2$, homogenized to that degree. Require
$$
s=f_\infty\,\lambda\big((x^{a-1}g')\bmod f\big)=c\,u^d\bmod u^{d+1},\qquad c\in k^\times. \tag{2}
$$
Restriction uses the complement description of local cohomology and binary Serre duality in the frame. Fix the sign so the ordered fraction has scalar one. The coefficient $c$ must be independent of the framed line. The same coefficient can be computed, up to the fixed orientation, by applying the functional to the homogeneous binary Jacobian divided by $ab$, using Euler's identity. The remainder formula is enough for the proof.
3. For an end used to identify the cycle, require
$$
\operatorname{ord}_u\mathrm{psc}_{e}=\tau,\qquad
[u^\tau]\mathrm{psc}_{e}
\ \sim\ H(p_\infty)^{a+b-2e}\mathrm{Ch}_Z(L')\,\mathrm{Ch}_C(L')^{m-\ell}.
\tag{3}
$$
Here $\mathrm{psc}_e$ is the principal subresultant on the framed line and $p_\infty$ its infinity vector. For the other end the order alone is enough. When $h=e$, the order is automatically zero and the coefficient condition says precisely $[V(F(0)/H,G(0)/H)]=[Z]+(m-\ell)[C]$.

These are finite tests. Condition 3 may need more equation coefficients than 1 and 2 if $\tau>d$. With $h=e$ it uses only the constant equations. No choice of intermediate $\beta_j$ at one end is identified with any coefficient at the other.

### Why one extra coefficient matters

Work modulo $u^{d+1}$. In $E=R[x]/(f)$ let $M$ be multiplication by $g'$, let $Y=(\lambda(x^{i+j}))_{0\le i,j<a}$, and let $C_f$ be the matrix of the perfect pairing $f_\infty^{-1}[x^{a-1}](vw\bmod f)$. Then
$$
Y M=s C_f\pmod {u^{d+1}}. \tag{4}
$$
Indeed annihilation by $f$ permits reduction of products through degree $a+b-2$. The functional $v\mapsto\lambda(g'v\bmod f)$ on $E$ kills $1,\ldots,x^{a-2}$ by annihilation by $g'$, and its value at $x^{a-1}$ is (2) divided by $f_\infty$. This proves (4). Working only modulo $u^d$ would erase the right side entirely.

Choose any lifts of the moment entries. Equation (4) implies
$$
Y M=u^d(cC_f+uD)
$$
over the full DVR for some matrix $D$. The parenthesis is invertible. Thus $M$ is generically invertible, and $u^dM^{-1}$ is integral. The special rank of $Y$ is $e$. To see this last fact, take a large auxiliary equation $J$ of $X$ coprime to $H$. The biliaison multiplier sends $J$ to $P'$ modulo $H$ and $\alpha=P'/[H,J]$, with $P'$ coprime to $H$. On a general line this is the perfect top-coefficient pairing on the degree-$e$ quotient by $H$, multiplied by the unit $P'/J$. In particular its leading $e$-square minor is nonzero, including for repeated factors.

The moment matrix of the **true** normalized fraction $u^d/[F,G]$ on the line is $u^d C_f M^{-1}$. Its reduction is $Y(0)/c$. This also holds for every moment through degree $a+b-2$, since both functionals factor by reduction modulo $f$ and the first row already determines the reduced functional. Thus the highest Smith exponent is $d$ and it occurs exactly $e$ times.

For clarity, the determinant step uses the exact generic fraction. If $Y^{\rm true}_e$ is its leading $e$-square block, truncated Sylvester elimination and Jacobi's complementary minor identity give
$$
\mathrm{psc}_e=\pm\operatorname{Res}(f,g')\,u^{-ed}\det Y^{\rm true}_e .
$$
The elimination removes the $b-e$ columns of multiples of $f$ with factor $f_\infty^{b-e}$, leaving rows $e,\ldots,a-1$ and columns $0,\ldots,a-e-1$ of $M$. The top-coefficient pairing reverses the complementary rows with unit antidiagonal up to $f_\infty^{-1}$. This gives the displayed identity. Also
$$
\det Y^{\rm true}_e(0)
\sim H(p_\infty)^{a+b-2e}\frac{\mathrm{Ch}_Z(L')}{\mathrm{Ch}_C(L')^\ell}.
$$
Indeed its determinant is proportional to $H(p_\infty)^{-e}\operatorname{Norm}_{k[x]/H}(P'/J)$. The multiplier identifies $\mathcal I_{X/H}/(J)$ with $\mathcal I_{Z/H}/(P')$ up to twist, giving $[V(H,P')]-[V(H,J)]=[Z]-[X]$. Converting the norm to the ratio of resultants gives the exponent displayed above. It follows that the actual resultant order is $ed+\tau$ and its leading coefficient at a cycle-tested end is proportional to $\mathrm{Ch}_C^m$.


## 4. The two-end criterion

**Proposition.** For the prescribed endpoint classes, adapted rows, contact orders and residual cycles, realization by one homogeneous CI with sole support $C$ is equivalent to existence of common orbit rows as in §2 passing §3 with independently chosen jets at the two ends, subject to (1). It suffices to check the coefficient in (3) at *one* end and its order at both.

Necessity follows by taking the actual normalized critical class in the two frames and truncating it. For sufficiency, (4) makes the line resultant generically nonzero. Its two orders add to its entire degree. After division by the prescribed endpoint monomial it is constant in the parameter. This assertion holds over the function field of framed lines, hence coefficientwise. One leading coefficient therefore gives the whole Chow polynomial for the fiber at $t=1$. That polynomial is proportional to $\mathrm{Ch}_C^m$. The two surfaces meet properly, and a proper CI is unmixed, so the support is exactly $C$.

There is one final identification to check. Now the actual critical class lies in $T$ on the punctured orbit. Restrictions to general lines detect every nonzero element of $T$. Indeed for a class $\gamma$ use a sufficiently large regular pair $J_1,J_2$ containing the neighborhood, and write $\gamma=P/[J_1,J_2]$. Equivalently the restriction paired with a binary form lifted to $D\in S_{g-2}$ is the duality pairing of $\gamma$ with the Čech class $D/(l_1 l_2)$ for the two linear equations of the line, up to a fixed sign. The latter description follows by taking the same four-fold residue in the two orders, first along $J_1,J_2$ or first along $l_1,l_2$. It can also be checked on the Koszul complexes by taking their tensor product. If all restrictions vanish, vary both $l_i$ in arbitrary linear directions and extract coefficients. This gives vanishing on every
$$
D L_1^j L_2^k/(l_1^{j+1}l_2^{k+1}),\qquad j,k\ge0 .
$$
Polarization spans all numerators of the indicated degree. These classes span $H^1(\mathcal O_{W_m}(g-4))$ by the affine two-open cover (use the saturated homogeneous coordinate ring). Thus $\gamma=0$. Consequently the leading order seen on a general line is the actual order in $T$, and the leading class is the prescribed line by §3. This proves the proposition, including the prescribed residual at the other end.

**Practical simplification.** When both full gcds equal the least equations, the two resultant orders follow from the two scalar tests alone. If the residual cycles already match, there is no higher subresultant calculation. When there are extra factors, (3) measures just the additional order $\tau_i$, and its first nonzero coefficient at one end determines the entire cycle. The local scalars in (2) must be ground-field scalars, since an arbitrary rational function of the variable line would change the cycle.

### How to compare the equations

For a row of homogeneous degree $j$ with fixed weight interval $[\mu,\mu+w]$, put $E_k=S_{j,\mu+k}$, its weight spaces. In the zero frame write the row as $\sum_{k=0}^w u^k P_k$. In the infinity frame its coefficients occur in reverse order. At each end the annihilation conditions are the triangular linear equations
$$
\sum_{k=0}^{\min(w,l)} P_{i,k}\beta_{i,l-k}=0,\qquad 0\le l\le d_i.
$$
Keep all coefficients used by (3) too. If the two precisions are $c_i=\max(d_i,\tau_i)$, the overlap in the original indexing is
$$
\max(0,w-c_\infty)\le k\le\min(w,c_0).
$$
Project the solutions of the linear equations at each end to that same direct sum of weight spaces and intersect there. Fixed leading rows make these affine spaces. A disjoint pair rules out that proposed lift. Enforce (2) and (3) on the **same** matched coefficient choices and fill untouched coefficients arbitrarily. Necessity and sufficiency follow from the proposition. No unseen middle coefficient can change a resultant whose total degree has already been exhausted. For independently adapted unequal-degree frames one first includes the transition shear from §2. Simply reversing the two independently chosen mates could discard solutions.

### Rigidity once the jets are fixed

Here is a stronger reason to work one order beyond the pole. Fix both jets and both ordered pairs of constant terms. Assume the two constant equations at each end do not divide one another. This is automatic in adapted frames. Two assertions hold.

* **Local invariance.** If one local solution of the linear annihilation conditions passes (2), every other solution with those constant terms has the same scalar through order $d$, the same resultant order and the same leading resultant coefficient. This includes $h>e$.
* **Global uniqueness.** For fixed displayed weight intervals and simultaneous adapted frames, if one matched solution passes the test, the linear matching spaces alone determine the lower row uniquely and the higher row modulo multiples of the lower. For equal degrees they determine the pencil, allowing a constant change of basis. No reducedness or irreducibility assumption on the surfaces is needed.

**Local proof.** Hold one equation $K$ fixed and vary the other from $R$ to $R+D$, with $D(0)=0$. For this paragraph let $l=\deg K$. On the line work in $E_K=R_{\rm DVR}[x]/(K)$ and write $M_B$ for multiplication by $B$. Define the moment matrix $Y_K$ by evaluating $\lambda$ on products reduced modulo $K$ *first*. In particular this definition works when $l=b>a$, since only remainders of degree $<l$ are needed. The argument of (4) gives
$$
Y_KM_R=s_R C_K,\qquad Y_KM_D=s_D C_K\pmod {u^{d+1}}.
$$
Here $s_R$ is (2) up to sign. To see the sign directly, pair $\lambda$ with the binary Jacobian. In the affine chart the Jacobian is, up to orientation, $(\deg R)K'R-lKR'$. Its degree is at most $a+b-2$. Reduce the entire expression modulo $K$ and use the top coefficient of $K'$ to obtain $l(\deg R)s_R$. Interchanging the two forms reverses the sign.

Multiplication commutes, so $s_R M_D=s_D M_R$ modulo $u^{d+1}$. The left side vanishes since $s_R$ has order $d$ and $D(0)=0$. Some entry of $M_R$ is a unit, since $K(0)$ does not divide $R(0)$ on a general line. Therefore $s_D=0$ modulo $u^{d+1}$. Lifting the matrices now yields
$$
Y_KM_R=u^d U,\qquad Y_KM_D=u^{d+1}V,\qquad
M_R^{-1}M_D=u U^{-1}V,\qquad U\text{ invertible}.
$$
Thus the quotient $D/R$ on $K=0$ extends regularly over this end and vanishes there. The determinant ratio for the two pairs is $\det(1+M_R^{-1}M_D)\equiv1\bmod u$. The leading scalar is unchanged as well. Vary the two rows successively to get the local assertion. The determinant formula in §3 also fixes the order and leading term of the relevant subresultant.

**Global proof.** Restrict to the ruled surface $L'\times\mathbf P^1$. On its curve $K=0$ the quotient $D/R$ is a function because the numerator and denominator have identical bidegree. It is regular off the two ends since the successful pair has no common zero on a disjoint line there. The local proof extends it by zero at both ends. The curve has bidegree $(l,w_K)$ with $w_K>0$. Its structure sequence and Künneth give $H^0(\mathcal O_{V(K)})=k$, even for a nonreduced divisor, since $H^1(\mathcal O(-l,-w_K))=0$. If $w_K=0$, the product description instead makes restriction to one fiber injective. Thus $D/R$ vanishes identically. In particular $K|_{L'}$ divides $D|_{L'}$ at parameter one. As this holds on general lines, every prime factor of $K$ divides $D$ with its full multiplicity. It follows that $D=0$ for the lower row in unequal degrees. In equal degrees $D$ is at most a constant multiple of the other row. A nonzero such change can preserve both ordered endpoints only if the other row's weight interval lies strictly inside the row being varied. This last possibility is a constant basis shear and leaves the pencil unchanged. For the higher row in unequal degrees $D$ is a homogeneous multiple of the lower row.

For independent adapted shears in unequal degrees, the local assertion still holds. With the lower row fixed, the two ratios of higher-row differences to the actual higher row agree on the moving lower surface, so the higher mate remains unique modulo the lower row. The displayed lower-row proof needs a common fixed mate. To obtain a lower-row test even without simultaneous adaptation, one can instead use the two raw frames of a single displayed mate, allowing the larger actual contact orders there. In this one-row argument only $G_i(0)\nmid F_i(0)$ is used, which follows from $a<b$. The raw scalar order increases by the amount of the shear shift described in the repository. This requires jets to that larger precision.

**Consequence.** For fixed adapted leading rows and jets, test any solution of the joint linear system in compatible frames. If it fails the local scalar or residual tests, none can pass, by comparison with a hypothetical successful solution. In displayed frames a nontrivial freedom beyond changes of generators already rules out realization. This is a restriction on the same two equations, even when the individual end counts pass.

### A smaller linear system already recovers the equations

Here is a useful strengthening. Use simultaneous displayed frames first. Let $J_R$ be the vector space of all homogeneous $D$ of the degree of row $R$ supported in its weight interval, whose two normalized expansions, using that same interval even if an extreme coefficient is zero, satisfy
$$
D_i\beta_i=0\bmod u^{d_i}\quad(i=0,\infty).
$$
This time omit the last coefficient of each jet, and impose **no** leading coefficients on $D$. If a realization exists, writing $K$ for the other row, one has
$$
\boxed{J_R=\big(kR+KS_{\deg R-\deg K}\big)\cap S_{\deg R,\text{ interval of }R}.} \tag{5}
$$
Here a negative subscript means zero, and the necessary nondivisibility is $K_i(0)\nmid R_i(0)$.

For inclusion from left to right, repeat the commuting-matrix argument modulo $u^d$ instead of $u^{d+1}$. Since $s_R=0$ modulo $u^d$ we get $s_D=0$ modulo $u^d$ even without $D(0)=0$. Thus $M_R^{-1}M_D$ is integral. On the line product the quotient $D/R$ on the moving $K=0$ is regular at both ends. By the same structure sequence it is a constant $c_{L'}$ on that entire curve, since the width of $K$ is positive by the [eigenform obstruction](https://github.com/markluxton1/STCI/blob/main/research/results/eigenform_trace_obstruction.md). In particular at parameter one,
$$
K|_{L'}\mid (D-c_{L'}R)|_{L'} .
$$
The constants agree across general lines. Pick an irreducible component $S'$ of $V(K)$. Every component contains $C$ because its intersection with $R$ is a nonempty curve supported on $C$. Hence $S'$ is not a plane. Two general points of $S'$ span a general line, since a general line meets $S'$ in at least two distinct points. The rational function $D/R$ on $S'$ takes equal values at those two points. Thus it is constant, and that constant is $c_{L'}$ for general $L'$. Full divisibility, including multiplicities, follows on general lines as before. The reverse inclusion follows from annihilation by the two original rows. For a multiple of $K$ in the interval, additivity of the two extreme weights makes the coefficient multiplier regular in both normalized frames.

Consequently, for $a<b$ the lower space must have dimension **one**. The upper space modulo allowed multiples must have dimension **one**. For $a=b$, each space has dimension one unless its interval contains the other interval, in which case it has dimension two. Their sum must be exactly the same two-plane. Both the dimension and the positions in $S_n$ are testable before prescribing any intermediate equation coefficients. Once this succeeds the extra jet coefficient in §3 still certifies the leading residue.

In arbitrary unequal degrees one can always work with a single displayed mate to recover the lower row by (5), even if that mate is not adapted at both ends. Use the raw scalar orders, which may be larger. After recovering the lower row, work with independently adapted mates for the upper test. For fixed lower row, take candidate higher sections in the quotient by its multiples, regular in both adapted frames and satisfying the truncated annihilation condition there. The ratio argument on the moving lower surface applies unchanged to these representatives. Changing by a local multiple of the lower row affects neither restriction to that surface nor annihilation. The possible higher classes therefore again span just one line if a realization exists. In using both tests one should demand compatible raw and adapted jets, for instance by taking the same primitive class with the extra raw coefficients retained.

For jets already known to be the actual jets of one global normalized class there is a quicker proof. Multiplying that class by the moving test row gives a vector polynomial of degree at most $A+w_R$. Its two zero orders add to at least $d_0+d_\infty=A+w_R+w_K>A+w_R$. Hence it vanishes everywhere. The ratio proof covers the stronger situation of independent local certificates in §3, which need not equal the actual global jets in higher coefficients.

The recovery statement assumes there is a successful extension of the truncated jets. It is a rejection test and a way of extracting the only possible ideal, not a claim that any compatible dimensions imply existence.

## 5. A joint obstruction before solving for any rows

Suppose candidate jets have the correct local Smith data. On a general framed line let $Y_i$ be their $a$-square moment matrices as in (4). For a binary polynomial vector $v$ of rank $a$ and parameter degree $j$, write $v_0,v_\infty$ in the two standard frames of $\mathcal O(j)$. Use the same line and basis at both ends.

**Joint test.** For any $0\le k_i\le d_i+1$ with $k_0+k_\infty>A+j$, the map
$$
H^0(\mathbf P^1,\mathcal O(j))^{a}
\longrightarrow
\bigoplus_{i=0,\infty}
\operatorname{im}(Y_i\bmod u^{k_i}),
\qquad v\longmapsto (Y_i v_i\bmod u^{k_i})_i
\tag{6}
$$
must be injective. In each target take the image on the full truncated free module. The order-zero target is zero.

Indeed (4) identifies the lifted $Y_i$ with the actual normalized moment matrix up to left multiplication by an invertible matrix over the local DVR. The latter two matrices come from a single matrix of sections of $\mathcal O(A)$, up to scalar units. A kernel vector would give a section of $\mathcal O(A+j)^a$ vanishing to total order larger than its degree. This section is identically zero. The generic moment matrix is invertible, so $v=0$.

Several consequences make this check easier to use.

* If the $a$ Smith exponents of multiplication by $g'$ modulo $f$ are $\sigma_{i,l}$, including zeros, the dimensions in (6) force
$$
a(j+1)\le\sum_{i,l}\max(0,k_i-d_i+\sigma_{i,l}).
$$
This only counts dimensions. The two actual kernels must also be in the required relative position.
* For $a=b=n$, take $j=P-1$ and $k_i=d_i$, assuming $P>0$. The target has dimension $r_0+r_\infty=nP$. Thus (6) must be an **isomorphism**. Equivalently the kernel bundle of the two local modifications of $\mathcal O^n$ has splitting $\mathcal O(-P)^n$. This follows by twisting by $P-1$, using its total degree $-nP$ and splitting on the projective line.
* For $A=1$ take $j=0$ and $k_0=k_\infty=1$. The two kernels are the multiples of $H_0|_{L'}$ and $H_\infty|_{L'}$ in binary degree $a-1$. Consequently $\deg\operatorname{lcm}(H_0,H_\infty)\ge a$. More generally, if the kernel modulo each $u^{k_i}$ contains all constant multiples in degree $a-1$ of its initial $H_i$, the same conclusion holds whenever $k_0+k_\infty>A$. This is a conditional obstruction to prolonged stationary contact at both ends.

### A geometric version in equal degrees

For a general disjoint line the total moving intersection on $L'\times\mathbf P^1$ is a finite scheme $T_0\amalg T_\infty$ of lengths $r_0,r_\infty$. In displayed frames its equations have bidegrees $(n,p),(n,q)$. The square test says that **no curve of bidegree $(n-1,P-1)$ contains both endpoint schemes**. Indeed (4) identifies the local kernel modulo $u^{d_i}$ with the image of multiplication by $g'$ in $E$: integrality of $M^{-1}v_i$ is equivalent to that image condition. This is precisely vanishing on $T_i$ for the polynomial of line degree at most $n-1$.

There is a direct check. Twist the two-equation Koszul resolution of the ideal by $(n-1,P-1)$. The first term becomes $\mathcal O(-n-1,-1)$ and the middle terms have first degree $-1$. All are acyclic, so evaluation on the finite scheme is an isomorphism. In unequal displayed degrees the same twist with $a-1$ in place of $n-1$ still gives injectivity by vanishing of $H^0$ of the middle terms and $H^1$ of $\mathcal O(-b-1,-1)$. The merit of (6) is that it tests this position using independent dual jets, without first constructing the two vertical schemes.

### A model showing what lengths forget

On a single line take $n=2e$ and $P=d>0$. Let the two schemes be $(H_0,u^d)$ and $(H_\infty,u^d)$ in their respective charts, with the $H_i$ binary of degree $e$. Each has length $ed$ and $e$ positive exponents all equal to $d$. If the two forms share a root, their least common multiple has degree at most $n-1$. A constant-in-parameter multiple of it gives a kernel vector, so these two ends cannot be the intersection in question.

For coprime forms the two schemes are realized on this product by
$$
F=H_0H_\infty,\qquad G=s^dH_0^2+t^dH_\infty^2.
$$
Here zero is $t=0$. On each component of $F=0$ the other factor is a unit locally, so the prescribed ideals hold, including multiplicities. This illustrates the line test only. It is not a supported quartic construction and makes no claim that linewise choices globalize in $\mathbf P^3$.

## 6. What is left

The exact criterion separates the work. At each end the unknowns include compatible jets of a dualizing class and any excess subresultant coefficient. Across the two ends there is a common linear interpolation problem for the equation coefficients once the class jets are fixed. The scalar and subresultant conditions test one representative of that matched space. The square test can discard candidate jets before that search. Neither a matching of cycle degrees nor the two lists of contact orders establishes the required interpolation.

