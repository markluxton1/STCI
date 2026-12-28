# Pure quadruple structures on the monomial rational quartic

Let $k$ be algebraically closed of characteristic zero. Fix $C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3_{[z:x:y:w]}$. Write $\mathcal J=\mathcal I_C$, $B_j=k[s,t]_j$ with $B_j=0$ for $j<0$. Bundle degrees are on $\mathbf P^1$, so an ambient twist by $n$ adds $4n$.

**Result.** There are two branches. The first uses three binary forms. The second adds one rational function to a triple. For each triple its restricted conormal is determined by a torsion divisor and a rank-two extension. A single matrix of size at most five determines the splitting. The complete list of Hilbert polynomials is
$$
 16n+\chi,\qquad \chi\in\{-33,-32\}\cup\{j\in\mathbf Z:j\ge-30\}.
$$
Exactly two quadruples have maximum arithmetic genus 34. The only quadruple of genus 33 is $4C$ as a Cartier divisor on the quadric $zw-xy=0$.

This is a classification of individual pure embedded schemes with cycle $4[C]$. No equivalence under projective transformations is taken. We use the general classification in [Bănică–Forster, §§3.7–3.9 and 4.1–4.3](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf), which applies to Cohen–Macaulay structures on smooth curves in smooth threefolds. See also [Vatne, Theorem 2.22](https://arxiv.org/pdf/math/0210042). The extension computation, splitting rule and polynomial range below specialize this framework to the given embedding.

## 1. The $(1,2,1)$ branch

The generic local algebra has embedding dimension at most two. If it has length four and embedding dimension two, its maximal-ideal layers have dimensions $(1,2,1)$. Thus
$$
 \mathcal J^3\subset\mathcal I_X\subset\mathcal J^2.
$$
These inclusions hold globally by purity of $X$ and of the first infinitesimal neighborhood. Indeed any discrepancy supported at finitely many points in a pure structure sheaf vanishes.

The quotient $\mathcal J^2/\mathcal I_X$ is torsion-free of rank one on $C$. As $N_C^*=\mathcal O(-7)^2$, all choices are
$$
 \mathcal J^2/\mathcal J^3=\operatorname{Sym}^2 N_C^*
     \simeq\mathcal O(-14)^3
 \xrightarrow{(a,b,c)}\mathcal O(j-14).
$$
Take $j\ge0$ and any three forms in $B_j$ without a common zero, up to common scalar. The kernel pulled back to $\mathcal J^2$ defines the quadruple. The choices form the space of degree-$j$ maps $\mathbf P^1\to\mathbf P^2$ in the specified frame, of dimension $3j+2$. Adding the final layer to $12n-11$ gives
$$
 \boxed{P_X(n)=16n+j-24.}
$$
The local complete intersection test is $ac-b^2\ne0$ at the point in question. This holds everywhere exactly when $j=0$ and the constant quadratic pairing is nonsingular.

**Homogeneous ideal.** On $z=1$ put $r=x$, $U=(y-r^3)/2$, $V=w-r^4-3rU$. These give the balanced conormal frame used in the double and triple calculations. For a homogeneous form $S$, expand
$$
 S(1,r,r^3+2U,r^4+3rU+V)=\sum S_{ij}(r)U^i V^j.
$$
The form belongs to $I_X$ precisely when $S_{00}=S_{10}=S_{01}=0$ and
$$
 a(1,r)S_{20}+b(1,r)S_{11}+c(1,r)S_{02}=0.
$$
This tests all degrees, including the conditions at infinity, because the ideal of a pure curve is the contraction of its generic ideal.

## 2. The $(1,1,1,1)$ branch

The remaining generic algebra is $k(C)[\epsilon]/(\epsilon^4)$. Its unique length-three and length-two quotients determine a unique pure triple $Y$ and double $D$ by contraction. Write
$$
 L=\mathcal J/\mathcal I_D=\mathcal O(d-7),\quad
 K=\mathcal I_D/\mathcal J^2=\mathcal O(-7-d),\quad
 M=\mathcal I_D/\mathcal I_Y=L^2(\Delta),
 \qquad \ell=\deg\Delta .
$$
Here $\Delta$ is the zero divisor of the multiplication map $L^2\to M$. The triple has polynomial $12n+3d+\ell-18$.

### Encoding the input triple

Choose a representative of a basepoint-free pair $[P:R]$ of degree $d$. Set $p=P(1,r)$ and $h=R(1,r)$. Choose $i,j$ in $k[r]$ with $ip+jh=1$, and put
$$
 F=pV-hU,\quad G=iU+jV,\qquad U=pG-jF,\quad V=hG+iF .
$$
A triple is specified by an arbitrary $\kappa=B/A\in k(r)$ in lowest terms, with $A$ monic. In the first chart
$$
 \mathcal I_Y=(H,F^2,FG,G^3),\qquad H=AF-BG^2.
$$
This follows by mapping $F,G^2$ in $\mathcal I_D/\mathcal J\mathcal I_D$ to $B,A$ respectively. The opposite chart uses
$$
 \rho=y/w,\qquad V'=(x/w-\rho^3)/2,\qquad U'=z/w-\rho^4-3\rho V'.
$$
For $F',G'$ apply the same definitions with $P(\rho,1),R(\rho,1)$ and an independent Bézout pair. In the double's restricted conormal one has $F'=r^{-7-d}(F+\Phi G^2)$ and $(G')^2=r^{2d-14}G^2$, where dots are derivatives in $r$ and
$$
 \Phi=-\frac{rp+h}{2r^5}\left[3(r^2p^2+h^2)+2r^2(p\dot h-h\dot p)\right].
$$
These formulas follow by expanding the change of coordinates to order two. Thus
$$
 \kappa_\infty(1/r)=r^{7-3d}(\kappa+\Phi).
$$
The finite poles of $\kappa$ and the pole at $\rho=0$ of $\kappa_\infty(\rho)$, with multiplicities, give $\Delta$. Using $A'(1/r)=r^{-\ell}A(r)$ and $B'(\rho)=A'(\rho)\kappa_\infty(\rho)$ gives coprime polynomials in $\rho$. Put $H'=A'F'-B'(G')^2$. Primes here denote opposite-chart expressions.

### The restricted conormal

Put $\mathcal N_Y=\mathcal I_Y/\mathcal J\mathcal I_Y$ and $E_Y=\mathcal N_Y/\mathrm{torsion}$. The answer is
$$
 \boxed{\begin{aligned}
 \mathrm{torsion}(\mathcal N_Y)&\simeq K^2|_{\Delta},\\
 0\longrightarrow L M&\longrightarrow E_Y\longrightarrow K(-\Delta)\longrightarrow0 .
 \end{aligned}} \tag{1}
$$
The torsion splits off noncanonically since the quotient is locally free and the torsion has zero-dimensional support. Every map to a line bundle kills that torsion.

**Proof.** Over $k[r]$ the restricted conormal has generators $H,F^2,FG,G^3$ with relations $AF^2=0$ and $A FG=B G^3$. Indeed these follow from $FH,GH$, and the remaining multiples kill $F^3,F^2G,FG^2,G^4$. Comparing coefficients in the independent coordinates $F,G$ gives no other relations. Thus $F^2$ generates the torsion, and it transforms by the square of the transition of $K$. In the free quotient use the frame $H,T$ with
$$
 FG=B T,\qquad G^3=A T .
$$
For $uA+vB=1$ we may take $T=uG^3+vFG$. The subline generated by $T$ is the image of multiplication $L\otimes M\to E_Y$. Modulo that subline, $H$ maps to $AF$ in $K$. This proves (1).

## 3. A single splitting test

Set
$$
 \alpha=3d-21+\ell,\qquad \beta=-7-d-\ell,\qquad
 q=\frac{\beta-\alpha}{2}=7-2d-\ell .
$$
Here $\alpha,\beta$ denote line degrees, independent of any torus characters. The outside terms of (1) have degrees $\alpha,\beta$ respectively.

* If $q\le0$, then $E_Y=\mathcal O(\alpha)\oplus\mathcal O(\beta)$.
* If $q>0$, compute the following Laurent coefficient and its $q$-by-$q$ Hankel matrix. For rank $s$,
$$
 \boxed{E_Y\simeq\mathcal O(\beta-s)\oplus\mathcal O(\alpha+s).}
$$

To compute the coefficient, express $H'$ in the original coordinates. In particular evaluate all its coefficient polynomials at the **actual** $\rho=y/w$ before taking Taylor coefficients. Use $U=pG-jF$, $V=hG+iF$ and set
$$
 \Psi=r^{-\beta}\left(B[FG]H'+A[G^3]H'\right),\qquad c_j=[r^{-j}]\Psi.
$$
The brackets extract the indicated coefficients at $F=G=0$. The matrix is
$$
 \mathcal H_q=(c_{i+j-1})_{1\le i,j\le q}. \tag{2}
$$
Equivalently, substitute $G=\epsilon,F=\kappa\epsilon^2$ into $H'$, take its cubic coefficient and multiply by $r^{-\beta}A$.

**Why it works.** Modulo torsion the transitions are $T'=r^\alpha T$, $H'=r^\beta(H+\Psi T)$. This follows by reducing the Taylor expansion using the two identities for $T$. The extension class lies in $H^1(\mathcal O(-2q))$, so only $c_1,\ldots,c_{2q-1}$ survive changes of lift. For $q>0$ twist (1) by $q-1-\beta$. The connecting map $H^0(\mathcal O(q-1))\to H^1(\mathcal O(-q-1))$ is (2) in monomial bases. The twisted bundle has degree $-2$ and $q-s$ sections, hence the stated splitting.

The only possible input ranges needing this test are
$$
 \begin{array}{c|c|c}
 d&\ell\text{ requiring the test}&\text{largest matrix}\\\hline
 0&2,\ldots,6&5\times5\\
 1&0,\ldots,4&5\times5\\
 2&0,1,2&3\times3\\
 3&0&1\times1
 \end{array}
$$
Indeed at $d=0$ the triple extension requires $\ell\ge2$ as checked in §5. This is a rank test for each actual triple. It requires no enumeration of the components of the loci where the rank drops.

## 4. From the triple to every quadruple over it

For the $(1,1,1,1)$ branch choose a line quotient $E_Y\twoheadrightarrow N=\mathcal O(f)$, up to target scalar, nonzero on $LM$. The kernel of $\mathcal I_Y\to N$ gives the homogeneous ideal sheaf. Conversely purity forces $\mathcal J\mathcal I_Y\subseteq\mathcal I_X$, and $\mathcal I_Y/\mathcal I_X$ is a line bundle. The nonzero restriction is exactly the requirement that the third power of the generic maximal ideal survive. Without it one gets a scheme of the other branch.

For a splitting $(a,b)$ in descending order the quotients are pairs of forms in $B_{f-a}\oplus B_{f-b}$ without a common zero, modulo a scalar. Exclude the one projection in (1) when $f=\beta$. Consequently the possible degrees are
$$
 \begin{array}{c|l}
 q\le0& f\ge\alpha\\
 q>0& f=\alpha+s\quad\text{or}\quad f\ge\beta-s .
 \end{array}
$$
Adding the layer gives
$$
 \boxed{P_X(n)=16n+3d+\ell+f-17.}
$$
Writing $N=LM(\Gamma)$ for the zero divisor $\Gamma$ of $LM\to N$, this becomes $16n+6d+2\ell+\deg\Gamma-38$. The local complete intersection condition in this branch is $\Gamma=0$ by [Bănică–Forster, §3.9](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf).

### Homogeneous ideals with no splitting choices

Once the frames above are fixed, one arbitrary rational function $\theta\in k(r)$ specifies a quadruple over $Y$ in this branch, without repetition. It is the ratio of the images of $H$ and $T$. The opposite ratio is
$$
 \theta_\infty(1/r)=r^{2q}(\theta+\Psi).
$$
The finite poles of $\theta$ and the pole of $\theta_\infty$ at $\rho=0$ give $\Gamma$. Here use the full $\Psi$, even when (1) splits. A generic line quotient extends uniquely on a smooth curve by clearing denominators and removing local common factors.

To test a homogeneous polynomial $S$, use
$$
 \begin{aligned}
 G&=\epsilon,\qquad F=\kappa\epsilon^2+\frac{\theta}{A^2}\epsilon^3,\\
 U&=pG-jF,\qquad V=hG+iF.
 \end{aligned}
$$
Then
$$
 \boxed{S\in I_X\ \Longleftrightarrow\
 S(1,r,r^3+2U,r^4+3rU+V)=0\quad\text{in }k(r)[\epsilon]/(\epsilon^4).}
$$
Indeed $T$ goes to $\epsilon^3/A$ and $H$ to $\theta\epsilon^3/A$. Purity gives the saturated ideal by contraction. For finite generators write $\theta=D_1/D_0$ in lowest terms. On $z=1$ use
$$
 (F,G)\mathcal I_Y+(F^2,D_0H-D_1T)
$$
where $T$ is represented by the Bézout formula in §2. Homogenize these generators and saturate by $z$. The same procedure works in the thick branch with $(U,V)^3$ and the quadratic syzygies of $(a,b,c)$ on this chart.

## 5. The complete list of Hilbert polynomials

We give the short exceptional-case check for the gap. The generic classification and splitting algorithm above do not require this enumeration.

**Low-degree triples.** Put $g=3d+\ell$, used only in this section. Since $\chi\ge2g-38$, only $g\le3$ could give $\chi\le-31$. The relevant triple calculation is the extension of $\mathcal O(-7-d)$ by $\mathcal O(2d-14)$ represented by $\Phi$ from §2. To recall its small-degree tests, twisting by 9 gives the connecting matrix for the double.

* At $d=0$ the four-by-three matrix has successive antidiagonal entries proportional to $(0,p^3,p^2h,ph^2,h^3,0)$. For $ph\ne0$ it has rank three and the double's restricted conormal splits as $(-10,-11)$. For $ph=0$ it has rank two and the splitting is $(-9,-12)$. Since the triple needs a line quotient of degree $-14+\ell$, the only cases with $\ell\le3$ are $\ell=2$ on the two axes and $\ell=3$ off them. The lower quotient in each case is unique.
* At $d=1$ we need $\ell=0$. This is a retraction to $\mathcal O(-12)$, so the extension for the double must split and the retraction is unique. Writing $p=a+br,h=c+fr$, the coefficients of $-2\Phi$ at exponents $-1,-2,-3$ are $b(9a^2+8af+bc+3f^2)$, $(a+f)(3a^2+2af+4bc+3f^2)$ and $c(3a^2+8af+bc+9f^2)$. Under $af-bc\ne0$ their simultaneous vanishing gives either $b=c=0$ with $(a+f)(3a^2+2af+3f^2)=0$, or $f=-a$ with $bc=-4a^2$.

For this calculation alone we use endpoint reversal and the longitudinal scaling $(r,U,V)\mapsto(\tau r,\tau^3U,\tau^4V)$ to choose representatives. These preserve the ranks. For linear pairs the latter replaces $(a,b,c,f)$ by $(a,b/\tau,\tau c,f)$. These coordinate changes do not identify distinct embedded ideals in the classification.

The table lists all cases with $g\le3$, followed by two additional examples. The input is $p,h,\kappa$. The column $s$ is the rank in (2).

| $d,\ell$ | $(p,h)$ | $\kappa$ | $q$ | $s$ | Possible $\chi$ over this triple |
|---|---|---|---:|---:|---|
| $0,2$ | $(0,1)$ and its reversal | $0$ for the displayed pair | 5 | 1 | $-33$ or $\ge-25$ |
| $0,3$ | $(1,1)$ | $3/(2r(r-1))$ | 4 | 3 | $-29$ or $\ge-27$ |
| $1,0$ | $(1,-r)$ | $0$ | 5 | 0 | $-32$ or $\ge-22$ |
| $1,0$ | $(1,\lambda r)$, $3\lambda^2+2\lambda+3=0$ | $0$ | 5 | 5 | $\ge-27$ |
| $1,0$ | $(1+r,-4-r)$ | $3r/2+3$ | 5 | 5 | $\ge-27$ |
| $0,4$ | $(1,1)$ | $3(r^2-r+2)/(2(r^2-r+1)^2)$ | 3 | 0 | $-30$ or $\ge-24$ |
| $0,5$ | $(1,0)$ | $0$ | 2 | 0 | $-28$ or $\ge-24$ |

**Reproducing the ranks.** Use $G=U$ for $p=1$, $G=V$ for $p=0,h=1$, and $G=-(U+V)/3$ for the nondiagonal linear example. In order down the table, the required coefficients of $\Psi$ are determined by the following expressions. Only exponents $-1,\ldots,-(2q-1)$ enter.

1. $\Psi=1/(2r^9)$ for the displayed axis.
2. The seven entries are $(1,-1,-1,-1,-1,-1,1)/2$.
3. For $\lambda=-1$ the class vanishes.
4. For either quadratic root the only nonzero entry is $c_5=(\lambda+1)(5\lambda^3+17\lambda^2+15\lambda+11)$. This also verifies the preceding row by substitution.
5. The nine entries are $(-1,3,-2,0,0,0,-32,192,-256)$, giving determinant $-458752$.
6. With $A=(r^2-r+1)^2$ and $G'=U'$, the expression $2\Psi$ is $r^3-3r^2+6r-8+28r^{-6}-30r^{-7}+42r^{-8}-17r^{-9}+9r^{-10}$.
7. Here $\Psi=7/(2r^5)$, outside the retained range.

These computations use the coefficient rule in §3. In the linear diagonal cases take $G'=V'/\lambda$, and in the nondiagonal example take $G'=(4U'+V')/3$. For example, in row 1 one has $H'=-\rho^2U'+3(V')^2/2$. Substituting $U=0,V=\epsilon$ gives cubic coefficient $1/(2r^{18})$. Multiplication by $r^9$ gives the claimed $\Psi$.

