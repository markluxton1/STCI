# Pure triples on the monomial rational quartic

Let $k$ be algebraically closed of characteristic zero. Fix
$$
 C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3_{[z:x:y:w]} .
$$
Write $\mathcal J=\mathcal I_C$, $S=k[z,x,y,w]$ and $B_i=k[s,t]_i$, with $B_i=0$ for $i<0$. All bundle degrees refer to $\mathbf P^1$, so the ambient twist by $n$ adds $4n$. This classification is of individual embedded pure schemes with cycle $3[C]$. Coordinates are fixed.

**Results.** There is one square-zero triple. Every other triple has a unique canonical double and one rational function specifying its second-order transverse direction in the coordinates below. The splitting over the double can jump only for $d=0,1$. The set of Hilbert polynomials is exactly $12n+\chi$ with $\chi\ge-16$, and precisely two triples attain arithmetic genus 17.

## 1. The canonical double and the two cases

At the generic point the local ring of a triple has length three. Its maximal-ideal filtration has dimensions $(1,2)$ or $(1,1,1)$ in the successive quotients. Purity implies that any containment of ideals into $\mathcal I_Y$ holding generically extends over $C$. Indeed its failure would give a nonzero subsheaf of $\mathcal O_Y$ with finite support.

* For $(1,2)$ the generic maximal ideal squares to zero, so $\mathcal J^2\subseteq\mathcal I_Y$. Since $\mathcal O_{\mathbf P^3}/\mathcal J^2$ is pure of multiplicity three, equality holds. Its layers are $\mathcal O_C$ and $\mathcal O(-7)^2$, and its polynomial is $12n-11$.
* For $(1,1,1)$ the generic algebra is $k(C)[\epsilon]/(\epsilon^3)$. Its unique length-two quotient gives a canonical double $D$, obtained globally by taking the pure hull of the scheme defined by $\mathcal I_Y+\mathcal J^2$. Then $\mathcal J\mathcal I_D\subseteq\mathcal I_Y\subseteq\mathcal I_D$.

The double is a Ferrand ribbon, determined by
$$
 \mathcal J/\mathcal J^2=\mathcal O(-7)^2
 \xrightarrow{(P,R)} L=\mathcal O(d-7)
$$
where $P,R\in B_d$ are basepoint-free, $d\ge0$, modulo common scaling. We use the frame of the double calculation, also specified in §3. Put
$$
 E_D=\mathcal I_D/\mathcal J\mathcal I_D,\qquad K=\mathcal I_D/\mathcal J^2=\mathcal O(-7-d).
$$
Locally $\mathcal J=(f,g)$ and $\mathcal I_D=(f,g^2)$. In particular
$$
 0\longrightarrow L^2=\mathcal O(2d-14)\longrightarrow E_D
 \longrightarrow K=\mathcal O(-7-d)\longrightarrow0. \tag{1}
$$

All triples of the second type over $D$ are the surjections $\psi:E_D\twoheadrightarrow M=\mathcal O(e)$ up to target scalar with $\psi|_{L^2}\ne0$ as a morphism. Its isolated zeros are allowed. The triple ideal is the kernel of $\mathcal I_D\to M$. This gives a pure triple by the exact sequence $0\to M\to\mathcal O_Y\to\mathcal O_D\to0$. Conversely the kernel of $\mathcal O_Y\to\mathcal O_D$ is a torsion-free rank-one sheaf on $C$, hence a line bundle. If the map kills $L^2$ the resulting triple is just $\mathcal J^2$. Excluding this quotient prevents every double from giving the same square-zero triple.

