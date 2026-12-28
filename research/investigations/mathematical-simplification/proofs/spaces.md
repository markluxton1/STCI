# The dimensions after fixing a shorter curve

Use [the one-rank theorem](rank.tex) and [the smaller neighborhood](rigidity.tex) in characteristic zero. For a fixed generically curvilinear precursor \(X\) of length \(p\), let \(W_{X,m}\) be the pure closure of the ideal of monomials of weight at least \(m\) for weights \(p,1\) in generic coordinates \(u,v\) with \(I_X=(u,v^p)\). Write \(T_W=H^1(\mathcal O_W(g-4))^\vee\). The bounds below are over a fixed \(X\). Existence as \(X\) varies remains a separate incidence problem.

## Only the high conormal layers can cost dimensions

Write $\mathcal E=I_C/I_C^2=\mathcal O(-7)^2$, $\mathcal E\twoheadrightarrow L=\mathcal O(-\ell)$ for the saturated first quotient of $X$, and $M=\mathcal O(\ell-14)$ for its kernel. See R-0020 and the saturated filtration owner. On $W_{X,m}$ filter the structure sheaf by the ordinary powers of $I_C$. The degree-$i$ quotient, after removing any finite torsion, is the quotient of $\operatorname{Sym}^i\mathcal E$ whose line factors are
$$
 M^jL^{i-j},\qquad
 0\le j\le i,\quad i+(p-1)j<m .
$$
Indeed this holds generically in the adapted coordinates. Globally the kernel after removing torsion is obtained by saturation in $\operatorname{Sym}^i\mathcal E$. The generic kernel is the space divisible by the first excluded power of the kernel line. The corresponding subbundle is saturated by local splitting of the two-dimensional bundle, proving the description. For an upper bound on $H^1$, finite torsion is irrelevant. Thus
$$
 \dim T_{W_{X,m}}\ \le\!
 \sum_{\substack{0\le j\le i\\ i+(p-1)j<m}}
 \max\bigl(0,(i-j)\ell+j(14-\ell)-4(g-4)-1\bigr).
$$
One can also bound a layer by its generic rank times $\max(0,7i-4(g-4)-1)$, because it is a quotient of the uniform split bundle of degree $-7i$. In particular layers with $7i\le4(g-4)+1$ contribute nothing even if some individual line factors seem to contribute.

## Sextics

For every hypothetical singleton $(6,6)$ pair the generic algebra is curvilinear by [the sextic reduction](../../../arguments/carriers/sextic_pair_reduction.md). The three possible values of $\ell$ are $5,6,7$ and only conormal orders at least five can contribute. Explicitly the following are upper bounds for $\dim T_W$ over a fixed lower scheme.

| Known data | generic ideal defining $W$ | length | $\ell=5$ | $\ell=6$ | $\ell=7$ |
|---|---|---:|---:|---:|---:|
| universal power | $I_C^9$ | 45 | 410 | 410 | 410 |
| triple $X$ | $I_X^3$ | 18 | 10 | 32 | 61 |
| quadruple $X$ | $I_C I_X^2$ | 15 | 9 | 27 | 52 |

For the quadruple use $u^3,u^2v,uv^5,v^9$. The surviving factors in orders at least five are $L^5,ML^4,L^6,L^7,L^8$. For the triple add $ML^5$. For the universal power the displayed number is the elementary bound $\sum_{i=5}^8(i+1)(7i-33)$, before any gluing calculation. The actual dimensions can depend on the family.

There is also a simple nonlinear restriction. The image on the top order-eight layer belongs to $H^0(\mathcal O(8\ell-34))$. For an actual source it is, up to scalar, the square of a binary form of degree $4\ell-17$ with divisor $D_4$. Indeed the generic map to the saturated top socle is the ordinary eighth multiplication with divisor $D_8=2D_4$ and the dualizing section of the CI is a generator. The known lower divisor $2D_2\le D_4$ can also be imposed from a triple. The top section cannot be zero. Consequently the projective search over a fixed triple has dimension at most $6,24,49$ respectively before imposing this latter divisibility or the single rank, by subtracting the top-layer upper bound and adding the dimension $4\ell-17$ of the projective square locus. For a fixed quadruple the analogous numbers are $5,19,40$. These counts bound the inverse-system choices at fixed precursor, not the total space as the precursor varies.

## A smaller actual multiplication matrix

For a curvilinear precursor $X$ of length $p$ with $m>p$, the top value on $v^{m-1}$ must be generically nonzero for a compatible actual source. Whenever this holds, every annihilator of $\alpha$ belongs to $I_X$. Indeed, if its restriction to $u=0$ has first term $v^i$ with $i<p$, multiply it by $v^{m-1-i}$. Every term containing $u$ is zero in the cap, and the remaining value is a nonzero multiple of $v^{m-1}$, which does not kill $\alpha$. Purity of $X$ passes from the generic point to the homogeneous ideal.

Thus it suffices to test multiplication by $(I_X)_b$. Its image lies in the dual system of the cap of weight $m-p$, since $I_X$ times that ideal is in the original cap. For $p=3,m=9$ the single matrix is
$$
 (I_X)_6 \longrightarrow
 (0:_M I_X^2)_{-6},\qquad F\longmapsto F\alpha,
