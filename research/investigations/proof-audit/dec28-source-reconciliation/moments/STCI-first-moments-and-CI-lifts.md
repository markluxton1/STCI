# The first transverse moments and the last CI step

Work over an algebraically closed field of characteristic zero. For a translated quartic use the fixed chart $[1:r:r^3U:r^4V]$ and a mark $p$. Write $R=\mathcal O_{T,p}$, $\mathfrak n=\mathfrak m_p$, $K=k(r)$. We need to distinguish two bundles on the same parameter line.

* The separated algebra $B=B_p=\bigoplus_{i=1}^n\mathcal O(\beta_i)$ is the quotient of the constant transverse algebra for the flat orbit closure. Its degrees are nonnegative, in increasing order. The endpoint drops measure this bundle.
* For a pure predecessor $Y$ on a single $C$, put $M_Y=I_Y/I_C I_Y$ and $E_Y=(M_Y)_{\rm tf}=\bigoplus\mathcal O(a_i)$ in increasing order. These degrees govern which next line quotients exist. They use physical coordinates at both ends.

**Result.** For $n\ge2$, first transverse moments recover $\beta_1,\beta_2$. They are minimal by transverse order even among actual homogeneous pairs. Numerical relations of bounded longitudinal degree do not work uniformly over arrangements. Section 5 gives a separate restriction on $a_2$ for an actual last step. Neither conclusion settles existence of singleton CIs.

## 1. Existing results and the remaining question

The [endpoint interpolation proof](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/orbit_endpoint_interpolation.md) identifies the duals of two successive defects with $H^0(B)$ and $H^0(B(-1))$ when the punctured family is vertical, after contracting the primary endpoint schemes. The [positive summand bound](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/orbit_positive_summand_bound.md) already gives the constant quotient, the least positive degree via the coefficient ideal, and the singleton tangent bound. The [tangent reconstruction](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/orbit_tangent_attachment_reconstruction.md) gives a stronger one-end reconstruction with actual singleton attachments. These inputs are much richer than the two limiting fibers.

