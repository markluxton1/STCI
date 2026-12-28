# Why the two blowups on S₁₂ do not suffice

**Conclusion.** With the four pair comparisons and the two endpoint quartics, each deletion from a schön compactification in the intrinsic torus to $Y=\operatorname{Bl}_{e,\delta} S_{12}$ fails flatness if it extends. One family of triples gives a three-dimensional fiber for all three maps simultaneously. It stays over finite positions.

For simultaneous flatness on toroidal refinements of $Y$, the calculations below force at least 21 additional boundary rays on each pair surface. This is a lower bound. We do not assert that it suffices or decide whether the three-label open is schön by itself.

## Setting and quotient

Work over an algebraically closed field of characteristic zero. For $p=(u,v)\in T=\mathbf G_m^2$ put
$$
q=u/v,\quad\eta=u^2/v,\quad\alpha=v^2/u^3,\quad\beta=v^3/u^4.
$$
Normalize the positions as $p_1=e=(1,1),p_2=a,p_3=b$. The pair maps retain $a,b,c=b/a$. On each of these three ratios require $\chi\ne 1$ for every $\chi\in\{q,u,\eta,\alpha\}$. Also exclude the zeros of
$$
D_0=\det(1,u_i,v_i),\qquad D_\infty=\det(1,\alpha_i,\beta_i).
$$
Here each tuple is a row. The toric rays of $S_{12}$ are the two directions of each kernel of $q,u,\eta,\alpha,v,\beta$. No levels of $v$ or $\beta$ are deleted. The second finite center is $\delta=(1,-1)$.

For finite positions the map from absolute labels to $(p_1,p_2/p_1,p_3/p_1)$ is a product decomposition. This includes the triple collision. At infinity we form the ratios on the punctured arc, and compactify the open quotient. A simultaneous parameter-dependent translation preserves those ratios. No step divides limiting points of a complete toric surface.

## How to tell which coefficients survive

