# Hübsch marked arrangements and the relative logarithmic determinant

*STCI research note · Algebraically closed field of characteristic zero · Ordered labels*

The torus acting on a stable test curve is the kernel of the map of intrinsic tori. Its character lattice is the residue lattice. A cycle gives one character in this lattice, and the relative logarithmic derivative of that character cuts out the zero divisor we have been counting.

There are three different objects in the construction. The moving markings give a map to a moduli space. The new **test point** varies in the fiber of a universal curve. The original quartics in $\mathbf P^3$ supply the markings and the cycle weights. The stable curve in the toric fiber is the parameter curve of the test point.

## 1. Established inputs

Write $\mathbb T_U$ for the intrinsic torus of a very affine variety $U$, with character lattice $\mathcal O^*(U)/k^*$. Choices of origins change the embeddings by translation. Write $M_r=M_{0,r}$, $\bar M_r=\overline M_{0,r}$ and $X_r$ for the toric variety of the log canonical fan of $M_r$.

* [Hacking–Keel–Tevelev, *Stable pair, tropical, and log canonical compactifications of moduli spaces of del Pezzo surfaces*](https://arxiv.org/pdf/math/0702505), Theorems 1.11, 1.12, 1.16, 1.18 and 10.17, Proposition 10.15. For the type-$D$ case (and the elementary three-mark base), $M_r$ is hübsch, and $\bar M_{r+1}\to\bar M_r$ is the flat log smooth universal family of stable pointed rational curves. The ambient toric map $X_{r+1}\to X_r$ is flat with reduced stable toric fibers. The curves are transverse to their toric strata. The kernel multiplication statement uses flatness with reduced fibers of the toric map, smooth toric target, smooth multiplication for both compactifications, and log smoothness of the map between them. The stable three-point case is elementary.
* [Keel–Tevelev, *Equations for $\overline M_{0,n}$*](https://arxiv.org/pdf/math/0507093), §2, in particular Lemmas 2.3 and 2.5 and Corollaries 2.6–2.7. The cotangent line of the extra label is $\psi_*=\omega_\pi(\Sigma)$, where $\Sigma$ is the sum of the old sections. Residues trivialize its direct image. Wedge product identifies the absolute log canonical line with the base log canonical line tensored, after pullback, with $\psi_*$. The latter is globally generated.
* [Luxton–Qu, *On Tropical Compactifications*](https://arxiv.org/pdf/0902.2009), Definitions 2.9–2.10 and Lemma 2.13. A schön compactification that is the log canonical model gives hübschness. For a toroidal compactification with the reduced boundary this requires ampleness of $K+\Delta$ in addition to the smooth multiplication condition.

The question for the quartic pencils is whether these conclusions survive when the moduli of positions is replaced by our particular parameter space. A restriction to an arbitrary subvariety need not preserve a schön embedding. There is a useful direction in which the construction does work.

The December 23 symmetric-compactification chat proposed the ambient
fiber product $Y=\bar M_5\times_{\bar M_4}\bar M_5$ and the
simultaneous two-forgetful map $\bar M_6\to Y$. The degeneration of
two universals over the same nodal four-pointed curve is an existing
construction: [Keel, §1](https://www.math.colostate.edu/~renzo/teaching/Moduli16/keel.pdf)
describes Knudsen's stabilization of the universal-curve self-product
(adding the diagonal as a section) as well as an alternative blowup
construction. The two independent probes in the product may coincide;
$M_{0,6}$ requires six distinct marks, and the stable compactification
records their collision positions by stabilization. In particular the
node-times-node local model $xy=s=uv$ of the self-product is not smooth.
The excerpt reported three such nodes, four divisorial modifications
and three small resolutions, and also a symmetric toric alternative
blowing up four coordinate points and four row/column lines in $\mathbf P^3$.
These latter comparison details and the maps from our two quartic
nets into the common four-pointed base were not recovered with proofs.
The abstract universal-curve stabilization is standard; the exact
STCI graph, its boundary incidences and its equality with a chosen
quotient blowup remain to be checked.

## 2. Pulling back the test curve

**Base change claim.** Let $B$ be a smooth irreducible very affine variety with a hübsch compactification $\bar B\subset X_B$ in its intrinsic torus. Let $f:B\to M_r$, $r\ge3$, be a regular classifying map. Then
$$
 E=B\times_{M_r}M_{r+1},\qquad
 \bar E=\bar B\times_{\bar M_r}\bar M_{r+1}
$$
give a hübsch open and its log canonical compactification. The projection $\pi:\bar E\to\bar B$ is log smooth with the reduced boundary log structures. The ambient variety may be taken to be
$$
 X_E=X_B\times_{X_r}X_{r+1}.
$$
This claim uses the genus-zero universal curve. It makes no general assertion that arbitrary fiber products of hübsch varieties are hübsch.

### Extension and intrinsic tori

Every regular map of very affine varieties acts on units, hence extends to a homomorphism of intrinsic tori up to translation. Its tropical linear map sends the support of the source fan into the target support. The type-$D$ fan is convexly disjoint by HKT Theorem 1.16. Thus the convex image of each cone lies in a single target cone. This gives the toric extension $X_B\to X_r$ and the extension $\bar B\to\bar M_r$. Dominance of $f$ is unnecessary. For a curve base it suffices to check one ray at a time.

Normalize three sections to $0,1,\infty$ and write $z_i$ for the $r-1$ finite sections. On $E$ the coordinate $T$ avoids them. Its units modulo base units are freely generated by $T-z_i$. Indeed over the function field of $B$ this follows by unique factorization in $k(B)[T]$. After division by these generators a remaining rational function of the base is a unit there, by faithfully flat descent along $E\to B$. The same computation applies on $M_{r+1}\to M_r$. Consequently
$$
 \mathbb T_E=\mathbb T_B\times_{\mathbb T_{M_r}}\mathbb T_{M_{r+1}},
 \qquad
 K=\ker(\mathbb T_E\to\mathbb T_B)\simeq\mathbf G_m^{r-1}.
$$
Intrinsically,
$$
 X^*(K)=\left\{(a_1,\ldots,a_r)\in\mathbf Z^r\ \middle|\ \sum a_i=0\right\}.
$$
These are divisors of rational functions supported at the punctures on a smooth rational fiber. $E$ is very affine, for instance by the displayed units and the closed embedding of $B$ in its torus.

### The ambient fiber product and smooth multiplication

In boundary parameters the universal toric forgetful map is locally a projection or has a single node equation $xy=s$, up to torus factors. This follows from the stable-tree fan. Deleting a leaf can leave the old edge lengths alone, drop a pendant parameter, or add two lengths to give one old edge length. The corresponding maps of monoids are primitive.

After toric base change the node chart has $xy=\chi^a$ up to a unit on a normal toric chart. This is normal. Indeed the monomials in the chart with ring $R[x,y]/(xy-\chi^a)$ can be written using $x$ and $y=\chi^a x^{-1}$. For $x$-exponent $j\ge0$ their coefficient exponent belongs to the saturated monoid of $R$. For $j<0$ it belongs to $(-j)a$ plus that monoid. This monoid is saturated. Thus the fiber product is toric with the indicated dense torus. Flatness and reduced fibers come from the universal toric map. On the curve the same charts give the stable log smooth family, including in the presence of higher boundary contact. Its total space can be singular.

For the universal family the map
$$
 K\times\bar M_{r+1}\longrightarrow\bar M_r\times_{X_r}X_{r+1}
$$
is smooth by HKT Proposition 10.15. It is onto. Over a fixed tree the toric orbits correspond to placing the extra point on a component away from its special points, at a node, or at a marking. Every placement occurs, and the kernel acts transitively on each corresponding orbit. Base change gives the smooth surjection
$$
 K\times\bar E\longrightarrow\bar B\times_{X_B}X_E .
$$
Choose a splitting of $\mathbb T_E\to\mathbb T_B$. Acting next by $\mathbb T_B$ is, after translating the second coordinate by this splitting, the base change of the smooth surjection $\mathbb T_B\times\bar B\to X_B$. The composite is multiplication $\mathbb T_E\times\bar E\to X_E$. Since $\bar E$ is proper, is closed in $X_E$, and has dense open $E$, this proves schönness.

### The determinant supplies ampleness

Let $\Delta_E,\Delta_B$ be the reduced boundaries. With the toroidal log structures there is an exact sequence
$$
 0\to\pi^*\Omega^1_{\bar B}(\log\Delta_B)
 \to\Omega^1_{\bar E}(\log\Delta_E)
 \to\Omega^1_{\bar E/\bar B,\log}\to0 .
$$
The last term is a line bundle $\mathcal L=\omega_\pi(\Sigma)$, the pullback of $\psi_*$. At a node its logarithmic generator is $d\log x=-d\log y$ relatively. Taking determinants gives
$$
 \boxed{\omega_{\bar E}(\Delta_E)
   \simeq \pi^*\omega_{\bar B}(\Delta_B)\otimes\mathcal L.}
$$
Here $\Omega^1(\log)$ denotes log differentials even on singular toroidal charts. On a stable component with $s$ special points, counting branches of nodes and markings, the degree of $\mathcal L$ is $s-2>0$. The map formed by $\pi$ and the globally generated $\psi_*$ system is proper and finite on every fiber, hence finite onto its image in $\bar B\times\mathbf P^{r-2}$. Pulling back the external product of the ample base log canonical line and $\mathcal O(1)$ proves ampleness. This finishes the base change argument.

A nodal fiber is a stable pair in a broken toric variety. The map $K\times C_b\to (X_E)_b$ is smooth and onto, and $\omega_{C_b}(\Sigma_b)$ is ample. This is the relative form of the properties in the question. The toric fiber may have several open $K$-orbits. In the usual single-torus terminology, each normalized component punctured at all its special points is hübsch in its own intrinsic torus of rank $s-1$. There is no single dense torus orbit on a reducible toric fiber. The nodal curve is described by the relative properties above.

## 3. Two explicit models for the quartics

The [actual pencil markings](marked_pencil_test_curves.md) establish the following framed functions.

On a translate $[1:t:u_it^3:v_it^4]$ let
$$
 q_i=u_i/v_i,\qquad h_i^+=1/v_i,\qquad
 h_i^-=u_i^4/v_i^3,\qquad \tau_i^\pm(S)=q_i+S h_i^\pm .
$$
The two frames satisfy $h_i^+h_i^-=q_i^4$. There are $N\ge2$ distinct translates, with positive cycle weights $n_i$ and total $m=\sum n_i$. Neither the construction nor its zero count uses a bound on the two equation degrees.

### A. Fixed arrangement, both pencils

Use a common parameter $S$ in chosen frames, or use the construction on each parameter line separately. Let $D\subset\mathbf P^1$ be the reduced set of all collision parameters in either pencil, including collisions with zero, together with $S=0,\infty$. These last two are our spectral and limiting pencil members. Designating them as boundary is a choice even when no collision occurs there. Since each $\tau_i$ has a nonzero finite root, $|D|\ge3$. Then
$$
 B=\mathbf P^1\setminus D,\qquad
 E_\pm=\{(S,T)\in B\times\mathbf A^1:T\ne\tau_i^\pm(S)\text{ for all }i\}.
$$
The base is hübsch with log canonical degree $|D|-2$. For one pencil the
same conclusion for its test surface follows directly from HKT Theorem
1.12: complete the affine $(S,T)$-plane by the line at infinity and remove
the trajectories and excluded verticals. The verticals and infinity
are a connected pencil matroid; every trajectory is in a three-line
concurrence circuit with another trajectory and the corresponding
vertical (or infinity). Hence the arrangement is connected and spans
the dual space. The resulting log canonical model is unique.
The same argument for the two trajectory families in the projective
$(S,T_+,T_-)$-space applies to their fixed-base product. The maps $S\mapsto(\tau_1^\pm,\ldots,\tau_N^\pm,\infty)$ land in $M_{N+1}$. Section 2 applies to each. Here the test point may equal zero. The units modulo base units are exactly the $T-\tau_i^\pm(S)$, and $K_\pm\simeq\mathbf G_m^N$. The product $E_+\times_B E_-$ also follows by applying §2 twice. Forgetting one test point has a curve as fiber.

One sees the compactification by starting with the linear sections of $\mathcal O_{\mathbf P^1}(1)$ on $\mathbb F_1$, blowing up groups of coincident sections, then stabilizing for the chosen punctures. Each distinct pair meets with order one. At a parameter where all finite sections meet, the original component may become unstable. The stable pullback incorporates that contraction. For a constant moduli map the extra distinguished parameter values above keep the framed base log positive. If one removes only a single collision value, the resulting affine line fails to be very affine.

In the noncontracted case a group $I$ colliding at a finite $S_0$ has exceptional coordinate $\xi=(T-T_0)/(S-S_0)$. The kernel cocharacter of the edge to that component is, up to orientation, $\sum_{i\in I}e_i$ for the basis dual to $T-\tau_i$. This follows from
$$
 T-\tau_i(S)=(S-S_0)(\xi-h_i)\quad (i\in I).
$$
The other coordinates are generically units on the exceptional component. This explains directly how the earlier exceptional curves appear in the broken toric fiber.

### B. Varying the arrangement, with an explicit log smooth tower

Here is a framed open chart for one pencil. Keep the original scale. Choose $S\ne0,1,\infty$, set $p_i=q_i+Sh_i$, and require the $p_i$ to be distinct and different from $0,1,\infty$. The value $1$ in each line is an auxiliary comparison point. Put $\rho_i=q_i/p_i$. Then
$$
 q_i=\rho_i p_i,\qquad
 h_i=(1-\rho_i)p_i/S,\qquad
 u_i=q_i/h_i,\quad v_i=1/h_i
$$
in the plus frame. Each $\rho_i$ avoids $0,1,\infty$. Thus the base of this chart is precisely
$$
 B_N=M_{0,N+3}\times M_{0,4}^{\,N+1}.
$$
The first factor records the moving positions with $0,1,\infty$, the remaining factors the $N$ ratios and $S$. This chart allows arbitrary coincidences among the $q_i$. Every fixed list of distinct translates admits a general choice of $S$ in the chart. The product of the ordinary stable compactifications is hübsch by product fans and the exterior product formula for log canonical lines. Deleting a translate forgets $p_i$ and drops its ratio factor. This map is log smooth with relative dimension two.

For the actual test point use
$$
 \bar E_N=\bar B_N\times_{\bar M_{0,N+1}}\bar M_{0,N+2},
$$
where the map out of $\bar B_N$ retains just $p_1,\ldots,p_N,\infty$ and stabilizes. This map **forgets the reference labels only when deciding the punctures of the test curve**. They remain on the base. Section 2 gives a hübsch compactification and a log smooth forgetful map of relative dimension one. This also avoids a spurious zero at either comparison point. At the toroidal boundary $\bar E_N$ need not be smooth as an ordinary variety.

One can instead quotient common scale at a fixed nonzero $S=1$ and omit the extra comparison point. The chart becomes $M_{0,N+2}\times M_{0,4}^{\,N}$, with the same test-point construction. The frame convention changes in this version.

The opposite pencil has the same chart in its own frame. On a common base where both evaluations are regular with distinct marked pole positions, the two test curves can always be treated together **if the base is hübsch**. The shared coordinate relations do not justify assuming that every simultaneous open or every CI incidence locus automatically has this property.

## 4. The character selected by the cycle

Take the $N$ finite markings and infinity as the $r=N+1$ punctures. The fiberwise residue map gives
$$
 \pi_*\mathcal L=X^*(K)\otimes_{\mathbf Z}\mathcal O_{\bar B},
 \quad
 H^0(\bar E,\omega_{\bar E}(\Delta_E))
 \simeq H^0(\bar B,\omega_{\bar B}(\Delta_B))
      \otimes_k\bigl(X^*(K)\otimes_{\mathbf Z}k\bigr).
$$
The cycle specifies the single character $\chi_n=(n_1,\ldots,n_N,-m)$. On a fixed pencil it is represented modulo base units by $P(S,T)=\prod_i(T-\tau_i(S))^{n_i}$. Hence
$$
 \boxed{\Omega_n=d_{\rm rel}\log\chi_n
        =\sum_i n_i\frac{dT}{T-\tau_i(S)}\in H^0(\bar E,\mathcal L).}
$$
Any lift of the character differs by a base unit, whose relative logarithmic differential vanishes. Equivalently the relative log cotangent quotient of the constant character space gives the relative Kapranov map, and $\Omega_n=0$ is its hyperplane section.

On an edge cutting off $I$ away from infinity, the valuation pairing gives $\langle\chi_n,\sum_{i\in I}e_i\rangle=\sum_{i\in I}n_i$. The two branches have opposite residues. No such sum vanishes in characteristic zero. The section is nonzero at every node and marking and on every irreducible component. Its fiberwise zeros, with multiplicity, form a finite flat divisor of degree
$$
 \sum_v(s_v-2)=N-1.
$$
Indeed this is a relative effective Cartier divisor with finite fibers in a proper curve family. A component carrying $k$ finite marks and just one attaching node contributes $k-1$ zeros. At a simple collision of a cluster the tail differential is $\sum_{i\in I}n_i\,d\xi/(\xi-h_i)$.

If $\eta$ is a nonzero section of the base log canonical line, the absolute determinant section is represented by $\pi^*\eta\wedge\widetilde\Omega_n$, using any local logarithmic lift. Its divisor is precisely
$$
 \pi^*\operatorname{div}(\eta)+Z(\Omega_n).
$$
This makes explicit which part of the absolute log canonical divisor comes from the moving marks.

**Keeping the zero anchor as a puncture.** With both $0,\infty$ and the $N$ marks, the kernel has rank $N+1$ and the relative log degree is $N$. Assigning residue zero at the anchor makes the form vanish there as a log section, possibly to higher order. Passing to the stabilized test curve with only the $N+1$ actual poles gives degree $N-1$. For a singleton there are only two actual poles. Their log canonical degree is zero. Retaining a third point stabilizes the curve but its extra log zero is imposed by the added boundary.

## 5. Scope and remaining gap

The [freely marked configuration open](marked_ambient_quotient_fans.md) $\operatorname{Conf}_N((\mathbf G_m)^2)\times((\mathbf G_m)^N/\mathbf G_m)$ uses the quotient on the marking coordinates. For $N\ge2$ the translate diagonals have codimension two in a normal torus. Removing only them leaves the same regular functions, so the resulting proper open subset of the torus cannot be affine. The compactification of the full torus with only toric boundary instead has $K+\Delta=0$. Toric blowups alone do not create log ampleness. Forgetting one whole freely marked translate also has relative dimension three. These are reasons to distinguish the test-point tower from the original free model.

The fixed-pencil construction applies to any actual CI with the stated support, including repeated components. It does not require that deleting a trajectory preserve the CI property. Changing the set of punctures of the parameter base during deletion can destroy log smoothness. For instance the identity from a log curve with a puncture to the same curve without it has $ds\mapsto s\,d\log s$ there.

For an irreducible parameter stratum of actual equations and ordered marks, one can obtain an existence statement with auxiliary boundary. Start on a smooth open where the desired evaluation maps to $M_{0,r}$ are defined. In characteristic zero [Luxton–Qu, Theorem 1.4 and its proof](https://arxiv.org/pdf/0902.2009) construct a schön open by adding general very ample divisors to a smooth projective compactification with simple normal crossings boundary. Taking sufficiently many of the same general divisors makes $K+\Delta$ ample as well, since they can be taken in fixed very ample systems. This extra ampleness observation is a consequence of the construction. Section 2 then gives the test curves over that smaller open. It leaves open the more intrinsic issue of which boundary supplied by the two equations alone suffices, and whether deletion of entire translates on a chosen realization space defines compatible log smooth maps.

The [logarithmic zero-scheme duality](logarithmic_zero_scheme_duality.md) extends this stable zero divisor with its actual normal cokernel, residue pairing, universal log Kodaira–Spencer quotient, trace discriminant and simple-zero critical values.
