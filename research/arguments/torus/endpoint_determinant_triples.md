# The quadric and the two quartic nets from determinant triples

*Rational quartic STCI · Arbitrary degrees · Algebraically closed field of characteristic zero*

Source: December 18–23 note `STCI-determinant-triples-and-the-quartic-nets.md` and the earlier determinant frames. The reduced-support interpolation spaces are those of the [endpoint delta account](arrangement_endpoint_delta.md); here the new object is their action in the actual CI. The [paired gluing companion](endpoint_log_adjoint_gluing.md) identifies the additional restriction shared by the two endpoint systems.

Let $Z=V(F_a,G_b)$ be a proper complete intersection in $\mathbf P^3_{[z:x:y:w]}$ with entire cycle $\sum n_i[C_i]$. The $N$ distinct reduced branches, in the affine chart of the homogeneous Chow marks $[1:u_i:v_i]$, are the closures of $[1:t:u_it^3:v_it^4]$ with $u_iv_i\ne0$. Put $A=k[z,x,y,w]/(F,G)$ and $d=a+b-4$. All divisibilities below are in $A$. The coordinates are nonzerodivisors by purity. We never assume either equation is an eigenform or prescribe the transverse Artin algebras.

**Main result.** Two scalars determine the restriction of a log adjoint to each endpoint scheme. One scalar is shared by both ends. The three measurements are the coordinates of the two quartic nets and their common quadric projection. Higher divisibility is governed by the same three functions. In particular, a third power of one endpoint coordinate forces a first power of the other.

## 1. One common normalization

