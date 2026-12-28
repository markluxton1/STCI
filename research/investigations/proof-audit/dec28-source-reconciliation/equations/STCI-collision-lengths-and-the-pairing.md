# Common singularities, marked limits and the endpoint pairing

## The geometric conclusion

A common singularity can accommodate considerable embedded length. There is a distinction between a change of transverse direction and a change of the normalized pair of first symbols. Both contribute to the common zero divisor. Only the former can by itself account for embedded length. In particular, at a simple common zero in the setting below, the normalized pair loses no degree. The local top defect plus one must divide **both** moving multiplicities.

A family of formal examples in §6 realizes the embedded lengths and the full required pairing in unbounded degrees. There is a separate obstruction in the actual projective space. For these profiles it comes from the first power of the quadric that would have to be a combination of the two equations.

## Setup and existing results

Work over an algebraically closed field of characteristic zero and a DVR with uniformizer $\pi$, completing and making a finite base change as needed. Suppose a flat family of proper $(a,b)$ complete intersections in $\mathbf P^3$ has two marked translates on the generic fiber, with weights $r\ge n\ge1$, and a generically curvilinear singleton $X$ on the special fiber. Write
$$
m=r+n=ab/4,\qquad t_*=4(a+b)-14,\qquad a\le b .
$$
The fixed curve is $C=[s^4:s^3t:st^3:t^4]$. Normalize the first moving support to $C$ by diagonal scaling. The second one has coordinates $[1:t:ut^3:vt^4]$ with $u,v\to1$. Throughout the comparison involving the separate symbol pairs assume a smooth local carrier at each generic endpoint, possibly a different equation at each end. The length identity (1) does not use this assumption.

Let $J=I_C\mathcal O_X$ and $F_i=\operatorname{sat}(J^i)$, with saturation taken along the generic point of $C$. The layers are $L_i=F_i/F_{i+1}=L^i(D_i)$, $L=\mathcal O_{\mathbf P^1}(-w)$. Write $d_i(p)=\operatorname{ord}_pD_i$, $d(p)=d_{m-1}(p)$, and $b_p=\operatorname{ord}_p B_X$ for the order of the common zero of the first symbols, with $\beta=\deg B_X$. The symbol direction is primitive after saturating in the balanced conormal $\mathcal O(-7)^2$. We use
$$
D_i+D_{m-1-i}=D_{m-1},\qquad
\deg D_{m-1}=(m-1)w-t_* .
$$
These follow from the perfect pairing on the saturated layers of a Gorenstein multiple curve and the adjunction line on $C$.

The following references delimit the argument.