This is the multiplicity-three case of [Bănică–Forster, §§1 and 3, Proposition 3.7](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf) and [Vatne, Theorem 2.22 and the proof of Proposition 2.26](https://arxiv.org/pdf/math/0210042). The splitting calculation below uses the particular quartic embedding.

## 2. The full list

In the table $(a,b)$ means $E_D\simeq\mathcal O(a)\oplus\mathcal O(b)$, $a\ge b$. The last column gives all values of $e$ for which a triple of type $(1,1,1)$ exists over that double.

| Double | Splitting $(a,b)$ | Allowed $e$ |
|---|---|---|
| $d=0$, $PR\ne0$ | $(-10,-11)$ | $e\ge-11$ |
| $d=0$, $PR=0$ | $(-9,-12)$ | $e=-12$ or $e\ge-9$ |
| $d=1$, rank 2 below | $(-10,-10)$ | $e\ge-10$ |
| $d=1$, rank 1 | $(-9,-11)$ | $e=-11$ or $e\ge-9$ |
| $d=1$, rank 0 | $(-8,-12)$ | $e=-12$ or $e\ge-8$ |
| $d=2$ | $(-9,-10)$ | $e\ge-10$ |
| $d\ge3$ | $(2d-14,-7-d)$ | $e\ge 2d-14$ |

For $d=1$, write $P=a_0s+b_0t,\ R=c_0s+f_0t$. Abbreviate these four coefficients by $a,b,c,f$ in the matrix test only, with $af-bc\ne0$. Use the rank of
$$
 \begin{pmatrix} X&Y\\Y&Z\end{pmatrix},
 \qquad
 \begin{aligned}
 X&=b(9a^2+8af+bc+3f^2),\\
 Y&=(a+f)(3a^2+2af+4bc+3f^2),\\
 Z&=c(3a^2+8af+bc+9f^2).
 \end{aligned}
$$
Rank zero means either $b=c=0$ with $(a+f)(3a^2+2af+3f^2)=0$, or $f=-a,\ bc=-4a^2$ with $a\ne0$. Rank one means $XZ=Y^2$ away from that locus. Examples of ranks two, one and zero are respectively $[s:t]$, $[s+t:-t]$, $[s:-t]$.

**The translate collision family.** For $[P:R]=[s:\lambda t]$, $\lambda\ne0$, the matrix has zero diagonal. The splitting is $(-10,-10)$ except at
$$
 (\lambda+1)(3\lambda^2+2\lambda+3)=0,
$$
where it is $(-8,-12)$. The root $-1$ is the double on the quadric. Rank one never occurs in this family.

**Parameter spaces.** For any chosen splitting $(a,b)$, the quotients to $\mathcal O(e)$ are basepoint-free pairs in $\mathbf P(B_{e-a}\oplus B_{e-b})$. When $e=-7-d$, remove the one point given by the projection in (1). Thus before that deletion, the possible degrees are $e=b$ or $e\ge a$. For $d\ge3$ the lower isolated quotient is precisely the excluded one. The table accounts for the deletion. The rational-function description in §4 avoids choosing any splitting.

**Hilbert polynomial.** Add $4n+e+1$ to $8n+d-5$ to get
$$
 \boxed{P_Y(n)=12n+d+e-4,\qquad p_a(Y)=5-d-e.}
$$
Equivalently $M=L^2(\Delta)$ for the effective zero divisor $\Delta$ of $L^2\to M$. If $\ell=\deg\Delta$, then $e=2d-14+\ell$ and $P_Y(n)=12n+3d+\ell-18$. The triple lies locally on a smooth surface exactly away from $\Delta$. In the local frame $(f,g^2)$ the new relation has a nonzero linear term precisely where the coefficient of $f$ is a unit, which is where $\psi(g^2)$ generates $M$.

For $d=0,PR\ne0$ all constants $d+e-4\ge-15$ occur. The two coordinate doubles give one additional minimum $-16$, with a unique quotient of degree $-12$ over each. No other row gives a smaller or equal constant. This proves the assertion about all polynomials and maximum genus.

## 3. Computing the extension and its splitting

On $z=1$ put
$$
 r=x,\qquad U=(y-r^3)/2,\qquad V=w-r^4-3rU,\qquad
 p=P(1,r),\quad h=R(1,r).
$$
The classes of $U,V$ map to $p,h$ in the local frame of $L$. Put $F=pV-hU$ and let $T$ denote the local frame of $L^2\subset E_D$ with
$$
 U^2=p^2T,\qquad UV=phT,\qquad V^2=h^2T .
$$
For example $T$ is represented by $(iU+jV)^2$ if $ip+jh=1$. Together $F,T$ form a frame of $E_D$.

On $w=1$, write $\rho=y/w$ and use the ordered pair
$$
 V'=(x/w-\rho^3)/2,\qquad U'=z/w-\rho^4-3\rho V'.
$$
The order of the two roles is reversed to keep the conormal frame aligned. Put $F'=P(\rho,1)V'-R(\rho,1)U'$ and use the corresponding $T'$. On $C$, $\rho=1/r$. The transition in $E_D$ is
$$
 T'=r^{2d-14}T,\qquad F'=r^{-7-d}(F+\Phi T),
$$
where dots denote derivatives in $r$ and
$$
 \boxed{\displaystyle
 \Phi=-\frac{rp+h}{2r^5}
 \left[3(r^2p^2+h^2)+2r^2(p\dot h-h\dot p)\right].} \tag{2}
$$
It is important to vary $\rho$ in $P(\rho,1),R(\rho,1)$ when computing the quadratic coefficient.

To verify (2), the linear normal terms in $U',V'$ are $r^{-7}U,r^{-7}V$. To get the remaining $T$ coefficient it suffices to substitute $U=p\epsilon,V=h\epsilon$ and read degree two. The expansions are
$$
\begin{aligned}
 \rho&=r^{-1}-(rp+h)r^{-5}\epsilon+O(\epsilon^2),\\
 U'&=p r^{-7}\epsilon+
 \frac{-9r^2p^2-2rph+3h^2}{2r^{12}}\epsilon^2+O(\epsilon^3),\\
 V'&=h r^{-7}\epsilon-
 \frac{3r^2p^2+12rph+5h^2}{2r^{11}}\epsilon^2+O(\epsilon^3).
\end{aligned}
$$
Substitution in $r^{7+d}F'$ gives (2). Changing the two local lifts of $K$ changes $\Phi$ by $k[r]+r^{3d-7}k[r^{-1}]$. Thus the extension class is in $H^1(\mathcal O(3d-7))$, represented by the terms with $3d-7<j<0$ in $\Phi=\sum\Phi_jr^j$. In particular (1) splits for every $d\ge2$.

For $d=1$, the three coefficients of $-2\Phi$ at exponents $-1,-2,-3$ are exactly $X,Y,Z$. Twist (1) by 9. The connecting map $H^0(\mathcal O(1))\to H^1(\mathcal O(-3))$ is multiplication by the class, with matrix as in §2 up to a common scalar. Consequently $h^0(E_D(9))=2-\operatorname{rank}$. Since $\deg E_D=-20$, this gives the three indicated splittings.

For $d=0$, the six coefficients at exponents $-1$ through $-6$ are proportional to $(0,p^3,p^2h,ph^2,h^3,0)$. Twisting (1) by 9 gives the connecting matrix
$$
 \begin{pmatrix}
 0&p^3&p^2h\\
 p^3&p^2h&ph^2\\
 p^2h&ph^2&h^3\\
 ph^2&h^3&0
 \end{pmatrix}.
$$
Its rank is three when $ph\ne0$ and two otherwise. As $\deg E_D=-21$, the two splittings follow.

## 4. One rational function and the homogeneous ideal

Fix a representative $(P,R)$ of the double. All type $(1,1,1)$ triples above it are parametrized without repetitions by
$$
 \kappa(r)\in k(r).
$$
It is the ratio $\psi(F)/\psi(T)$ in the generic fiber. Indeed a nonzero quotient on $T$ is exactly a finite such ratio. A generic line quotient of a vector bundle on a smooth curve extends uniquely as a quotient line bundle, by clearing all local denominators and removing common factors. In the opposite chart (2) gives
$$
 \kappa_\infty(1/r)=r^{7-3d}\big(\kappa(r)+\Phi(r)\big).
$$
The divisor $\Delta$ is the sum of the finite poles of $\kappa$ and the pole at $\rho=0$ of $\kappa_\infty(\rho)$, with their orders. This is because when $\psi(T)$ vanishes, $\psi(F)$ must be a unit in a local frame of the target. This formula includes the endpoints. Scaling $(P,R)$ by $\lambda$ scales the same triple's coordinate $\kappa$ by $\lambda^3$.

**Computing the ideal.** For any homogeneous $G\in S_n$, expand
$$
 G(1,r,r^3+2U,r^4+3rU+V)=G_0+G_1(U,V)+G_2(U,V)+\cdots,
$$
with $G_i$ homogeneous of degree $i$ in $U,V$ and coefficients in $k[r]$. The exact test is
$$
\boxed{
 G\in I_Y \iff
 \begin{cases}
 G_0=0,\\
 G_1=H(r)(pV-hU),\\
 G_2(p,h)+\kappa H=0 .
 \end{cases}} \tag{3}
$$
The second line is equivalent to $G_1(p,h)=0$ because $p,h$ are coprime. The last line is an identity of rational functions and becomes a linear system after clearing denominators. These are precisely the condition to vanish on $D$ and then to vanish under $\psi$. All normal orders at least three vanish automatically.

Equivalently, choose any $\xi,\zeta\in k(r)$ with $p\zeta-h\xi=\kappa$. In the displayed substitution take
$$
 U=p\epsilon+\xi\epsilon^2,\qquad
 V=h\epsilon+\zeta\epsilon^2,\qquad \epsilon^3=0.
$$
Vanishing of all three coefficients is (3). The test at the generic point gives the **saturated homogeneous ideal** by purity. In particular poles in the formula do not introduce extra embedded points.

**Local equations at every point.** Write $\kappa=B/A$ in lowest terms on the first chart with $A,B\in k[r]$. Then
$$
 I_Y\big|_{z=1}=(U,V) I_D+(A F-B(iU+jV)^2),\qquad
 I_D=(F)+(U,V)^2,\qquad ip+jh=1 .
$$
The same construction applies at infinity with the primed coordinates and $\kappa_\infty$. This description also gives a finite procedure for the homogeneous ideal by homogenizing the first-chart generators and saturating by $z$.

**Examples.** The quadric double $[s:-t]$ has $\Phi=0$. Taking $\kappa=0$ gives the Cartier triple $3C$ on $zw-xy=0$, of polynomial $12n-15$. The two triples of genus 17 are
$$
 \begin{array}{c|c|c}
 [P:R]&\kappa&\Delta\\ \hline
 [1:0]&3/(2r^2)&2[0]\\
 [0:1]&0&2[\infty]
 \end{array}
$$
as follows directly from (2) and the pole formula.

## 5. A uniform bound for finding homogeneous generators

For the square-zero triple take the products of pairs of generators of $I_C$, where
$$
 I_C=(zw-xy,\ z^2y-x^3,\ zy^2-x^2w,\ y^3-xw^2).
$$
For every other triple compute (3) in degrees up to
$$
 N=\max\left\{9,\ \left\lceil\frac{d+15}{4}\right\rceil,\ \left\lceil\frac{e-d+22}{4}\right\rceil\right\}.
$$
Bases of the resulting vector spaces generate $I_Y$. This is a sufficient bound, with no claim of minimality.

**Proof.** On the smooth quadric $Q$ containing $C$, choose the order of the rulings with $C$ of class $(1,3)$. Restriction gives
$$
 0\to\mathcal J^{j-1}(n-2)\xrightarrow{\cdot Q}\mathcal J^j(n)
 \to\mathcal O_Q(n-j,n-3j)\to0 .
$$
The kernel follows locally from the two regular parameters cutting out $C$, one of which is $Q$. The three cubic generators restrict to a defining section of $C$ times a basis of $H^0(\mathcal O_Q(2,0))$, by the Segre parametrization. Products of $j$ of them, multiplied by forms of degree $n-3j$, span the last space of sections when $n\ge3j$. For smaller $n$ that space is zero. Thus by induction $I_C^j$ is saturated and generated through degree $3j$. The same sequence and the cohomology of the quadric give $H^1(\mathcal J^j(n))=0$ for $n\ge3j-1$.

For a triple of type $(1,1,1)$ use
$$
 \mathcal J^3\subset\mathcal J\mathcal I_D\subset\mathcal I_Y .
$$
Its two successive quotients are
$$
 K\otimes N_C^*=\mathcal O(-14-d)^2,\qquad
 \ker\psi=\mathcal O(d-21-e).
$$
The first identity is multiplication of a conormal form by the line $K$ in the symmetric square. The second follows by determinants in (1). For $n\ge N$ both quotients twisted by $4n$ on $\mathbf P^1$ have summand degrees at least one. The vanishing for $\mathcal J^3(n)$ and the two exact sequences show that all quotient sections lift. Multiplication of binary forms of any degree $j\ge1$ by the span of $s^4,s^3t,st^3,t^4$ spans the entire degree $j+4$ space. Consequently multiplication by ambient linear forms generates the next degree on both quotients, and it already does so on $I_C^3$ for $n\ge9$. This proves the bound.

## 6. How to use partitions in the induction

First fix the support multiplicities in the cycle. For one support, organize the subcases by the ordered dimensions $h_j$ of the generic maximal-ideal layers. These dimensions form an admissible local Hilbert function. Their sum is the multiplicity. The partial subschemes are the pure hulls of intersections with the successive infinitesimal neighborhoods of $C$.

For multiplicity three, $(1,1,1)$ has its unique double, while $(1,2)$ contains every double and has no canonical intermediate double. Keeping the whole rank-two layer prevents repetition. For multiplicity four the possibilities are $(1,1,1,1)$ and $(1,2,1)$. Their canonical predecessors are respectively the generically curvilinear triples and the square-zero triple. The case $(1,2,1)$ can therefore be started directly from $\mathcal J^2/\mathcal J^3=\operatorname{Sym}^2 N_C^*$.

The description classifies embedded pure curves. It does not assert that the canonical filtration stays flat in arbitrary families or that all these curves are limits of translates.

