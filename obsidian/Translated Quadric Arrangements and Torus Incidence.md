---
tags:
  - stci
  - chow-forms
  - torus-actions
---

# Translated Quadric Arrangements and Torus Incidence

The translated rational quartic has two torus coordinates. Joining-line restrictions of its Chow form recover the two spectral coordinates separately. The full Chow form recovers their pairing and the cycle weights.

## The translate torus and its carrier quadrics

Over an algebraically closed field of characteristic zero, fix coordinates, endpoints $p_0=[1:0:0:0]$, $p_\infty=[0:0:0:1]$, and the family

$$
C_{u,v}=[s^4:s^3t:u\,st^3:v\,t^4],\qquad (u,v)\in T=(\mathbb G_m)^2.
$$

The diagonal stabilizer of $C=C_{1,1}$ has weights $(0,1,3,4)$. Normalizing the $s^3t$ coefficient by reparametrization gives the transverse torus $T$. On the ambient torus, $r=t/s=x_1/x_0$ determines the point of the normalization, and $x_2/x_0=u r^3$, $x_3/x_0=v r^4$ recover the translate. Distinct translates meet only at the two endpoints. The intrinsic automorphisms of the normalization $\mathbb P^1$ are larger than the embedded stabilizer. See [The monomial quartic and its normal bundle](The%20monomial%20quartic%20and%20its%20normal%20bundle.md).

The two spectral coordinates and their inverse are

$$
q=u/v,\qquad h=u^2/v,\qquad u=h/q,\qquad v=h/q^2.
$$

Each $C_{u,v}$ lies on the smooth quadric $Q_q=(x_1x_2=q x_0x_3)$. In the Segre chart $(a,b)=(x_1/x_0,x_2/x_0)$, with $x_3/x_0=ab/q$, the quartic is the graph $(a,b)=(r,u r^3)$. Its projection degrees are $(1,3)$ and its divisor class is $(3,1)$ in that factor order. Many distinct translates share one $Q_q$. Reversing the coordinate frame at $p_\infty$ exchanges the local weights $1$ and $3$ on the two transverse ratios. [Multiplicative to Additive Degeneration](Multiplicative%20to%20Additive%20Degeneration.md) describes the coefficient conic over a fixed $q$, and [Collision Families and Complete Intersection Limits](Collision%20Families%20and%20Complete%20Intersection%20Limits.md) gives the exact reversal and contact of two nearby branches.

On the dense ambient torus the quotient characters are $\xi=x_1x_2/(x_0x_3)$ and $\eta=x_0x_2^2/(x_1^2x_3)$. The values on a translate are $(q,h)$. They form an integral basis of transverse characters. Cutting $Q_q$ by the cubic $x_0x_2^2=h x_1^2x_3$ gives $C_{h/q,h/q^2}$ and the two fixed ruling lines $V(x_0,x_1)$ and $V(x_2,x_3)$. The cubic therefore marks the position within the quadric and leaves boundary components in the projective intersection. [Spectral–Jacobian bridge, §1](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/spectral_jacobian_first_jet_bridge.md)

## Three joining surfaces in the Grassmannian

For a pair of skew coordinate axes $L,L'$, the joining lines give $L\times L'\subset \operatorname{Gr}(2,4)$. Use coordinates $[a:b]$, $[c:d]$ in the indicated order on the axes. The Plücker line bundle restricts to $\mathcal O(1,1)$. The following restrictions are equalities up to nonzero scalar.

| Surface | Axes, in order | Projected ratios $(b/a,d/c)$ | Restricted quartic Chow form |
| --- | --- | --- | --- |
| $S$ | $02$ and $13$ | $(u r^3,v r^3)$ | $bc(bc-qad)^3$ |
| $S_1$ | $01$ and $23$ | $(r,r/q)$ | $b^3c^3(bc-qad)$ |
| $S_2$ | $03$ and $12$ | $(v r^4,u r^2)$ | $ab(bc^2h-ad^2)^2$ |

