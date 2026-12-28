# Splitting degrees from two endpoint tests on moments

Let $C=[s^4:s^3z:sz^3:z^4]$ over an algebraically closed field $k$ of characteristic zero, $J=I_C$, and $X$ a pure curve with cycle $m[C]$. Write
$$
E_X=(I_X/JI_X)_{\rm tf}=\bigoplus_{i=1}^{\rho}\mathcal O_{\mathbf P^1}(a_i),
\qquad a_1\le\cdots\le a_\rho.
$$
The degrees refer to $\mathbf P^1$ and $\rho\ge2$ since the generic transverse ideal has height two.

**Answer.** Enlarge the given moment space by one shift in both directions, modulo the old space. Keep the resulting classes regular at all finite points. Their first two successive minima for signed pole order at infinity are $a_1,a_2$. One reduction computes both, even when the rank is large. The second minimum counts independent directions over $k(r)$, so polynomial multiples of the first direction cannot contribute.

## 1. Existing results and the issue for this embedding

- [Vatne, Theorem 2.22](https://arxiv.org/pdf/math/0210042), identifies Cohen–Macaulay enlargements of a Cohen–Macaulay predecessor, between $JI_X$ and $I_X$, with locally free quotients of $I_X/JI_X$ on the smooth support. For a one-step enlargement the quotient is a line and automatically kills torsion.
- [Kleiman–Kleppe, §§3–4](https://arxiv.org/pdf/2210.10934), give relative Macaulay duality over a Noetherian base. Here we only require duals of finite locally free quotients of a truncated polynomial ring.
- [Schoemann–Wiedmann, §2](https://arxiv.org/abs/1712.03056), give the lattice description of vector bundles on the projective line over a field. [Bauch, Proposition 1.10, Theorem 1.12 and Corollary 1.13](https://arxiv.org/pdf/1601.01361), show how a reduced basis of a polynomial lattice realizes the successive minima.

What needs to be supplied for this curve is the pair of regularity tests on the **same** space of new directions. In particular the longitudinal coordinate at the opposite end changes by a nilpotent factor. We give both tests using only moments.

## 2. A new direction on one chart

Use $[1:r:r^3u:r^4v]$ on the torus, and write $x=u-1$, $y=v-1$. Use ordinary moment coordinates $\lambda(x^iy^j)$. If starting from the centered Chow convention, divide the coefficients by the binomial factors and change from $q=u/v,p=1/v$ using $u=q/p,v=1/p$ in the truncated algebra.

On the finite chart the actual transverse coordinates are $G=r^3x$, $F=r^4y$. Put
$$
R=k[r],\quad K=k(r),\quad D=R[G,F]/(G,F)^{m+1}.
$$
Regard the given $m$-plane $W$ as a subspace of $D_K^\vee$, by inserting zero moments in degree $m$ and using
$$
\lambda(G^iF^j)=r^{3i+4j}\lambda(x^iy^j).
$$
Define
$$
L=W\cap D^\vee,\qquad
L^+=\{\lambda\in D^\vee:G\lambda,F\lambda\in L\},\qquad
M_0=L^+/L,
$$
where $(G\lambda)(H)=\lambda(GH)$. Intersection with the polynomial dual means saturation at **all** finite points. This is essential when the supplied rational frame has poles or drops rank.

**Claim.** $M_0$ is the module of sections of $E_X^\vee$ on this chart.

Indeed $J^m\subset I_X$ by generic length and purity. Thus $J^{m+1}\subset JI_X$ and the chosen truncation loses nothing. Write $I$ for the image of $I_X$ in $D$. The algebra $D/I$ is finite torsion-free, hence free over $R$, by purity. Then $L=I^\perp$ and $L^+=((G,F)I)^\perp$. Restriction gives
$$
L^+/L\simeq \operatorname{Hom}_R(I/(G,F)I,R).
$$
Surjectivity follows by extending a functional on $I$ to $D$ using the freeness of $D/I$. This also explains why one must allow a representative to change by an old moment before testing regularity.

## 3. The opposite endpoint without reconstructing equations

On the overlap set
$$
q=u/v,\quad t=q/r,\quad
x'=v^2/u^3-1,\quad y'=v^3/u^4-1,\quad
U=t^3x',\quad V=t^4y'.
$$
These are the actual reversed coordinates since $[x_3:x_2:x_1:x_0]=[1:t:t^3+U:t^4+V]$ in that chart. On the reduced curve $t=1/r$.

For a Laurent representative on the overlap expand the **unweighted** moments as $\lambda=\sum_n r^n\lambda_n$. The opposite physical moments are
$$
\boxed{\displaystyle
(T\lambda)(U^i V^j)=
\sum_n t^{3i+4j-n}\lambda_n\!\left(q^n(x')^i(y')^j\right).
}
$$
Every term is computed modulo $(x,y)^{m+1}$. In particular negative powers of $q$ are finite to the required order. This formula keeps track of the change of base parameter without differentiating a moving frame.

**Proof.** Pair Laurent functionals with functions by taking the constant coefficient. Require $\operatorname{CT}_t(T\lambda)(H)=\operatorname{CT}_r\lambda(H)$ after substitution, for all $H$ on the overlap. Testing $H=t^bU^iV^j$ gives exactly the displayed formula. The coordinate change is invertible and constant coefficients after all Laurent shifts determine every coefficient. The transform therefore identifies the Laurent duals. A functional annihilates an ideal exactly when its constant-coefficient pairing vanishes on the ideal, since the ideal admits all Laurent shifts. Hence $T$ takes old moments to old moments and enlarged moments to enlarged moments.

The transform need not be scalar-linear on representatives. On $L^+/L$ it identifies multiplication by $r$ with multiplication by $t^{-1}$, since $r-t^{-1}=(q-1)/t$ and multiplication by $q-1$ takes enlarged moments into old ones. Equivalently, on an equation $H\in I_X$, the factors $q^b$ in the constant-coefficient test can be replaced by $1$ since $\lambda$ kills $JI_X$. Thus the induced gluing is exactly that of the restricted dual.

Let $M_\infty$ be the regular module over $k[[t]]$ formed as in §2 using the reversed moments and $U,V$. Recover the old space here by transporting its Laurent module and taking its generic span, then saturating. With a finite set of Laurent generators one can close their transforms under both transverse shifts. Indeed $T(r^b\lambda)=t^{-b}q^b T\lambda$, with $q$ acting by dual multiplication in the new coordinates, so those shifts suffice.

## 4. The two minima

For an integer $d$ let
$$
V_d=\{\xi\in M_0:t^d T\xi\in M_\infty\},\qquad h(d)=\dim_k V_d.
$$
A negative pole bound requires vanishing. Equivalently, for each $\xi$ one may add old moments in the opposite chart before checking the orders of $t^dT\xi$. These are precisely the sections of $E_X^\vee(d)$ on $\mathbf P^1$. Therefore
$$
h(d)=\sum_i\max(0,d-a_i+1),\qquad
h(d)-h(d-1)=\#\{i:a_i\le d\}.
$$
In particular
$$
\boxed{\displaystyle a_j=\min\{d:\dim_K\langle V_d\rangle_K\ge j\},\qquad j=1,2.}
$$
The same formula holds through rank $\rho$. The rank can jump as $X$ varies without requiring a new rule.

**A direct Plücker version.** Let $\Omega$ be the wedge of any generic basis of the old opposite physical moments. For a vector or wedge let $\nu$ be the least $t$-order of its coordinates. For $j=1,2$ put
$$
b_j=\min_{\xi_1,\ldots,\xi_j}
\left[\nu(\Omega)-\nu\!\left(\Omega\wedge T\lambda_1\wedge\cdots\wedge T\lambda_j\right)\right],
$$
where $\xi_i\in M_0$ are generically independent and $\lambda_i$ are representatives. Then
$$
a_1=b_1,\qquad a_2=b_2-b_1.
$$
Indeed rescaling $\Omega$ cancels, and adding an old moment to any representative leaves the wedge unchanged. Take a basis of the saturated old module and extend it to an ambient integral basis. The order difference is then exactly the signed pole order of the wedge of the new classes. The enlarged module is saturated, so the quotient by the old module is saturated in the ambient quotient as well. In a split frame the smallest pole order of such a wedge is $a_1+\cdots+a_j$, attained by the first $j$ basis elements.

**Finite calculation without a search over $d$.** Choose any $k[r]$-basis $\xi_i$ of $M_0$. Let $d_i$ be the signed pole order of $T\xi_i$ in the opposite quotient. Its leading vector is the residue of $t^{d_i}T\xi_i$ in $M_\infty/tM_\infty$. Whenever these vectors satisfy a relation with coefficients $c_i\in k$, choose $j$ of largest $d_j$ in the relation, normalize $c_j=1$, and replace
$$
\xi_j\ \longleftarrow\ \xi_j+\sum_{i\ne j,\ c_i\ne0} c_i r^{d_j-d_i}\xi_i.
$$
This preserves the polynomial basis and strictly decreases $d_j$. The sum of the pole orders is bounded below by the signed pole order of the determinant. At termination the leading vectors are independent, so the normalized vectors form an integral basis at infinity. The sorted $d_i$ are the splitting degrees. This implements polynomial lattice reduction directly on moment classes.

## 5. Checks and scope

**The earlier pencil.** Use the coordinates of §5 of *STCI-moving-moments-and-endpoint-lifts.md*. To give the moment input explicitly, set $z^4=0$ and
$$
u=1+2z,\qquad
v=1+(3+r)z+(r^4+r^3)z^2+(2r^7+4r^6+cr^5)z^3.
$$
The four rows are coefficient extraction in $1,z,z^2,z^3$. In the finite frame dual to $G^4$ and the adjusted equation of that note, the two transported columns in suitable integral frames at infinity are
$$
(t^{14},\mu t^{13}),\qquad (0,t^{12}),\qquad \mu=\tfrac12-5c.
$$
More explicitly, for this example use $G=r^3z$ and $F=r^4(v-1-3z-rz)$ as the two finite coordinates. The adjusted equation is
$$
F-(r^2+r)G^2-(2r^2+4r+c)G^3-(5r^2+15r+5+5c)G^4.
$$
Use $U=t^3x'$ and the sheared $V=t^4(y'-(t+3)x'/2)$ at infinity.

For clarity, these columns follow from the endpoint expansion in that note. Write $V=b_*U^2+d_*U^3+e_*U^4$ in its sheared coordinates with the free coefficient $H=0$, and put $\beta=t^3b_*$, a unit. Use the equations $V^2$ and $U^2-V/b_*+(d_*/b_*^2)UV$. They generate the restricted conormal at infinity since the predecessor has basis $1,U,V,UV$ and the second equation eliminates $U^2$ modulo $V^2$. The linear part of the sheared $V$ is $-t^9F$, and $U=2t^5G$ on the transverse tangent. Their values on the first finite direction are $16\beta^2t^{14}$ and that quantity times $d_*^2/b_*^4-e_*/b_*^3$. Their values on the second are $0,t^{12}/\beta$, by the linear part of $V$. Dividing the first row by $16\beta^2$ and multiplying the second by $\beta$ leaves the off-diagonal term $\mu t^{13}$ modulo $t^{14}$, using $e_*=(10c-1)/(32t^{10})+O(t^{-9})$. Subtract an integral multiple of the first row to obtain the displayed columns.

For $\mu=0$ the pole orders already give $(-14,-12)$. Otherwise the second column minus $r/\mu$ times the first column is $(-t^{13}/\mu,0)$. The two independent leading vectors give $(-13,-13)$. Thus the earlier jump is visible before constructing any fifth lift.

**Unbounded rank.** For $I_X=J^h$, all moments of total degree below $h$ are present. The quotient adds the homogeneous degree $h$ part. Consequently $E_X=\operatorname{Sym}^h N_C^*=\mathcal O(-7h)^{h+1}$ and both minima are $-7h$. The same calculation applies when special fibers change their Hilbert function, because the modules are constructed by saturation on the curve.

**What follows for induction.** For a fixed predecessor the degrees of the possible new line quotients are $\{a_1\}\cup\{d\in\mathbf Z:d\ge a_2\}$. A single positive-degree binary form has a zero, whereas two forms of nonnegative degrees can be chosen with no common zero. A lift of degree $d$ adds $4n+1+d$ to the Hilbert polynomial. This determines every next polynomial over the supplied $W$. Determining the next moment space requires retaining the chosen quotient. The calculation does not classify the minima attained as $W$ varies.

The accompanying Python implementation uses exact rational arithmetic and polynomial saturation. Its input is a list of ordinary moment rows in $u-1,v-1$. Its checks include a moving rank-three example, the two pencil values, powers of the curve ideal, and a rational change of input basis with finite poles.