- [Bănică–Forster, §3](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf#page=10) treats quasiprimitive extensions. [Franco–Kleiman–Lascu, Propositions 2.1 and 2.3](https://arxiv.org/pdf/math/0003075#page=3) give linkage for Cohen–Macaulay subcurves of a Gorenstein complete intersection.
- [Djaljapayan, Propositions 2.1 and 2.4](https://hexagonmath.org/pdf/2612.05475v1#page=2) give the multiplication identities on a generically smooth integral carrier. Our [saturated extension calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/quasiprimitive_lci_extensions.md) gives the complementary pairings intrinsically. The [balanced normal bundle and degree-four exclusion](https://arxiv.org/pdf/2612.26121) concern smooth rational quartics in characteristic zero.
- [Drézet's reducible deformations](https://arxiv.org/abs/1409.4175) start with primitive multiple curves and a maximal number of smooth components. The present marked limits may be nonpure, and both moving supports may be thick.
- The preceding note *STCI-second-support-and-endpoint-pairing.md* gives equality of the two local embedded lengths and their global sum. The point here is to determine the lengths individually and to compare them with specialization of the actual equation pair. No claim of priority is made.

## 1. The exact length at a singularity

Let $e_p$ be the embedded length of either flat primary limit at $p$. Let $\delta_p$ be the intersection length of the two generic primary structures specializing to $p$. Denote by $\kappa_p$ the vanishing order of the first nonzero displacement of the moving support as a section of $L^\vee$.

To define this section, divide the difference of the two parametrizations by the first nonzero power $\pi^s$ and reduce. Every limiting equation annihilates that normal vector, by subtraction of its two vanishing restrictions. The rank-one kernel of the first symbols is the saturated line $L^\vee$, so the displacement belongs to this line globally. In the incoming chart its transverse coordinates are $(A t^3,B t^4)$ for $(A,B)\ne(0,0)$. The opposite cubic parameter is $v^2/u^3$, with derivative $2B-3A$. Thus $\kappa$ is supported at the two ends, of orders three or four, and
$$
w=\sum\kappa_p\in\{6,7\}.
$$
Let $c_p$ denote the actual generic reduced contact order, zero off the endpoints. Then $\kappa_p\ge c_p$. In the smooth-carrier case $\delta_p=rn c_p$ and $c=\sum c_p$ is six or seven for an arc approaching the diagonal.

The exact comparison is
$$
\boxed{2e_p=n d(p)-2\sum_{i=0}^{n-1}d_i(p)+\delta_p-rn\kappa_p.} \tag{1}
$$
At an interior point this depends only on the singleton's earlier products. The same is true at an endpoint with smooth generic carrier and unchanged contact.

**Determinant proof.** Complete at $p$ and project to a longitudinal parameter $z$ common to the support graphs. Over $S=k[[z,\pi]]$ the total algebra $M$ is finite free of rank $m$. Finiteness follows by the parameter choice and completeness, and freeness follows from Cohen–Macaulayness. Choose a normal function $y$ zero on the first support and generating the special first layer near $p$. Its value on the second support is $h=\pi^s h_0$ with $\operatorname{ord}_z h_0(z,0)=\kappa_p$.

Write $A,B$ for the two flat closure algebras, which are torsion-free over $S$. Their double duals are free by [reflexivity on a regular surface](https://stacks.math.columbia.edu/tag/0B3N). Compare the two ways of mapping
$$
S[Y]/(Y^r(Y-h)^n)\ \longrightarrow\ A^{**}\oplus B^{**}.
$$
One passes through $M$ by evaluation at $y$. The other passes through $S[Y]/(Y^r)\oplus S[Y]/((Y-h)^n)$.

For each determinant remove its power of $\pi$, reduce, and take its $z$-order. These orders add in a composition.

- The power basis into $M$ has order $\sum_{i<m}d_i(p)$, by triangularity on the special saturated filtration. Its determinant is nonzero modulo $\pi$ at the generic point.
- The map from $M$ to the two hulls has order $\delta_p$. Away from $\pi$ its cokernel is the intersection module, and the only horizontal intersection divisors are the endpoint sections. The hulls change nothing there.
- The monic-polynomial splitting has determinant $\pm h^{rn}$ by the resultant formula. Its order after removing the vertical factor is $rn\kappa_p$.
- The two power bases into the hulls have orders $\sum_{i<r}d_i(p)+e_p$ and $\sum_{i<n}d_i(p)+e_p$. Indeed $A^{**}/A$ has finite length. On reduction the kernel and cokernel of $A_0\to A^{**}/\pi A^{**}$ have equal lengths, the kernel being the embedded part. The image is the pure truncation. The same proof applies on the other side.

For the equality of the two embedded lengths, one may work directly over the two-dimensional Gorenstein total local ring $R$. If $D=\operatorname{Ext}^1_R(A,R)$, a finite-length module, reduction of the liaison duality sequence identifies the embedded length of $B_0$ with $\ell(D[\pi])$. The embedded length of $A_0$ is $\ell(D/\pi D)$ by local duality and $\operatorname{Ext}^2_R(A,R)=0$. These lengths agree. This is the local argument in §4 of the preceding note.

Equating the two sums and using $d_i+d_{m-1-i}=d$ proves (1).

## 2. A bound from the same two first symbols

Write $T_i$ for the torsion of $J^i/J^{i+1}$. At $p$, $J/J^2$ is a free line plus a cyclic torsion module of length $b_p$. Its $i$-th symmetric power surjects onto $J^i/J^{i+1}$ and is generically an isomorphism for $i<m$. Hence $\ell_p T_i\le i b_p$. Comparing ordinary and saturated powers gives
$$
\ell_p(F_k/J^k)=\sum_{i<k}(\ell_p T_i-d_i(p)).
$$
Indeed the kernel of $F_{i+1}/J^{i+1}\to F_i/J^i$ is $T_i$ and its cokernel has length $d_i(p)$.

The moving $n$-component is killed by the $n$-th power of its reduced ideal by purity. The containment specializes. Its limiting ideal inside $X$ therefore lies between $J^n$ and $F_n$. This gives
$$
\boxed{e_p\le {n\choose2}b_p-\sum_{i<n}d_i(p).} \tag{2}
$$
Using (1), all lower terms cancel. With smooth generic endpoint carriers this becomes
$$
d(p)-r(\kappa_p-c_p)\le(n-1)b_p. \tag{3}
$$

Let $\rho$ denote the least killing degree of the endpoint extension class, equivalently the middle pairing rank for the even normalization used in the preceding notes. On the branch where the smaller equation has nonzero first symbol, its two divided symbols have degrees $4a+w-14-\beta$ and $4b+w-14-\beta$ and generate the same line without a common zero. Their Koszul resolution gives $\rho=4a+w-14-\beta$. If only the larger equation has a nonzero first symbol, $\beta=4b+w-14$ and $\rho=0$. Summing (3) on the former branch gives
$$
\boxed{(n-1)\rho\le 4b+n(4a-14)-cr.} \tag{4}
$$
On the latter branch the right test is $0\le4a+n(4b-14)-cr$. Without smooth generic carriers, replace $cr$ in these tests by $\sum\delta_p/n$. If $n=1$ the reduced moving component already has a pure limit, incompatible with the positive length required under the smooth-endpoint hypothesis for $a,b\ge5$.

## 3. Which part of the common zero can actually contribute?

Assume $n\ge2$ and smooth generic endpoint carriers. On the $n$-mark write the generic first-symbol matrix as a product of a primitive normal vector, the common scalar factor, and the pair of coprime divided symbols. Normalize each factor over the DVR so that its reduction is nonzero as a vector or pair. The product still has nonzero reduction, since the special symbol matrix has generic rank one. Let

- $U_p$ be the common zero order acquired by the two entries of the primitive normal vector,
- $V_p$ be the limiting common-symbol multiplicity already present on the moving component,
- $P_p$ be the common zero order acquired by the two divided symbols.

This factorization is intrinsic up to the choices of frames and units. In particular
$$
b_p=U_p+V_p+P_p .
$$
For the isolated moving component $B$, let $d_B^{\lim}(p)$ be the sum of its top defect orders specializing to $p$. It is locally a complete intersection since it is isolated off the endpoints and a Cartier multiple on a smooth surface at each endpoint.

There is an exact second description of the same top defect,
$$
\boxed{d(p)=r(\kappa_p-c_p)+(n-1)U_p+d_B^{\lim}(p).} \tag{5}
$$
To prove it use the element $y^r(y-h)^{n-1}$ in the local algebra of §1. It is annihilated by the ideal of the second reduced graph. This is true generically and follows throughout by freeness. Its relative socle along that graph is a free $S$-line commuting with reduction, since a relative Frobenius pairing identifies it with the dual of the reduced graph. Its scalar on the special fiber is that of $y^{m-1}$ and has order $d(p)$.

On the generic component the scalar acquires $r\operatorname{div}(h)$, the top defect of $B$, and $n-1$ times the zeros of the first class of $y-h$. These last zeros specializing to $p$ have total order $U_p$, since $y$ generates the surviving special first layer and the normal vector is primitive before reduction. The socle of the whole pair maps into that of $B$ with divisor of order $rc_p$, by restriction of the other Cartier multiple on the smooth local carrier. Remove this contribution to express the scalar in the whole pair's frame. The scalar has no vertical factor since $y^{m-1}$ survives generically on the special fiber. Taking the order after reduction proves (5).

For any local length-$n$ generically curvilinear complete intersection with first-symbol order $v$, one has
$$
d_{n-1}\le \left\lfloor\frac{n-2}{2}\right\rfloor v .
$$
Here is a quick justification. Use a local generator with least first-symbol order as carrier. Continue its symbolic filtration past $n$ using division by the companion. Purity of the original intersection gives the order-$n$ ideal generated by the companion, then the order-$n+j$ ideal is the companion times the order-$j$ ideal. The socle determinant gives $d_n=d_{n-1}+v$ and hence $d_{n+1}=d_n$. Explicitly, write the carrier and companion in the two normal generators as rows of a matrix. Its determinant generates the socle. Multiplying by a surviving normal generator on the carrier gives the companion times the opposite carrier coefficient, of order $v$. Superadditivity at $n+1$ and complementarity at $n-1$ now give $d_j-d_{j-2}\le v$ for $2\le j\le n-1$. Use $d_{n-1}=d_{n-2}$ to conclude.

Thus the pointwise slack in (3) obeys
$$
(n-1)b_p-d(p)+r(\kappa_p-c_p)
\ \ge\ (n-1)P_p+\left\lceil n/2\right\rceil V_p. \tag{6}
$$
There is an identical comparison with the two weights exchanged.

**Interpretation for the pairing.** A zero lost from the normalized symbol pair consumes the whole allowance of that zero in (3). On the branch with surviving smaller first symbol, the pairing rank on the marked reduced component of the whole generic pair is $\rho+\sum P_p$, by the degrees of the divided symbols. When every $P_p=0$, the actual pairing specializes without any rank loss. Indeed the divided pairs are basepoint free over the DVR, giving the same Koszul extension on both fibers, and Serre duality commutes with this specialization. This concerns the whole pair restricted to the chosen mark, not the extension of the isolated primary component.

## 4. A simple common zero forces a common divisor

We first recall the single-fiber calculation, also in the [normal-carrier argument, reduced common first-normal divisor](https://github.com/markluxton1/STCI/blob/main/research/arguments/carriers/normal_carrier_divisor_geometry.md). At a simple common zero of a length-$M$ curvilinear multiple curve that is locally a complete intersection, choose a local carrier with simple first-symbol zero. In formal coordinates along the reduced curve its equation can be written $T x-y^h$ with $h\ge2$.

For detail, first absorb the coefficient of $x$ into the longitudinal parameter $T$, leaving $Tx+y^2 b(T,y)$ after absorbing the terms divisible by $x$ into that coefficient. Subtract $b(0,y)$ from $b(T,y)$ and absorb the difference into $x$. If $b(0,y)$ is identically zero the extra surface component $T=0$ intersects the companion in a curve outside the prescribed support. Otherwise rescale a unit. On $Tx=y^h$ the companion has divisor $M C$. Pull back via $x=u^h,T=v^h,y=uv$. The companion is a unit times $u^M$, and invariance under $(u,v)\mapsto(\zeta u,\zeta^{-1}v)$ gives $h\mid M$. The unit descends. Hence the local ideal and defects are
$$
(Tx-y^h,x^\ell),\qquad M=h\ell,\quad
\ell\ge2,\qquad d_i=\lfloor i/h\rfloor,\quad d_{\rm top}=\ell-1.
$$
The bound $\ell\ge2$ uses that both equations are singular.

Now let $b_p=1$ on the singleton. Then $0<d(p)\le m/2-1<r$. Equation (5) forces $\kappa_p=c_p$. As $U_p+V_p+P_p=1$ there are only two possibilities.

- $U_p=1$. Then $d(p)+1=n$.
- $V_p=1$. One simple common zero on the moving curve specializes here. The single-fiber calculation there gives $d(p)+1\mid n$.

$P_p=1$ would give $d(p)=0$. Repeating the argument on the other mark proves
$$
\boxed{2\le d(p)+1\mid\gcd(r,n),\qquad P_p=0
\text{ on both marks}.} \tag{7}
$$
The assertion applies to simple zeros even when there are higher-order zeros elsewhere.

**If $B_X$ is reduced**, write $g=\gcd(r,n)$. The required positive embedded length for $a,b\ge5$ implies $B_X\ne0$. Indeed at a smooth carrier the marked limits are Cartier and pure. Alternatively use (2). Therefore $g>1$. No contact can increase at either endpoint by (5) and the bound at a simple zero, so $w=c$. For $\ell_p=d(p)+1$ one has
$$
D_i=\sum_{p\in B_X}\left\lfloor\frac{i\ell_p}{m}\right\rfloor[p],
\qquad
D_{m-1}=gD_{m/g}-B_X .
$$
This is periodicity of the increments of the actual divisors. On the smaller-symbol branch it implies
$$
g\left(\frac m g w-\deg D_{m/g}\right)=4b+\rho,\qquad
\rho\le4a+w-14-
\left\lceil\frac{(m-1)w-t_*}{g-1}\right\rceil .
$$
On the other branch the displayed equality has right side $4a$. These are necessary conditions, not existence criteria.

## 5. A long primitive prefix forces a quadric relation

Under the reduced hypothesis let $k=m/\max_p\ell_p$. The first $k$ layers form a primitive thickening $X_k$ since $D_i=0$ for $i<k$. If $k\ge4$, then
$$
\boxed{X_k=kC\text{ on }Q,\qquad 3k\le a,\qquad 2m/k+k\ge a+b.} \tag{8}
$$

**Why the quadric appears.** The limiting displacement determines a torus-invariant double. Every primitive further extension with this first line is unique when it exists. For a primitive length-$j$ prefix the difference of two normalized lifts is in $H^0(L^jR^{-1})$ where $R=\ker(N_C^\vee\to L)=\mathcal O(w-14)$. Its degree $14-(j+1)w$ is negative for $j\ge2$. Thus the entire primitive prefix is torus invariant.

On the open torus use transverse coordinates $(u,v)$ centered at $(1,1)$. If $du\ne0$ on the tangent line, the invariant length-$k$ jet has
$$
v=1+z(u-1)\pmod{(u-1)^k}.
$$
Indeed a higher term of order $j\ge2$ would have coefficient proportional to $t^{4-3j}$ in the incoming smooth graph and violate regularity. Here the incoming coordinate $y-t^3$ generates the local first layer because the leading displacement has nonzero cubic component. The same test at the opposite end uses $(\alpha,\gamma)=(v^2/u^3,v^3/u^4)$. If $du=0$, regularity forces $u=1$ to the full order, while $(v^2,v^3)$ has nonlinear quadratic term at the opposite end. The case $d\alpha=0$ follows by reversal.

With both cubic components nonzero the opposite graph must also be linear through order three. Substitute the displayed $v$ into
$$
(2z-3)(v^3-u^4)-(3z-4)(uv^2-u^4).
$$
The quadratic and cubic coefficients are $(z-1)(3z^2-8z+6)$ and $2(z-1)(z^3-2z^2+2)$, with only common root $1$. Hence the generic jet lies on $u=v$, which is the quadric $Q$. Purity gives the claim on the entire prefix. See also the [intrinsic fourth extension calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/intrinsic_fourth_extension.md).

**The homogeneous step.** Let $j$ be the order of $Q$ in the generic transverse algebra of $X$, so $j\ge k$. Neither defining form is divisible by $Q$, since a single hypersurface section of $Q$ cannot have support the $(1,3)$ curve. The two restricted forms have greatest common divisor precisely $h_C^j$, where $h_C$ cuts out $C$ on $Q$. This follows by taking the length modulo $Q$ at the generic point and using the absence of other components. In particular $3j\le a$.

The least power of $Q$ in the saturated complete intersection ideal is $q=\lceil m/j\rceil$, by purity. Write $Q^q=UF+VG$. Restrict to $Q$ and divide by $h_C^j$. The remaining forms are coprime, so $(U|_Q,V|_Q)$ is their Koszul relation times a nonzero section of
$$
\mathcal O_Q(2q-a-b+j,\ 2q-a-b+3j).
$$
It is nonzero by minimality of $q$. Thus $2\lceil m/j\rceil+j\ge a+b$. The left side decreases with $j$ for $1\le j\le a/3$ since $m\ge a^2/4$. Now $k\mid m$ gives (8). In particular $m/g\ge4$ forces $2g+m/g\ge a+b$.

## 6. A control where the full pairing and the lengths fit together

The next construction uses a **modified smooth formal ambient neighborhood**. Its purpose is to check exactly what is seen by the pairing. The argument in §5 will exclude the same profile for actual homogeneous equations.

First, the local family
$$
((z^b+\pi)x-y(y-\pi z^c),\ x^q),\qquad q\ge2,\ b\ge1
$$
is finite free over $k[[z,\pi]]$ by the monic relation in $y$. It has two smooth supports of weight $q$. Take $c=0$ off an endpoint or $c=3,4$ at an endpoint. The generic endpoint carrier is smooth when $c>0$. On the special fiber $b_p=b$ and $d_i=b\lfloor i/2\rfloor$. Equations (1) and (2) give equality in the local capacity bound, with
$$
e_p=b\lfloor q^2/4\rfloor .
$$
In particular a simple common zero can carry quadratically growing embedded length.

For a global calculation on the parametrizing line take any integer $j\ge1$ and put
$$
k=4j,\quad \ell=9j,\quad a=b=3k,\quad
m=k\ell=ab/4,\quad r=n=m/2 .
$$
On the Segre quadric take the two marks $(1,1)$ and $(1+\pi,1+\pi)$. Their equations $H_1,H_2$ have class $(1,3)$ and contact three at each endpoint. Put
$$
P=(H_1H_2)^{k/2},\qquad
\phi\in H^0(Q,\mathcal O_Q(k-2,3k-2)).
$$
Choose $\phi$ with simple zeros on $C$ away from the endpoints. There are $6k-8$ of them. This is possible by basepoint freeness and separability. Use the two usual affine charts of $\mathbf P^3$ along $C$, completed along the special curve and $\pi$, with normal coordinate $x$ given by the dehomogenized quadric equation. Lift $P,\phi$ as functions of the chart's two coordinates on $Q$. Use the local ideal
$$
F=\phi x-P,\qquad G=x^\ell.
$$
At a zero of $\phi$ it is a parameter along the curve. On the special fiber the model is $(Tx-y^k,x^\ell)$. Elsewhere the first equation eliminates $x$. The family is flat, as the special two equations have codimension two in every chart and form a regular sequence. At generic points the two components have the indicated weights. The endpoints have smooth carriers. The support equations and the local relations here can all be read over the DVR before completion.

**How to glue the equation pairing.** Write $[1:t:v:tv]$ for coordinates on $Q$ on the incoming chart, so the two graphs are $v=\nu t^3$ for $\nu=1,1+\pi$. Use $t',v'$ equal to the actual opposite ambient chart coordinates, restricting on $Q$ to $1/t,1/v$. Shrink the second chart by deleting the special zeros of $\phi$, which are covered by the first. On the overlap $P'=gP$ along $Q$, $g=t^{-3k}v^{-k}$, using compatible frames. Define the remaining coordinate change by
$$
x'=\frac{g F+c x^\ell+P'(t',v')}{\phi'(t',v')},
\qquad c=t^{-12k}.
$$
The numerator is divisible by $x$ and $x'/x$ is a unit near the marked curve. Indeed $P$ vanishes to order at least two on both graphs, so on either graph $x'/x=g\phi/\phi'=(tv)^{-2}$. This is the ordinary conormal transition there. The formal inverse function theorem gives an invertible change of charts. The ideals glue since $F'=gF+c x^\ell$ and $(x')^\ell=(x'/x)^\ell x^\ell$. One can work on neighborhoods with the indicated denominators inverted and then complete. The same equations on the finite thickenings give actual gluing over the DVR, since the normal coordinates are nilpotent there.

On the marked special curve the transition for the equation generators is therefore
$$
\begin{pmatrix}
t^{-6k}&t^{-12k}\\
0&t^{-18k}
\end{pmatrix}.
$$
On the two separate generic marks the diagonal entries differ from these by constant units $\nu^{-k}$ and $\nu^{-2\ell}$. The resulting extension on the special curve is exactly the Koszul extension of the pair $s^{6k},t^{6k}$. In an incoming split frame $e_1,e_2$ for $\mathcal O(-12k)^2$ take the lift $e_1$ and kernel $-t^{6k}e_1+e_2$. The opposite lift is $t^{-12k}e_2$, giving precisely the displayed first row. On either generic mark the same extension is obtained up to constant rescaling of frames.

Thus $w=6$, $\beta=6k-8$, $\rho=6k$ and both the equation bundle and the entire pairing on $C$ are of the required type. The functional is the middle coefficient on forms of degree $12k-2$, up to a scalar. The local profiles and embedded lengths at each of the $6k-8$ common zeros are
$$
d_i(p)=\lfloor i/k\rfloor,\qquad e_p=\frac{k}{2}\lfloor\ell^2/4\rfloor .
$$
The total top degree is $(6k-8)(\ell-1)=6(m-1)-t_*$. The coordinate change in $x$ is a deliberate change of the higher ambient neighborhood. The construction prescribes the equation bundles along the marked curves and the formal local ideals. It makes no claim of a global pair of sections of the two required ambient twists on the entire thickening.

**Why this profile cannot come from two actual equations in $\mathbf P^3$.** It would have the primitive $k$-fold prefix on the quadric and would have to satisfy (8). But
$$
2m/k+k=2\ell+k=\tfrac{11}{2}k<6k=a+b .
$$
The contradiction holds for every $j$. Even a pairing of exactly the right form can coexist with all the prescribed lengths while the homogeneous relation fails.

## Remaining question

These results concern an actual collision if it exists. They do not show that a general singleton has to arise in one. For higher common multiplicities, (1), (5) and (6) still apply with the stated endpoint hypotheses, but the single-divisor rule (7) needs the simple-zero assumption. Even for simple zeros, a short primitive prefix or a sufficiently large common divisor can escape (8). The open issue is to recover an equally effective homogeneous compatibility condition on those strata. The comparison has not treated a singleton of generic transverse embedding dimension two.
