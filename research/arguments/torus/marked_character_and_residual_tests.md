# Marked characters from the equations and residual plane tests

**Scope.** Marked distinct interior translates of the rational quartic, algebraically closed field of characteristic zero, arbitrary positive degrees. All cycle multiplicities refer to a proper pair with entire translated support unless otherwise stated.

A log form on the stable test curve can have any prescribed residues summing to zero. A pair of surfaces has to realize all those residues by a single intersection. This has a visible consequence on a broken fiber. **A coefficient of one surface can fix a weighted sum of the locations of the zeros on different exceptional components.** In §3 it determines the entire character together with the ordinary first moment, even before we choose which curves to double.

There are three levels of control. The trace and the residual plane test apply to every proper pair. The simple coefficient formula applies when one equation is a torus eigenform with a pure middle power, a condition the unweighted support can force. The Jacobian incidence in §5 is an exact test with the equations as variables.

## 1. The first jet couples the exceptional curves

Work over an algebraically closed field of characteristic zero. Use coordinates $[z:x:y:w]$ and distinct projective closures

$$
 C_i=[1:t:u_i t^3:v_i t^4],\qquad
 q_i=u_i/v_i,\quad h_i=1/v_i,\quad u_iv_i\ne0.
$$

The marked test point is $T$. We retain $\tau_i(S)=q_i+S h_i$ and infinity as punctures. Let $K$ be the kernel of the map of intrinsic tori forgetting $T$. For $N\ge2$ the units $T-\tau_i$ modulo base units identify $X^*(K)$ with $\{(r_1,\ldots,r_N,r_\infty)\in\mathbf Z^{N+1}:\sum_i r_i+r_\infty=0\}$. A proper homogeneous CI $Y=V(F_a,G_b)$ whose entire cycle is supported on these curves supplies

$$
 [Y]=\sum_i n_i[C_i],\qquad
 \chi=(n_1,\ldots,n_N,-m),\qquad
 n_i\in\mathbf Z_{>0},\qquad m=\sum n_i=ab/4.
$$

The relative log canonical line is $\mathcal L=\omega_\pi(\Sigma)$ for the actual marked sections $\Sigma$. Its character section is

$$
 \Omega_\chi=\sum_i n_i\,\frac{dT}{T-\tau_i(S)}.
$$

