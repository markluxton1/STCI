# Singleton inverse systems: endpoint interpolation and available weights

Over an algebraically closed field of characteristic zero fix
\(C=[s^4:s^3t:st^3:t^4]\) in coordinates \([z:x:y:w]\).
We specialize the [marked apolar geometric-point criterion](marked_apolar_realization.md)
to one mark. This section determines **linear availability** of dualizing
sections, not existence of a rank-successful section.

Classical input: Castravet, [*Mori dream spaces and blow-ups*](https://arxiv.org/abs/1701.04738),
§8, Lemmas 8.2–8.5, uses the duality between Taylor-jet matrices of toric
monomials and ordinary polynomial evaluation on the exponent lattice.
Here the evaluation mechanism uses the union of two endpoint triangles
in a congruence class, rather than one polygon.

Fix \(5\le a\le b,\ 4\mid ab\), and set
\[
 g=a+b,\quad d=g-4,\quad e=g-2,\quad m=ab/4 .
\]
For an actual singleton the [degree exclusions](../../frameworks/carrier-normalization/degree_exclusions.md)
and Bézout imply these assumptions. Put \(W_k=V(\mathcal I_C^k)\)
(sheaf-theoretic thickening), \(V_k=H^1(W_k,\mathcal O(d))^\vee\).
By the marked criterion this is the space of homogeneous
\(B=k[z,w]\)-linear functionals of degree \(-e\) on the saturated
homogeneous coordinate ring.

## 1. Exact two endpoint triangles

On \(z=1,w=t^4\) write \(x=tX,y=t^3Y\). This splits the generic
projection into four conjugate fat points. At \((X,Y)=(1,1)\) use
truncated logarithms \(\xi=\log X,\eta=\log Y\) through total order \(r\).
A functional on \(k[\xi,\eta]/(\xi,\eta)^{r+1}\), evaluated on
\(X^iY^j=\exp(i\xi+j\eta)\), is a polynomial in \(i,j\) of total
degree at most \(r\); conversely every such polynomial determines a
functional by the exponential coefficients \(i^p j^q/(p!q!)\).
Fourth-root-of-unity character projection makes the weight-\(\rho\)
functional on the quartet zero unless \(i-j\equiv\rho\pmod4\).
Write \(U=i+3j,V=3i+j,\beta=4e-\rho\). The marked criterion gives
the exact direct sum of \(V_{r+1}\) into spaces
\[
 \mathcal P_{\rho,r}=\{P\in k[i,j]_{\le r}:\ P(i,j)=0
 \ \text{for }i,j\in\mathbb Z_{\ge0},\ i-j\equiv\rho\ (4),\
 (U<\rho\ \text{or}\ V<\beta)\}.                           \tag{1}
\]
Indeed
\[
 \lambda(x^iy^j)=
 \sum_{\rho\equiv i-j\ (4)}P_\rho(i,j)
 w^{(U-\rho)/4}z^{(V-4e+\rho)/4}.
\]
The congruence makes both exponents integers, and the inequalities
describe exactly the terms that must be zero to avoid negative powers
of \(z,w\). Conversely the formula defines the homogeneous \(B\)-linear
map and kills the saturated ideal, since relations vanish on the generic
quartet and \(B\) is a domain. The polynomials are unique since the
nonnegative congruence lattice is Zariski dense. The forbidden set is the
**union** of the two discrete triangles, counted only once in overlaps.
Reversal exchanges \((i,j,\rho)\mapsto(j,i,4e-\rho)\).
The strictly forbidden nonnegative \(U\)-rows are \(U=\rho-4k\)
for positive integers \(k\); each contains
\(\lfloor(\rho-4k)/3\rfloor+1\) lattice points. The \(V\)-rows use
\(\beta\) in the same way.

For the tuple in (1), the fixed-branch polynomial over \(k(t)\),
up to the nonzero Fourier scalar \(1/4\), is
\[
 P_t=\sum_\rho t^{-\rho}P_\rho .
\]
Write \(\mathcal D(P)\) for the span of all partial derivatives,
including \(P\). Multiplication by the logarithmic normal coordinates
on the dual is differentiation of \(P\). The two tests of the
[marked apolar criterion](marked_apolar_realization.md) are
\[
 R=\dim_{k(t)}\mathcal D(P_t)\le m,\qquad
 \operatorname{rank}(c_{i+j})_{0\le i<a,\ 0\le j<b}=a,\quad
 c_j=P_{e+2j}(e-j,j).                                      \tag{2}
\]
At any successful tuple, \(R=m\), its quotient is the actual CI,
and \(\deg P_t\) is the last nonzero maximal-ideal power at its
generic point. The full search may be conducted at \(r=m-1\);
a smaller \(r\) restricts that Loewy bound. No prescribed generic
Hilbert function or embedding dimension enters (2).

## 2. High-order symbols and independent center coordinates

For the coefficient of \(U^jV^{r-j}\) in the degree-\(r\)
homogeneous symbol of \(P_\rho\), the necessary weight window is
\[
 4e-4r-3+j\ \le \rho\le\ 3r+3+j.                          \tag{3}
\]
Indeed successively factor the initial rows \(U=\rho-4k\)
for \(1\le k\le \rho-3r-3\): at step \(k\) the row has more
zeros than the remaining degree \(r-k+1\), and previous parallel
factors are nonzero there. If too many factors are forced, the
polynomial is zero. Otherwise the leading form is divisible by
\(U^{\max(0,\rho-3r-3)}\). Reversing the ends gives the corresponding
\(V\)-divisibility, proving (3). Applying this at the actual degree
bounds the entire possible weight support at cutoff \(r\) by
\([4e-4r-3,4r+3]\cap\mathbb Z\).

**For every \(r\ge d\ge8\)**, every slot in (3) is independently
available, jointly with all \(e+1\) center moments \(c_j\).
In particular, the weights **available in the linear space**, not
asserted to occur on realizations, at \(r=m-1\ge d\) are exactly
\[
 [4e-4m+1,4m-1]\cap\mathbb Z.                              \tag{4}
\]
Here \(4(m-1-d)=(a-4)(b-4)-4\ge0\) by the degree assumptions.

The needed stability is
\[
 H^0(W_k,\mathcal O(n))=S_n\quad(n\ge8,\ k\ge n-1)          \tag{5}
\]
via restriction. Injectivity for \(2k>n\) follows by restricting a
form vanishing to order \(k\) along \(C\) to its general secants.
Secants fill \(\mathbf P^3\): the endpoint tangent lines span it,
and the differential of the secant parametrization has full rank.

For surjectivity, the base \(n=8,k=7\) uses (1) at \(e=10,r=6\).
The nullities for \(\rho=13,\ldots,20\) are
\(0,1,1,1,2,3,3,3\); reflection supplies the others through 27,
and (3) excludes the remaining weights. Hence \(h^1=25\).
By the [conormal splitting R-0020](../../results/quartic_conormal_characteristic_jump.md),
\(\operatorname{Sym}^lN_C^*=\mathcal O_{\mathbf P^1}(-7l)^{l+1}\).
The Euler characteristic is \(\sum_{l=0}^6(l+1)(33-7l)=140\),
giving \(h^0=165=\dim S_8\).

Induct on \(n\) at order \(n-1\). Locally lift the section to
homogeneous degree-\(n\) functions on the punctured affine cone.
Partial derivatives lower ideal-sheaf power by at most one,
so the four derivatives glue as sections of \(\mathcal O(n-1)\)
on \(W_{n-2}\). By induction these come from four ambient forms.
Euler's formula recovers a degree-\(n\) ambient form agreeing
with the original section on \(W_{n-2}\). The difference has no
sections in the final layer since \(4n-7(n-2)<0\) for \(n\ge9\).
All subsequent layers have negative degree too, proving (5).

For \(r\ge d\), the restriction \(H^0(W_{r+1},\mathcal O(d))
\to H^0(W_r,\mathcal O(d))\) is an isomorphism by (5).
Its layer sequence with kernel
\(\mathcal O_{\mathbf P^1}(4d-7r)^{r+1}\) gives
\[
 \dim(V_{r+1}/V_r)=(r+1)(7r-4d-1).
\]
The top symbol map has kernel \(V_r\) by (1); the count of its
possible slots in (3) is precisely this dimension. All are
therefore filled independently.

The center map on \(V_r\) is already surjective. The Čech class
\(f/(zw)\) for \(f\in k[x,y]_e\) is the connecting homomorphism
of the Koszul sequence for the disjoint projection center on \(W_r\).
If this class vanishes, \(f|_{W_r}=zA+wB'\) with \(A,B'\) sections
of \(\mathcal O(d+1)\) on \(W_r\). By (5) these are ambient
restrictions. Since \(2r>e\), restriction is injective in degree
\(e\), so \(f\in(z,w)S\), and this forces \(f=0\) for a binary
form. Dualize and adjust any specified top symbol by \(V_r\) to
prescribe any center vector independently.

In particular, at the full cap, a tuple can have the moving pure
power \(t^{-L}(V+t^{-1}U)^r\), \(L=4e-4r-3\), as its top symbol
and any prescribed center; this specifies only a symbol, not the
local rank of a lift. Linear availability therefore leaves the
nonlinear rank condition in (2) indispensable.

## 3. Reproducible support and boundary

Source: December 18–23 note STCI-singleton-weights.md, §§1–2, and
its companion [verify_STCI_singleton_weights.py](../../computations/verify_STCI_singleton_weights.py).
Replay with Python 3: python3 research/computations/verify_STCI_singleton_weights.py. the script uses exact primitive-integer
elimination in the basis \(\binom{i}{p}\binom{j}{q}\),
\(p+q\le r\). Both its base calculation for (5) and the short band
in [the extremal rank analysis](singleton_extremal_rank_bounds.md)
were reproduced. A second replay explicitly enumerated the
nonnegative lattice pairs in a finite bounding square and used
fraction Gaussian elimination in the ordinary monomial basis.
For \((a,b)=(6,6)\) it also reproduced 31 available weights, 5
through 35 at \(r=8\), all 11 center moments adjustable already
at \(r=7\), and 207 top symbol slots. These are finite rank
checks; the induction and symbol dimension arguments extend
their relevant consequences to all indicated orders. No
nonlinear rank-success point or general existence theorem follows.
