# Pure doubles on the monomial rational quartic

Work over an algebraically closed field of characteristic zero. Fix the embedding
$$
\gamma(s,t)=[s^4:s^3t:st^3:t^4]\quad\text{in coordinates }[z:x:y:w].
$$
Write $C=\gamma(\mathbf P^1)$, $S=k[z,x,y,w]$, and $B_j=k[s,t]_j$, with $B_j=0$ for $j<0$. All line bundle degrees below are on $\mathbf P^1$, so $\mathcal O_C(1)=\mathcal O_{\mathbf P^1}(4)$. We classify subschemes of this fixed projective space, without dividing by automorphisms.

## 1. Classification

Every pure curve with cycle $2[C]$ is a ribbon. Its unique parameter, in the frame specified below, is
$$
 d\ge 0,\qquad [P:R]\in\mathbf P(B_d\oplus B_d),\qquad
 P,R\text{ have no common zero on }\mathbf P^1.
$$
Only a simultaneous nonzero scalar is immaterial. In degree zero the pairs with one zero entry are included. The nilpotent line, Hilbert polynomial, and arithmetic genus are
$$
 L=\mathcal O_{\mathbf P^1}(d-7),\qquad
 P_D(n)=8n+d-5,\qquad p_a(D)=6-d .
$$
For fixed $d$ the parameter space is the basepoint-free open of dimension $2d+1$. Equivalently it is the space of maps $\mathbf P^1\to\mathbf P^1$ of degree $d$, including constant maps for $d=0$. The value of the map specifies the normal direction of the ribbon at each point in the chosen frame.

**Reason.** At the generic point the maximal ideal of the local algebra of length two has square zero. The image of $\mathcal I_C^2$ in $\mathcal O_D$ thus has finite support and vanishes by purity. The ideal $\mathcal I_C/\mathcal I_D$ is a torsion-free sheaf of rank one on the smooth curve $C$, hence a line bundle $L$. We get
$$
 N^*_{C/\mathbf P^3}\twoheadrightarrow L,\qquad
 0\longrightarrow L\longrightarrow\mathcal O_D\longrightarrow\mathcal O_C\longrightarrow0.
$$
Conversely, the inverse image of the kernel of such a quotient is the ideal sheaf of a pure double. In local parameters adapted to the quotient, $\mathcal I_C=(f,g)$ and $\mathcal I_D=(f,g^2)$. Quotients differ by an isomorphism of targets exactly when they define the same double.

