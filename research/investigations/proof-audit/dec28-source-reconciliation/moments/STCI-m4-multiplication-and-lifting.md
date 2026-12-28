# Multiplication and lifting at multiplicity four

Let $C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3$ over an algebraically closed field of characteristic zero. Write $\mathcal O(j)$ for a line bundle on $\mathbf P^1$ and $J=\mathcal I_C$. We consider pure schemes of cycle $4[C]$, with no complete intersection assumption.

**The distinction.** The degrees of the graded pieces give the polynomial. Realizability of those pieces in the given embedding is a lifting problem. Over an embedded triple, one integer from the lifting problem gives the full set of possible polynomials. It does not determine which *particular* divisors occur.

## 1. The information in multiplication

Use the Cohen–Macaulay filtration, obtained by removing embedded points from the successive intersections with the infinitesimal neighborhoods of $C$. Its graded pieces are bundles on $C$. A rank-$a$ bundle of degree $b$ contributes $4an+a+b$ to the polynomial. The two branches and the extension construction are those of [Bănică–Forster, §§3.7–3.9 and 4.1](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf) for a smooth curve in a smooth threefold. See also [Vatne, Theorem 2.22](https://arxiv.org/pdf/math/0210042) for the description by locally free quotients.

**Type $(1,2,1)$.** The pieces are $\mathcal O$, $N_C^*=\mathcal O(-7)^2$ and $\mathcal O(j-14)$. Every surjection
$$
\operatorname{Sym}^2 N_C^*\longrightarrow\mathcal O(j-14)
$$
works. Take its kernel upstairs in $J^2$ using $J^2/J^3=\operatorname{Sym}^2 N_C^*$. Thus $\chi=j-24$ for $P(n)=16n+\chi$, and every $j\ge0$ occurs. The target degree is part of the multiplication map. The discriminant alone would lose that degree if the pairing were everywhere degenerate.

**Type $(1,1,1,1)$.** Write the pieces as $\mathcal O,L,M,N$. The first quotient and the two multiplication maps give
$$
N_C^*\twoheadrightarrow L=\mathcal O(d-7),\qquad
M=L^2(\Delta),\qquad N=LM(\Gamma).
$$
Here $\Delta$ measures the zeros of $L^2\to M$ and $\Gamma$ those of $LM\to N$. The composite $L^3\to N$ vanishes on $\Delta+\Gamma$. With $\ell=\deg\Delta$, $\gamma=\deg\Gamma$ and $u=3d+\ell$, additivity gives
$$
\boxed{\chi=6d+2\ell+\gamma-38=2u+\gamma-38.}
$$
Given an actual triple, every effective $\Gamma$ gives an abstract graded multiplication law. The only positive-degree associativity check in total degree at most three is the product of three sections of $L$, and the two parenthesizations agree. This leaves the embedding question.

## 2. The single lifting test

Fix the embedded triple $Y$ with canonical double $D$. Put $K=\ker(N_C^*\to L)=\mathcal O(-7-d)$. The torsion-free restricted conormal fits into
$$
0\longrightarrow A=LM\longrightarrow E_Y=(\mathcal I_Y/J\mathcal I_Y)/\mathrm{tors}
\longrightarrow B=K(-\Delta)\longrightarrow0. \tag{1}
$$
For example, locally write $J=(F,G)$ with $F$ lifting $K$, and take the triple relation $aF-bG^2$ with $a,b$ coprime. Modulo $J\mathcal I_Y$, the other generators $F^2,FG,G^3$ satisfy $aF^2=0$ and $aFG=bG^3$. After removing torsion the last two generate the line $LM$, and the generator $aF-bG^2$ maps to $aF$ in $K$. This gives (1).

An extension with the prescribed $\Gamma$ is exactly a surjection $E_Y\to A(\Gamma)$ restricting to $A\hookrightarrow A(\Gamma)$. Write
$$
b_0=\deg B-\deg A=14-4d-2\ell,\qquad
e_Y\in H^1(AB^{-1})=H^1(\mathcal O(-b_0))
$$
for the degree difference and the class of (1). Applying $\operatorname{Hom}(-,A(\Gamma))$ shows that a **map** with the prescribed restriction exists exactly when
$$
e_Y\longmapsto0\quad\text{in } H^1(AB^{-1}(\Gamma)).
$$
For a **quotient**, the map must also be surjective at the zeros of that restriction. Equivalently, $e_Y$ must have a representative by principal parts of $AB^{-1}$ with pole divisor *exactly* $\Gamma$. Indeed, at a point of multiplicity $k>0$ a local map has entries $(t^k,v)$. The principal part is $v/t^k$ up to sign, and surjectivity means $v$ is a unit.

When $b_0\ge2$, Serre duality identifies $e_Y$ with a functional on binary forms of degree $b_0-2$. Killing it by $\Gamma$ means it factors through restriction to $\Gamma$. For reduced divisors this is a sum of point evaluations. Multiplicities allow derivatives as well. This is the line bundle lifting criterion recalled in [Hitching, §1](https://arxiv.org/pdf/math/0610970), here obtained directly by duality.

### Knowing only the possible degrees

For $b_0\le0$ the sequence splits and every $\gamma\ge0$ occurs. Otherwise let $r_Y$ be the smallest degree of an effective divisor killing $e_Y$, taking $r_Y=0$ for the zero class. Then
$$
\boxed{0\le r_Y\le b_0/2,\qquad
\gamma=r_Y\quad\text{or}\quad\gamma\ge b_0-r_Y.} \tag{2}
$$
Indeed $b_0$ is even. The bundle $E_Y^*\otimes A(b_0/2)$ has degree zero and rank two, so Riemann–Roch gives a nonzero map $E_Y\to A(b_0/2)$, which cannot vanish on $A$ since $\operatorname{Hom}(B,A(b_0/2))=0$. A lift for a minimal divisor $R$ is automatically onto, since removing a base point would reduce its degree. Its kernel is $B(-R)$, and the new sequence splits because $H^1(B A^{-1}(-2R))=0$. The summands now have degrees $\deg A+r_Y$ and $\deg A+b_0-r_Y$. A line quotient must have the smaller degree or at least the larger degree. Conversely, in the latter range choose two forms without common zeros, avoiding the projection that kills $A$. This proves (2).

The same argument applies one step earlier to $0\to L^2\to E_D\to K\to0$ with divisor $\Delta$. For a fixed embedded double and specified $\Delta$, two normalized triple lifts differ by a section of $MK^{-1}=\mathcal O(u-7)$. Thus **for $u\le6$ there is at most one triple for the specified data**, even though its next obstruction still has to be checked. These are precisely the values of $u$ for which the numerical lower bound is below the entire $(1,2,1)$ range.

## 3. Why the graded triple alone cannot predict the answer

Fix **any one** first quotient of degree $d=3$, for example $[s^3:t^3]$. Take $\Delta=0$. Then $K=\mathcal O(-10)$ and $L=\mathcal O(-4)$. The primitive triples over this double form an affine space under
$$
\operatorname{Hom}(K,L^2)=H^0(\mathcal O(2)),
$$
since the first obstruction group is $H^1(\mathcal O(2))=0$. All these triples have the same map $N_C^*\to L$ and the same graded product $L^2\simeq M$. The next obstruction is a scalar in $H^1(\mathcal O(-2))$.

Here is why this scalar takes both zero and nonzero values. Let $\nu\in H^1(\mathcal O(-6))$ be the class of $0\to K\to N_C^*\to L\to0$. It is nonzero since the middle bundle is $\mathcal O(-7)^2$. Choose an origin among the triples. The next obstruction as a function of $h\in H^0(\mathcal O(2))$ has quadratic part
$$
\pm 2\nu h^2\in H^1(\mathcal O(-2)).
$$
To see the quadratic term, choose local equations $(F_i,G_i^3)$ of the origin, with $G_i$ lifting $L$. On overlaps one has
$$
F_j=aF_i+O(F_iG_i,F_i^2,G_i^3),\qquad
G_j=cG_i+vF_i+O(J^2).
$$
Here $O(\ldots)$ denotes membership in the displayed ideal. The new relation is $F_i-h_iG_i^2$, and $h_j|_C=ac^{-2}h_i$ in the local frames. Set $F_i=h_iG_i^2$ and read the cubic coefficient of $(F_j-h_jG_j^2)/a$. Only the cross term in $G_j^2$ is quadratic in $h$, giving $-2(v/c)h_i^2$. The normalized change of lift $v/c$ represents $\nu$. Terms from variation of the base parameter at first order are linear in $h$.

By Serre duality $\nu$ is a nonzero functional on quartics. Squares of quadratics span the quartics by polarization, so there is a direction in which the obstruction is a genuine quadratic polynomial. Over our field it has a root and also takes nonzero values. Formula (2) with $b_0=2$ now gives the promised difference.

| Same graded triple | Allowed $\gamma$ | Allowed $\chi$ |
|---|---|---|
| $e_Y=0$ | $0$ or $\ge2$ | $-20$ or $\ge-18$ |
| $e_Y\ne0$ | $\ge1$ | $\ge-19$ |

The ambiguity occurs inside the polynomial range already covered by the thick branch. Its significance is for induction over an individual triple.

## 4. Recovering the global list with evaluation tests

This section uses the coordinate representatives of the extension classes in *STCI-pure-triple-structures.md*, §§2–3, and *STCI-pure-quadruple-structures.md*, §5. The calculation specific to the quartic is the identification of those functionals. The following argument uses no ranks of matrices.

Taking the embedded triples as given, the minimum $u$ is $2$. Thus formal multiplication permits all $\chi\ge-34$. To decide which $\chi\le-31$ occur, only $u=2,3$ matter. Write $\mathrm{ev}_p$ for point evaluation in the indicated binary degree, with the usual affine coordinate on $\mathbf P^1$.

* For $d=0$ the first obstruction, on quintics, is up to scaling and the coordinate symmetries either a first derivative at $\infty$ for a coordinate double, or $\mathrm{ev}_1-\mathrm{ev}_0-\mathrm{ev}_\infty$ otherwise. Their least supporting lengths are $2$ and $3$. Indeed, restriction to any divisor of length at most six is onto for quintics, so a shorter support would contradict independent interpolation on the union. The degree difference in this first step is $7$. The same minimal quotient argument as in (2) gives $\ell=2$ or $\ell\ge5$ in the first case, and $\ell\ge3$ in the second. In particular the only relevant values are $2$ and $3$, respectively.
* For $d=1$ only $\ell=0$ matters. This requires the first extension to split. The vanishing conditions in the triple calculation give the three kinds of first quotients displayed below. For $d\ge2$ one has $u\ge6$.

Use $z=t/s$ as the affine parameter. The next obstruction is listed up to nonzero scale, in the dual of forms of degree $b_0-2$. In the last two rows it suffices to know that the functional is nonzero and is not a point evaluation.

| $(d,\ell)$ | First quotient in affine coordinates | Next obstruction $e_Y$ |
|---|---|---|
| $(0,2)$ | $[0:1]$ or its reversal | $\mathrm{ev}_\infty$ or its reversal on octics |
| $(0,3)$ | $[1:1]$ after scaling | $2\mathrm{ev}_0+2\mathrm{ev}_\infty-\mathrm{ev}_1$ on sextics |
| $(1,0)$ | $[1:-z]$ | Zero |
| $(1,0)$ | $[1:\lambda z]$, $3\lambda^2+2\lambda+3=0$ | Middle coefficient on octics |
| $(1,0)$ | $[1+z:-4-z]$ after scaling | Values on $1,z,z^2$ proportional to $(-1,3,-2)$ |

For the first row, (2) gives $\gamma=1$ or $\gamma\ge9$. Thus $-33$ occurs and neither $-34$ nor $-31$ can come from $u=2$.

For $u=3$ one needs $\gamma=1$ to get $-31$. A degree-one quotient requires a **nonzero point evaluation**. A nonzero class must be supported on that one point. None of the four rows for $u=3$ qualifies. For the quadric row the only lifts of the prescribed inclusion for a single point factor through $A$ because $\operatorname{Hom}(B,A(1))=0$. For the last row, evaluation on $1,z,z^2$ would give a geometric progression or three zeros. The zero class in the quadric row gives $\gamma=0$ and $\chi=-32$.

For completeness the three-point functional on sextics has least support $3$ by interpolation. With $b_0=8$ this gives $\chi=-29$ and all $\chi\ge-27$. The two split examples in §5 of the quadruple calculation with $(d,\ell)=(0,4),(0,5)$ give $\chi=-30,-28$ respectively with $\Gamma=0$. This exhausts the range
$$
\boxed{P_X(n)=16n+\chi,\qquad \chi\in\{-33,-32\}\cup\{a\in\mathbf Z:a\ge-30\}.}
$$

For the list over a fixed triple it suffices to retain the least degree $r_Y$. For a prescribed divisor one needs the actual support and the exact pole orders. The graded pieces alone settle the polynomial as soon as existence is known.

