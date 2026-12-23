# Singleton inverse systems: extremal ranks and Loewy bounds

Work over an algebraically closed field of characteristic zero. Fix the
Macaulay quartic \(C=[s^4:s^3t:st^3:t^4]\), and consider **actual**
homogeneous CI sources of degrees \(5\le a\le b\), \(4\mid ab\), with
sole reduced support \(C\). Put \(g=a+b,\ d=g-4,\ e=g-2,\ m=ab/4\),
\(\Delta=b-a\). Let \(r\) be the **last nonzero** maximal-ideal power
in the generic local algebra (Loewy length \(r+1\)). In particular
\(r\le m-1\). Use \(U=i+3j,V=3i+j,\beta=4e-\rho\), the exact forbidden
union (1) and local/central rank criterion (2) from the
[singleton interpolation owner](singleton_weight_availability.md).
Set \(u=\rho-2e,\ h=3r-2d\).

**Necessary conditions on every actual singleton** (no curvilinearity
assumption, no prescribed transverse Hilbert function):
- All weights used by its dualizing functional satisfy
  \(|u|\le5h,\ |u|\ne5h-1\), and if \(h>0,\rho\equiv e\pmod2\)
  then \(|u|\le5h-2\).
- At least \(\lfloor b/a\rfloor+1\) distinct weights occur.
  The smallest and largest used weights separately satisfy the
  first-nonzero-row rank bound (8) below. Interior coefficients
  are not required to satisfy that extremal rank bound independently.
- In particular
\[
 \boxed{3r\ge2(a+b-4)+2,\qquad 17r>10a+12b-44.}              \tag{A}
\]
  There is also the quadratic refinement (10) when \(5h\le\Delta\).

This sharpens the generic Loewy lower bound from
[the full conormal socle budget R-0032](../../results/full_conormal_socle_budget.md),
\(7r\ge4g-14\), in this fixed characteristic-zero embedding:
the unrounded bound \((2g-6)/3\) exceeds \((4g-14)/7\) by \(2g/21\).
In particular equality in the older bound is unattainable for an actual
singleton of these degrees. At \((6,6)\) the new lower bound is \(r\ge6\)
(previously \(r\ge5\)); at \((6,8)\), \(m=12\), it is \(r\ge8\)
(the weak full-conormal bound gives \(r\ge6\), the prior strict bound gives \(r\ge7\)). Thus the old conditional constant-graded-algebra
description at \((6,8),r=6\) is not a remaining possibility, and neither is
\(r=7\). The general socle-budget and conditional equality identity for
other supports remain unchanged. The upper bound and nonemptiness of the
rank locus are still separate questions.