On $z=1$ write the equations as a matrix times the ordered column $(y-u_it^3,w-v_it^4)^t$, with $t=x$. Write $\Delta_i$ for its determinant modulo $(F,G)$. The [Scheja–Storch determinant lemma](https://arxiv.org/pdf/2111.06848#page=2) applies to the two nested regular sequences. It identifies $(\Delta_i)$ with $\mathcal D_i=\operatorname{Ann}_{\mathcal O_Z}\mathcal I_{C_i/Z}$, and its annihilator with $\mathcal I_{C_i/Z}$. By [Noether linkage](https://arxiv.org/pdf/math/0003075#page=4) for the smooth subcurve $C_i$ of the complete intersection,
$$
\mathcal D_i(d)=\omega_{C_i},\qquad
V_i=H^0(\mathcal D_i(d+1))=H^0(\mathbf P^1,\mathcal O(2)).
$$
The first triple, in a common adjunction normalization, is
$$
(P_i^+,P_i^0,P_i^-)=v_i\Delta_i(1,t,u_i^-t^2),
\qquad u_i^-=\frac{v_i^2}{u_i^3},\quad v_i^-=\frac{v_i^3}{u_i^4}.
$$
In degree $d$ define the meromorphic class $L_i$ by $\Delta_i/t$ on $z=1$. On $w=1$ it is $\Delta_i^-/s$ for $s=y/w$ and the ordered branch equations $(z/w-v_i^-s^4,x/w-u_i^-s^3)$. Indeed the branch parameter changes by $s=(u_i/v_i)/t$, and the determinant transition is $\Delta_i^-=(u_i/v_i)t^{-2}(w/z)^{-d}\Delta_i$. The transition follows by comparing the dehomogenized equation determinant (factor \( (w/z)^{-a-b} \)) and the branch normal coordinate determinant (factor \( q_i^{-1}t^2(w/z)^{-4} \)); indeed the new ambient coordinate Jacobian is \( -(w/z)^{-4} \) and \( ds/dt=-q_i/t^2 \). The branch annihilator kills the error in evaluating these factors on the reduced branch. Consequently, as homogeneous meromorphic sections,
$$
P_i^+=v_ixL_i,\qquad P_i^0=v_i(x^2/z)L_i,\qquad P_i^-=v_i^-yL_i.
$$
All three spaces of coefficients can therefore be compared in the same frame.

Here is the elementary endpoint test used throughout. For $D(c)=\sum c_i\Delta_i$ and $h\ge1$,
$$
t^h\mid D(c)\quad\Longleftrightarrow\quad
\sum_i c_i u_i^p v_i^r=0\quad(3p+4r<h,\ p,r\ge0). \tag{1}
$$
To see sufficiency, take for $H=F,G$ the polynomial rows
$$
\left(\frac{H(t,y,w)-H(t,U,w)}{y-U},
\frac{H(t,U,w)-H(t,U,V)}{w-V}\right).
$$
Evaluate their common determinant at $(U,V)=(u_it^3,v_it^4)$ and expand. For necessity multiply by $y^pw^r$, cancel $t^{3p+4r}$ and reduce modulo $t$. All $\Delta_i$ there are the same [nonzero socle generator](https://arxiv.org/pdf/1608.05669#page=6). The minus endpoint has the identical test with $s,u_i^-,v_i^-$. More generally, regularity of a sum of terms $t^{-h}D(c_h)$ at the plus endpoint is equivalent to the separate moment tests at each distinct pole order: multiply the highest pole $H$ by $t^{H-3p-4b}y^pw^b$ for $3p+4b<H$, reduce modulo $t$, and then descend after removing its now regular contribution. The other end is identical.

In particular,
$$
L(c)=\sum c_iL_i\in A_d\quad\Longleftrightarrow\quad\sum c_i=0. \tag{2}
$$
Sections lift to $A$ by the Koszul resolution of the complete intersection. The map on balanced tuples is injective by restriction to the generic factors. The [projection Jacobian](endpoint_jacobian_transfer.md) with coefficients $\rho_i$ gives $J_\rho=4zwL(c)$ for $c_i=n_i\rho_i$.

## 2. Why precisely these surfaces?

Ask which homogeneous monomials, divided by powers of the two endpoint coordinates of the same total degree, act by a constant on each $L_i$. Since the branch ideal kills $L_i$, we may evaluate on the reduced branch. A monomial $z^\alpha x^\beta y^\gamma w^\delta$ has parameter exponent $\beta+3\gamma+4\delta$, so an endpoint denominator exists exactly when $\beta\equiv\gamma\pmod 4$. Factor out the largest power of $xy$. The remainder uses $z,w$ and a power of $x^4$ or $y^4$. Thus all the ratios are generated by
$$
q=\frac{xy}{zw},\qquad h_+=\frac{x^4}{z^3w},\qquad h_-=\frac{y^4}{w^3z},
\qquad h_+h_-=q^4.
$$
There are no further universal polynomial relations. Reduce every monomial using $h_+h_-=q^4$ and the surviving monomials are distinct Laurent characters of the ambient torus. A finite arrangement imposes its own further relations.

The first spaces are obtained by keeping the denominator fixed and allowing every monomial numerator of the requisite weight.

| Denominator | Numerator space | Column on branch $i$ after division |
|---|---|---|
| $zw$ | $\langle xy,zw\rangle$ | $(q_i,1)$ |
| $z^3w$ | $\langle x^4,z^2xy,z^3w\rangle$ | $(h_{+,i},q_i,1)$ |
| $w^3z$ | $\langle y^4,w^2xy,w^3z\rangle$ | $(h_{-,i},q_i,1)$ |

Here $q_i=u_i/v_i$, $h_{+,i}=1/v_i$, and $h_{-,i}=u_i^4/v_i^3$; in homogeneous mark coordinates $[w_i:u_i:v_i]$ these are $q_i=u_i/v_i$, $h_{+,i}=w_i/v_i$, $h_{-,i}=u_i^4/(w_iv_i^3)$. The net columns are projectively $[1:u_i:v_i]$ and $[1:u_i^-:v_i^-]$. Dropping the first coordinate gives the same quadric pencil. With denominator $z^2w^2$ one gets the symmetric square of that pencil. This classification concerns scalar actions with the specified endpoint denominators. A general quartic surface need not belong to either net.

## 3. What divisibility means on the whole scheme

For a tuple $f$ of mark values let $\langle c,f\rangle=\sum c_if_i$. Write $fc$ for componentwise multiplication. The three multiplication laws are
$$
xyL(c)=zwL(qc),\qquad
x^4L(c)=z^3wL(h_+c),\qquad
y^4L(c)=w^3zL(h_-c).
$$
These identities hold on the thickening because the branch ideals annihilate $L_i$. For balanced $c$ one has
$$
\begin{aligned}
zw\mid xyL(c)&\iff\langle c,q\rangle=0,\\
w\mid L(c)&\iff\langle c,q\rangle=\langle c,h_+\rangle=0,\\
z\mid L(c)&\iff\langle c,q\rangle=\langle c,h_-\rangle=0.
\end{aligned} \tag{3}
$$
The first equivalence follows from (2) and cancellation of the regular product $zw$. For the second, at $z=1$ the quotient $L(c)/w$ is $t^{-5}D(c/v)$. The weights below five in (1) give $1,u,v$, which pair with $c/v$ to give $h_+,q,1$ paired with $c$. The other endpoint is symmetric. This proves sufficiency even in the presence of nilpotents.

In fact, write $E_0=Z\cap V(w)$ and $E_\infty=Z\cap V(z)$, and use the endpoint affine frames. All $zwL_i$ give the same socle generator $\epsilon_p$ on a given endpoint plane, by the change-of-generators determinant $v_it^3$ at zero and its mirror at infinity. Thus
$$
\begin{array}{c|cc}
 & E_0 & E_\infty\\ \hline
xy L(c) &\langle c,q\rangle\epsilon_0&\langle c,q\rangle\epsilon_\infty\\
x^4 L(c)&\langle c,h_+\rangle\epsilon_0&0\\
y^4 L(c)&0&\langle c,h_-\rangle\epsilon_\infty
\end{array}
$$
The two measurements in either column detect the entire restriction of $L(c)$ by (3). They need not be independent on a special arrangement.

### The five adjacent quotients

Each row below starts from the original triples. A sum with coefficients $c_i$ is divisible by the indicated denominator exactly when the corresponding columns have relation $c$. All quotients have degree $d-1$.

| Numerator per branch | Divisor | Pole orders before cancellation | Column |
|---|---|---|---|
| $P_i^+$ | $xw$ | $(5,1)$ | $(1,u_i,v_i)$ |
| $P_i^+$ | $zw$ | $(4,2)$ | $(1,u_i)$ |
| $P_i^0$ | $zw$ | $(3,3)$ | $(1,u_i^2/v_i)$ |
| $P_i^-$ | $zw$ | $(2,4)$ | $(1,u_i^-)$ |
| $P_i^-$ | $yz$ | $(1,5)$ | $(1,u_i^-,v_i^-)$ |

The outside rows follow from (3) after rescaling by $v_i$ or $v_i^-$. For the inside rows, the plus-frame quotients per branch are $t^{-4}\Delta_i$, $t^{-3}\Delta_i$ and $u_i^-t^{-2}\Delta_i$. The minus-frame quotients are $u_i s^{-2}\Delta_i^-$, $(u_i^2/v_i)s^{-3}\Delta_i^-$ and $s^{-4}\Delta_i^-$. Apply (1).

### A consequence for the actual log zeros

On the smooth plus pencil let $\tau_i=q_i+Sh_{+,i}$. At a finite nonpole log zero $\zeta$ take $c_i=n_i/(\zeta-\tau_i)$. Balance gives
$$
\langle c,q\rangle+S\langle c,h_+\rangle
=\sum_i\frac{n_i\tau_i}{\zeta-\tau_i}=-\sum_i n_i=-m.
$$
Thus the divided adjoint is always nonzero on $E_0$. More precisely $(xy+Sx^4)L(c)|_{E_0}=-m\epsilon_0$ in the $z=1$ frame. The same identity holds over the zero scheme of the logarithmic differential, since the discarded term is $\zeta\sum c_i$. For the opposite pencil exchange the endpoints. This uses characteristic zero.

## 4. Geometric consequences for arrangements

**Two different kernels.** The matrix with columns $(h_{+,i},q_i,1)$ has a right kernel of dependencies among marks. By (3) this is precisely the space of $c$ for which $w\mid L(c)$ and $L(c)$ is global. Its left kernel is the space of quartic equations in the plus net containing the reduced arrangement. In particular, the rank of the restriction of balanced log adjoints to $E_0$ equals the matrix rank minus one. There is a common member of the net exactly when this restriction has rank at most one. Apply the same argument at $E_\infty$.

**Both nets at once.** If $q$ is constant on the marks, the shared quadric gives a quartic in each net by multiplication by $z^2$ and $w^2$. Otherwise, if both nets have a common member on the arrangement, there are affine functions $A+Bq$ and $C+Dq$ giving $h_+$ and $h_-$ respectively. Each $q_i$ determines the mark, and
$$
q_i^4-(A+Bq_i)(C+Dq_i)=0.
$$
Hence there are at most four distinct marks. If there are four, their unweighted sum of $q_i$ is zero. This assertion concerns reduced support. It does not assert that either quartic contains a thickening or that four marks are necessary.

**All higher orders.** Let $W_r^+$ be the span of the evaluation vectors
$$
q^i h_+^j\quad(i+j\le r),\qquad
q^i h_-^j\quad(i+3j\le r)
\qquad(i,j\ge0).
$$
Define $W_r^-$ by exchanging $h_+,h_-$. Then for any $r,s\ge0$,
$$
\boxed{L(c)\text{ is global and }w^rz^s\mid L(c)
\iff c\perp W_r^++W_s^-.} \tag{4}
$$
Indeed $L(c)/w^r$ in the plus frame is $t^{-4r-1}D(c/v^r)$. Equation (1) asks for the moments of $u^p v^{b-r}$ with $3p+4b\le4r$. Write these as $q^p h_+^{r-b-p}$. For a negative exponent $-j$, use $q^{p-4j}h_-^j$, where $p\ge4j$. These substitutions are reversible. The endpoint divisors are disjoint on $Z$, so one may divide simultaneously.

The first two positive levels at zero test lines and conics in the plus plane. The third tests cubics there and also the opposite quartic coordinate $h_-$. In general $W_{\lfloor r/3\rfloor}^-\subset W_r^+$, so
$$
w^r\mid L(c)\quad\Longrightarrow\quad z^{\lfloor r/3\rfloor}\mid L(c)
$$
with the symmetric implication after exchanging the ends.

**A necessary test for a cycle with repetitions.** If any label repeats, then
$$
\boxed{W_r^++W_s^-=k^N\qquad(r+s=d-1).} \tag{5}
$$
Otherwise (4) produces a nonzero degree-one class $L(c)/(w^rz^s)$. On a repeated branch its ordinary restriction vanishes. Indeed the generic socle is in the maximal ideal of the nonfield Artin algebra, and all the other branch terms vanish there. The class would therefore be a plane containing a nondegenerate rational quartic. This is impossible. The test is automatic for a singleton.

More generally let $Y_{\mathrm{rep}}$ be the reduced union of repeated components and take $j=d-r-s\ge0$. Division in (4) is injective on its coefficient space. It gives
$$
\operatorname{codim}_{k^N}(W_r^++W_s^-)
\ \le\ \dim(I_{Y_{\mathrm{rep}}})_j-\dim(I_Z)_j.
$$
In degree two the right side is at most one if there is a repeated component. If the repeated labels have different $q_i$, the right side is zero. Thus a deficiency at $r+s=d-2$ forces all repeated components to share a quadric. Indeed each translate has the unique quadric $xy-q_i zw$.

There is also a test using the larger generator degree. Suppose $a\le b$, $0\ne c\perp W_r^++W_s^-$, and $j=d-r-s\ge0$. Every degree-$l$ surface through the reduced union of the active labels ($c_i\ne0$) annihilates $H=L(c)/(w^rz^s)$. If $j+l<b$, then $F$ divides the product of each such equation with a polynomial lift $\widehat H$. Hence the system has the positive-degree fixed factor $F/\gcd(F,\widehat H)$ whenever it is nonempty. This uses the two generators separately.

## 5. Where the actual two equations enter the multiplication table

The preceding moment spaces can be computed before $F,G$ are known. Here is a complementary calculation with the actual homogeneous lifts. It explains the information retained by the five linear multiplication relations on each triple.

Fix a label, suppress the subscript, and put $\lambda=v/u$. Normalize the triple as
$$
R=(P^+/v,\ P^0/v,\ P^-/(u^-v)).
$$
On $z=1$ this is $\Delta(1,t,t^2)$. The kernel of multiplication $S_1\otimes V_i\to A_{d+2}$ for $S=k[z,x,y,w]$ has dimension five. The twelve products give exactly the seven powers $t^0,\ldots,t^6$ times $\Delta$ on the chart. Five independent relations are the columns of
$$
B=\begin{pmatrix}
x&0&y&w&0\\
-z&x&0&-\lambda y&w\\
0&-z&-ux&0&-\lambda y
\end{pmatrix},\qquad RB=0\text{ in }A.
$$
Two dependencies $Bh=Bk=0$ follow directly, with
$$
h=(w,-\lambda y,0,-x,z)^t,\quad
k=(\lambda y^2,-uxw,zw-\lambda xy,-zy,ux^2)^t.
$$
The third entry of $k$ is the quadric. With $D_{ij}=h_i k_j-h_j k_i$, the three minors $D_{45},D_{15},D_{12}$ give, up to nonzero scalars, the cubics
$$
z^2y-ux^3,\qquad zy^2-(u^2/v)x^2w,\qquad w^2x-u^-y^3.
$$
The complementary maximal minors of $B$ agree with the $D_{ij}$ up to signs. They cut out the quartic curve scheme-theoretically in projective space, since they generate the three cubics and the coordinate multiples of the quadric. The [ordinary monomial quartic ideal](https://www.macaulay2.com/doc/Macaulay2/share/doc/Macaulay2/Macaulay2Doc/html/_monomial__Curve__Ideal.html) is obtained by diagonal rescaling. For one branch the two-dimensional space of plus-net equations through it is spanned by the quadric times $z^2$ and the first cubic times $x$. For the other net use $w^2$ and the last cubic times $y$.

**Lifting the relations.** Choose arbitrary polynomial lifts $\widehat R$ of the triple. Because the degree of each entry of $\widehat R B$ is $a+b-2$, there are unique rows $U,V$ of degrees $b-2,a-2$ such that
$$
\widehat R B=F U+G V.
$$
They satisfy
$$
\boxed{Uh=Vh=0,\qquad Uk=G,\qquad Vk=-F.} \tag{6}
$$
Indeed the Koszul relation of $F,G$ gives the first two equalities by degree, and gives $Uk=\mu G$, $Vk=-\mu F$ for a scalar $\mu$.

To fix $\mu$, work on $z=1$ with $Y=y-ux^3$, $W=w-vx^4$, $F=A_1Y+B_1W$, $G=C_1Y+D_1W$. For the affine lift $\Delta(1,x,x^2)$, where $\Delta=A_1D_1-B_1C_1$, direct multiplication gives the row
$$
U_0=(0,0,D_1,-C_1-\lambda xD_1,-xC_1-\lambda x^2D_1),
\qquad U_0 k=G.
$$
The other row is obtained by replacing $(C_1,D_1)$ with $(-A_1,-B_1)$. A different affine lift changes $U_0$ by a row times $B$ and a row times $G$, by the Koszul relation. Thus $\mu-1$ is a polynomial combination of the entries of $k$ on this chart. They all vanish at $p_0$, so $\mu=1$.

The symbolic identities involving $B,h,k$ and the affine rows, along with finite cost-table controls, are reproduced by `python3 research/computations/verify_endpoint_determinant_compatibility.py` ([script](../../computations/verify_endpoint_determinant_compatibility.py)). The finite enumeration is not the proof of the all-order monomial identity.

In particular every branch gives the **same** pair of equations on the right of (6), despite having a different matrix $B$. This is a compatibility of the lifted relations. The coefficient rows require the presentation by $F,G$. The abstract three-dimensional spaces or their moment kernels alone do not reconstruct those rows or decide which multiple structures occur.

The [weighted Jacobian character test and compression](marked_character_and_residual_tests.md#exact-incidence-on-the-jacobian-span) recover the same trace components from a proper pair and give the stable test-curve zero spectra. The compression does not replace the higher endpoint determinant compatibility studied here.