This is the residue description of the extra cotangent line in [Keel–Tevelev, Lemmas 2.3 and 2.5](https://arxiv.org/pdf/math/0507093). Wedge with a pulled-back base log volume form gives the corresponding absolute determinant section. On the component with $s$ special points there are $s-2$ zeros counted with multiplicity. The node residues are nonzero signed sums of positive weights. Thus the total $N-1$ is automatic.

In the chosen frame, with $X=1/T$, put $A=\sum n_iq_i$ and $B=\sum n_i h_i$. At infinity on a smooth fiber,

$$
 \Omega_\chi=-\left(m+(A+SB)X+O(X^2)\right)\frac{dX}{X}. \tag{1}
$$

On the fiber over $S=0$ group the labels by $I_c=\{i:q_i=c\}$ and let $m_c=\sum_{I_c}n_i$. On the exceptional component over $c$ use $\xi=(T-c)/S$. Let $Z_c$ be the multiset of its log zeros. For a singleton use the empty multiset. In this coordinate the differential has numerator

$$
 \sum_{i\in I_c} n_i\prod_{j\in I_c\setminus\{i\}}(\xi-h_j)
 = m_c\prod_{\zeta\in Z_c}(\xi-\zeta).
$$

Comparison of the next coefficient, with the singleton case immediate, gives

$$
 \boxed{\displaystyle
 \sum_c m_c\left(\sum_{i\in I_c}h_i-\sum_{\zeta\in Z_c}\zeta\right)=B.} \tag{2}
$$

In fact evaluating at each pole recovers $n_i/m_c$ as
$\prod_{\zeta\in Z_c}(h_i-\zeta)/\prod_{j\in I_c\setminus\{i\}}(h_i-h_j)$.
The main component gives the analogous formula for $m_c/m$ using the distinct $c$'s. If all labels collide, use $m_c=m$ on the surviving component. This explains why the stable zero divisor with the marks and total mass remembers the integral character. On a smooth fiber the analogue of (2) is
$\sum_{\zeta\in Z_S}\zeta=\sum_i\tau_i(S)-(A+SB)/m$.

**What fixes the right side?** Put $R=k[z,w]$ and $E=k[z,x,y,w]/(F,G)$. Every translate misses $z=w=0$. Thus $E$ is graded free of rank $ab$ over $R$ by the regular sequence and Hilbert series. The traces satisfy

$$
 \operatorname{Tr}_{E/R}(xy)=4Azw,\qquad
 \operatorname{Tr}_{E/R}(x^4)=4Bz^3w. \tag{3}
$$

Over $k(z,w)$ each reduced component gives the degree-four extension $x^4=h_i z^3w$, $xy=q_i zw$. A composition series of its local algebra repeats the field trace $n_i$ times. This needs no assumption on the shape of the nilpotents. In particular the coefficient on the right of (2) is already determined by reducing the two equations modulo $(z^4,w^2)$, since the trace commutes with base change. Thus the weighted sum of exceptional zeros is compared with a coefficient of the same pair. For the general trace identities see [residue moments](residue_moments_and_joint_spectrum.md).

## 2. When one equation fixes the jet

Suppose all monomials of the degree-$a$ equation have the same weight for $(0,1,3,4)$ and the coefficient of $x^a$ is normalized to one. Write

$$
 F=x^a+c z^2 y x^{a-3}+d z^3w x^{a-4}+\text{terms divisible by }z^4.
$$

Absent coefficients are zero. For **every** homogeneous mate of degree $b$ giving an entire translated cycle,

$$
 \boxed{\displaystyle A=0,\quad B=-bd,\quad
 \frac1m\sum_i n_i\tau_i(S)=-\frac{4d}{a}S.} \tag{4}
$$

Thus in this frame the barycenter of the poles with their CI weights moves independently of the choice and degree of the mate. This is an algebraic first moment, with no metric on the markings. Reversal interchanges $z,w$ and $x,y$, using $h_i^-=q_i^4/h_i$ and the corresponding coefficient of the opposite equation when available.

The $A=0$ assertion and the reduction to eigenpairs are in the project's [first-moment theorem](chow_arrangement_moments.md). Here is the computation of $B$. First take a mate of weight $3b$ normalized at $y^b$. It is $y^b$ modulo $w^2$. The weights allow only the indicated terms of $F$ modulo $z^4$. Over $R/(z^4,w^2)$ first adjoin $y$ with $y^b=0$, then $x$ with the monic equation $F$. Newton's fourth power sum in $x$ is $-4d z^3w$. Taking the trace through the $y$ algebra multiplies by $b$. Equation (3) gives (4). Modulo $(z^2,w^2)$ the two equations are $x^a,y^b$, which also proves the first equality by the trace of $xy$.

For completeness factor $F$ into irreducible eigenforms with powers, normalized at their pure $x$ terms. For each factor $D$ the radical of the mate in the domain $k[z,x,y,w]/(D)$ is weight-homogeneous, because its support is a union of the translates. A nonzero weight part of the mate has a power divisible by the mate in this domain. The difference of the largest and smallest occurring weights adds under products in a graded domain. Thus the mate has just one weight modulo $D$. The missed $y$-vertex forces this weight to be $3b$. The same weight part of $G$ therefore works on every factor. Cartier intersection is additive with the factor powers, as is the coefficient $d$ since the first correction in each factor is divisible by $z^2$. This proves (4) even for a non-eigen mate.

There is a geometric way to recognize when to use this. If the reduced union has only one degree-$a$ equation up to scale, its line is invariant. In particular, an irreducible degree-$a$ surface through the $N$ translates is forced as soon as $4N>a^2$, by Bézout. For such an irreducible equation the domain argument forces it to be nonzero at one middle vertex, since otherwise its mate would require two distinct weights there. Reverse the coordinates if necessary. We do not assume that an arbitrary repeated arrangement has an eigenform generator.

**An exact linear system when $F$ is fixed.** On the open torus write $x=t,y=ut^3,w=vt^4,z=1$. Suppose $F$ is irreducible as above, so that $F=t^af(u,v)$ cuts an integral quotient curve $D$ in $(\mathbf G_m)^2$. Put

$$
 U=v^2/u^3,\qquad V=v^3/u^4.
$$

The allowable characters for this $F$ are exactly the vanishing orders on the normalization of $D$, summed over branches at each mark, of a nonzero restriction

$$
 g(U,V)\in\left\langle U^iV^j:\ i,j\ge0,\ 3i+4j\le b\right\rangle,
 \qquad \sum_i n_i=ab/4. \tag{5}
$$

Indeed, a normalized opposite equation is $y^b g(xw^2/y^3,zw^3/y^4)$. Local intersection lengths on the quotient curve are the sums of the branch orders. This follows by comparing multiplication by $g$ on its local ring and on the normalization, whose quotient has finite length. Conversely, clearing denominators gives a homogeneous mate. An irreducible $F$ here meets the open torus, so a nonzero restriction guarantees proper intersection, and the displayed total exhausts Bézout, leaving no boundary component. For a proposed vector distribute the orders among branches, impose vanishing to at least those orders by linear equations, and discard the subspace restricting identically to zero. This gives a criterion entirely on the quotient curve.

## 3. A character forced by ten unweighted labels

Take the ten distinct roots of

$$
 L(u)=(u^2+2)(2u^2+1)(12u^6+27u^4+22u^2+6)
$$

and mark $(u,v)=(u,1+u^2)$ at each root. Consider total mass $12$. These ten translates lie on

$$
 F=x^6+z^4 y^2-z^3 x^2 w.
$$

It is irreducible by primitivity and linearity in $w$. The union has degree $40>36$, hence no equation of degree below six and only this sextic up to scale. Since $ab=48$, the degrees must be $(6,8)$ up to order. Thus (4) gives $A=0$, $B=8$ for any realization.

On the unweighted set, $\sum q_i=0$ by symmetry and $\sum h_i=10$. For the latter, the monic polynomial of the ten $h_i$, including coincidences, is
$(H-2)^2(H+1)^2(H^3-4H^2+9H-12)^2$ by substitution. There are exactly two units of mass left after giving every label one. Allow them to land at the same label. Their coordinates must satisfy

$$
 q'+q''=0,\qquad h'+h''=-2,\qquad q^2=h(1-h).
$$

Consequently $(h'-h'')(1-h'-h'')=0$, so $h'=h''=-1$. As $q\ne0$ the two labels must be distinct. **The only character doubles both labels with $u^2=-2$ and leaves the other eight simple.** Its last entry is $-12$.

This character occurs. Take

$$
 G=y^8+16x^2 y^2 w^4+2zy^4w^3+24z^2w^6.
$$

On $F$ in torus coordinates the restriction is $t^{24}(u^2+2)L(u)$. Its orders give the asserted multiplicities, and all $48$ degrees are accounted for. This example was selected to have two simultaneous collisions.

**What the ordinary spectrum misses.** The spectral polynomial on $S=0$ is

$$
 P(T)=(T^2+2)^3(T^6-6T^4-6T^2+72).
$$

Over each of the two roots of $c^2=-2$, the two slopes are $-1,2$ and the total residue is three. The actual residues are $(2,1)$, so the differential on each tail is

$$
 \left(\frac{2}{\xi+1}+\frac{1}{\xi-2}\right)d\xi
 =\frac{3(\xi-1)}{(\xi+1)(\xi-2)}\,d\xi.
$$

Swapping the residues on one tail changes its zero from $1$ to $0$. Every ordinary pole, residue and zero of $d\log P$ stays fixed. The other six labels contribute $8$ to $B$. Formula (2) gives

$$
 8+3(1-\zeta_+)+3(1-\zeta_-)=8.
$$

Thus $\zeta_++\zeta_-=2$. Each zero can only be $0$ or $1$ by integrality, and both must be $1$. This also excludes switching both tails. The nine zeros on this stable fiber split into seven on the main component and one on each tail.

## 4. A restriction from the unweighted marks for arbitrary pairs

No symmetry of the two equations is needed here. Cut $Y$ by $w=z$ and dehomogenize to $w=z=1$. This misses the shared endpoints, meets each translate transversely and gives the quartet

$$
 R_i=\{x^4=h_i,\ xy=q_i\}.
$$

Each of its four points has length $n_i$ in the plane CI $D_0$, by intersection with the fundamental cycle. Let $R_0=\bigcup R_i$ be the reduced plane section. The scheme $Z$ residual to $R_0$ in $D_0$ has local lengths $n_i-1$, since taking the ideal quotient removes the one-dimensional socle at each point. Put $e=a+b-2$ and let $h$ denote the first difference of the projective Hilbert function, extended by zero. The residual formula is

$$
 \boxed{h_Z(j)=h_{a,b}(j)-h_{R_0}(e-j)},\qquad
 \sum_j h_{a,b}(j)t^j=(1+\cdots+t^{a-1})(1+\cdots+t^{b-1}). \tag{6}
$$

In particular the entire $h$-vector of the residual is fixed **before the multiplicities are chosen**.

The input is classical Gorenstein duality, as in [Trung–Valla, Theorem 1.1](https://archive.mpim-bonn.mpg.de/id/eprint/3773/1/preprint_1993_71.pdf). Here is a filtered proof that includes shared support. In the affine algebra $C$ of $D_0$, let $C_j$ be the forms of degree at most $j$. Its associated graded is the binary CI of the two highest forms, since the plane section avoids infinity. A functional $\lambda$ with kernel $C_{e-1}$ gives a perfect pairing by the graded socle pairing. Thus $C_j^\perp=C_{e-1-j}$. For the ideal $I$ defining $R_0$ in $C$, its annihilator is $I^\perp$. The dimension of $I^\perp\cap C_j$ is the codimension of $I+C_{e-1-j}$ in $C$. Taking first differences proves (6) for $C/I^\perp$.

For a proposed character put $r_i=n_i-1$. Let $R_+$ be the union of the quartets with $r_i>0$ and let $R_{\rm fat}$ impose the ordinary plane point powers $\mathfrak m_p^{r_i}$ on these quartets. Then

$$
 h_{R_+}(j)\le h_{a,b}(j)-h_{R_0}(e-j)\le h_{R_{\rm fat}}(j). \tag{7}
$$

Indeed $R_+\subseteq Z\subseteq R_{\rm fat}$ by the local length bound. Taking the quotient by the same linear form avoiding all points preserves the surjections and gives the termwise inequalities. The same argument removes one layer from any chosen subset of labels, with $r_i=n_i$ on the unchosen ones and the chosen reduced quartets in place of $R_0$ in (6). Neither a curvilinear structure nor any Cohen–Macaulay assumption on the reduced space curve enters this test.

**Conic consequence.** Suppose $a,b\ge3$ and there is some repetition. Every quartet spans the plane, so $h_Z(0)=1$, $h_Z(1)=2$. The vector space dimension of conics through $Z$ is exactly $h_{R_0}(e-2)$. If this is positive and at least two labels repeat, all repeated labels have a common $q$ or all have a common $\eta=q^2/h=u^2/v$.

Indeed, evaluation on one quartet gives the pencil
$\langle xy-q_i,\ y^2-\eta_i x^2\rangle$
in the affine chart. The four independent functions $1,x,y,x^2$ on the quartet prove equality. A common conic with nonzero $xy$ coefficient forces the same $q$ at every repeated label. A common conic with nonzero $y^2$ coefficient forces the same $\eta$. Both equalities together determine the label. In the second case the repeated labels lie on $h=q^2/\eta$ in the moving pencil coordinates. In the first case all extra mass lies over a single pole on $S=0$.

For §3 the unweighted $h$-vector is
$(1,2,3,4,5,6,6,6,4,2,1)$, giving residual $(1,2,2,2,1)$. The actual doubled labels share $\eta=2$. Switching just one tail gives two repeated labels with distinct $q$ and distinct $\eta$. This violates the conic condition alone. Switching both tails passes that conic test, and (2)–(4) still exclude it.

## Exact incidence on the Jacobian span

Keep $E,R,e$ as above and put $J=F_xG_y-F_yG_x\in E_e$. Bars denote reduction modulo $(z,w)$, where $\bar J$ spans the binary socle in degree $e$. Start with a pair missing $z=w=0$ and a list of distinct proposed pairs $(q_i,h_i)\in(k^\times)^2$ with positive integral $n_i$ summing to $m=ab/4$.

**Criterion.** The pair realizes precisely that marked character if and only if there are classes $J_i\in E_e$ with

$$
 \begin{gathered}
 \sum_i J_i=J,\qquad m\bar J_i=n_i\bar J,\\
 (xy-q_i zw)J_i=0,\qquad
 (x^4-h_i z^3w)J_i=0.
 \end{gathered} \tag{8}
$$

For fixed equations this is linear algebra in ambient degrees at most $a+b+2$. Allowing the coefficients of $F,G$ to vary, (8) defines an incidence over the marked configuration space on the open where their binary restrictions have no common projective root. Its image specifies exactly the realizable locus for that character. Projection is an existential condition, and taking the closure could add limits.

**Proof.** Finite CI duality gives a perfect homogeneous residue pairing with functional $\lambda:E\to R$ of degree $-e$ satisfying
$\lambda(J f)=\operatorname{Tr}_{E/R}(f)$. See [Stacks, Lemma 49.12.4](https://stacks.math.columbia.edu/tag/0BWH) and [Proposition 49.13.2](https://stacks.math.columbia.edu/tag/0FKD) for the Jacobian, trace and base change. The grading follows from the two equation degrees and $dx\wedge dy$.

For an actual arrangement let $J_i$ represent the $R$-linear functional sending $f$ to $n_i$ times its field trace on the $i$th reduced component. This trace is integral over $R$ and belongs to its fraction field, hence lies in $R$. It preserves degree, so $J_i$ is in degree $e$. Both displayed binomials kill the functional, and summing gives $J$. Finally $\lambda(J_i)=4n_i$ and $\lambda(J)=ab$, proving the assertion about the central fiber.

Conversely work over $k(z,w)$. On a local Artin factor the Jacobian is nonzero, since its trace functional on the unit of that factor is its positive dimension in characteristic zero. Some $J_i$ is nonzero there. Each of its two binomials must vanish in the residue field, since otherwise it acts as a unit. The equations determine the degree-four field of the translate with $u_i=q_i/h_i,\ v_i=1/h_i$ by Eisenstein at $w$. Distinct pairs cannot both act on the same factor. Hence $J_i$ is exactly the Jacobian on its factor and zero on all others. Every label occurs because its central reduction is nonzero and $E$ is free over $R$. The central trace now gives the specified multiplicities. There are no vertical components by freeness and purity.

**Starting from the equations alone.** One can recover the labels as well. Starting with $J$, repeatedly close its $k$-span in $E_e$ under

$$
 Q(v)=\frac{xy\,v}{zw},\qquad H(v)=\frac{x^4 v}{z^3w}.
$$

Test division in $E_e$ by linear equations. A failure or a singular resulting operator excludes entire translated support in the torus. For translated support, interpolation in the distinct joint eigenvalues shows that the resulting space is $W=\bigoplus_i kJ_i$. Conversely if closure succeeds with invertible operators, their characteristic polynomials annihilate $J$ over the fraction field. On each reduced factor $Q,H$ must take nonzero values in $k$, which proves translated support as in (8). The process terminates by finite dimension. Decompose $J$ into its joint eigenlines and read off the weights from (8).

**The hyperplane of zeros.** Let $\ell(v)$ be defined by $\bar v=\ell(v)\bar J$ on $W$. On a smooth test fiber, the projective point

$$
 \left[\sum_i\frac{J_i}{T-\tau_i(S)}\right]\in\mathbf P(W)
$$

lies on $\mathbf P(\ker\ell)$ exactly at the log zeros. On a tail replace the sum by $\sum_{I_c}J_i/(\xi-h_i)$, obtained by rescaling by $S$ before taking the limit. In fact

$$
 \ker\ell=W\cap zw E_{a+b-4}.
$$

To see this, pair $v=\sum b_i J_i$ against monomials in $x,y$ over $R$. The trace on a quartet vanishes unless the two exponents agree modulo four. In positive degree every surviving trace is divisible by $zw$, by $xy=q_i zw$, $x^4=h_i z^3w$, $y^4=(q_i^4/h_i)zw^3$. The constant trace is $4\sum b_i n_i$, zero exactly on $\ker\ell$. Perfect duality proves the equality. Thus the residues define the hyperplane where a single homogeneous Jacobian combination becomes divisible by $zw$ on the full CI. Its quotient has adjunction degree $a+b-4$.

The [endpoint determinant triples](endpoint_determinant_triples.md) express the same \(zw\)-divisible trace combination in the three coefficient directions. Their higher divisibility and simultaneous endpoint conditions concern the actual source and are not replaced by this compression.

There is a finer distinction on the plane of §4. For a nonpole $T$ on the original pencil take the Jacobian combination with coefficients $1/(T-q_i)$. On a tail over $c$ take $1/(\xi-h_i)$ on $I_c$ and zero elsewhere. Their minimum representative degrees in $C$ are

| Point on the stable fiber at $S=0$ | Degree |
|---|---:|
| Away from poles and zeros in either finite chart | $e$ |
| Ordinary log zero | $e-2$ |
| Exceptional log zero | $e-4$ |

Indeed the least degree of a test polynomial pairing nontrivially with a class of minimum degree $j$ is $e-j$, by the filtered pairing. The quartet trace kills odd degrees. At an ordinary zero the constant pairing vanishes and the $xy$ pairing is $-4m$. At an exceptional zero the $xy$ pairing vanishes because $q$ is constant on the group, and the $x^4$ pairing is $-4m_c$. Here the residue pairing in §4 can be taken to be the specialization of the homogeneous one, by base change and its degree. This explains geometrically why the exceptional zeros give a deeper drop. For example the minimal degrees are $12$, $10$ and $8$, respectively. The [exact replay](../../computations/verify_STCI_characters.py) verifies these directly in the full plane CI algebra over $\mathbf Q(\sqrt{-2})$.


### The logarithmic zero divisor as a compression of the actual adjoint space

The weighted Cauchy-transform compression is established in
[Borcea, Lemma 3 and Theorem 2](https://arxiv.org/abs/math/0601519).
In the notation of (8), set \(P=1-J\ell\) (projection along \(J\)), \(V=\ker\ell\), and
\(D(S)=Q+SH\) on \(W=\bigoplus kJ_i\). Thus \(Q,H\) act by the
joint eigenvalues \(q_i,h_i\) and \(\ell(J_i)=n_i/m\).
The Cramer cofactor identity in the decomposition \(W=V\oplus kJ\)
gives
\[
 \det(T-PD(S)|_V)=\det(T-D(S))\ell((T-D(S))^{-1}J)
 =\sum_i(n_i/m)\prod_{j\ne i}(T-q_j-Sh_j).
\]
At a nonpole zero the resolvent vector lies in \(V=W\cap zw E_{e-2}\)
and spans the compressed eigenspace: \((T-D)v=J\), so projecting
gives \((T-PD)v=0\); conversely this relation makes
\((T-D)v\) a multiple of \(J\).

For each spectral cluster \(I_c\), let \(V_c\) be its supported
zero-sum subspace and \(J_c=\sum_{i\in I_c}J_i\). The decomposition
of \(V\) into the \(V_c\)'s and the zero-sum subspace on the span
of the \(J_c\)'s is invariant under \(PD(0)\). The cluster block
is \(c\,1_{V_c}\). The determinant of the remaining compressed
operator does not vanish at \(c\): the grouped formula gives
\((m_c/m)\prod_{d\ne c}(c-d)\ne0\).
Thus for \(|I_c|\ge2\) the eigenvalue \(c\) is semisimple of multiplicity
\(|I_c|-1\); a singleton contributes no such block. Substitution \(T=c+S\xi\) and invertible-block
Schur complement give the leading characteristic polynomial in
the cluster as that of \(P_cH|_{V_c}\), where \(P_c\) subtracts
\(J_c\) times the normalized cluster residue. It is precisely the
weighted numerator of the tail differential divided by \(m_c\) in
[the stable test curve](marked_pencil_test_curves.md).
This is a comparison of limiting eigenvalues, counted with
multiplicity; higher-order splitting need not be simple.
It acts on actual adjoints via \(V=W\cap zw E_{e-2}\), but every
matrix in it depends only on the cycle and frame. It forgets
nilpotent multiplication in the full CI. With one label, \(V=0\).

## Scope and remaining gap

The project already has [finite normal-jet tests](../residuals/finite_normal_jets.md), [Jacobian support recognition](full_translated_support_compatibility.md) and [joint trace moments](residue_moments_and_joint_spectrum.md). The deductions here put the character, the residual Hilbert function and the exceptional zeros on the same marked space. No priority claim is intended.

The [apolar rank criterion](marked_apolar_realization.md) is a cycle-first construction; (8) here is an equation-first reading of weighted incidence, not a replacement for that criterion. Equation (4) cannot be imposed on every pair. The [quartic–quintic example](orbit_endpoint_examples.md#the-quartic-and-quintic) has $A=3-2=1$. The residual inequalities alone have no asserted converse. What remains open is an explicit intrinsic description or nonemptiness decision for the marked realization locus. The existing cycle-first apolar rank locus already gives a bounded equation-free finite criterion; (8) does not decide its nonemptiness. In particular for a singleton the two-puncture log line has degree zero. These tests do not prove that a second translate must occur.

For the actual whole translated arrangement, the [weighted endpoint cutoff](weighted_endpoint_conductor_cutoffs.md#multiplicity-and-stable-log-zero-cutoffs) bounds each generic multiplicity when the selected coefficient differentials span the cotangent space. Applied to the stable count above, it yields a lower bound on the number of ordinary and exceptional log zeros, without an assumed list of distinct marks.

The [weighted Jacobian endpoint cut](embedded_jacobian_endpoint_cuts.md#3-the-log-normal-determinant-as-a-degeneracy-scheme-in-projective-space) realizes the same log zero divisor as the Fitting scheme of each actual endpoint-plane cut.

The [homogeneous adjoint lifts](logarithmic_adjoint_lifting.md) retain the actual net multiplication, normalized first-order lift and whole-pencil identity, rather than just the compression determinant.
