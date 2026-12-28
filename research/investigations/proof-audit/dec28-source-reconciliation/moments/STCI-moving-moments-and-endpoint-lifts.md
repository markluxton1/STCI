# Moving moment spaces on the rational quartic

Work over an algebraically closed field $k$ of characteristic zero. Write $C=[s^4:s^3z:sz^3:z^4]$ and $r=z/s$. All curves below are pure and have cycle $m[C]$.

**Main point.** For a fixed generically curvilinear predecessor of any length, adding the next moment in the fixed transverse plane amounts to choosing one rational section on $\mathbf P^1$. The embedding in $\mathbf P^3$ imposes two local interpolation tests for the desired layer degree. The tests depend on the actual predecessor. Even the entire list of Plücker degrees can miss their effect.

## 1. What varies when the Chow form stays fixed

On the open torus use $[1:r:r^3u:r^4v]$, with marks $q=u/v$, $p=1/v$. Put $D_m=k[q-1,p-1]/(q-1,p-1)^m$. For a length-$m$ quotient $B$ supported at $(1,1)$, the ordinary centered Chow polynomial is $1$. Our space of moments is
$$
W_B=\left\{\lambda\left((1-(q-1)X-(p-1)Y)^{-1}\right):\lambda\in B^\vee\right\}.
$$
Dividing the coefficient of $X^iY^j$ by $\binom{i+j}{i}$ identifies it with the subspace $B^\vee\subset D_m^\vee$.