For example, on $S$ the two plane equations of a join pull back to $s(bs^3-au t^3)$ and $t(ds^3-cv t^3)$. The binary resultant factors into the two endpoint contributions and the cube of $vbc-uad$. The other two rows follow by applying the same multiplication rule to their projected plane equations. The powers $3,1,2$ are the generic degrees onto the non-endpoint correspondences. On $S_2$ the relation is $(d/c)^2=h(b/a)$, and the correspondence retains $r^2$. Generic points of the correspondence on $S$ meet a branch at three simple points in characteristic different from $3$. The displayed identity itself holds as a polynomial identity in all characteristics.

On $S$ and $S_1$ the correspondence $bc=qad$ is the graph of $\phi_q([a:b])=[a:b/q]$ between the marked axes, with common marks $0,\infty$. The convention $\operatorname{cr}(0,\infty;x,y)=x/y$ gives

$$
\operatorname{cr}(0,\infty;\phi_{q_i}(P),\phi_{q_j}(P))=q_j/q_i
$$

for a general $P$ on the first axis. This compares two relative projectivities and is independent of $P$. Pairwise ratios determine the marked $q$-configuration up to common scale. Equal $q$ gives ratio $1$, even when the $h$ values differ. For distinct marked $q_i$, the configurations $(0,\infty,q_1,\ldots,q_m)$ modulo the common $\mathbb G_m$ rescaling sit in $M_{0,m+2}$. The stable-configuration compactification controls these labeled spectral points and their colliding scales. [Kapranov](https://arxiv.org/abs/alg-geom/9210002) · [Giansiracusa–Gillam](https://doi.org/10.3906/mat-1306-17)

If one axis moves until it intersects the other at $P$, keep the axes distinct and take their two Schubert incidence hyperplanes in the Klein quadric. The resulting flat quadric surface specializes to the plane of lines through $P$ and the plane of lines contained in the span of the axes. Their intersection is the pencil through $P$ in that span. The quadric calculation supplies the incidence surface at the boundary. A limiting projectivity graph requires the additional choice of how the axes approach. [Klein quadric, §20.3](https://www.math.uwaterloo.ca/~cgodsil/pdfs/bigGeom.pdf)

In this geometry simple incidence is a reduced local intersection, equivalently a nontangent line at a smooth point of the curve. For example, $x_0=x_1,\ x_2=x_3$ meets $C_{1,1}$ simply and misses $C_{2,1}$. Even a line incident to two translates can be tangent to just one. The tangent to $C_{1,1}$ at $r=1$ passes through $[1:2:4:5]$ and meets $C_{1/2,5/16}$ simply there. Secant and tangent behavior on the full Chow hypersurface is described by the secant congruence for a smooth nonplanar curve in characteristic zero. [Kohn–Nødland–Tripoli](https://arxiv.org/abs/1701.03711)

## Weighted cycles and the information in their restrictions

For $Z=\sum_i n_i[C_{u_i,v_i}]$ of total weight $m$, Chow multiplicativity gives

$$
[R_Z]=\left[\prod_iR_{C_{u_i,v_i}}^{\,n_i}\right],
\qquad
H_Z(A,B)=\prod_i(A-q_iB)^{n_i}
         =A^m-M_1(Z)A^{m-1}B+\cdots.
$$

The full product records the prime incidence divisors of the individual translates and their weights. The restriction to $S$ gives $(bc)^m H_Z(bc,ad)^3$, and $S_1$ gives $(bc)^{3m}H_Z(bc,ad)$, so the latter reads the $q$-polynomial directly. The third restriction similarly reads the $h$-multiset. Recovering the translated cycle from these coordinates requires the pairs $(q_i,h_i)$ with multiplicities. Separate spectra can lose the pairing.

The spectral quotient $\operatorname{Sym}^m(\mathbb P^1)\simeq\mathbb P^m$ parametrizes one binary form. The two-coordinate cycle space is $\operatorname{Sym}^m(T)$. Ordered configurations, allowing repetitions, admit projection to any chosen subset of occurrences. For unordered configurations use the marked decomposition $Z=Z_{\mathrm{keep}}+Z_{\mathrm{omit}}$ in the addition correspondence of symmetric powers. Omitting a marked occurrence divides the product by that factor and changes the first moment by $-q_i$. Whether a subcycle has an actual two-equation realization is a separate condition.

The passage from equations to a Chow cycle forgets the nilpotent and endpoint gluing schemes. [Chow Resultants and Schubert Pencils](Chow%20Resultants%20and%20Schubert%20Pencils.md) gives the cycle certificate for a specified proper pair of equations. [Quartic–Quintic Pairs and Translate Weights](Quartic%E2%80%93Quintic%20Pairs%20and%20Translate%20Weights.md) compares actual equation classes over a fixed arrangement, and [Endpoint Residues and Pair-Dependent Trace](Endpoint%20Residues%20and%20Pair-Dependent%20Trace.md) explains what the moment coefficient means for the weighted differential.

## Point incidence and actual endpoint schemes

For four distinct interior translates over an algebraically closed field, the reduced union is a scheme-theoretic $(4,4)$ CI exactly when the $P_i=[w_i:u_i:v_i]$ are collinear, the $P_i^\vee=[u_i^4:w_i u_i v_i^2:w_i v_i^3]$ are collinear, and the curves have no common quadric. Both configurations retain the parameter within each quadric. Eliminating it between the two line equations gives a binary quartic in the quadric marks with missing first coefficient, so $M_1=0$ on this locus. [Four-curve criterion and defining equations](../research/arguments/torus/arrangement_strata_and_orders.md#2-intrinsic-endpoint-planarity-and-the-four-component-threshold) · [Spectral elimination](../research/arguments/torus/marked_chow_endpoint_incidence.md#3-four-markings-same-ranks-different-realization)

In a repeated arrangement the cycle weights give generic lengths. The actual multiplication and endpoint attachments can vary at fixed full cycle. In an interior moving plane, an actual $(a,b)$ CI cuts a length-$3m$ endpoint scheme and a length-$m$ residual scheme. Their liaison deficiency measures the dimension of the extra forms through the endpoint scheme modulo the forms through the whole plane cut. The two plane families come from the same two global equations. [Fixed-cycle multiplication comparison](../research/arguments/torus/residue_cycle_and_scheme.md#endpoint-slope-cyclicity-can-change-in-the-same-fixed-cycle-family) · [Plane liaison](../research/arguments/torus/chow_endpoint_coordinate_geometry.md#endpoint-recovery-by-plane-liaison)

For a specified pure lift $X$ of that support, use the whole endpoint cut $X\cap V(x_3)$ of length $4m$. Let $C$ be its algebra with the filtration $F_dC$ by ambient plane degree and put $g_d=\dim_k(F_dC/F_{d-1}C)$. The global homogeneous CI criterion is

$$
\chi(\mathcal O_X)=\sum_d(1-d)g_d,\qquad \dim_k\operatorname{Soc}(\operatorname{gr}_F C)=1.
$$

The Euler equality detects arithmetical Cohen–Macaulayness. With that equality, the graded socle tests generation by two equations. A test on one lift can rule out that lift. Ruling out a repeated weighted arrangement requires control of every possible lift. [Filtered endpoint CI criterion](../research/arguments/torus/endpoint_plane_section_ci_test.md#the-finite-algebra-and-the-test)

## Sources

- `Mathematical Research Notes/Chow Forms and Cross-Ratio Geometry.md`, §§1–5. Companion Page, source blocks 1–67
- `Mathematical Research Notes/STCI-context/Pages - STCI crossover source passages.md`, Chow Page and symmetry passages. Geometry and Algebra from Symmetry
- `Mathematical Research Notes/Roadmap - Frame collisions and moduli of configurations.md`, §6 of the roadmap. Symmetry of geometry
- `Mathematical Research Notes/Roadmap - Formal and embedded comparison examples.md`, configurations and separate spectral restrictions. Intrinsic Geometry of STCI
- `research/arguments/torus/spectral_jacobian_first_jet_bridge.md`, §1 on quotient characters and the quadric–cubic cut. [Pinned argument](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/spectral_jacobian_first_jet_bridge.md#1-set-up-and-the-two-intrinsic-quotient-characters)
