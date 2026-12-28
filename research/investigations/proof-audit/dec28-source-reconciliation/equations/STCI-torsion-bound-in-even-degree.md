# Why a quintic torsion bound loses force in even degree

**Conclusion.** The two numerical bounds of Djaljapayan’s quintic Lemma 4.2 extend to normal surfaces of every degree $s\ge5$. For the first degree-zero combination of the quartic and a plane section, the symbolic filtration already gives a strictly stronger lower bound in every even degree $s\ge6$. This isolates a limitation of one step. Tests of other divisor classes and actual multiplication maps retain independent content.

The argument below is a deduction from the cited results. No priority claim is intended. Work over an algebraically closed field of characteristic zero.

## 1. The uniform statement

Let $S\subset\mathbf P^3$ be an integral normal surface of degree $s\ge5$ and $H$ the plane class. For a nonzero torsion class $T\in\operatorname{Cl}(S)$ of order $n$, set

$$
\delta(T)=\chi(\mathcal O_S)-\chi(\mathcal O_S(T)).
$$

Then

$$
\delta(T)\ge s-2,\qquad
\delta(T)\ge s-1\quad\text{if }n\le s-2.
$$

In the notation of [Djaljapayan, §§2 and 4.1.2](https://hexagonmath.org/pdf/2612.05475v1), for $T=(4h/s)H-hC$ with $s\mid 4h$, this is $\delta(T)=\kappa_h/2$. At $s=5$ the paper writes $K_h=5\kappa_h$, giving exactly the bounds 30 and 40.

### A general plane section detects the torsion

Choose a general plane section $P$ of $S$, smooth and disjoint from the singular locus. The normalized cyclic cover of $T$ is integral by [Ambro, Lemmas 4.1–4.2](https://arxiv.org/pdf/1310.3951#page=25). Its restriction over $P$ is finite étale and connected by [connectedness for inverse images of linear sections](https://arxiv.org/abs/1412.1978). Equivalently the inverse image is an ample Cartier divisor on a projective integral surface. Thus $\eta=\mathcal O_P(T)$ has exact order $n$. Indeed if $\eta^j$ were trivial for $0<j<n$, the corresponding eigensheaf would give an extra independent global function on the connected étale cover.

### A section is lost at every twist

For $0\le j\le s-4$, [Hartshorne’s version of Noether’s theorem, Theorem 2.1](https://doi.org/10.1215/kjm/1250520873) yields

$$
h^0(P,\mathcal O_P(j)\otimes\eta^{\pm1})\le {j+2\choose2}-1 .
$$

Indeed, among degree-$js$ line bundles attaining the plane maximum, the equality case forces $\mathcal O_P(j)$ itself. The assertion at $j=0$ is immediate. Restriction to $P$ in consecutive twists, starting with the vanishing in negative degree, gives

$$
h^0(S,K_S\pm T)\le {s-1\choose3}-(s-3).
$$

A nonzero torsion class has no section since an effective nonzero divisor has positive hyperplane degree. Hence $\chi(\mathcal O_S(T))\le h^0(S,K_S-T)$ by duality. The first bound follows from $K_S=(s-4)H$ and $\chi(\mathcal O_S)=1+{s-1\choose3}$.

### What equality would require

The Euler characteristic is the same for $T$ and $-T$. Indeed $\chi(jH+T)-\chi(jH)$ is constant in $j$ by restriction to $P$, and duality exchanges the two signs. Equality in the first bound therefore forces equality at every twist for both signs. In particular $h^0(H+T)=h^0(H-T)=2$.

Now the matrix argument in Djaljapayan’s Lemma 4.2 applies in every degree $s>4$. The four products of basis sections lift uniquely to quadrics. Their determinant vanishes on $S$, hence identically by degree. Over the polynomial ring, rank one and independence in both directions factor the entries as $u_i v_j$ for two pairs of independent linear forms. Comparing divisors, the sections of $H+T$ differ from the $u_i$ by a fixed Weil divisor $R$ representing $T$, and those of $H-T$ differ from the $v_j$ by $-R$.

Each sign of $R$ is bounded by the fixed divisor of a plane pencil. Such a divisor is at most a line with coefficient one, since the two linear forms generate its ideal at the generic point and $S$ is normal. As $R$ has degree zero and is nontrivial, it is a difference of distinct lines. Restricting to $P$ gives $n p\sim n q$ for distinct points. The smooth plane curve $P$ has gonality $s-1$ by the same Noether theorem. Thus $n\ge s-1$, proving the improvement for smaller orders.

## 2. Why the first torsion class passes automatically

Suppose a hypersurface cuts out a smooth rational quartic $C$ set-theoretically on $S$. Let $g=\gcd(s,4)$, $h=s/g$ and $T=(4/g)H-hC$. The companion relation makes $T$ torsion. It is nonzero since otherwise there would be a companion of degree $4/g\le4$, excluded by [Djaljapayan’s quartic theorem](https://arxiv.org/pdf/2612.26121).

Write $L_1=\mathcal O_{\mathbf P^1}(-w)$ and $e_i=\deg D_i$ for the symbolic multiplication defects. By the quintic paper’s Proposition 2.1, valid for a generically smooth carrier in arbitrary degree,

$$
\begin{aligned}
\delta(T)
&=\frac h2\left(4s-14+\frac{16h}{s}-(h-1)w\right)+\sum_{i<h}e_i\\
&\ge \frac h2\left(4s-7-\left(7-\frac{16}{s}\right)h\right).
\end{aligned}
$$

Only $w\le7$ and $e_i\ge0$ were used. If $s$ is even, the two possibilities give the following lower bounds.

| Condition | $h$ | Lower bound |
|---|---:|---:|
| $s\equiv2\pmod4$ | $s/2$ | $s(s+2)/8$ |
| $4\mid s$ | $s/4$ | $3s(3s-4)/32$ |

The second expression exceeds the first by $5s(s-4)/32$. The first exceeds $s-1$ by $(s-2)(s-4)/8$. Thus **even the strengthened torsion bound imposes no additional restriction on this particular class in any even degree $s\ge6$**.

For [our $(6,6)$ reduction](https://github.com/markluxton1/STCI/blob/main/research/arguments/carriers/sextic_pair_reduction.md), $T=2H-3C$ has order three and $\delta(T)=27-3w+e_2$. The required lower bound is 5. The crude estimate gives 6. The [surviving ADE profile](https://github.com/markluxton1/STCI/blob/main/research/arguments/carriers/sextic_ade_reduction.md) gives 9 because $w=6$ and $e_2=0$. Both nonzero classes in this order-three subgroup have the same correction.

## 3. Limits

This comparison does not cover nonnormal surfaces, odd degrees in the last estimate, or every multiple of $T$ in larger cyclic groups. It says nothing against the full set of restriction tests for $hC+tH$ of nonzero degree. It also leaves open whether the numerical profiles can come from two homogeneous equations.