Classical ingredients: monomial jet evaluation as in Castravet
([Mori dream spaces and blow-ups, §8](https://arxiv.org/abs/1701.04738));
binary Artin Gorenstein quotients are complete intersections by their
codimension-two socle/resolution criterion, as used in the
[marked apolar realization proof](marked_apolar_realization.md).
The [one-eigenform exclusion R-0042](../../results/eigenform_trace_obstruction.md)
and [finite-flat sign theorem R-0084](../../results/chow_acm_parity_vanishing.md)
provide the geometric obstructions only for the actual hypotheses
established below. The argument uses only the established bound $a\ge5$.

## 1. Coupled forced rows at low order

Write $u=\rho-2e$ and $h=3r-2d$. The stronger bound near the bottom is
$$
 |u|\le5h,\qquad |u|\ne5h-1. \tag{5}
$$
When $h>0$ and $u\equiv e\bmod2$, even $|u|=5h$ is impossible. In particular a weight visible at the center has $|u|\le5h-2$ for $h>0$.

To see this, successively remove forced rows from (1), taking the largest remaining row on either side whenever the following test succeeds. Suppose $k$ rows of the $U$ family and $l$ of the $V$ family have been removed. The next $U$ row loses at most $\lceil l/2\rceil$ of its points. Indeed $3U-V=8j$, so of the removed $V$ rows only every second one can meet the row in a lattice point. The remaining degree is $r-k-l$. The two sufficient tests for removing the next line are respectively
$$
 A=u-h-k+3\lfloor l/2\rfloor\ge0,\qquad
 B'=-u-h-l+3\lfloor k/2\rfloor\ge0.
$$
At each successful test the row contains more surviving points than the remaining degree, so its line divides the remaining polynomial. The inequality itself ensures that this row is nonnegative when the polynomial has nonnegative degree. A nonzero polynomial cannot exhaust its degree in forced factors and then still pass a test. Thus the process stops with $A,B'\le-1$. At that stop
$$
 0\ge 3(A+1)+2(B'+1)
 =u-5h+3(1-(k\bmod2))+5\lfloor l/2\rfloor+2(1-(l\bmod2)).
$$
All correction terms are nonnegative. If $u=5h-1$, the correction must be zero, leaving $-1$, which cannot be a nonpositive combination of $3$ and $2$ with integer coefficients. Reversal proves (5). At $u=5h$ we need both tests equal to $-1$, $k$ odd and $l=1$. If $\rho-e$ is even, the next $U$ row with index $k+1$ misses that first $V$ row by parity. The count improves by one point, forcing another removal. This rules out the endpoint for the stated parity.

## 2. Number of weights in an actual source

Suppose there is a CI $(F,G)$ of degrees $(a,b)$. In the fixed transverse chart let $f_s=F(1,sX,s^3Y,s^4)$, considered in the truncated local ring at $(1,1)$. Write $\psi_t$ for the local functional given by $P_t/4$. For any $j\ge1$,
$$
 f_s^j\psi_t=(f_s-f_t)^j\psi_t
$$
since $f_t$ annihilates $\psi_t$. With $s$ fixed this has a zero of order at least $j$ at $t=s$.

For $1\le j\le\lfloor b/a\rfloor$ it is nonzero as a Laurent polynomial in $t$ with coefficients over $k(s)$, hence nonzero for generic $s$. Indeed if it vanished identically, its extreme coefficient in $s$ would give $H^j\in(F,G)$ for an extreme weight component $H$ of $F$. The coefficient is the action of a power of the weight component on the fixed-branch dual. For the global homogeneous component the other three branches are conjugate over the projection function field; hence it annihilates the generic global quotient. Purity of the **original CI** gives membership in its saturated homogeneous ideal. Below degree $b$ this forces $F\mid H^j$, impossible since the weight widths of factors add and $F$ cannot be an eigenform. In degree $b$ the other possibility replaces $G$ by $H^j$. This too is excluded by the project's [one-eigenform theorem](../../results/eigenform_trace_obstruction.md), which in characteristic zero prohibits even one eigenform generator on this support. This use of powers also occurs in the project's [movement bounds](../../results/torus_quotient_movement_bounds.md).

A nonzero Laurent polynomial with $N$ distinct exponents has vanishing order at most $N-1$ at a nonzero point, by applying $(t\,d/dt)^i$ and using Vandermonde. Apply this to a nonzero scalar component. At least $j+1$ distinct weights must survive multiplication by $f_s^j$, giving the asserted count. Together with (5), this implies $h\ge1$: negative $h$ allows no weight and $h=0$ allows only one. No generator was assumed to have a single weight.

## 3. Extremal rank and first nonzero binary row

Let $\rho$ be the smallest or largest weight **used**. After rescaling $P_t$, the limiting polynomial at one end is $P_\rho$. This is a specialization of the **functional** only; we do not identify its annihilator quotient with a flat Hilbert limit of the CI or assume that it is ACM. Thus $R_\rho=\dim_k\mathcal D(P_\rho)\le m$ by specialization of minors. The one-weight functional $\lambda_\rho$ has generic rank $4R_\rho$ over $K=k(z,w)$. Interior coefficients need not satisfy this inequality individually.

Let $e+k$ be the smallest binary degree with $\lambda_\rho(x^iy^j)\ne0$ for some $i+j=e+k$. Then
$$
 0\le k\le K_r:=2r+2-e. \tag{6}
$$
The lower bound follows from (1). For the upper bound take the $r+1$ rows $i+j=n$ of the required parity, starting at $2r+2$ for even parity or $2r+1$ for odd parity and decreasing by two. The congruence on $i-j$ leaves at least $r+1,r,\ldots,1$ points respectively. If the evaluations on these rows were all zero, factoring the parallel lines from largest to smallest would force $r+1$ distinct factors in degree at most $r$, which is impossible.

On this first nonzero row the endpoint inequalities force
$$
 (e+u-k)/2\ \le j\le\ (e+u+3k)/2. \tag{7}
$$
Put $L=e+k$. The homogeneous binary functional of degree $L$ on that row, now over $K$, has apolar length at most $4R_\rho$. Indeed, in the generic pairing of $\lambda_\rho$, entries below total degree $L$ vanish. Lifting a homogeneous basis of the apolar algebra gives a block anti-triangular submatrix with perfect pairings on its anti-diagonal.

If $j_0$ is the first nonzero index on the row, the smaller binary apolar generator degree is at least $\min(j_0,L-j_0)+1$. For any such order $s\le\min(j_0,L-j_0)$ use the catalecticant minor with row indices $0,\ldots,s$ and column indices $j_0-s,\ldots,j_0$. Its anti-diagonal is the first nonzero moment and all entries below that sum vanish. Therefore the length is at least $(j_0+1)(L-j_0+1)$. By (7), $|2j_0-L|\le |u|+2k$. This gives the concrete necessary inequality
$$
 \boxed{4ab\ \ge\ (g+k)^2-(|u|+2k)^2.} \tag{8}
$$
In particular
$$
 |u|+k>\Delta. \tag{9}
$$
Indeed if $|u|+k\le\Delta$, the first factor $g-|u|-k$ is positive. The product with $g+|u|+3k$ is at least $g^2-\Delta^2=4ab$, strictly so if $k>0$. Equality for $k=0$ would make the one central anti-diagonal have full row rank. By the apolar criterion (2) in the [availability owner](singleton_weight_availability.md), that single weight would realize a CI. Its annihilator is sign invariant, which is impossible by the [finite-flat sign theorem](chow_acm_parity_vanishing.md). That result applies to a finite graded free $k[z,w]$-algebra of this form invariant under $(x,y)\mapsto(-x,-y)$, with cycle supported on the quartic translates. It forces $\sum n_iq_i=0$, whereas here the sum is a positive integer in characteristic zero.

Equations (5), (6), (9) give $\Delta<5h+K_r=17r-11g+44$, proving the second bound in (A). A convenient refinement, whenever $5h\le\Delta$, is
$$
 (g-5h-K_r)(g+5h+3K_r)\le4ab. \tag{10}
$$
The polynomial on the right of (8) decreases with $|u|$ and is concave in $k$. At $k=0$ with $|u|=5h$ it is at least $4ab$. A visible extreme is impossible here by (9), so the other endpoint $k=K_r$ must satisfy (10).

For example $(a,b)=(6,48)$ has $m=72$. The conormal bound gives $r\ge29$ and the linear bounds in (A) give $r\ge35$. At $r=35$ one has $h=5$, $K_r=20$, and the left side of (10) is $1251>1152$. Thus $r\ge36$.

## 4. Excluding the band h=1 by finite freeness

We have $h\ge1$ already. Suppose $h=1$. Then $e$ is divisible by three, $e\ge12$, $r=2e/3-1$ and $K_r=e/3$. We first show that both extreme functional coefficients must have $k=0$.

For $e\ge24$, if $k\ge1$ then (8) would require
$$
 \Delta^2-u^2+k(2e+4-4|u|-3k)\le0.
$$
For $|u|\le5$ the left side is bounded below by $-25+k(2e-16-3k)$. This is positive at $1$ and at $e/3$, and hence throughout the interval by concavity. For the short initial range the following exact nullities of (1), checked by the companion script, give $|u|\le2$.

| $e$ | $u=0$ | $1$ | $2$ | $3$ | $4$ | $5$ |
|---|---:|---:|---:|---:|---:|---:|
| 12 | 1 | 1 | 1 | 0 | 0 | 0 |
| 15 | 2 | 1 | 0 | 0 | 0 | 0 |
| 18 | 1 | 1 | 1 | 0 | 0 | 0 |
| 21 | 2 | 1 | 0 | 0 | 0 | 0 |

In this range $-4+k(2e-4-3k)>0$ for $1\le k\le e/3$, giving the same conclusion. Thus each extreme is visible. The parity refinement of (5) now gives $|u|\le3$.

### The small complement of the central rectangle

Fix such an extreme. Put $p=(g-u)/2$, $q=(g+u)/2$. Its binary apolar ideal at the center is $(x^p,y^q)$. In the generic pairing quotient of $\lambda_\rho$, the monomials
$$
 E=\{x^iy^j:0\le i<p,\ 0\le j<q\}
$$
have unit Gram determinant over $B$ by the homogeneous Gram determinant argument in the [marked apolar criterion](marked_apolar_realization.md#1-statement-and-proof). Their orthogonal complement $M$ over $K$ is nondegenerate and
$$
 \dim_K M=4R_\rho-pq\le ab-pq=(u^2-\Delta^2)/4\le 2.
$$
The last estimate uses integrality. In this paragraph write $E_B$ for their $B$-span. Orthogonal projection away from $E_B$ preserves both degree and weight and takes polynomials to polynomials modulo the pairing radical, by the unit determinant. Let $F_0,G_0$ be the projections of $x^p,y^q$ into $M$; their degrees are $p,q$ and intrinsic weights $p,3q$.

Here is the key point. Each of $F_0^2,xF_0^2,yF_0^2$ has weight at most $2p+3<\rho$ because $e>5+2|u|$. All three pairings with $1$ vanish. Reversal of the endpoint weights gives the same vanishing for $G_0$. For either $v=F_0,G_0$ that is nonzero, $v$ is isotropic and its orthogonal in $M$ must be its own line, since $\dim M\le2$. The projections of $xv,yv$ to $M$ belong to that line. But the fourth roots of unity fix $K$ and change the character by $1$ or $-1$ under multiplication by $x$ or $y$. The line has the original character. Both projections must therefore vanish. This proves
$$
 xF_0,\ yF_0,\ xG_0,\ yG_0\ \in E_B.
$$
For membership over $B$ use again the unit Gram determinant.

It follows that the entire polynomial pairing quotient over $B$ is spanned by $E_B,F_0,G_0$. Indeed $x^p-F_0$ and $y^q-G_0$ belong to $E_B$. Their coefficients in its basis are in $(z,w)$ since their projections under the central binary Gram pairing vanish, so their binary degree is strictly lower. Substitute these relations into any monomial outside the rectangle. For a nonconstant multiplier on $F_0$ or $G_0$, absorb its first letter by the last display. Each of $xF_0,yF_0,xG_0,yG_0$ pairs to zero under the central binary apolar pairing, being a multiple of a binary relation there (we have not yet proved flatness of the quotient). Thus the coefficients of its expansion in $E_B$ belong to $(z,w)$ by invertibility of the central Gram matrix. This strictly lowers binary degree and proves the induction.

The projections $F_0,G_0$ now span $M$ over $K$. A nondegenerate symmetric form in dimension one admits no nonzero isotropic vector, so this dimension is impossible. In dimension two the two vectors are independent since they span. In dimension zero the rectangle alone is a basis. Thus the polynomial pairing quotient by its bilinear radical is free over $B$ with basis $E$ plus the necessary projections: they span over $B$ and are independent over $K$. This proves flatness rather than imposing it on the degeneration. Its ideal is sign invariant since $\lambda_\rho$ has a single weight. The quotient factors through the original sheaf thickening $W_{r+1}$ and is free over $B$, so its entire projective cycle is $R_\rho[C]$, with $R_\rho>0$. This contradicts the finite-flat sign theorem. We have proved $h\ge2$ without any CI or flatness assumption on the extreme-weight annihilator quotient itself at the start.

## 5. Why linear availability does not settle the rank locus

Take only the central anti-diagonal $j=a-1$, of weight $\rho=e+2(a-1)$. It gives full row rank. One explicit lift at this weight is
$$
 P=\prod_{\substack{k\ge1\\ \beta-4k\ge0}}(V-\beta+4k)
 \ \prod_{\substack{k\ge1\\3(\rho-4k)\ge\beta}}(U-\rho+4k).
$$
Indeed $V\le3U$ on the positive exponent quadrant, so any omitted forbidden $U$ row is covered by the $V$ factors. The value at the central point is nonzero. The degree is at most $\lfloor5e/6\rfloor\le e-2$ since $\rho\le2e$. The factors separate in the independent directions $U,V$. Consequently
$$
 \dim\mathcal D(P)
 =\left\lfloor\frac{a+3b}{4}\right\rfloor
  \left\lfloor\frac{2a+1}{3}\right\rfloor
 \ \ge\ \frac{3ab}{8}>m.
$$
For example at $(6,6)$ there are $31$ weights, from $5$ to $35$, and all $11$ central entries are free. This lift costs $24$ transverse dimensions. Only $9$ are available. This calculation diagnoses the failure of a particular lift and leaves room for cancellations across weights.

### A check on mixed terms from the two cubics and quadric

Let $H=x^3-z^2y$, $J=y^3-w^2x$ and $Q=xy-zw$. On the branch these are units times $3\xi-\eta$, $3\eta-\xi$ and $\xi+\eta$ respectively. On inverse systems the linear factors are $8\partial_V$, $8\partial_U$ and $4(\partial_U+\partial_V)$. A unit changes the cyclic generator without changing its cyclic module; hence the codimensions below can be computed using the displayed linear logarithmic factors.

Put $c_3=\lceil3a/4\rceil-1$ and $c_2=\lceil a/2\rceil-1$. In a realization the generic local algebra $A$ satisfies $\dim A/HA\le c_3$. Indeed $F$ has no eigenform factor by the one-eigenform theorem applied to that factor and $G$. Thus $F,H$ intersect properly. Their intersection contains $C$ with multiplicity at least $\dim A/HA$, and has a residual cycle of positive degree by the same theorem applied to $F,H$. The argument for $J$ and $Q$ is identical. Codimensions of images of products of linear maps are subadditive. Hence for all $i,j,l\ge0$,
$$
 \dim\mathcal D\big(\partial_U^i\partial_V^j
                (\partial_U+\partial_V)^lP_t\big)
 \ge m-(i+j)c_3-lc_2. \tag{11}
$$
In particular the mixed derivative cannot vanish when $m>2c_3$. This holds for the assumed degree pairs, since $b\ge6$ and $2c_3<3a/2$. A sum of a polynomial purely in $U$ and one purely in $V$ cannot work. More precisely $\deg(\partial_U\partial_VP_t)\ge r-2c_3$. If that derivative has degree $s$, then the derivatives of $P_t$ in a general single direction of orders $s+1$ through $r$ are independent and killed by $\partial_U\partial_V$. This accounts for at least $r-s$ of the at most $2c_3$ dimensions lost.

Thus the two ends allow many separate choices but the two cubic directions must interact in the same transverse pairing. Conditions (8) and (11) constrain different aspects of that pairing. Neither asserts that an arbitrary tuple satisfying those inequalities has rank $m$.


## Reproducibility and boundaries

Source: December 18–23 note STCI-singleton-weights.md §§3–7.
The four short interpolation rows in §4 are exact rational nullities
of the forbidden evaluation map (1), computed by the supplied
verify_STCI_singleton_weights.py and independently replayed by fraction
Gaussian elimination on explicit lattice pairs. They close exactly
the finite initial range specified in §4; they are not empirical
extrapolation. The other steps are degree and rank arguments for the
stated hypotheses. Degrees for the \((6,48)\) quadratic-refinement
example are integers and its numerical values follow from (10);
the example excludes \(r=35\) and hence gives \(r\ge36\).
Neither plentiful weights nor the separate inequalities on them
establish joint success in the actual rank locus (2).
