# Three translated quartics with the four cubic comparisons

Work over an algebraically closed field of characteristic zero with trivial valuation. Keep the endpoints fixed. For $p=(u,v)$ write
$$
C_p=[s^4:s^3t:u st^3:v t^4],\qquad
q=u/v,\quad \eta=u^2/v,\quad \alpha=v^2/u^3,\quad \beta=v^3/u^4 .
$$
Set $\mathcal D=\{u,\alpha,q,\eta\}$, $e=(1,1)$ and $\delta=(1,-1)$ in the original $(u,v)$ coordinates. The four comparisons exclude exactly the pairs on a common cubic. No quartic conditions are imposed.

**Main result.** The three-label open is hübsch. Its log canonical compactification is singular, and each projection to the two-label log canonical surface has a three-dimensional fiber over $\delta$. One additional blowup of the two-label surface at $\delta$ suffices for simultaneous flatness after compatible subdivisions. Smooth schön models exist for these flat maps. A separate issue persists even on the smooth models. Three pair limits cannot recover the relative rates at which three values of the same character coalesce.

The general tools are cited below. The fan counts and the tests for these four characters are specific to this arrangement.

## 1. The open and the fibers

In ordered labels modulo simultaneous translation put $a=p_2/p_1$, $c=p_3/p_2$, $b=p_3/p_1=ac$. Then
$$
F=\{p\in T:\chi(p)\ne1\ \forall\chi\in\mathcal D\},\qquad
X=\{(a,b,c)\in F^3:b=ac\}.
$$
The joint pair map is a closed immersion here. The intrinsic graph retains the four coordinates of $(a,c)$ and the twelve units $\chi(d)-1$ for $d=a,b,c$. These units give a basis together with the four coordinates by unique factorization of Laurent polynomials. Multiplying the differences by monomials recovers the graph using $u-1,v^2-u^3,u-v,u^2-v$ on each block. The intrinsic torus ranks are 16 upstairs and 6 downstairs. The kernel has rank 10.

