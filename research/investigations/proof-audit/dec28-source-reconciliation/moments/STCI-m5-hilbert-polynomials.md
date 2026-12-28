# Hilbert polynomials of pure quintuple structures on the rational quartic

Let $C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3$ over an algebraically closed field of characteristic zero. Put $J=\mathcal I_C$ and $V=N_C^*=\mathcal O(-7)^2$. Degrees on $C$ refer to $\mathbf P^1$. We consider pure embedded curves of cycle $5[C]$ without a complete intersection or smoothing assumption.

**Result.** For $P(n)=20n+\chi$ the possibilities are

| Generic maximal-ideal Hilbert function | Attainable $\chi$ |
|---|---|
| $(1,2,2)$ | $\chi\ge-37$ |
| $(1,2,1,1)$ | $\chi\ge-42$ |
| $(1,1,1,1,1)$ | $-55,-51,-49$ and every $\chi\ge-47$ |

In particular the maximum arithmetic genus is $56$. The third row contains the other two ranges. In particular $20n-50$, the polynomial of a $(4,5)$ complete intersection, is absent. For a fixed generically curvilinear quadruple, the possible fifth-layer degrees depend on a single new minimum supporting degree once the earlier multiplication divisors are known. Section 5 gives a counterexample to predicting it from the previous minima, even with the triple fixed.