We use the relation between initial degenerations and orbit intersections in [Gubler–Rabinoff–Werner, Theorem 9.3 and (9.4.1)](https://arxiv.org/pdf/1508.01179). Here is a direct version for a schön compactification, valid even if the fan is singular.

Let an arc have valuation vector $w$ and vector of leading coefficients $l$ in the intrinsic torus. Write $\sigma$ for the cone containing $w$ in its relative interior. The subtorus $T_\sigma$ with cocharacter space spanned by $\sigma$ acts trivially on the orbit. All vectors $g l$ for $g\in T_\sigma$ obey the same initial equations. Indeed, the ambient arc $t^w g l$ has the same limit $P$ on the orbit. Lift it through the smooth multiplication map with special point $(1,P)$ by [formal smoothness](https://stacks.math.columbia.edu/tag/02GZ). Its second component has leading coefficients $g l$.

Consequently, in a leading relation among characters with no proper vanishing subsum, all terms transform by the same character of $T_\sigma$. Otherwise distinct characters of this torus would give independent subsums. Ratios between the terms therefore descend to the orbit. We apply this to units of the chosen open, which are characters up to constants in its intrinsic torus.

## 1. A finite collision contracts a divisor under all three maps

Take $\chi=u$ first. For general $r,L,M$ put
$$
(q_1,q_2,q_3)=(1,1+t,1+rt),\qquad
(\chi_1,\chi_2,\chi_3)=(1,1+Lt^2,1+Mt^2).
$$
Each pair has $q$ difference of order one and $\chi$ difference of order two. Its limiting direction on $E_e$ is the point $P_\chi$ where the strict transform of $\chi=1$ meets $E_e$. Blowing up $\delta$ does nothing here.

To see what the source retains, put
$$
x=q_2-1,\quad y=q_3-1,\quad z=\chi_2-1,\quad w=\chi_3-1,\quad V=xy(y-x).
$$
The two endpoint determinants, up to Laurent units, are
$$
F=\det(1,q_i,q_i/u_i),\qquad G=\det(1,q_i,q_i^3u_i).
$$
This follows by dividing the rows of $D_0$ by $v_i$ and those of $D_\infty$ by $\beta_i$, then permuting columns. For $\chi=u$ the leading coefficients of $F,G$ in degree three are
$$
rL-M,\qquad 3r(r-1)+M-rL.
$$
They are nonzero generically. The remaining comparisons also hold on the punctured arc.

In fact the proof works for three choices of $\chi$. In each row the indicated determinant is $D=\det(1,q_i,q_i^d\chi_i)$.

| $\chi$ | $D$ | $d$ |
|---|---|---:|
| $u$ | $G$ | 3 |
| $\alpha$ | $F$ | 3 |
| $\eta$ | $G$ | 2 |

Each $(q,\chi)$ is a torus coordinate system. We have the exact identity
$$
D=V P_d + xq_3^d w-yq_2^d z,\qquad
P_2=1,\qquad P_3=1+q_2+q_3.
$$
On these arcs $q_i$ has fixed leading coefficient one, also under $T_\sigma$ since $q_i-1$ has positive order. The leading equation is
$$
D^{\rm lead}=\binom d2 r(r-1)+M-rL .
$$
For the $\alpha$ row the second determinant follows by reversing endpoints. For the $\eta$ row it has coefficient $r(r-1)-M+rL$. Thus all rows give arcs in the prescribed open.

The triangle $y-x=q_3-q_2$ forces $x,y,y-x$ to transform alike. The four-term leading determinant equation has no proper vanishing subsum for general $r,L,M$. Its terms must also transform alike, so $z,w$ transform by the square of the character of $x$. Hence the orbit itself sees
$$
\frac yx=r,\qquad \frac z{x^2}=L,\qquad \frac w{x^2}=M
$$
in the limit. For general coefficients the valuation vector is constant, and these are three independent parameters on the same orbit intersection. Its dimension is at least three and it is on the boundary of a fourfold. This gives a divisor. All three projections send it to $P_\chi$ on their respective targets. The general fiber has dimension two, proving nonflatness.

The pair chart at $P_\chi$ has coordinates $q-1,(\chi-1)/(q-1)$. Their orders are $(1,1)$. Therefore a toroidal refinement must insert the ray $(1,1)$ at each of the three points. The blowup records $(\chi-1)/(q-1)^2$ on its exceptional line.

## 2. An independent obstruction at infinity

Keep the map retaining $a$. For general $L,B,C$ start with
$$
a=(t^{-1},t^{-1}+L),\qquad b=(Bt,Ct^2).
$$
The point of $Y$ specified by $a$ is the crossing of $q=1$ with the toric boundary in direction $(-1,-1)$. The other two pair maps see $\eta(b)\to B^2/C$ and $\alpha(c)\to C^2/B^3$. Meanwhile
$$
D_0=L-B+O(t),\qquad D_\infty=(C^2/B^3)t+O(t^2).
$$
The two leading terms on the right of the first identity come from $v_a-u_a=-v_a(q_a-1)$ and $-u_bv_a$. The leading relation forces their ratio to survive on the orbit, recovering $L/B$ up to sign. Together with the two pair values this gives three independent parameters above one point of $Y$.

### Other rates forced by compatibility with all three pair maps

At a toric crossing let $r$ be the order of the toric boundary parameter and $s$ the order of $\chi(a)-1$. Use two families, with coordinates in $(u,v)$ order.

* For $\chi=q$ take $a=(t^{-r},(1+Lt^s)t^{-r})$ and $b=(Bt^h,Ct^k)$.
* For $\chi=u$ take $a=(1+Lt^s,t^r)$ and $b=(Bt^{-h},Ct^{-k})$.

In the table the two characters in the final columns have order zero on $b,c$ respectively and give the coordinates on their toric boundary orbits.

| $\chi$ | $(r,s)$ | $(h,k)$ | $b$ | $c=b/a$ |
|---|---|---|---|---|
| $q$ | $(1,1)$ | $(1,2)$ | $\eta$ | $\alpha$ |
| $q$ | $(2,1)$ | $(1,2)$ | $\eta$ | $\beta$ |
| $q$ | $(1,2)$ | $(2,3)$ | $\alpha$ | $\beta$ |
| $u$ | $(1,1)$ | $(2,3)$ | $\alpha$ | $\eta$ |
| $u$ | $(2,1)$ | $(3,4)$ | $\beta$ | $\eta$ |
| $u$ | $(1,2)$ | $(6,8)$ | $\beta$ | $\alpha$ |

These coordinates are two distinct monomials among $B^2/C,C^2/B^3,C^3/B^4$. Any two are algebraically independent. They survive because the other two maps extend to $Y$, and each listed character extends to a map $S_{12}\to\mathbf P^1$.

For the first three rows $s=h$ and the leading term of $D_0$ is $(L-B)t^{h-r}$. For the last three $s=k-h$ and the leading term is $(LC+B)t^{-h}$. The same leading relation as before gives the third independent parameter $L/B$ or $LC/B$. For the last three rows use the ratio $(u_a-1)v_b/u_b$. The leading term of $D_\infty$ is $(C^2/B^3)t^{2k-3h}$ in the first three rows and $-(C^3/B^4)t^{4h-3k}$ in the last three. Thus the two endpoint requirements are both respected.

Exchanging the retained labels gives the opposite toric end. Reversing the curve's endpoints interchanges $u,\alpha$ and preserves $q$. In total these examples require the three local rays $(1,1),(2,1),(1,2)$ at both toric ends of each of $q=1,u=1,\alpha=1$. If any one of the rays is absent from a toroidal refinement, its valuation lies in the interior of a two-cone. All the corresponding limits still map to a point, while the two other pair values and the determinant ratio still give three dimensions upstairs.

This accounts for $6\cdot3=18$ further necessary rays at infinity in addition to the three over $e$. All these modifications keep the same open. The argument is a lower bound for simultaneous flatness and makes no assertion of minimality or eventual sufficiency.