$$
with $M$ here denoting the local cohomology module. The cap on the right has generic ideal $(u^2,uv^3,v^6)$; taking pure closure does not affect annihilation. In twist two the potentially contributing layers are $L^2,M_0L,L^3,M_0L^2,L^4,L^5$, where $M_0=\ker(\mathcal E\twoheadrightarrow L)$. Their total $H^1$ bound is $15\ell-26$. The following are therefore valid upper bounds on the two sizes over a fixed admissible triple, with $A=\deg D_2$.

| $\ell$ | domain dimension at most | codomain dimension at most |
|---|---:|---:|
| 5 | $27-A$ | 49 |
| 6 | $28-A$ | 64 |
| 7 | $30-A$ | 79 |

Here is the domain proof. Let $Q$ be the containing quadric, and $W$ its projection to $L(2)$, a binary form of degree $8-\ell$. Then $W\ne0$. Otherwise the quadric subline $\mathcal O(-8)\subset\mathcal E$ is $M_0$ and $\ell=6$. The sextic bounds give $A\le3$, so $H^0(L^2(D_2)(2))=0$. The entire triple would lie on the quadric. Each sextic restricted to it would have to vanish along $3C$, impossible for a nonzero restriction by the bidegree comparison. A zero restriction is also excluded by the unbalanced curve.

First, $(I_C)_6$ has dimension 59 and maps onto $H^0(\mathcal E(6))$. Indeed the conormal sequence for $C$ on the quadric has subline $\mathcal O(-8)$ generated by $Q$ and quotient $\mathcal O(-6)$. Multiples of $Q$ by quartics cover the subline after twist. In the quotient the three cubics through $C$ modulo multiples of $Q$ give a base-point-free system of degree six, since the residual bundle on the quadric is $\mathcal O(0,2)$ up to switching factors. Two coprime members multiplied by the full binary forms of degree twelve already span degree eighteen. Restriction from ambient forms onto the curve is full in degrees at least two, as the monomial degrees are sums from $\{0,1,3,4\}$.

Thus the first condition of vanishing on $X$ costs $h^0(L(6))=25-\ell$, leaving $34+\ell$. The second condition has image in $E_2(6)=L^2(D_2)(6)$. Modulo $L^2(6)$ the image has length and dimension $A$. Indeed the sheaf map from $M_0$ onto $E_2/L^2$ is obtained by lifting the first symbol. A change by products of two normal functions maps into $L^2$, and any second-layer element lifts locally from the ideal of $C$. The kernel is $M_0(-D_2)$. In twist six its first cohomology vanishes since $\deg M_0(6)=10+\ell$ and $A\le5$.

Inside $H^0(L^2(6))$ the multiples of $Q^2$ by quadrics give nine dimensions. Choose a cubic through $C$ with projected symbol $R$ nonvanishing at every zero of $W$; this is possible since the cubics generate the ideal sheaf there. Products of $Q$ and this cubic with linear forms add at least $\min(2,8-\ell)$ dimensions modulo the nine, by restriction to the divisor of $W$ after cancelling $W$. The embedding separates every length-two subscheme. The square of the cubic adds another dimension since it is not divisible by $W$ in the binary symbols. Hence
$$
 \dim (I_X)_6\le34+\ell-A-9-\min(2,8-\ell)-1,
$$
as displayed. The three domains are respectively bounded below by $9+3\ell-A$ from the triple Hilbert function, so the bound in the last row is exact.

These rank and dimension reductions preserve all actual equations. They do not prove that the determinantal locus is empty across triples.


For an integral sextic through the triple and of generic normal order one, the last paragraph of the smaller search in [the main proof](rigidity.tex) reduces recognition to failure of injectivity. The displayed bounds apply to the map with source \(T_{W_{X,9}}\) and target \((0:_{H_I^2(S)} I_{W_{X,6}})_{-6}\). Multiplication by the sextic has this target since its transverse weight is at least three.

## A general test for nilpotent sections

This is a supplement to [the square argument](rigidity.tex). Let \(Z=V(F_a,G_b)\) be a proper intersection with sole support \(C\), \(F\) squarefree and \(m=ab/4\). If a nonzero class \(\bar H\in(S/(F,G))_j\) satisfies \(\bar H^n=0\) and \(nj\le b+2\), then \(n\mid m\) unless \(a\) is odd and \(b\equiv4\pmod 8\).

Indeed suppose \(n\nmid m\). In \(H^n=AF+BG\), both coefficients vanish on \(C\) by length additivity. Squarefreeness rules out \(B=0\). Thus \(nj=b+2\) and \(B\) is a scalar multiple of the containing quadric \(Q\). The bidegree obstruction excludes a quadric factor of either equation. Hence \(H,F\) are coprime, and
\[
                      n[F\cdot H]=[F\cdot Q]+m[C]
\]
is an equality of cycles supported on the smooth quadric. Its two degrees imply \(n\mid a+m\) and \(n\mid a+3m\). Thus \(n\mid2m\) and \(a\equiv-m\equiv n/2\bmod n\). In particular \(v_2(a)=v_2(m)\), hence \(v_2(b)=2\). Since \(n\mid b+2\), we have \(v_2(n)=1\), forcing \(a\) odd. The exception is therefore impossible when \(a+b\) is even. The argument does not assert existence in the exceptional congruence class.