For a full-row-rank polynomial matrix over a field, [Van Dooren–Dopico, Theorem 3.3](https://perso.uclouvain.be/paul.vandooren/publications/VanDoorenD18.pdf#page=8) recovers minimal indices from Sylvester nullities. [Kleiman–Kleppe](https://arxiv.org/abs/2210.10934) give relative Macaulay duality. [Vatne, Theorem 2.22](https://arxiv.org/pdf/math/0210042) treats Cohen–Macaulay enlargements along smooth support by locally free quotients. For linkage use [Franco–Kleiman–Lascu, Proposition 2.3](https://arxiv.org/pdf/math/0003075#page=4) and the repository's [penultimate equation bundle](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md). For the general degree question [Djaljapayan, Theorem 1.1](https://hexagonmath.org/pdf/2612.05475v1#page=1) reports a computer-assisted exclusion of singleton carriers of degree at most five in characteristic zero. No such exclusion is assumed for multiple marks.

The questions left by these results concern how far one can truncate, which failures already occur inside the CI locus, and the comparison between the two bundles. No bibliographic priority is claimed.

## 2. One geometric measurement

Let $W_\eta\subset (R/\mathfrak n^n)^\vee\otimes K$ be the dual of the generic algebra. Intersect it with the functionals killing $\mathfrak n^2$ and vanishing on $1$. Saturate this subspace over the parameter line inside the constant two-dimensional space $(\mathfrak n/\mathfrak n^2)^\vee$. Call the resulting bundle $D_1$. Equivalently take
$$
Q=(\mathfrak n B/\mathfrak n^2 B)_{\rm tf},\qquad D_1=Q^\vee.
$$
The inclusion in the constant plane makes $\mathbf P(D_1)$ a family of directions. A general fixed linear form in the two centered coordinates cuts a divisor on the parameter line where it kills **all** these directions. Its degree, with multiplicity, is $\delta$. For a constant plane or constant line this divisor is empty. Then
$$
\boxed{\beta_1=0,\qquad \beta_2=\delta=-\deg D_1.}
$$
A mark of multiplicity one has only $\beta_1=0$. On the whole disjoint family merge the ordered lists, so two distinct marks already give two zeros.

**Proof.** The augmentation splits by the unit, $B=\mathcal O\oplus N$, $N=\mathfrak nB$. Write $b$ for the smallest summand degree of $N$. The quotient $N\to Q$ shows $\min\deg Q\ge b$. Project $N$ to $\mathcal O(b)$. Precompose with a transverse monomial of maximal total degree for which the composite is nonzero. Such a choice exists since $\mathfrak n^nB=0$ by generic length and flatness. This composite kills $\mathfrak n N$, hence descends to a nonzero map $Q\to\mathcal O(b)$. Thus equality holds. A nonzero globally generated quotient of $\mathcal O^2$ is either trivial of rank two or a line. In both cases its minimum is its degree, measured by the indicated general linear form. This proof makes no assumption on the special fibers or the generic Hilbert function.

For two equations take the generic kernel of their first transverse rows. For any nonzero row $(A,B')$ remove the binary gcd including common endpoint factors. Its primitive kernel $[-B':A]$ has degree $\delta$. If both rows vanish the whole plane survives, giving zero. Recovering only the number requires just the degree of the incidence divisor. This notion of minimality concerns the order of moments, not arbitrary encodings of an integer.

**Coefficient scheme.** Let $J$ be the ideal of all coefficients of both stripped rows. Then
$$
d=\ell(R/J)=\#\{i:\beta_i=0\}.
$$
Indeed the positive summands form an ideal by multiplication of degrees, and all coefficients vanish in the constant quotient by independence of the longitudinal powers. Conversely the constant scheme $R/J$ lies in every punctured fiber and hence in the closure. Its quotient kills all positive summands. Thus $d\ge2$ finishes the calculation, and $d=1$ tells us only that $\delta>0$. The first-order test works without computing $J$.

### The fixed-cycle shear

Use the [example's notation](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/orbit_endpoint_examples.md). Set $h=U-1$, $j=U^3-V^2$, $q_0=U-V$, $\tau=r^5$. The original rows are
$$
f=(1-\tau U^2)h+\tau(1-\tau V)j,\qquad
g=(1+\tau UV)h+\tau(1+\tau U^2)j.
$$
Expanding gives $(1+\tau U^2)^2 f-(1+\tau q_0-\tau^2U^2V)g=\tau q_0 h^2$. Near $\tau=0$ on the smooth $f=0$, $h/\tau$ cuts the two sections simply and $q_0$ cuts the positive one simply. Hence the generic lengths are $3,2$, exhausting degree $20$. Properness also follows from the coprime restrictions $x^2y^2,y^5-x^5$ on $z=w=0$.

For $A_c=F^2+z(Q_{\rm quad}+cz^2)G$ and $G^2$, reduction modulo $G$ and Cartier additivity multiply the cycle by four. The first row is $r^6 f^2+r^9 q_0 g+c r^5g$. The three groups have distinct residues modulo five. At $p_+$ the nonzero shear gives $h,U^2j$ up to units. At zero shear one obtains $h^2,V^2j^2,q_0h,U^2q_0j$, generating $\mathfrak n^2$ since $(U+V)q_0=j-U^2h$. At $p_-$, $q_0$ is a unit. The linear relation is that of $g$ wherever the shear multiplier is generically a unit. Its primitive rows in $h,j$ are $(1,\tau)$ at $p_+$ and $(1-\tau,\tau(1+\tau))$ at $p_-$. The coordinate change to $U,V$ is invertible at each mark.

| Mark | Shear | $J$ | $T(0)$ | $T(1)$ | $(\beta_1,\beta_2)$ |
|---|---|---|---:|---:|---|
| $+$ | $0$ | $\mathfrak n^2$ | 12 | 9 | $(0,0)$ |
| $+$ | nonzero | $\mathfrak n$ | 12 | 11 | $(0,5)$ |
| $-$ | any | $\mathfrak n$ | 8 | 7 | $(0,10)$ |

These are the first two degrees with multiplicity, not the first two strictly positive degrees.

## 3. Exactly which pencil relations to keep

Localize the interpolation modules at the mark and put $E_0=E_{D-2,p}$, $E_1=E_{D-1,p}$, where $D$ is the sum of the widths. Use the padding in the interpolation note for zero widths. The dual multiplication pencil $P=t\mu_s^\vee-s\mu_t^\vee$ presents $B$. Its **left** relations, equivalently right relations of $P^\top$, have dimension
$$
h_j=\dim\ker\big[E_0\otimes k[s,t]_j\xrightarrow{t\mu_s-s\mu_t}
 E_1\otimes k[s,t]_{j+1}\big]
=\sum_i(j+1-\beta_i)_+.
$$
This follows by dualizing the evaluation resolution and taking sections. Therefore $\beta_2=\min\{j:h_j>j+1\}$, with the $j+1$ accounting for all multiples of evaluation at the mark. Equivalently stop when $h_j-h_{j-1}\ge2$, with $h_{-1}=0$.

Even here one may restrict the source to $0:_{E_0}\mathfrak n^2$ and the target to $0:_{E_1}\mathfrak n^2$. The resulting kernel consists of maps $B\to\mathcal O(j)$ killing $\mathfrak n^2B$. Indeed $B$ is generated by $H^0(B)$ and the resolution is $R$-linear. Its dimension is $j+1+h^0(Q^\vee(j))$, giving the same stopping rule. Taking annihilators on this side is essential. Reducing the interpolation modules modulo $\mathfrak n^2$ instead dualizes to a socle test. The full pencil as an unlabelled pair of matrices determines all $\beta_i$. The action of $R$ is needed for the indicated truncation.

## 4. Actual CIs that defeat the coefficient scheme and any fixed relation cutoff

For $k_0\ge1$ put $l=12k_0$ and work in coordinates $[z:x:y:w]$. Set
$$
G=x^4-z^3w,\quad F=y^l-z^{l/4}w^{3l/4},\quad
M_i=z^{3k_0-3}w^{8k_0-1}i^{k_0}\quad(i=y,x).
$$
Take the two pairs
$$
\big(F+M_iG+z^{l-8}G^2,\ G^3\big).
$$
Both have type $(l,12)$ up to order. On $G=0$ the first equation is $F$. The reduced intersection consists of $l$ quartics with $V=1,U^l=1$, as is seen directly on the torus. These transverse intersections exhaust $4l$ and the coordinate boundary adds no curve. The pairs therefore have the same full Chow cycle, with multiplicity three at each mark.

Put $f=U^l-V^{3l/4}$, $g=1-V$. They form local parameters. Dividing the first equation by $r^{3l}$ gives
$$
 f+r^{-d}m_i g+r^{-H}g^2=0,\qquad g^3=0,
 \quad (d_y,d_x)=(k_0,3k_0),\quad H=36k_0-8,
$$
where $m_y=V^{8k_0-1}U^{k_0}$ and $m_x=V^{8k_0-1}$ are units. Thus the global coefficient ideals coincide on the mark torus and equal $(f,g)$. The direction has degree $d$.

To verify that even the pencil dimensions agree, solve $f=A g+B'g^2$. Then $A=-m_i(p)r^{-d}$ and $B'=-r^{-H}+c_1r^{-d}+c_2r^{-2d}$ for constants from the first derivatives of $m_i$. In the basis $g,f,g^2,fg,f^2$ the two nonconstant dual rows are
$$
 (1,A,0,0,0),\qquad(0,B',1,A,A^2).
$$
Their wedge has a constant minor and a unique highest pole of order $H>3d$ in the $g,f$ minor. Consequently the two limits are $\mathfrak n^2$ at zero and $(f,g^3)$ at infinity for both families. The Plücker degree is $H$. This proves
$$
 (\beta_1,\beta_2,\beta_3)=(0,d,H-d),\qquad
 (\dim E_0,\dim E_1)=(H+3,H).
$$
For $k_0=1$ the lists are $(0,1,27)$ and $(0,3,25)$. For $k_0$ larger than any prescribed cutoff the relations through that cutoff consist only of multiples of the constant evaluation in both examples. This concerns low-degree relation spaces, not access to the entire pencil. These examples are arrangements with zero first Chow moment. They do not demonstrate variation inside a singleton CI fiber.

## 5. What the two measurements force on a singleton CI

Let $Z$ be an actual singleton CI of type $a\le b$, $m=ab/4\ge3$, $a,b\ge4$. Set
$$
 L=4(a+b)-14,\qquad Y=Z:C,\qquad H_0=\mathcal O(-4a)\oplus\mathcal O(-4b).
$$
Use the first normal symbol map $\phi:H_0\to N_C^*=\mathcal O(-7)^2$. The [adjugate sequence](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md) gives
$$
 E_Y\simeq\mathcal O(-L)\oplus(\operatorname{coker}\operatorname{adj}\phi)_{\rm tf}.
$$
Consequently $a_1=-L$ is simple. Vanishing of both symbols forces the full list $(-L,-4b,-4a)$ and zero torsion in $M_Y$. In particular no rank greater than three is possible.

Here is a numerical test linking the two bundles. It applies whenever $\beta_2>0$, and more generally whenever $\phi$ has generic rank one. The latter is automatic for an actual predecessor with $\operatorname{rank}E_Y=2$. In this situation the generic tangent is a line, unchanged by removing the socle since $m\ge3$. Thus it can be read from $Y$ alone. Normalize the mark to $(1,1)$ and write its primitive direction in $U-1,V-1$ as $[P:Q]$, of degree $\delta=\beta_2$. Set
$$
 \epsilon_0=[P(0)=0],\qquad \epsilon_\infty=[2Q(\infty)-3P(\infty)=0],\qquad
 c=6+\epsilon_0+\epsilon_\infty-\delta.
$$
The first physical quotient line is $\mathcal O(-c)$. Indeed the two local images at zero are $r^3P,r^4Q$. At infinity the incoming coordinates use $t=U/(Vr)$ and the two coefficients $V^2/U^3,V^3/U^4$. Their differentials give $2Q-3P,3Q-4P$ with factors of orders three and four. Thus the losses are exactly $3+\epsilon_0,3+\epsilon_\infty$ as in the [endpoint proof](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/orbit_tangent_attachment_reconstruction.md).

Put $t_B=\ell(\operatorname{tors}M_Y)$, $D_*=(m-1)c-L$, and $q=\lfloor(m-1)/2\rfloor$. Then
$$
\boxed{\quad a_2=c-14-t_B,\qquad t_B\le D_*\le q t_B.\quad} \tag{1}
$$
In particular the earlier upper bound $\delta\le\lfloor8-L/(m-1)\rfloor\le7$ holds. For a singleton the first eight relation tests, degrees zero through seven, always suffice if the pair exists. The comparison (1) also bounds the **other** second degree, without a classification of successive fiber types.

**Proof of the equality.** The saturated image of $\phi$ is the kernel of $N_C^*\to\mathcal O(-c)$, of degree $c-14$. The actual image loses the common zero divisor of the two symbols. Its length is $t_B$ by the local Smith form of the adjugate sequence, and the torsion-free part of the cokernel of the adjugate is $\operatorname{im}\phi$.

**Proof of the inequalities.** The map from the $(m-1)$st power of the first physical quotient line to the socle $\omega_C(4-a-b)=\mathcal O(-L)$ is generically an isomorphism. Its zero divisor has degree $D_*$. We compare it pointwise with the common zero divisor. This uses the [saturated normal filtration](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/curvilinear_genus_and_defects.md).

Complete at a point using a lifted uniformizer, with DVR $A=k[[u]]$. Let $S$ be the completed CI algebra, free of rank $m$ over $A$, $K_1$ its augmentation ideal, and $F_i$ the saturation of $K_1^i$. The generic cotangent has dimension one, so its algebra is generated by any nonzero cotangent lift and has relation $x^m=0$. Choose transverse coordinates $x,y$ so that $x$ generates $F_1/F_2$ and $y\in F_2$, by a unimodular change over $A$. Then $K_1=(x,y)$ and $F_2=(y,x^2)$ in $S$. Write $b_u=\ell(F_2/K_1^2)$ for the local common zero order. This is the first conormal torsion length, equal to the local torsion length of $M_Y$ by Smith form.

The determinant of multiplication
$$
 x:F_1/F_{m-1}\longrightarrow F_2
$$
has order equal to the local top divisor coefficient $d_u$. Indeed the map respects the saturated flags with shift one. On the graded lines the product of the successive scalar maps is the coefficient of $x^{m-1}$ in a saturated socle frame. Thus $d_u=\ell(F_2/xK_1)\ge b_u$. Modulo $xK_1$, the module $F_2$ is spanned over $A$ by $y,\ldots,y^q$ since $y\in F_2$ and $F_m=0$. Moreover $u^{b_u}y\in K_1^2$, which reduces to a multiple of $y^2$ modulo $xK_1$. Each successive power quotient therefore has length at most $b_u$. This gives $d_u\le q b_u$. Summation proves (1). The local length comparison allows special fibers to jump. The upper factor is attained locally at every even length $m=2h$ by $S=A[x,y]/(x^2-u^b y,y^h)$ with $b>0$. Its basis consists of $y^i,xy^i$ for $0\le i<h$. The first torsion length is $b$ and $x^{2h-1}=u^{(h-1)b}xy^{h-1}$, where $xy^{h-1}$ generates the saturated socle. This checks the local estimate only.

**Example.** A proposed $(6,6)$ singleton has $m=9,L=34$. If $\beta_2=3$, then $c\ge\lceil34/8\rceil=5$ forces both incidences and $c=5$. Now $D_*=6$, giving $2\le t_B\le6$ and
$$
 a_1=-34,\qquad -15\le a_2\le-11.
$$
Under these hypotheses no member of the sextic pencil can have identically zero first symbol. Otherwise its image line would be generated by a single copy of $\mathcal O(-24)$, giving $a_2=-24$. This is a restriction on the proposed stratum, not an exclusion of the entire degree pair.

## 6. A restriction involving two different marks

Let $Z$ now be an entire arrangement and let $i$ be a target with $n_i\ge2$ and $\delta_i=\beta_{i2}>0$. Form $c_i$ as above in normalized coordinates. For $j\ne i$ put $e_{ij}=\ell(C_i\cap C_j)$. At every $j$ with a unique generic tangent and $n_j\ge2$, let $D_j$ be the pure projective double determined by that direction, and $b_{ij}=\ell(C_i\cap D_j)$. Use $b_{ij}=2e_{ij}$ as a conservative bound if the double is unavailable. Then
$$
 L\le(n_i-1)c_i+\sum_{j\ne i}\left(\lfloor n_j/2\rfloor b_{ij}+(n_j\bmod 2)e_{ij}\right). \tag{2}
$$
Indeed the double ideal has image in the square of the generic maximal ideal at $j$. Its $\lfloor n_j/2\rfloor$th power times $I_{C_j}^{n_j\bmod 2}$ kills that component. Without the double just use $I_{C_j}^{n_j}$. Multiply all these separators by $I_{C_i}^{n_i-1}$. The product gives a nonzero map into the socle on $C_i$ by purity and adjunction, as in the [contact proof](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/orbit_mark_forcing.md). On the target it factors through the $(n_i-1)$st tensor power of the first physical quotient and the restriction ideals of the separators. This factorization holds generically, so the kernel maps to zero in the torsion-free socle everywhere. Comparing degrees proves (2). Since $I_{C_j}^2\subset I_{D_j}$ the replacement cannot increase the original separator cost.

For opposite marks $e_{ij}=8$. At either end normalize $j$ and let $v$ be the order of the incoming first tangent coordinate, namely $P$ or $2Q-3P$. In physical deviations $X,Y$ the tangent vector is $(r^3P,r^4Q)$ in the incoming frame. The double is cut by the square of the reduced ideal and the primitive linear equation perpendicular to that vector. The other branch has $X=0$ and $Y$ of order four. Thus the contact there is $\min(8,4+v-\min(v,1))$. For a moving direction $v\le\delta_j$ at either end. Hence for an arrangement consisting only of two opposite marks, both with positive second degree,
$$
 (n_i-1)\delta_i+2\lfloor n_j/2\rfloor(5-\delta_j)_+
 \le 8(n_i+n_j-1)-L. \tag{3}
$$
The same inequality is required with the indices exchanged. This test needs only the two numerical measurements and the marked cycle. For type $(6,6)$ and multiplicities $(5,4)$ the proposed second degrees $(4,1)$ give $32>30$. The separate reduced-contact bounds permit these numbers. This exclusion does not presume the underlying cycle is realizable. For the original quartic–quintic with $(3,2)$ and $(5,10)$ both inequalities are equalities.

## 7. Why this does not recover arbitrary predecessor degrees

For any pure $Y$ the correct construction for $E_Y^\vee$ is the one-shift enlargement of the old moment module modulo that module, in physical frames. In a finite free truncation through order $m$ for a length-$m$ predecessor, let $W$ be the saturated old dual module and $x,y$ physical transverse parameters. Then
$$
 E_Y^\vee=\{\lambda:x\lambda,y\lambda\in W\}/W
$$
locally. This follows by restricting functionals to $I_Y$ and killing $I_C I_Y$. Freeness of the old quotient extends these functionals. Glue with the actual opposite parameter $U/(Vr)$ and take the first two jumps in generic rank of sections after twisting. Equivalently, if $u(d)=h^0(E_Y^\vee(d))$, then $a_i=\min\{d:u(d)-u(d-1)\ge i\}$. The needed extra information concerns new moment directions modulo old ones, including their endpoint lattices.

For a concrete check in the earlier length-four pencil use a nilpotent $z_0^4=0$ and
$$
 U=1+2z_0,\qquad V=1+(3+r)z_0+(r^4+r^3)z_0^2+
 (2r^7+4r^6+\lambda r^5)z_0^3.
$$
At $\lambda=0,1/10$ the tangent direction is identical. For the successive quotients of lengths one through four the maximal degrees of the minors of the coefficient-extraction matrices are $0,1,4,8$ at both values. A constant unit minor exists from the powers of $U-1$, so these are the determinant degrees. The increments $0,1,3,4$ give the actual orbit splitting since the successive extensions by the higher-degree lines split on $\mathbf P^1$. Thus all numerical pencil relations agree. Replaying the physical-lattice calculation gives respectively $(-13,-13)$ and $(-14,-12)$. These are pure predecessors, with no assertion of a CI lift. Even the entire numerical orbit splitting cannot substitute for the physical calculation.

For a fixed predecessor the exact criterion in the penultimate equation note additionally requires the homogeneous sources. A nonzero map $M_Y\to\mathcal O(-L)$ and coprime degree-$a,b$ forms in $I_Y$ suffice. The forms vanish under the map by degree, so the generic intersection has length at least $m$ and Bézout forces equality. In particular, none of the smaller numerical measurements alone certifies existence.