Thus $\chi=-31$ is impossible. The table realizes every $\chi\ge-33$ except that value. The first row gives one lowest quotient over each of two distinct triples. The third gives a unique lowest quotient, the divisor $4C$ on the smooth quadric. Indeed $C$ has bidegree $(1,3)$ there and $4C$ has arithmetic genus $(4-1)(12-1)=33$.

As a consequence, the only pure structure with the Hilbert polynomial of a $(4,4)$ complete intersection is contained in a quadric. It cannot be that complete intersection. The other factorizations of 16 have smaller constant terms than the range permits.

## 6. Using the calculator

The accompanying Python file uses SymPy with exact rational coefficients. The proof applies also to nonrational input over the stated field. The arguments to the calculator are dehomogenized at $s=1$. Its returned Bézout pair and monic denominator fix the convention for $\theta$.

~~~python
import stci_m4 as m
r = m.r
data = m.classify(0, 1, 0)
print(data["splitting"], data["isolated_degree"], data["tail_from"])
# (-10, -18)  -18  -10
print(m.classify(1, -r, 0, theta=0)["chi"])  # -32
print(m.contains_curvilinear(m.z*m.w-m.x*m.y, 1, -r, 0, 0))  # True
print(m.thick_chi(1, 0, 1))  # -24
~~~

For the induction, retain the canonical predecessor, the line degrees, the defect divisor, and the extension class only when its cohomology group is nonzero. The size-five bound is specific to this step. The formulas classify individual schemes and do not assert a flat decomposition of a Hilbert scheme into these parameter spaces.