This is the [Ferrand construction, reviewed by Bănică–Forster, §1](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf). The splitting $N^*_{C/\mathbf P^3}\simeq \mathcal O(-7)^2$ follows from [Eisenbud–Van de Ven, Theorem 4 and p. 463](https://eisenbud.github.io/papers/pdfs/1981-001.pdf) for smooth rational quartics in characteristic zero. We also exhibit the splitting below. A surjection to $L$ is a pair of generating sections of $L(7)$, giving exactly the parameters displayed above. Adding the Euler characteristics in the sequence gives the polynomial.

## 2. The homogeneous ideal in one formula

For every degree $n$ and every $F\in S_n$ we have
$$
\boxed{
 F\in I_{D(P,R)}
 \iff F(\gamma)=0,\quad
 s^3P\,F_z(\gamma)+t^3R\,F_w(\gamma)=0 .
}
$$
Both conditions are binary polynomial identities. Equivalently the saturated ideal is the kernel of
$$
 S\longrightarrow k[s,t,\epsilon]/(\epsilon^2),\qquad
 (z,x,y,w)\longmapsto
 (s^4+\epsilon s^3P,\ s^3t,\ st^3,\ t^4+\epsilon t^3R).
$$
One can assign $\epsilon$ weight $1-d$ to keep the formula homogeneous. This kernel describes the global embedded ideal, including both endpoints.

**The frame.** On $J=I_C$, define
$$
 E(F)=\left(\frac{F_z(\gamma)}{t^3},\frac{F_w(\gamma)}{s^3}\right)
 \in B_{4n-7}^2.
$$
Differentiating $F(\gamma)=0$ in $s,t$ gives the alternative expressions
$$
 E_1(F)=\frac{2sF_y(\gamma)+3tF_w(\gamma)}{s^4},\qquad
 E_2(F)=\frac{3sF_z(\gamma)+2tF_x(\gamma)}{t^4}.
$$
In particular the apparent denominators cancel. The product rule makes this a conormal map. On $z=1$ put $r=x$, $Y=y-r^3$, $W=w-r^4$. The frame takes $Y$ to $(2,0)$ and $W$ to $(3r,1)$. The reversed chart $w=1$ uses the same calculation with the entries exchanged. Thus this is an isomorphism also at both endpoints. Pairing it with $(P,R)$ and clearing $s^3t^3$ proves the formula.

On the first chart, write $p=P(1,r)$ and $h=R(1,r)$. The full local ideal is
$$
 (Y,W)^2+\big(2p W-(3rp+h)Y\big).
$$
On the other chart use $r'=y/w$, $Y'=x/w-(r')^3$, $W'=z/w-(r')^4$ and replace $p,h$ by $R(r',1),P(r',1)$.

## 3. Finite generators and low degrees

The kernel above often suffices. For explicit generators put
$$
 Q=zw-xy,\quad G_0=z^2y-x^3,\quad G_1=zy^2-x^2w,\quad G_2=y^3-xw^2 .
$$
Then $J=(Q,G_0,G_1,G_2)$, and the table determines $E$ on all their polynomial multiples by restriction of the multipliers to $C$.

| Form | $E_1$ | $E_2$ |
|---|---|---|
| $Q$ | $t$ | $s$ |
| $G_0$ | $2s^5$ | $0$ |
| $G_1$ | $s^2t^3$ | $-s^3t^2$ |
| $G_2$ | $0$ | $-2t^5$ |

**Finite algorithm.** In each degree $2\le n\le N$ solve the two binary identities of §2 by linear algebra, where
$$
 N=\max\left(6,\left\lceil\frac{d+8}{4}\right\rceil\right).
$$
Bases of the solution spaces together generate the saturated ideal. This bound does not require minimal generators.

A smaller calculation uses $J^2$ and lifts. Write $K=tP+sR$. In degree $n$ the additional forms modulo $J^2$ are uniquely described by their images
$$
 E(F)=(-R H,P H),\qquad H\in B_{4n-7-d}.
$$
The exact conditions on $H$ are in the table. Write $[U]_j$ for the coefficient of the term of $t$-exponent $j$ in a binary form $U$.

| Degree | Conditions |
|---|---|
| 2 | The only possible quadric is $Q$, present exactly when $K=0$, equivalently $[P:R]=[s:-t]$. |
| 3 | $KH$ is supported on $t$-exponents $0,3,6$, and $[RH]_3=[PH]_2$. |
| 4 | $[KH]_2=[KH]_5=[KH]_8=0$. Include $Q^2$ from $J^2$. |
| $\ge5$ | Every $H\in B_{4n-7-d}$ lifts. |

In particular for $n\ge5$ the homogeneous coordinate ring has Hilbert function
$$
\dim(S/I_D)_n=12n-11-\max(4n-6-d,0).
$$

**Proof of the finite algorithm.** On $Q\simeq\mathbf P^1\times\mathbf P^1$ choose the order for which $C$ has class $(1,3)$. The three cubics restrict to its defining section times a basis of $H^0(\mathcal O_Q(2,0))$, directly by the Segre substitution. Multiplication by restrictions of ordinary forms generates the ideal on $Q$ in all higher degrees. This proves the assertion about $J$. Likewise a form vanishing to order two on $C$ restricts to the square of that section times a section of $\mathcal O_Q(n-2,n-6)$. These are generated by products of the three cubics with forms of degree $n-6$, and vanish in smaller degrees. Subtracting the lifts leaves $QG$ with $G$ vanishing along $C$ because $Q$ is smooth there. Thus $\ker E=J^2$ as homogeneous ideals.

Apply $(U,V)\mapsto sU-tV$ to the table. It kills $E(Q)$ and gives $2s^6,2s^3t^3,2t^6$ on the cubics. The restrictions of forms of degree $m\ge2$ span $B_{4m}$, as the four exponents $0,1,3,4$ have every two-fold sum from 0 to 8 and this persists in higher degrees. Hence for $n\ge5$ the three sextics times $B_{4n-12}$ span $B_{4n-6}$. The $Q$ multiples supply the entire kernel $(t,s)B_{4n-8}$. This proves surjectivity of $E$ in these degrees. The evaluation dimensions on $C$ and in its conormal are $4n+1$ and $8n-12$, giving the Hilbert function.

In degree four the sextics multiply the span of $s^4,s^3t,st^3,t^4$, missing precisely exponents $2,5,8$. In degree three their span has exponents $0,3,6$. The remaining missing multiple of $(t,s)$ corresponds to $s^2t^2$, and the extra equation is $[E_1]_3+[E_2]_2=0$. These prove the low-degree tests. Finally, for $j\ge1$ the four coordinate monomials multiply $B_j$ onto $B_{j+4}$ in the sense of linear span. At $n\ge N$ we have $4n-7-d\ge1$ and $J^2$ is generated through degree six. This proves the bound by induction.

## 4. Exactly which doubles arise by collision?

Use two distinct translates $C_{u,v}=[s^4:s^3t:u st^3:v t^4]$ on the general fiber and assume both specialize to $C$. A regular diagonal change of frame over the arc, equal to the identity on the special fiber, fixes the first translate. Thus $(u,v)$ below denotes the second position relative to the first. Let $[a:b]$ be the first nonzero direction of $(u-1,v-1)$ and put $h=2b-3a$.

On the first chart the displacement is $((u-1)r^3,(v-1)r^4)$ in $(Y,W)$. Away from the endpoints the double direction is therefore $[a:br]$. In the conormal frame the direction is $[2P(1,r):3rP(1,r)+R(1,r)]$. Equating these determines the pure closure uniquely, since a pure curve has no ideal subsheaf of its structure sheaf supported at finitely many points. The answer is
$$
 [P:R]=[a s:h t]\quad\text{after cancelling any common factor}.
$$
The opposite endpoint has coordinates $(\alpha,\beta)=(v^2/u^3,v^3/u^4)$, with direction $[h:3b-4a]$. Thus the special behavior occurs at opposite ends for $a=0$ and $h=0$.

| Direction | Pure ribbon | Polynomial of pure ribbon | Flat limit from general pairs of polynomial $8n-4$ |
|---|---|---|---|
| $ah\ne0$ | $[s:\lambda t]$, $\lambda=h/a\ne0$ | $8n-4$ | This ribbon |
| $a=0$ | $[0:1]$ | $8n-5$ | Ribbon plus embedded length one at $[1:0:0:0]$ |
| $h=0$ | $[1:0]$ | $8n-5$ | Ribbon plus embedded length one at $[0:0:0:1]$ |

Indeed, distinct translates meet only at the endpoints. Their intersection lengths are $3+[u=1]$ and $3+[\alpha=1]$. The polynomial of the reduced union follows by subtracting both lengths from $2(4n+1)$. The two special directions give pure flat limits if the incoming pair is already constrained respectively to $u=1$ or $\alpha=1$, with polynomial $8n-5$. Example arcs are $(1,1+\tau)$ and $((1+\tau)^2,(1+\tau)^3)$. Away from the two special directions any first-order arc with the prescribed direction works.

For clarity, on the first chart the flat limit from general pairs has ideal
$$
 (Y,W)^2+(aW-brY).
$$
To check this, write $u-1=\tau^k a_\tau$, $v-1=\tau^k b_\tau$ with one coefficient a unit. The family is given by $a_\tau W-b_\tau rY$ and
$$
 Y^2-(u-1)r^3Y,\quad YW-(v-1)r^4Y,\quad W^2-(v-1)r^4W.
$$
For $a_\tau$ a unit eliminate $W$. Otherwise $b_\tau$ is a unit and a basis over the parameter DVR consists of $r^j,r^j W$ for $j\ge0$, together with $Y$. Reduction gives spanning and generic independence proves freeness. At $a=0$ the torsion is generated by $Y$, killed by $(r,Y,W)$. The reversed chart proves the other case. For incoming pairs with $u=1$ identically, the first chart instead has ideal $(Y,W(W-(v-1)r^4))$, giving $(Y,W^2)$ directly. The reverse applies for $\alpha=1$.

**Geometric characterization.** Allowing both types of incoming families, these are exactly the pure doubles invariant under
$$
 [z:x:y:w]\longmapsto[z:\lambda x:\lambda^3y:\lambda^4w].
$$
All translates and their limits are invariant. Conversely on $r\ne0$ the normal coordinates $Y/r^3,W/r^4$ are invariant and the action is transitive on the support there. An invariant normal direction is constant in this frame, so it is one of the directions just classified. Purity fixes the extension to the endpoints.

## 5. Equations for the collision locus

There is a short membership test for the pure hull in direction $[a:b]$. For each fixed weight $j+3k+4\ell$ among the monomials $z^i x^j y^k w^\ell$ of a form of degree $n$, impose
$$
 \sum c_{ijk\ell}=0,\qquad
 \sum (ak+b\ell)c_{ijk\ell}=0.
$$
The sums run separately over each weight. These are ordinary evaluation and first variation on the dense orbit, which suffice by purity. The small-degree consequences are as follows.

| Pure ribbon | Quadrics | Cubics | Dimension of quartics |
|---|---|---|---:|
| $[s:-t]$ | $kQ$ | $Q S_1$ | 10 |
| $[s:t]$ | 0 | $kG_1$ | 7 |
| $[s:\lambda t]$ with $\lambda\ne0,\pm1$ | 0 | 0 | 7 |
| $[0:1]$ | 0 | $kG_0$ | 8 |
| $[1:0]$ | 0 | $kG_2$ | 8 |

In particular the four comparisons $q=u/v,\ \eta=u^2/v,\ u,\ \alpha$ distinguish the respective tangent directions of the quadric and the three exceptional cubic equations. A double on the quadric is unique. It is the Cartier divisor $2C$ on $Q$.

The line of degree-one pairs $[a s:h t]$ has two basepoint-bearing members. Specializing the local family of §4 retains the embedded point at either such member. In contrast, the kernel formula of §2 automatically cancels any common factor in $P,R$ and therefore always gives the pure hull. Passing to the hull changes the Hilbert polynomial. This is why the pure collision list spans two different Hilbert polynomials.