For fixed $a\in F$ the fiber is the $b$-torus with the eight levels $\chi(b)=1,\chi(a)$ deleted. The open map is smooth. Write $S$ for the smooth eight-ray surface with rays through
$$
\pm(1,1),\quad\pm(2,3),\quad\pm(1,2),\quad\pm(0,1).
$$
On $S$ the identity arrangement has a quadruple point at $e$ and a double point at $\delta$. The translated copy has these at $a,a\delta$. A mixed triple crossing of the curves must use a vertex of one of the two copies. As $a\in F$, it cannot use $e$ or $a$. Since $q(\delta)=\eta(\delta)=-1$ and $u(\delta)=\alpha(\delta)=1$, the only incidence changes occur at
$$
q(a)=-1\qquad\text{or}\qquad \eta(a)=-1 .
$$
These walls are disjoint inside $F$. On either wall the points $\delta,a\delta$ both become triple crossings. At infinity the two levels of each character meet distinct points of each associated toric boundary component. This is the elementary form of the discriminant calculation in [Pagaria, §8](https://arxiv.org/abs/1710.00409).

Over $F$ the compactified fiber of the log canonical total space is $\operatorname{Bl}_{e,a}S$. Indeed the $a$ block has no active equations, and $b,c$ are independent coordinates on the total space. The graph restricted to the fiber is translation by $a$ between the two copies of $S$, with the two disjoint centers $e,a$ blown up. On the walls this surface is smooth but its induced boundary has the two triple crossings. Blowing up $\delta$ on every pair target as in §4 adds both $\delta,a\delta$ to the centers on this fiber.

## 2. First loss under pairwise reconstruction

Take three distinct translates with equal $q$ and all other comparisons generic. Use
$$
x=q(a)-1,\qquad y=q(b)-1,\qquad q(c)-1=(y-x)/(1+x).
$$
The boundary of the joint pair graph has transverse equation $xy(y-x)=0$. The three independent difference coordinates vanish in codimension two. The graph misses the expected orbit codimension for a tropical compactification.

The intrinsic tropicalization requires the minimum of the three difference weights to occur at least twice. In particular the weights $(1,2,2)$ pass all individual pair tests and the linear condition on the original positions but fail the triple test. The equal positive weights form a compulsory ray. A two-sided perturbation about equal weights would require both minimum and maximum to occur twice, forcing equality. All other weights remain zero under such a perturbation by the tropical lines for each character and its difference.

The blowup of $x=y=0$ records $[x:y]$, with $0,1,\infty$ distinguished. For $x=t,y=\lambda t$ the three pair limits are independent of $\lambda\ne0,1$, whereas $y/x$ is a character on the orbit of the new ray. Thus all intrinsic tropical models retaining these pair maps have more information than the pair limits. The same argument works for any of the four characters. This is a local failure of the orbit dimension condition in [Tevelev, §2](https://arxiv.org/abs/math/0412329).

## 3. The log canonical fan

Here are details to distinguish the smoothness of initial schemes from smoothness of the fan. Use $t=(a,c)$ and write the twelve characters as $t^{m_i}$. Let $v=\nu(t)$, $w_i=\nu(t^{m_i}-1)$, $\ell_i=\langle m_i,v\rangle$ and
$$
I=\{i:\ell_i=0\},\qquad J=\{i\in I:w_i>0\}.
$$
Elsewhere $w_i=\min(0,\ell_i)$. With the determined graph coordinates omitted, the initial scheme is
$$
\{t:t^{m_j}=1\ (j\in J),\ t^{m_i}\ne1\ (i\in I\setminus J)\}
\times(\operatorname{in}_{w_J}L_J\cap\mathbf G_m^J),
\qquad L_J=\operatorname{im}(h\mapsto(\langle m_j,h\rangle)_{j\in J}).
$$
Indeed, near a leading solution $t_0$ take formal logarithms of $t/t_0$. For integral weights the rescaled equations $t^{m_j}=1+s^{w_j}z_j$ become linear after replacing $z_j$ by $s^{-w_j}\log(1+s^{w_j}z_j)$, which agrees with $z_j$ at $s=0$. Splitting off the common kernel gives the claimed product locally after saturation. Rational weights suffice by the Gröbner fan. Each factor is smooth when nonempty, as it is open in a union of disjoint torus cosets or a linear space. Apply [Helm–Katz as stated in Proposition 9.8 of Gubler–Rabinoff–Werner](https://arxiv.org/pdf/1508.01179).

Take the sign fan of the twelve $\ell_i$. On the positive set $J$ use the fan of maximum-weight bases of the active rows with loopless initial matroid $N$. Only keep nonempty initials. These subdivisions agree on faces by basis restriction and contraction when weights reach zero. When the sign face shrinks, newly zero characters cannot lie in the span of the formerly active characters, so cannot exclude a surviving coset identically. The cone dimension is
$$
4-\operatorname{rank}(I)+c(N),
$$
where $c(N)$ counts matroid components. This follows from [Feichtner–Sturmfels, Proposition 2.4](https://arxiv.org/pdf/math/0411260). The connected stabilizer of each initial component has this same dimension. For the first factor, the graph coordinates force the characters in $I$ to be fixed, including those constant on the component. For the second, the diagonal stabilizer has one scalar per component by the nonzero Plücker coordinates. Quotienting out the cone torus leaves no positive-dimensional stabilizer. Thus this fan gives the hübsch model by [Luxton–Qu, Theorems 1.5 and 2.14](https://arxiv.org/pdf/0902.2009). Every intrinsic tropical fan refines it by [Hacking–Keel–Tevelev, Theorem 1.10](https://arxiv.org/pdf/math/0702505).

### Rays and singularities

The sign part gives 72 rays. Among the three oriented edge valuations with sum zero, either one vanishes and the other two are opposite along one kernel (24 rays), or all three are on distinct kernel lines ($4\cdot 6\cdot 2=48$ rays). The lift uses the minimum weights. On the positive part the rays have a common weight on a connected active set, with all position weights zero. There are 35 more rays.

| Active sets on the three pairs, up to permutation | Count |
|---|---:|
| One character on one pair | 12 |
| Four characters at $e$ on one pair | 3 |
| One common character on all three pairs | 4 |
| One $e$ and the same singleton on both other pairs | 12 |
| Two $\delta$ and one $e$ | 3 |
| Three $e$ | 1 |

For completeness, two nonempty blocks alone are independent. Three singletons are dependent only for the same character. With one vertex and two singletons, a dependence across blocks requires identical singleton directions. At $\delta$ the unused vertex row then splits off. Two vertices force the third to be a vertex because $\{e,\delta\}$ is a group. In the two remaining patterns the character triangles link all rows through a four-character block. This proves the count of **107 rays**.

The canonical fan is singular already where all differences take their minimum weights. Write $X=\nu(a),Y=\nu(c)$ in the original lattice. Take the three consecutive sectors
$$
 X\in\langle(1,1),(2,3)\rangle,\qquad
 X+Y\in\langle(2,3),(1,2)\rangle,\qquad
 Y\in\langle(1,2),(0,1)\rangle .
$$
The four-dimensional cone has the six extreme rays, in $(X,Y)$ order,
$$
(0,0,1,2),\ (2,3,0,0),\ (1,1,0,1),\ (2,2,0,1),\
(2,3,0,1),\ (1,1,1,2).
$$
It is nonsimplicial. The graph is locally a torus-valued section over this toric chart near the closed orbit, so the compactified fourfold itself is singular.

## 4. Flatness and the one necessary change downstairs

Let $B=\operatorname{Bl}_e S$ be the smooth hübsch two-label surface. Each projection extends to $B$. Signs are respected, and over $e$ the four active weights are equal except possibly one larger weight, as every triple of forms is a circuit. Over the ordinary double point $\delta$ no comparison of its two positive weights is needed for this target.

Take the triple $(p_1,p_2,p_3)=(e,\delta,e)$. Then $(a,b,c)=(\delta,e,\delta)$. The $u$ and $\alpha$ comparisons vanish on all three pairs, and $q,\eta$ also vanish as differences on the $b$ block. The two character triangles are joined by the four forms in that block. Their common positive weight gives the connected ray of type $(2,4,2)$. The open divisor is the complement of the eight tangent hyperplanes in $\mathbf P^3$. Its image in $B_a$ is just $\delta$. The fiber dimension jumps from two to three. Every intrinsic tropical refinement still has this ray.

**Repair.** Take $B'=\operatorname{Bl}_\delta B$ on each pair and cut the source fan by the pullbacks of the corresponding subdivisions. This compares the two positive heights at every double vertex. There is no deletion of an open locus. By [Luxton–Qu, Theorem 1.5](https://arxiv.org/pdf/0902.2009) these models remain schön. The new exceptional line of $B'$ has two punctures and log degree zero, so $B'$ loses log ampleness.

Here is a check that all three maps are flat. The cuts can connect two independent rows at $\delta$. They add just three rays supported on a single $\delta$ and six of type $(2,1,1)$, with two equal singletons $u$ or $\alpha$ at the other pairs. Indeed, local basis exchange inequalities and the new comparisons are order inequalities. Distinct positive levels can vary independently. A new ray must therefore have equal active heights and be connected after tying the two rows at each double vertex. The enumeration in §3 now includes precisely those nine additional cases.

* A sign ray maps to zero or to a boundary ray in each sign fan. Generic leading coefficients vary freely, so the corresponding divisor never maps to a point.
* An inactive pair block has dominant image for any positive ray in the list with that block inactive. A singleton pair block varies along its whole character level. In the linked cases this follows by varying the other singleton along its level with the vertex fixed.
* At a vertex, the direction maps dominantly to the exceptional line. The active linear space projects onto the tangent plane of that block, since each ratio map is a submersion. The projectivized complement of the hyperplanes therefore has dense image in the direction line.

No boundary divisor maps to a point. The open map is smooth, so a three-dimensional fiber component would have to be just such a divisor. All fibers have dimension two. The source is Cohen–Macaulay because the multiplication map is smooth over a normal toric variety and one can descend along the torus projection. The base is smooth. [Miracle flatness](https://stacks.math.columbia.edu/tag/00R4) proves the assertion. This argument concerns dimension and flatness. It does not require reduced fibers. The maps come from projections of intrinsic tori, so the scheme fibers embed by base change in their ambient toric-map fibers.

### Optional smooth refinement with no new rays

For the sign part, consider the sectors of the oriented vectors $X,Y,-X-Y$. If two sectors are opposite, relabel so two vectors after a sign reversal lie in the same sector. In its unimodular basis prescribe the difference vector in its own sector and the coordinatewise minima of the two vectors. This is an integral linear parametrization by a smooth sector and two nonnegative parameters, since the signs of the coordinates of the difference are fixed. Otherwise the three sector gaps are $3,3,2$ around the eight sectors. Indeed a gap of at least five leaves the vectors in an open half plane, and a gap of four gives opposite sectors. In the lattice basis of the characters $q,\eta$ the sector fan is given by axes and diagonals. Signed permutations and relabeling take all gap patterns $3,3,2$ to the example of §3.

Pull rays in a common order, first those for which one oriented vector vanishes and the other two lie on the $q,\eta$ coordinate axes, then the remaining rays with a vanishing vector, then the others. The six rays displayed in §3, numbered in the order given there, yield simplices $1234,1235,1246$, all of determinant $\pm1$. Each exceptional sector pattern has exactly one ray of each of the first two types. After these pulls there is no choice left. In total the 168 already smooth and 48 nonsimplicial full sign chambers give $168+3\cdot48=312$ smooth full sign chambers.

For the positive part, each cone in its span is given by equalities identifying some heights and inequalities $h_i\ge h_j$ or $h_i\ge0$, by single-element basis exchanges and the cuts. Its primitive extremal generators are zero-one vectors, by decomposition into upper level sets. Pulling triangulations are unimodular by induction on dimension. Each primitive facet equation takes value one on every ray outside that facet. These two triangulations agree on faces and combine on the products since the lift by minimum weights is an integral shear on each sign cone. The resulting smooth schön refinement has the same rays, so the flatness check is unchanged.

## 5. Where quartic surfaces enter

For the endpoint net spanned by $x^4,z^2xy,z^3w$, evaluation on a translate gives $[1:u:v]$. A pair in $F$ determines a unique member through both translates. After normalizing the first label to $e$, a fixed member through it cuts a line in the second position before we restrict to the open. In particular the binomial $x^4-z^3w$ gives $v=1$. Reversal gives $\beta=1$.

A third label gives the two endpoint divisors
$$
 \det(1,u_i,v_i)_{i=1}^3=0,\qquad
 \det(1,\alpha_i,\beta_i)_{i=1}^3=0 .
$$
Here each displayed triple is a row. If arbitrary quartics are allowed, the [project's weight table](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/quartic_three_support_vanishing.md#quartic-weight-spaces) gives precisely the following six tests on $X$. In each row the equation is $\det(1,q_i,f_i)_{i=1}^3=0$.

| Weight | $f$ |
|---:|---|
| 4 | $q^2/\eta$ |
| 6 | $\eta$ |
| 7 | $q/\eta$ |
| 9 | $q\eta$ |
| 10 | $1/\eta$ |
| 12 | $q^2\eta$ |

Indeed rescale each evaluation row by a monomial and permute columns. The central Vandermonde block is nonsingular because the $q_i$ are distinct. The remaining blocks have full column rank by the cubic comparisons. Each $(q,f)$ is a torus basis, so collinearity in that plane is a divisor. All six conditions remain inside the moduli problem.

**Embedded union versus forgetful map.** Let $d$ be the number of the two endpoint determinants that vanish. The reduced union has Hilbert polynomial
$$
12n-11-2d .
$$
At either end the initial independent columns have orders $0,3,4$ in general and $0,3,6$ on collinearity, giving normalization defects 7 and 9. See the [endpoint rank calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/marked_chow_endpoint_incidence.md#2-three-markings-the-cusp-appears-intrinsically).

There is nevertheless a unique limit from the generic-polynomial family over the entire open $X$. In the zero chart write $U=(u_i)$, $V=(v_i)$ and interpolate $V=A+BU+CU^2$ over the base ring $R$. This is regular since the $u_i$ are distinct. Inside $R[x]^3$ the algebra of the total union is
$$
 R[x]\cdot 1\ \oplus\ x^3 R[x]U\ \oplus\ x^4(C,x^2)R[x]U^2 .
$$
In degrees four and five the last summand is generated by $C$ and from degree six onward by 1. Thus it is free over $R$. Specializing to $C=0$ kills the degree-four and degree-five classes in the map to the reduced union, leaving length two embedded at the endpoint. The same calculation applies at infinity with $\alpha,\beta$. The two charts glue off the endpoints, where the translates are disjoint. This proves uniqueness even on the intersection of the two divisors. It only treats the open of distinct cubic comparisons.