**Scope and sources.** We use the Cohen–Macaulay filtration on a smooth support inside a smooth threefold and the extension correspondence of [Bănică–Forster, §§3.7–3.9 and 4.1](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf) and [Vatne, Theorem 2.22](https://arxiv.org/pdf/math/0210042). In particular, for a Cohen–Macaulay predecessor $X$, extensions between $J\mathcal I_X$ and $\mathcal I_X$ correspond to locally free quotients of $\mathcal I_X/J\mathcal I_X$. To keep $X$ as the canonical predecessor, the last power must survive generically. The line bundle lifting criterion is also described in [Hitching, §1](https://arxiv.org/pdf/math/0610970). We use the double and triple computations of *STCI-pure-triple-structures.md* and *STCI-m4-multiplication-and-lifting.md*. The numerical range here is a calculation for this embedding. The accompanying **stci_m5.py** verifies the coefficient and elimination steps by exact arithmetic.

## 1. The two branches containing the full first neighborhood

At the generic point the local algebra has embedding dimension at most two. If its degree-one part has dimension two, there are two dimensions left after degrees zero and one. This gives exactly the first two rows. The graded bundles on $C$ come from the pure hulls of intersections with successive infinitesimal neighborhoods. A rank-$a$ bundle of degree $b$ contributes $4an+a+b$.

**Type $(1,2,2)$.** Take a rank-two bundle quotient of $\operatorname{Sym}^2 V=\mathcal O(-14)^3$. Its kernel is $\mathcal O(-14-j)$, $j\ge0$. All $j$ occur by a basepoint-free triple of degree $j$. The rank-two quotient has degree $-28+j$. Adding the layers $\mathcal O$ and $V$ gives $\chi=-37+j$.

**Type $(1,2,1,1)$.** Over the function field write $uv=B(u,v)z$ and $uz=\lambda(u)w$ for generators of degrees two and three. Associativity implies $\ker\lambda\subseteq\operatorname{rad}(B)$, so $B$ has rank one. The quadruple's quadratic quotient therefore factors through the Veronese conic, giving $V\twoheadrightarrow L=\mathcal O(d-7)$ with kernel $K=\mathcal O(-7-d)$. Its canonical quadruple is $X$ with $\mathcal I_X=J\mathcal I_D$, where $D$ is the corresponding double. Locally these ideals are $(F^2,FG,G^3)$ and $(F,G^2)$.

The first four layers give $\chi_X=2d-24$. The last line has degree $f\ge3d-21$ by the nonzero product from $L^3$. Thus $\chi\ge5d-44$, which for $d\ge1$ is already above $-42$.

For $d=0$, $V=K\oplus L$. Put $E_D=\mathcal I_D/J\mathcal I_D$. Multiplication identifies
$$
\mathcal I_X/J\mathcal I_X
=(V\otimes E_D)/(K\otimes L^2)
\simeq K^2\oplus(L\otimes E_D).
$$
Indeed the only kernel generator is $F\otimes G^2$. The two splittings of $E_D$ are $(-9,-12)$ on the two coordinate directions and $(-10,-11)$ elsewhere, as recalled in §3. Thus $f\ge-19$ and equality occurs on a coordinate direction. Off those directions $L\otimes E_D=\mathcal O(-17)\oplus\mathcal O(-18)$ gives every $f\ge-18$. One can always choose the map nonzero on the distinguished $L^3$. This gives exactly $\chi=f-23\ge-42$.

## 2. The two products that control the fifth layer

Suppose all five generic layers are lines. Write them as $\mathcal O,L,M,N,P$ with
$$
L=\mathcal O(d-7),\qquad M=L^2(\Delta),\qquad N=L^3(\Delta+\Gamma).
$$
Set $\ell=\deg\Delta$, $\gamma=\deg\Gamma$, and form the coefficientwise maximum
$$
H=\max(2\Delta,\Delta+\Gamma)=\Delta+\max(\Delta,\Gamma),\qquad h=\deg H.
$$
Both $M^2$ and $LN$ map into $P$ with the same composite from $L^4$. Their sum is $L^4(H)$. Hence $P=L^4(H+\Omega)$ for some effective $\Omega$. Write $\omega=\deg\Omega$. Additivity now gives
$$
\boxed{\chi=\chi_0+\omega,\qquad \chi_0=-65+10d+2\ell+\gamma+h.} \tag{1}
$$
Equivalently, $h=2\ell+\gamma-\deg\min(\Delta,\Gamma)$. This is the first point where the relative positions of earlier defects enter the numerical lower bound.

Let $X$ be the quadruple with triple $Y$. The exact sequence needed for the next lift is
$$
0\longrightarrow A_4=L^4(H)\longrightarrow E_X=(\mathcal I_X/J\mathcal I_X)_{\rm tf}
\longrightarrow B_4=K(-\Delta-\Gamma)\longrightarrow0. \tag{2}
$$

**Local proof.** Choose $F,G$ lifting a frame of $K$ and a lift of a frame of $L$. Take equations $A,D$ for $\Delta,\Gamma$, and use functions $B,C_1$ with $(A,B)=(D,C_1)=(1)$ as unit ideals. Write
$$
H_3=AF-BG^2,\quad T=uG^3+vFG,\quad uA+vB=1,\quad H_4=DH_3-C_1 T.
$$
The quotient construction gives $\mathcal I_Y=(H_3,F^2,FG,G^3)$ and $\mathcal I_X=(H_4,F^2,J\mathcal I_Y)$. The linear image of $H_4$ is $AD F$. To compute the kernel modulo torsion work in the generic fiber, with $H_4=0$ and $G$ the transverse parameter. The products spanning the kernel have fourth coefficients generated by
$$
1,\quad B/A,\quad B^2/A^2,\quad C_1/(AD).
$$
Indeed these come from $G^4,FG^2,F^2,GH_3$. Their largest pole order is exactly $\max(2\operatorname{ord}A,\operatorname{ord}A+\operatorname{ord}D)$. This proves (2).

**Numerical lifting rule.** Let $b=\deg B_4-\deg A_4=21-5d-\ell-\gamma-h$. The class $e_X$ of (2) lies in $H^1(\mathcal O(-b))$. Let $r_X$ be the smallest degree of an effective divisor killing this class after twisting, with $r_X=0$ for a split extension. The full answer over this quadruple is
$$
\boxed{\begin{array}{ll}
 b\le0 & \omega\ge0,\\
 b>0 & \omega=r_X\quad\text{or}\quad \omega\ge b-r_X.
\end{array}} \tag{3}
$$
For $b>0$, Riemann–Roch applied to $E_X^\vee\otimes A_4(\lfloor b/2\rfloor)$ gives a map nonzero on $A_4$, so $r_X\le\lfloor b/2\rfloor$. A lift at minimum degree has no base point. Its kernel is $B_4(-R)$ for a minimum divisor $R$, and the resulting sequence splits since $H^1(B_4A_4^{-1}(-2R))=0$. The line quotient degrees of the two summands give (3), excluding maps that kill $A_4$. For $b\le0$ the original sequence splits and the same quotient argument applies.

For $b\ge2$, view $e_X$ as a functional on binary forms of degree $b-2$. Killing it by a divisor means the functional factors through restriction to that divisor. A sum of $r$ nonzero evaluations at distinct points with $2r\le b$ has minimum supporting degree $r$, by interpolation on the union with any proposed smaller support. We use the same observation for earlier lifts.

## 3. Finding the range

The following table gives the small cases needed for the proof. All entries with $d=0,\ell\le3$ and the quadric row follow from the earlier classification and the fourth coefficients in §6. Section 4 treats the remaining pairs that can contribute below $-47$. In the table $z=t/s$ and the pair is the first quotient in the balanced conormal frame. We use endpoint reversal and longitudinal scaling to choose representatives.

| $(d,\ell,\gamma)$ | Pair $(p,q)$ | $\chi_0$ | $b$ | $r_X$ | Resulting $\chi$ |
|---|---|---:|---:|---:|---|
| $(0,2,1)$ | $(0,1)$ | $-56$ | 14 | 1 | $-55$ or $\ge-43$ |
| $(1,0,0)$ | $(1,-z)$ | $-55$ | 16 | 0 | $-55$ or $\ge-39$ |
| $(1,1,0)$ | $(1+z,4+z)$ | $-51$ | 13 | 0 | $-51$ or $\ge-38$ |
| $(1,1,1)$ | $(1+z,-z)$ | $-50$ | 12 | 1 | $-49$ or $\ge-39$ |
| $(0,3,3)$ | $(1,1)$ | $-50$ | 9 | 3 | $-47$ or $\ge-44$ |
| $(0,4,0)$ | $(1,1)$ | $-49$ | 9 | 0 | $-49$ or $\ge-40$ |
| $(1,1,2)$ | $(1+z,16+z)$ | $-48$ | 10 | 2 | $-46$ or $\ge-40$ |
| $(0,5,0)$ | $(1,0)$ | $-45$ | 6 | 0 | $-45$ or $\ge-39$ |

The last row is an existence example. The table gives $-55,-51,-49$ and every integer from $-47$ onward. To prove exhaustion it suffices to examine $\chi_0\le-48$.

* For $d=0$ the first obstruction on quintics is, up to scale, a derivative at an endpoint on a coordinate direction, or $\mathrm{ev}_1-\mathrm{ev}_0-\mathrm{ev}_\infty$ on the normalized remaining direction. These have minimal lengths 2 and 3. Applying (3) with degree difference 7 gives $\ell=2$ or $\ell\ge5$ on the axes and $\ell\ge3$ elsewhere. This also gives the splittings in §1. If $\ell=2$, the next obstruction is an endpoint evaluation on octics, so $\gamma=1$ or $\gamma\ge9$. If $\ell=3$ it is $2\mathrm{ev}_0+2\mathrm{ev}_\infty-\mathrm{ev}_1$ on sextics up to scale, so $\gamma=3$ or $\gamma\ge5$. The larger ranges have $\chi_0>-48$. For $\ell=4$ only $\gamma=0,1$ need checking. For $\ell\ge5$ we have $\chi_0\ge-45$.
* For $d=1,\ell=0$ the first obstruction must vanish. The three kinds of pairs are $(1,-z)$, $(1,\lambda z)$ with $3\lambda^2+2\lambda+3=0$, and $(1+z,-4-z)$ after scaling. The first gives the Cartier quadruple on the quadric. Its defining quadric splits (2), and its fifth Cartier multiple realizes $-55$. For the other two, no divisor of length at most three kills the triple obstruction. The first functional extracts the middle coefficient on octics. The second has successive moments $(-1,3,-2,0,0,0,-32,192,-256)$. In each case a cubic annihilator must have all four coefficients zero, by testing its products with $1,z,\ldots,z^5$. Thus $\gamma\ge4$ there, too large for the cutoff.
* For $d=1,\ell=1$ the only possibilities under the cutoff are $\gamma=0,1$ or $\gamma=2$ with $\Delta\le\Gamma$. For $\ell\ge2$, $\chi_0\ge-47$. For $d\ge2$, $\chi_0\ge-45$.

## 4. The two remaining restrictions on triples

These are the only elimination steps in the argument. They use the cubic transition of the triple, given in §6. For fixed first quotient and specified $\Delta$ the triple lift, if it exists, is unique in these cases because the difference of two normalized lifts belongs to $H^0(\mathcal O(3d+\ell-7))=0$. For fixed $\Gamma$ the quadruple lifts in the low range are unique by the same argument with degree $\gamma-(14-4d-2\ell)<0$.

**Case $d=0,\ell=4$.** Normalize to $(1,1)$. For a quartic defining $\Delta$, killing $\mathrm{ev}_1-\mathrm{ev}_0-\mathrm{ev}_\infty$ means its values at $0,1,\infty$ agree. They cannot all vanish, since the lift would then have a base point beyond the minimum three-point support. Scale them to one. Thus
$$
A=(z^2-z+1)^2+x(z^3-z)-\tfrac y2 z(z-1)^2,\qquad
B=\tfrac32(z^2+(x-1-y/2)z+x+2+y/2).
$$
The triple functional on quartics has moments $m_0,\ldots,m_4$ scaled so that
$$
18x=m_1-m_3,\quad5y=2m_2-m_1-m_3,\quad4x^2=m_2-2y,\quad
4xy=m_4-m_0,\quad y^2=m_2-10y-m_0-m_4.
$$
It vanishes exactly at $x=y=0$. A lift with $\gamma=1$ would require a nonzero evaluation. Substituting $m_j=t^j$ up to common scale, the two consistency identities $x(xy)=y(x^2)$ and $x(y^2)=y(xy)$ have gcd $t(t-1)$ after clearing constants. Both roots and the evaluation at infinity force $x=y=0$, which gives zero. Thus only the displayed split case contributes.

**Case $d=1,\ell=1$.** The first obstruction is a nonzero point evaluation on quadratics, supported at $\Delta$. Reverse endpoints if necessary to put that point in the finite chart. By scaling the pair and rescaling the longitudinal coordinate one can write
$$
p=a+z,\qquad q=c+fz,\qquad a\in\{0,1\},\qquad af-c\ne0.
$$
Indeed the first moment is nonzero, so the coefficient of $z$ in $p$ is nonzero by the formula for $\Phi$ below. Denote the three moments $[z^{-1}]\Phi,[z^{-2}]\Phi,[z^{-3}]\Phi$ by $X,Y,Z$. Then $X\ne0$, $XZ=Y^2$, and $A=Xz-Y$ cuts out $\Delta$.

For any of the three possibilities under the cutoff, multiplying the triple functional by $A$ leaves zero or a single evaluation. In the $\gamma=2$ case this uses precisely the forced overlap $\Delta\le\Gamma$, including the possibility of a double point. Thus for its six moments $w_j=[z^{-1-j}]A\Psi$ it is necessary that
$$
w_0w_2=w_1^2,\qquad w_3w_5=w_4^2. \tag{4}
$$
These two conditions suffice to reduce the problem to three pairs. Here are reproducible details for the elimination, over characteristic zero. Use $B=-[A\Phi]_{\ge0}$ in the Laurent expansion and the formula for $\Psi$ in §6. Scale all $w_j$ by $(af-c)^3$ to clear frame denominators. Take the resultants in $c$ of $T=-4(XZ-Y^2)$ against the two differences in (4).

* For $a=0$ their gcd is proportional to $f^{96}$, which would force $c=f=0$ by $T=0$.
* For $a=1$ the gcd is proportional to
$$
(f-1)^{11}(f+1)^{20}(3f^2+10f+11)^6
(f^6+3f^5+3f^4+f^3+3f^2+3f+1)^5.
$$
Imposing $X(af-c)\ne0$ by adjoining $vX(af-c)-1$, the quadratic and sextic factors each give the unit ideal together with $T$ and (4). At $f=-1$ the same system forces $c=0$. At $f=1$ one has $T=-(c-16)(c-4)^2$.

For $(c,f)=(4,1),(0,-1),(16,1)$ the triple functional is respectively zero, an evaluation at $0$, or a sum of two nonzero evaluations at $4,-4$. In the last case $\Delta=[4]$. Interpolation gives the unique possible small support in each case. These are exactly the three $d=\ell=1$ rows of §3. The tests in (4) were used only as necessary conditions, and the actual lifts are constructed next.

## 5. Why the minimum degree cannot be propagated

Use the coordinates of §6. Fix the **same embedded triple** given by
$$
p=1,\quad q=z^2,\quad \kappa=z^2+z,\qquad \Delta=3[\infty].
$$
Its degree difference $14-4d-2\ell$ is zero. For each constant $c$, the formula $\theta=2z^2+4z+c$ gives a quadruple with $\Gamma=0$. These quadruples have identical earlier supporting degrees and identical multiplication on the graded layers. Now $H=6[\infty]$, $\chi_0=-33$ and $b=2$, so the new obstruction is one scalar. In these frames it is $1/2-5c$. In particular

| $c$ | $r_X$ | Allowed $\chi$ |
|---|---:|---|
| $1/10$ | 0 | $-33$ or $\ge-31$ |
| $0$ | 1 | $\ge-32$ |

Thus knowledge of the whole embedded triple and the new multiplication divisor still does not suffice to predict the next minimum. The two examples differ by the choice of lift to the quadruple. This does not affect the union of the ranges in §3, but matters for any further induction.

## 6. Coordinate checks and explicit witnesses

On the chart with first homogeneous coordinate one write a point as
$$
[1:z:z^3+2U:z^4+3zU+V_1].
$$
Use $\rho=(z^3+2U)/w$, $V_1'=(z/w-\rho^3)/2$, $U'=1/w-\rho^4-3\rho V_1'$ with $w=z^4+3zU+V_1$. Write $F=pV_1-qU$, $G=iU+jV_1$, $ip+jq=1$. Use the reversed degree-$d$ polynomials on the opposite chart, evaluated at the actual $\rho$. In choosing a Bézout pair for any two polynomials use the first nonzero constant entry if possible, otherwise the reduced extended Euclidean pair. For linear pairs with both entries nonconstant this gives $(i,j)=(f,-1)/(af-c)$ and $(i',j')=(-c,a)/(af-c)$ in §4.

Our parameters $\kappa=B/A$ and $\theta=C_1/D$ are the ratios in §2. The table lists the nonquadric witnesses, numbered in the order of §3. Every row has a canonical pure interpretation by the quotient construction. Equivalently, contract the indicated generic ideal to get the pure scheme.

| Row | $\kappa$ | $\theta$ | Fourth-order functional up to scale |
|---|---|---|---|
| 1 | $0$ | $0$ | $\mathrm{ev}_\infty$ |
| 3 | $3z(z+2)/(2(z-2))$ | $-(3z^3+9z^2+4z-2)/2$ | $0$ |
| 4 | $(3z^2+6z+4)/(2z)$ | $-(9z^4+27z^3+34z^2+18z+4)/(2z)$ | $\mathrm{ev}_0$ |
| 5 | $3/(2z(z-1))$ | $-1/z+1/(2(z-1))$ | $4\mathrm{ev}_0+4\mathrm{ev}_\infty-\mathrm{ev}_1$ |
| 6 | $3(z^2-z+2)/(2(z^2-z+1)^2)$ | $-(z^3-3z^2+6z-8)/2$ | $0$ |
| 7 | $3(z^2-4)/(2(z-4))$ | $(-3z^5+3z^4+64z^3-54z^2-288z+8)/(10(z^2-16))$ | $27\mathrm{ev}_4+25\mathrm{ev}_{-4}$ |
| 8 | $0$ | $0$ | $0$ |

Here is the coefficient rule used in the checks. It also specifies how infinity enters. Take $A,D$ monic on the finite chart except when a different common scale is explicitly used. The first transition is
$$
\Phi=-\frac{zp+q}{2z^5}\big(3(z^2p^2+q^2)+2z^2(pq'-qp')\big),\qquad
\kappa_\infty(1/z)=z^{7-3d}(\kappa+\Phi),
$$
where the derivatives in this formula are with respect to $z$. The finite poles of $\kappa$ and the pole of $\kappa_\infty$ at $\rho=0$ give $\Delta$. Put $A'(1/z)=z^{-\ell}A(z)$ and $B'=A'\kappa_\infty$. For the triple class substitute $G=\epsilon,F=\kappa\epsilon^2$ using $U=pG-jF,V_1=qG+iF$, and take
$$
\Psi=z^{7+d+\ell} A[\epsilon^3]H_3',\qquad
\theta_\infty(1/z)=z^{14-4d-2\ell}(\theta+\Psi).
$$
This gives $\Gamma$ in the same way. Put $D'(1/z)=z^{-\gamma}D(z)$ and $C_1'=D'\theta_\infty$. For the quadruple substitute
$$
G=\epsilon,\qquad F=\kappa\epsilon^2+\tau\epsilon^3+\sigma\epsilon^4,\qquad
\tau=\frac{C_1}{A^2D},\qquad \sigma=\frac{C_1 v\tau}{AD}.
$$
This makes $H_4$ vanish through degree four. The quadruple ideal generically is $(G^4,F-\kappa G^2-\tau G^3)$. With $W=\operatorname{lcm}(A,D)$ on the finite chart, the fourth transition is
$$
\Xi=z^{7+d+\ell+\gamma}AW[\epsilon^4]H_4'.
$$
Indeed $H_4$ projects to $AD F$, and $G^4$ is $AW$ times a generator of the saturated product line. The factors in this expression undo those two frame changes. The moments of $e_X$ are the coefficients of $z^{-1},\ldots,z^{-(b-1)}$ in $\Xi$. The omitted Laurent terms are coboundaries. This computes (2) directly, without finding any splitting matrices.

The checks in **stci_m5.py** use Python 3 with SymPy. Run the file with assertions enabled. It checks the witnesses, the two choices in §5, the primitive functionals, the quartic-divisor identities, and the two polynomial eliminations in §4. The geometric reductions and the argument that the list is exhaustive are given above.

