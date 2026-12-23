# Scheme linkage for successive occupied-quadric residuals

Work over an algebraically closed field of characteristic zero with a
proper homogeneous pair whose entire cycle consists of translated
rational quartics, as in the [occupied-quadric account](occupied_quadric_residual_layers.md).
Fix an occupied smooth quadric with equation \(\kappa\). Both rows restrict
nontrivially and have a common effective divisor on it; removing the
divisor gives a finite complete intersection \(W_0\). The following
comparison allows arbitrary Jordan blocks and components on other
quadrics. It is not a claim that the ordinary intermediate cuts are CM.

## Complementary residual schemes

There is also a condition that forgets no ideal structure. In the singleton one-block setting of the [decrease budget](../normal-geometry/one_block_quadric_decrease_budgets.md), set \(H=\mathcal O_{W_0}\) and \(J_j=\mathcal I_{W_j}/\mathcal I_{W_0}\subset H\). Then
\[
\boxed{J_{m-1-j}=\operatorname{Ann}_H(J_j).} \tag{5}
\]
Thus opposite residual schemes are linked by the very same \(f,g\) on \(Q\). For odd \(m\), the middle ideal equals its own annihilator. The underlying linkage principle is [Peskine–Szpiro as in Franco–Kleiman–Lascu, Proposition 2.1](https://arxiv.org/pdf/math/0003075) for a pure codimension-zero Cohen–Macaulay subscheme of a Gorenstein scheme. The point to check here is which ideals are linked after taking the cut by a zero divisor.

**General form.** Allow arbitrary Jordan blocks on an occupied \(Q\) and also components off \(Q\), as in the translated-curve setting. Write the image on \(Q\) of the \(j\)th colon as \(s_j\mathcal I_{W_j}\) where \(s_j\) cuts the divisorial part. Set \(s=s_0\), \(h_j=s/s_j\) in local frames. Let \(X_i\) be the pure part of \(Y\cap iQ\), and write the image of its ideal on \(Q\) as \(s\mathcal I_{U_i}\) for \(i\ge1\). This divisorial part is independent of \(i\) by restriction at generic points. In \(W_0\) the linked pair is
\[
\boxed{\ \text{the scheme defined by }(\mathcal I_{W_j}:h_j)
\quad\text{and}\quad U_{j+1}.\ } \tag{6}
\]
For a constant divisorial part starting at the first cut, \(h_j\) is a unit. If all generic blocks have the same length \(N\) and there are no other marks, \(U_{j+1}=W_{N-1-j}\) by generic comparison and purity. This gives (5) with \(N\) in place of \(m\), including a single block.

**Proof.** Complete at a point and choose a common finite parameter \(t\) along the branches. The local algebra \(M\) of \(Y\) is finite free over \(A=k[[t]]\) by Cohen–Macaulayness. Write \(K=\operatorname{Frac}A\), \(M_K=M\otimes_A K\) and \(V_i=M\cap\kappa^i M_K\). These are the ideals of \(X_i\) inside \(Y\). By [finite Gorenstein duality](https://stacks.math.columbia.edu/tag/0C14), its canonical module \(\operatorname{Hom}_A(M,A)\) has a generator \(\lambda\) over \(M\). Consequently \((x,y)\mapsto\lambda(xy)\) is a perfect \(A\)-pairing.

The torsion of \(M/\kappa M\) is \(T=V_1/\kappa M=sH\), free of rank one over \(H\) locally by cancellation of \(s\) in \(\mathcal O_Q\). For \(x,y\in V_1\) write \(y=\kappa z\) with \(z\in M_K\) and put
\[
\langle\bar x,\bar y\rangle=\lambda_K(xz)\bmod A\quad\text{in }K/A.
\]
Ambiguity in \(z\) is killed by \(x\in\kappa M_K\). Changing a representative by \(\kappa M\) changes the value by an integral element. The pairing is symmetric and balanced over \(H\).

Let \(S=V_1\cap\operatorname{Ann}_M\kappa^j\). If \(y\) is orthogonal to its image, then the functional \(x\mapsto\lambda_K(xz)\) on \(S\) is integral. Since \(S\) is saturated over the DVR it is a direct summand, so that functional extends to \(M\) as multiplication against some \(u\in M\) under the perfect pairing. Thus
\[
z-u\in (S_K)^\perp=\ker\kappa+\kappa^j M_K,\qquad
y-\kappa u\in V_{j+1}.
\]
The equality follows by taking orthogonals of the intersection of image and kernel for a self-adjoint operator. Conversely any representative in \(V_{j+1}\) pairs trivially with \(S\). The pairing on \(T\) is nonsingular by the same extension argument with \(S=V_1\), whose generic orthogonal is \(\ker\kappa\). Balance and the rank-one identification give orthogonality exactly when the corresponding ideals annihilate one another.

Finally the image of \(S\) is
\[
\frac{(s)\cap s_j\mathcal I_{W_j}}{s\mathcal I_{W_0}}
=\frac{s(\mathcal I_{W_j}:h_j)}{s\mathcal I_{W_0}},
\]
and the other image is \(s\mathcal I_{U_{j+1}}/s\mathcal I_{W_0}\). This proves (6). All statements descend from completion.

**A global consequence.** In the one-block case any two sections vanishing on opposite residuals multiply into the ideal sheaf of \(W_0\). For example write \(\nu_j\) for the smallest \(k\ge0\) with \(s^k\) vanishing on \(W_j\), and assume \(a\le b\). Then
\[
3(\nu_j+\nu_{m-1-j})\ge a+b-6 .
\]
Indeed, if \(s^N\) vanishes on \(W_0\) and \(3N<a+b-6\), the Koszul resolution for \(f,g\) in bidegree \((N,3N)\) has left term \(\mathcal O_Q(N-a-b+2,3N-a-b+6)\) with both entries negative, so its \(H^1\) vanishes. As \(N<b-1\), only a multiple of \(f\) can occur. But \(\operatorname{div} f\) has class \((a-1,a-3)\) and cannot be supported on \(C\). Apply this to \(N=\nu_j+\nu_{m-1-j}\).

The practical order is to use the [one-block length tests](../normal-geometry/one_block_quadric_decrease_budgets.md#3-why-consecutive-extra-losses-compete) on \(f,g\) and the proposed losses, then (5) for their ideals. Passing these tests leaves the problem of lifting the whole flag to a homogeneous pair with no remaining cycle elsewhere.


## Provenance

December 20 consolidation of the scheme-level continuation in
`STCI-simultaneous-decreases.md`. The finite Gorenstein linkage theorem
is classical; the torsion pairing identifies the actual two lifted
residual ideals to which it applies. Independent review reconstructed the
self-adjoint pairing, its nondegeneracy and the annihilator identification
for varying widths, including other marks.