**Exact description on geometric points.** The pure embedded curves correspond to morphisms
$$
w:\mathbf P^1\longrightarrow\operatorname{Gr}(m,D_m^\vee)
$$
whose spaces are stable under the two operators dual to multiplication by $q-1,p-1$. Equivalently, these are maps to the punctual Hilbert scheme of the transverse plane. This is the finite-dimensional inverse-system description, within [Kleiman–Kleppe's relative Macaulay duality](https://arxiv.org/pdf/2210.10934).

Indeed stability means that the annihilator is an ideal. The dual of the tautological subbundle gives a quotient algebra bundle $\mathcal B$ of rank $m$. Its relative spectrum $\widehat X$ lies in $\mathbf P^1\times\mathbf G_m^2$. Take its scheme-theoretic image under
$$
([s:z],u,v)\longmapsto[s^4:s^3z:usz^3:vz^4].
$$
This map on $\widehat X$ is proper with finite fibers, hence finite, and an isomorphism off the endpoints. Its image $X$ is pure since its functions inject into the pushforward from a finite flat family over the smooth curve. Conversely, a pure $X$ determines the generic quotient, which extends uniquely by properness of the Grassmannian and closedness of the stability conditions. Purity recovers $X$ by contraction of its generic ideal.

Forgetting the last layer means taking the generic quotient by the last nonzero power of the maximal ideal and extending. Dually it is intersection with the corresponding degree cutoff, followed by saturation. The rank can drop by more than one. For a generically curvilinear algebra this gives a canonical full flag. Special fibers need not have the generic Hilbert function.

The [earlier finite modification](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus_hilbert_boundary.md) and its [Plücker interpretation](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/tropical_thickenings_and_endpoint_duality.md) give
$$
P_X(n)=4mn+m+e-\delta_0-\delta_\infty,\qquad e=\deg\det\mathcal B.
$$
Indeed the hyperplane bundle pulls back to $\mathcal O(4)$ and $\delta_P$ is the colength of the image algebra at $P$. At zero the image is generated over $k[[r]]$ by $r^3(u-1),r^4(v-1)$. At infinity it is generated over $k[[t]]$ by $t^3(\alpha-1),t^4(\beta-1)$, where
$$
t=q/r,\qquad \alpha=v^2/u^3,\qquad \beta=v^3/u^4 .
$$
The [change of base parameter](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/longitudinal_parameter_and_one_sided_covers.md) includes the nilpotent part of $q$. A pure limit of translates has constant $w$, hence $e=0$. Constancy by itself does not check flatness of a specified incoming arrangement at the two ends.

**Check at length two.** Write $(u-1,v-1)=(a,b)\epsilon$ in local frames, with $\epsilon^2=0$ and $[a:b]$ a morphism of degree $e$. At zero the first generator costs three unless $a(0)=0$, in which case the second costs four. At infinity the first linear form is $2b-3a$. Thus
$$
P_X(n)=8n-4+e-
\mathbf 1_{\{a(0)=0\}}-
\mathbf 1_{\{2b(\infty)=3a(\infty)\}}.
$$
A constant direction gives precisely the two collision polynomials. Both endpoint exceptions can occur together for a moving direction.

## 2. How much motion does the first varying coefficient force?

Suppose the generic algebra is curvilinear. Choose fixed linear coordinates $x,y$ in $u-1,v-1$ such that generically
$$
x^m=0,\qquad y=\sum_{i=1}^{m-1}c_i(r)x^i.
$$
Let $j$ be the first index with $c_j$ nonconstant, of degree $h$ as a rational map to $\mathbf P^1$. Two general fibers have common quotient of length exactly $j$, by subtracting their equations for $y$. More precisely,
$$
\boxed{e\ \ge\ h\sum_{i=1}^{m-1}\left\lfloor i/j\right\rfloor.}
$$

Subtract the constant lower terms from $y$ to obtain $Y$. Use the two lists of $m$ monomials
$$
x^i,\qquad x^{i\bmod j}Y^{\lfloor i/j\rfloor},\qquad 0\le i<m.
$$
Each list gives a determinant section of $\det\mathcal B$. In the generic algebra the second list is triangular in the first, with diagonal $c_j^{\lfloor i/j\rfloor}$. The degree of their ratio is bounded by $e$, proving the inequality. Equality holds for $Y=c_jx^j$, since in the fixed coordinates $x,Y$ all nonzero Plücker ratios to the first determinant are powers of $c_j$ between zero and the displayed sum, including both extremes.

At length five this gives $10h,4h,2h,h$ for $j=1,2,3,4$. The same argument identifies the smallest fixed transverse scheme containing all fibers. Its ideal consists of the monomials $x^aY^b$ with $a+jb\ge m$. In a putative relation of smaller weight, the lowest weight terms give a nonzero polynomial over $k$ in the nonconstant $c_j$, which is impossible.

## 3. Lifting a fixed predecessor

[Bănică–Forster, Proposition 3.7](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf), treats quasi-primitive extensions on a smooth curve in a smooth complex threefold. [Vatne, Theorem 2.22](https://arxiv.org/pdf/math/0210042), gives the general correspondence for a Cohen–Macaulay predecessor with smooth reduction. Intermediate Cohen–Macaulay structures between the ideals $I$ and $\mathfrak n I$ correspond to locally free quotients of $I/\mathfrak n I$, where $\mathfrak n$ defines the reduction. The question here is what that quotient construction becomes in the fixed transverse plane and how its degree changes on projection.

Let $\widehat X_j$ be the fixed generically curvilinear predecessor of length $j\ge2$ in the product, with ideal $I$. Write $\mathfrak n=(u-1,v-1)$ and set $E=(I/\mathfrak n I)_{\rm tf}$, where the subscript removes finite torsion. It has rank two by the generic equations. Taking linear parts gives an exact sequence
$$
0\longrightarrow A\longrightarrow E\longrightarrow B\longrightarrow0,
\qquad B\subset\mathfrak n/\mathfrak n^2=\mathcal O^2
$$
with $A,B$ line bundles. Thus $B=\mathcal O(b)$ with $b\le0$. Flatness gives $\mathfrak n^j\subset I$ from the generic containment. The induced map $\mathfrak n^j/\mathfrak n^{j+1}\to A$ is nonzero since $x^j$ is a generic minimal generator. Its source is trivial, so $A=\mathcal O(a)$ with $a\ge0$. Therefore
$$
H^1(\mathcal O(a-b))=0,\qquad E\simeq A\oplus B.
$$
The splitting respects the distinguished top-power line and is generally noncanonical. This proof permits noncurvilinear special fibers.

Choose a splitting. Every generically curvilinear lift over this predecessor is given by
$$
(f,g):A\oplus B\twoheadrightarrow\mathcal O(a+d),\qquad
\deg f=d,\quad\deg g=d+a-b,\quad d\ge0,
$$
with $f\ne0$, no common zero, modulo a common scalar. Indeed the generic top power must survive and the kernel of the quotient defines the lift. Conversely that kernel gives a flat extension by a line, with generic algebra of length $j+1$ and nonzero $j$th power. All $d\ge0$ occur. Equivalently choose the rational section $g/f$ of $\mathcal O(a-b)$, whose pole divisor is the zero divisor of $f$. The Plücker degree increases by $a+d$.

## 4. Where the extension information goes

Write $X_j$ for the image in $\mathbf P^3$. Pulling equations back to the product gives an injection
$$
\mathcal F=(I_{X_j}/I_C I_{X_j})_{\rm tf}\hookrightarrow E
$$
since the map is an isomorphism off $0,\infty$ and we removed torsion. The image of $\mathcal F$ in the new line $\mathcal O(a+d)$ is precisely $I_{X_j}/I_{X_{j+1}}$. Indeed an equation maps to zero exactly when its pullback vanishes on the lift, by the definition of scheme-theoretic image.

At either endpoint $P$, use a uniformizer $t$ and local frames for $A,B$. Project $\mathcal F$ onto $B$ and intersect it with $A$. This gives local generators
$$
t^{\ell_P}e_A,\qquad \lambda_P(t)e_A+t^{k_P}e_B.
$$
Here $\lambda_P$ is defined modulo $t^{\ell_P}$. The colength of the resulting image in the new line is
$$
\nu_P=\min\left\{\ell_P+\operatorname{ord}_P f,\
              \operatorname{ord}_P(\lambda_P f+t^{k_P}g)\right\}.
$$
It follows that
$$
\boxed{P_{X_{j+1}}(n)-P_{X_j}(n)
=4n+1+a+d-\nu_0-\nu_\infty.}
$$
For prescribed lower bounds on the two losses we have linear jet conditions on binary forms. Exact losses require excluding higher vanishing, and the pair must still be basepoint-free. In particular the two off-diagonal terms record how the two endpoint conditions fit together under a single global choice of splitting. This explains why keeping only degrees can lose the next lifting obstruction.

The inclusion and image calculation work in any rank for a chosen one-step flag. The splitting argument with a distinguished line and a single rational section uses generic curvilinearity. This is a description for fixed predecessors, with no assertion of flatness as the predecessor varies.

## 5. The jump from four to five

Take the pencil in §5 of *STCI-m5-hilbert-polynomials.md*. Write
$$
x=(u-1)/2,\quad y=v-1-3x,\qquad G=r^3x,\quad F=r^4(y-rx).
$$
The quadruple has $G^4=0$ and $F=(r^2+r)G^2+(2r^2+4r+c)G^3$. All generically curvilinear fifth lifts are described over $k(r)$ by $G^5=0$ and
$$
F=(r^2+r)G^2+(2r^2+4r+c)G^3+
(5r^2+15r+5+5c+H(r))G^4.
$$
We chose the polynomial part to simplify the opposite endpoint. For any rational $H$, the answer is
$$
\begin{aligned}
P_{5,c,H}(n)=20n-33
&+\sum_{P\ne\infty}\operatorname{pole}_P(H)\\
&+\max\{0,2-\operatorname{ord}_{t=0}
 (H(1/t)-(5c-\tfrac12)t)\}.
\end{aligned}
$$
Here $\operatorname{pole}$ denotes nonnegative pole order and $\operatorname{ord}(0)=+\infty$.

**Finite chart.** The coordinates $r,G,F$ are regular affine coordinates even at zero. The quadruple has basis $1,G,G^2,G^3$. The last layer of a lift is generated by $G^4$ and $H G^4$. This accounts for every finite pole.

**Infinity.** In the opposite chart of §1 put $A=\alpha-1$, $B=\beta-1$, $W=B-(t+3)A/2$. Modulo $A^5$ write $W=bA^2+dA^3+eA^4$. The required principal parts are
$$
b=-\frac1{4t}+O(1),\quad d=\frac{1-c}{8t}+O(1),\quad
e=-\frac{H(1/t)}{16t^3}+\frac{10c-1}{32t^2}+O(t^{-1}).
$$
For a direct check, reversion of the fifth equation gives
$$
x=y/r-(r+1)y^2+(2-c)r y^3+
[5(c-1)r^2-r^3H(r)]y^4.
$$
Insert $r=q/t$ and successively substitute, starting with $x=0$, through degree four using
$$
y=(1+A)^{1/2}(1+2x)^{3/2}-1-3x,\quad
q=((1+A)(1+2x))^{-1/2},\quad
B=(1+A)^{3/2}(1+2x)^{1/2}-1.
$$
Only in the term multiplying $y^4$ may one immediately replace $q$ by $1$.

The image algebra is generated by $U=t^3A$ and $V=t^4W$. Write
$$
V=b_*U^2+d_*U^3+e_*U^4,\qquad
(b_*,d_*,e_*)=(b/t^2,d/t^5,e/t^8).
$$
The first coefficient has pole order three and the second at most six. Thus $1,U,V,UV$ form a basis of the predecessor at infinity. The last layer is generated by
$$
V^2=b_*^2U^4,\qquad
U^2-V/b_*+(d_*/b_*^2)UV
=(d_*^2/b_*^2-e_*/b_*)U^4 .
$$
Indeed $U^4,U^2V$ are integral multiples of $V^2$, and $U^3$ reduces by $UV$ and $V^2$. The ratio of the second generator to the first has integral first term $d_*^2/b_*^4$, while $e_*/b_*^3$ has order $\operatorname{ord}e+1$. This gives exactly the stated excess at infinity.

For the baseline, $U=2t^5G$ modulo $G^2$. The predecessor determinant in the displayed frames has order $5(1+2+3)-6=24$, hence $\chi_4=4-24=-20$. Also $V^2$ has order $20-6=14$ relative to $G^4$, contributing a line of degree $-14$ before the excesses. Thus $\chi_5$ starts at $-20+1-14=-33$.

**Consequence.** For zero excess, $H$ must be polynomial and $H(1/t)\equiv(5c-\tfrac12)t\bmod t^2$. This forces $H=0$ and $c=1/10$. A nonzero polynomial of degree $N$ gives excess $N+2$. At $c=1/10$ excess one is impossible since a single finite simple pole cannot coexist with a double zero at infinity. Thus the range is $-33$ or $\ge-31$ there, and $\ge-32$ elsewhere.

**Same motion degrees, different polynomials.** At $c=1/10$, $H=0$ and $H=1$ give $\chi_5=-33,-31$ respectively. Both flags have Plücker degrees $(0,1,4,8,14)$. Indeed for constant $H$ the product family has the power basis in $x$ on the finite chart. At infinity in the product put $\sigma=1/r$ and $Z=x-\sigma y$. By the reversion formula the coefficients of $y^2,y^3,y^4$ in $Z$ have pole orders $1,\le1,\le3$ respectively. The same reduction as above gives basis $1,y,Z,yZ,Z^2$, truncated for the shorter lengths. Relative to the power basis in $x$, the successive diagonal terms have pole orders $0,1,3,4,6$. Their partial sums give the stated degrees. Thus at the fifth step the missing information can already be seen in the required Laurent coefficients at the ends.

