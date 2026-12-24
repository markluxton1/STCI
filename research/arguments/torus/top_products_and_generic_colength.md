# Top normal products and exact support-versus-colength tests

## Scope and established inputs

Work over an algebraically closed field of characteristic zero. The source
STCI-fourth-products.tex combines conditional singleton calculations with
tests for actual translated arrangements. A sole-support \((4,5)\) pair
is already impossible by [R-0001](../../results/quartic_carrier_exclusion.md)
and [Djaljapayan, Theorem 1.1](https://arxiv.org/abs/2612.26121).
The general inputs are the [actual conormal and saturated layer
identities](../normal-geometry/curvilinear_genus_and_defects.md), finite duality
([Stacks 0BUK](https://stacks.math.columbia.edu/tag/0BUK),
[0C16](https://stacks.math.columbia.edu/tag/0C16)), and
Franco–Kleiman–Lascu's [Proposition 2.3](https://arxiv.org/abs/math/0003075).
Use full paired Chow coordinates for the cycle; the following affine
formulas use the specific torus chart for evaluation and local length.
Write \(C=C_{1,1}\), \(C_{U,V}=[1:r:Ur^3:Vr^4]\) in coordinates
\([z:x:y:w]\), \(UV\ne0\), and put
\[
 Q=xy-zw,\quad H=z^2y-x^3,\quad J=y^3-xw^2,\quad K_4=zy^2-x^2w.
\]

## Top products on a sole-support source

Suppose an actual proper homogeneous \((a,b)\) CI \(Z\) has reduced support
\(C\). Let \(I=\mathcal I_C\mathcal O_Z\), \(m=ab/4>1\), and let \(\ell\)
be the largest exponent for which \(I^\ell\) is nonzero at the generic
point. Purity implies \(I^{\ell+1}=0\) everywhere. The ordinary top power
maps into the socle line \(S=\operatorname{Ann}_{\mathcal O_Z} I
=\omega_C(4-a-b)=\mathcal O_{\mathbf P^1}(14-4(a+b))\).
The generators of \(I\) induce a nonzero map
\(\operatorname{Sym}^{\ell}N_C^*\to S\): changing an input by
\(\mathcal I_C^2\) contributes a product in \(I^{\ell+1}=0\).
The balanced split \(N_C^*=\mathcal O(-7)^2\) therefore gives
\(\ell+1\) binary forms, at least one nonzero, of degree
\[
 D=7\ell+14-4(a+b)\ge0.
\]
Neither generic curvilinearity nor a retraction of \(Z\) to \(C\) is needed.
For noncurvilinear generic algebras these forms need not be consecutive
products of two scalars. In the generically curvilinear case
\(\ell=m-1\), the saturated first quotient \(L=\mathcal O(-7+d)\)
has \(d\ge0\). Write the quotient of the conormal frame as coprime
degree-\(d\) binary forms \(A,B\). The top map factors through
\(L^\ell\), so the forms are \(R A^{\ell-i}B^i\), for one \(R\)
of degree \(D-\ell d\ge0\). In particular \(d\le6\), since \(a+b>14/4\)
when \(m>1\). This is the top-socle inequality in the cited
saturated-layer account, not a claim of sufficiency.

On \(z=1\) set \(r=x\) and use the balanced conormal frame
\[
 H,\quad L_+=rH+2Q,\qquad J=r^5 L_+,\quad K_4=r^3H+r^2Q
 \pmod{\mathcal I_C^2}.
\]
On \(w=1\) set \(\bar r=y/w\) and use \(L_-=\bar rJ-2Q,\ J\)
where forms are divided by the appropriate powers of \(w\).
The frames are related by \((L_-,J)=r^{-7}(H,L_+)\) to first order,
since \(w=r^4\) on \(C\). Homogenizing gives the first classes
\[
 H:s^5A,\qquad J:t^5B,\qquad Q:(sB-tA)/2,\qquad
 K_4:s^2t^2(sB+tA)/2 .
\]
Thus the \(i\)-th top product is
\[
 [H^{\ell-i}J^i]=s^{5(\ell-i)}t^{5i}R A^{\ell-i}B^i.
\]
These are sections of \(S(3\ell)\), not ordinary restriction to \(C\).
The endpoint cancellation is legitimate because a higher-order factor
kills the top product globally on the singleton. It does not extend
without an attachment correction to a non-singleton primary piece.

### The conditional quartic–quintic coordinates

If \((a,b)=(4,5)\) and \(Z_{\mathrm{red}}=C\), intersecting an irreducible
degree-\(j\) factor of the quartic with the quintic gives \(5j\) divisible
by four. Hence the quartic is integral. Its nonzero restriction to the
quadric contains \(C\) with multiplicity exactly one by the ruling
classes \((3,1)\) and \((4,4)\). Therefore it is generically regular
along \(C\) and \(Q\) is a parameter there at the generic point.
In this impossible sole-support CI one would have \(m=5,\ell=4\).
Thus \(S=\mathcal O(-22)\); the five products are degree-26 forms;
their divided sextics are \(R A^{4-i}B^i\), \(d\le1,\deg R=6-4d\).

The zero divisor of the saturated first class of \(Q\) is \(sB-tA=0\),
the fixed-point divisor of \([s:t]\mapsto[A:B]\) (constant: one point;
projectivity other than identity: two counted with multiplicity).
This is a **first-normal direction** comparison, not a higher-contact
formula. In the actual \(3+2\) source below, on the triple the ratio
\(J/H=-r\) gives the map \(r\mapsto-1/r^4\), having five coincidences
with the quadric direction. Its socle and attachment calculation differs.

The conditional common factor \(R\) is a square up to scalar. Let
\(P_i\) be the saturated \(i\)-th power and \(E_i=P_i/P_{i+1}\).
The perfect finite Gorenstein pairing over a completed parameter ring
has \(P_j^\perp=P_{5-j}\), by the generic curvilinear algebra
and saturation on both sides. Its free quotients give a perfect product
\(E_2^{\otimes2}\to E_4=S\) (the Frobenius functional identifies
the last layer with the base, and the orthogonal flag identifies
the middle quotient with its own dual). Thus \(E_2=\mathcal O(-11)\).
The map \(L^2\to E_2\) is a form of degree \(3-2d\); its square
supplies \(R\), including
\([Q^4]=R(sB-tA)^4/16\).
For example \(A=s,B=2t,R=(s+t)^2\), or \(A=t,B=s\) and the same
\(R\), satisfy the product constraints only, without a CI realization.

At \((1,1)\), \(h=U-1,j=U^3-V^2\) are independent local parameters.
Evaluation gives \(H=r^3h,J=r^9j\), so the generic first tangent in
these coordinates is \([h:j]=[rA(1,r):B(1,r)]\).
Both actual equations \(P\) must satisfy
\(rA(1,r)\partial_h P+B(1,r)\partial_j P=0\)
after evaluating at the mark over \(k(r)\). In the conditional
quartic–quintic case the quartic has nonzero first class, so the
common generic tangent is exactly this line. A varying line
cannot give a nonzero fixed tangent vector in the coefficient scheme.

## Reduced support recovery in bounded degree

For distinct marks \(p_i=(U_i,V_i)\in(\mathbf G_m)^2\), \(1\le i\le k\),
the degree-\(d\), weight-\(w\) evaluation uses monomials \(U^iV^j\)
with \(i,j\ge0,\ 3i+4j\le w,\ 2i+3j\ge w-d\).
The [evaluation matrices](transverse_chow_moment_realization.md#3-degreeweight-evaluation-maps-and-coefficient-determinants)
already give the exact reduced-ideal kernels.

Degrees through \(3k\) suffice to recover the reduced support on the torus.
Given a candidate mark outside the support, for each true mark choose
the quadric \(xy-q_i zw,\ q_i=U_i/V_i\), if the candidate has different
ratio; otherwise choose \(z^2y-U_i x^3\), since distinct marks with
equal ratio have different \(U\). Each form vanishes on its designated
curve but not the candidate. Their product separates the candidate
from the union and has degree at most \(3k\); padding by powers of
\(z\) preserves this on the torus. The bound is sharp when all \(q_i\)
coincide: the reduced support on the common quadric has class
\((3k,k)\), up to interchanging rulings. Every containing degree-\(d\)
form with \(d<3k\) restricts identically to zero there, so cannot
distinguish the occupied curves from that quadric. This is a
set-theoretic recovery bound, not bounded ideal generation or
recovery of the multiplicities \(n_i\).

## What selected weight equations recover

Some generator contains \(x^d\), some \(y^e\), \(d,e\in\{a,b\}\),
possibly from the same generator. Select their weights and normalize
to constant coefficient one after torus evaluation:
\[
 f=1+\sum_{0<3i+4j\le d}a_{ij}U^iV^j,\quad
 g=1+\sum_{0<3i+4j\le e}b_{ij}(U')^i(V')^j,\quad
 (U',V')=(V^2/U^3,V^3/U^4).
\]
In each normalized interpolation matrix the constant column must lie
in the span of the other columns. Put \(N_b=\#\{(i,j)\ge0:
3i+4j\le b\}\) for \(a\le b\). If \(k\ge N_b\), independence of
these characters gives full column rank for general evaluations;
a relation in degree at most \(b\) thus forces a proper
determinantal locus. This is a necessary condition only.

Their homogeneous lifts are proper, since their restrictions to
\(z=w=0\) are \(x^d,y^e\) with disjoint zero sets, whereas every
projective hypersurface meets that line. The [finite-fiber comparison](full_finite_fiber_descent.md#scope-and-the-two-opposite-equation-systems)
already retains their balanced joint zero scheme, of length at
most \(de/4\), possibly differing from the actual mixed scheme in
length and support. The normalized test on \(ab/4\) distinct marks,
\(d,e\) an oriented assignment of \(a,b\), is necessary by invariant
minimal-generator lifting and sufficient by properness, Bézout and
purity. For nonzero *unnormalized* arbitrary weight-space kernels
a coprime-pair condition is still needed.

For the alternative norm calculation put \(T=V/U,\eta=U^2/V\);
then \((U,V)=(T\eta,T^2\eta)\), \((U',V')=(T/\eta,T^2/\eta)\).
If \(l=\deg_{\eta^{-1}}g>0\), \(g_*=\eta^l g\) is monic in \(\eta\);
\(g_*\bmod T=\eta^l\), \(f\bmod T^2=1+a_{10}T\eta\).
The determinant of multiplication by \(f\) on the free
\(k[T]\)-module \(k[T][\eta]/(g_*)\) has constant term one and linear
term zero by the nilpotent trace at \(T=0\). No common zero occurs
on \(T=0\) or \(\eta=0\) (there \(f=1\)). The cokernel is the entire
finite joint zero scheme; localization at each root expresses the
determinant multiplicity as the sum of local lengths above it.
Hence the determinant is \(\prod_{p\in V(f,g)}(1-q_pT)^{\mu_p}\),
and \(\sum_p\mu_pq_p=0\). This is the same monic norm as
[intrinsic eigen-cut precision](intrinsic_eigen_cut_precision.md),
with auxiliary lengths \(\mu_p\), not generally \(n_p\).

If both degrees are four or five, normalized rows
\(AU+BV=CU'+D'V'=1\) yield \(q^4=(Aq+B)(Cq+D')\).
At \((1,\pm1)\) the only such rows are \(U=U'=1\), giving two
simple points rather than the actual triple and double.
For just the reduced mark \((1,1)\), choose \(U=1\) with either
\(U'=1\) or \(V'=1\); the resulting balanced lists \(q^2=1\)
and \(q^3=1\) have no common companion to \(1\).
Neither auxiliary spectrum forces a partner on the actual source.
Even a given mark and the first moment do not determine the other
marks of a reduced pair: \(x^4-z^3w\) paired with either \(y^4-zw^3\)
or \(y^4-15xyw^2+14zw^3\) gives four marks \((q,1)\) with \(q^4-1=0\)
or \(q^4-15q+14=(q-1)(q-2)(q^2+3q+7)=0\); both have zero moment,
distinct nonzero roots and a common mark \(1\). The missed-line
restrictions prove properness and the four curves exhaust the degree.

For \((6,6)\) the selected pure-power rows have weights \(6,18\),
so each vanishes to order at least two on \(x=y=0\), as order zero
or one has weight \(0,1,3\bmod4\). Their proper intersection has
length at least four along that generic line, leaving at most
eight distinct torus marks. The **stronger existing bound of six
distinct marks** uses linkage in [translated arrangement endpoint geometry](translated_arrangement_endpoint_geometry.md#an-endpoint-incidence-restriction-for-several-marks);
the weaker bound only explains degree spent on the auxiliary boundary.

## Exact finite local colength test

Keep the two actual evaluated equations over \(L=k(r)\), without
splitting their \(r\)-weights. When their whole CI consists of
translated quartics,
\[
 \mathcal A=L[U^{\pm1},V^{\pm1}]/(F(1,r,r^3U,r^4V),G(1,r,r^3U,r^4V))
\]
has dimension \(m=ab/4\), being the generic slice on the ambient torus.
The joint norm
\[
 \det(XI+Y M_U+W M_V)=\prod_i(X+YU_i+WV_i)^{n_i}
\]
is the homogeneous paired transverse Chow form in this chart. On each
local factor the commuting multiplication operators equal their scalar
values plus nilpotents. This is the classical [eigenvalue formula (Cox,
equation (1.2))](https://arxiv.org/abs/2007.12573) and the
[existing Chow norm](transverse_chow_moment_realization.md).
It separates marks even when their spectral ratios coincide.

Conversely, to test a proposed weighted arrangement for a given proper
\((a,b)\) CI, or impose it on unknown equation coefficients, let \(F_i,G_i\)
be the two evaluations with \(U=U_i+u,V=V_i+v\) in
\[
 B_i=L[u,v]/(u,v)^{n_i},\quad n_i\ge1,\qquad
 \dim_L B_i=\binom{n_i+1}{2}.
\]
Use the multiplication matrices on \(B_i\), imposing
\[
 \operatorname{rank}[M_{F_i}\ \ M_{G_i}]
       \le \binom{n_i+1}{2}-n_i .
\]
The matrix image is \((F_i,G_i)B_i\); the inequality is equivalent
to local colength at least \(n_i\) in the actual generic-slice local ring.
If the local quotient has length smaller than \(n_i\), its truncation
has no greater length. Otherwise either the first \(n_i\) maximal-ideal
layers are all nonzero, or a layer dies earlier and all succeeding
layers vanish by Nakayama ([Stacks 00DV](https://stacks.math.columbia.edu/tag/00DV)),
so the truncation retains length at least \(n_i\). No curvilinearity
or given nilpotence index is needed. Clearing powers of \(r\) in
the minors and comparing coefficients gives finitely many equations
on marks and source coefficients. Distinct torus marks, positive
prescribed lengths, properness and \(\sum n_i=ab/4\) make the
conditions **sufficient** by Bézout: each curve contributes at least
\(4n_i\), exhausting degree, so no other components or greater
lengths occur. Purity excludes embedded punctual components.
Properness is a separate condition; the ranks do not prove existence.

If instead one splits all coefficients, their common mark scheme
\(Z_c\) has the actual reduced mark support and lengths bounded by
the actual lengths. It is the largest constant subscheme of the
generic slice. Total length \(m\) forces equality in that slice
and, by purity and contraction from generic points, an invariant
ideal; conversely use eigen-generator lifting. This is the
[full finite-fiber descent comparison](full_finite_fiber_descent.md),
not a local colength test after splitting.

### Two local lengths from the same evaluations

For the accepted [R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
pair write \(F=(xy)^2-(zw)^2+zH-wJ,\ G=(x^2+yw)H+(y^2+zx)J\).
With \(h=U-1,j=U^3-V^2\), their evaluations are
\[
 \begin{aligned}
 F&=r^3h+r^8(U^2-V^2)-r^{13}Vj,\\
 G&=r^5h+r^{10}(UVh+j)+r^{15}U^2j .
 \end{aligned}
\]
Splitting all coefficients gives precisely \((h,j)\) on the mark
torus since \(V\) is a unit. The constant subscheme has two *simple*
marks \((1,\pm1)\). Without splitting use the polynomial identity
\[
 e^2F-QH^2=(z^3+x^2y-we)G,\qquad e=y^2+zx .
\]
Expansion verifies this identity and the evaluations (also replayed
by exact symbolic arithmetic). At both marks \(e=r(1+r^5)\) is a
unit over \(L\); \(h,j\) are independent local coordinates and
\(G_j=r^{10}(1+r^5)\ne0\). Thus \(h\) is a uniformizer on \(G=0\).
At the negative mark \(Q=r^4(U-V)\) is a unit and \(H=r^3h\), so
\(F\) has order two. At the positive mark \(h=-r^5j\) to first
order and \(Q/r^4=(j-h)/2\) to first order. This is nonzero in the
first layer on \(G=0\), so \(F\) has order three. The restrictions
\(x^2y^2\), \(y^5-x^5\) to \(z=w=0\) prove properness; the lengths
exhaust degree twenty. Changing the sign of \(w\) interchanges
the two lengths without changing the reduced ideal. This is an
alternate local check of the known \(3+2\) source.

## Source reconciliation and limitations

Sections 1–4, 12 and the arbitrary-degree paragraph reuse the
conormal, socle and dual-pairing mechanisms, with explicit conditional
coordinate factors; the \((4,5)\) singleton is already excluded.
Sections 5, 7–9 and the final coefficient-scheme paragraph reuse
existing interpolation, normalized extreme-row, norm and full-fiber
comparisons. Section 10's examples distinguish projected, reduced and
actual embedded schemes (its sextic bound is superseded).
Section 6 gives the sharp reduced-support separation bound; Section 11
gives the exact truncated generic colength incidence with independent
properness and degree exhaustion. These refinements do not prove
that generally nonzero-period sources have a balanced subcycle
or classify which weighted marks admit homogeneous defining equations.
