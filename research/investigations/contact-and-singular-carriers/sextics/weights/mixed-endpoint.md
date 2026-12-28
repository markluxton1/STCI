# Mixed extrema of a sextic singleton

This note concerns actual pairs of homogeneous sextics whose sole reduced
support in characteristic zero is
\(C=[s^4:s^3t:st^3:t^4]\) in coordinates \(z,x,y,w\).
The base field may be taken algebraically closed. Its inputs are
[the all-pairs curvilinear and defect reduction](../../../../arguments/carriers/sextic_pair_reduction.md),
[the two-triangle formula](../../../../arguments/torus/singleton_weight_availability.md) (1)–(3)
and [extreme specialization](../../../../arguments/torus/singleton_extremal_rank_bounds.md) §3
in the checkout at 1132587e. File paths are relative to that checkout.
**Conclusion.** No such pair has a simple zero of the direction coordinate
\(f\) at zero or of \(g\) at infinity in the frame below.
The exact finite checks use
`python3 -B mixed_endpoint.py` and `python3 -B mixed_rigidity.py`
from this directory, with standard Python assertions enabled.
No affirmative examples or exclusions in other degrees are implied.

## 1. Direction and the weighted bound

Write \(a=y-x^3,\ b=w-x^4\) on the chart \(z=1\).
Use the parameter \(t=x\) along the curve.
The saturated normal kernel is the kernel line of
\(N_C^*\to E_1\), where \(E_1\) is the first saturated quotient.
Generically this is the kernel of \(N_C^*\to J/J^2\) for the nilradical \(J\). It corresponds to a field
of planes through the tangent lines. Over \(t\) that plane cuts the
parametrization with polynomial
\[
 (u-t)^2\big[2t f(t)+(f(t)+t g(t))u+2g(t)u^2\big].
\]
Indeed its plane coordinates are
\((2t^3 f,-3t^2 f+t^3g,f-3tg,2g)\).
The two cubic columns are independent everywhere, including infinity,
and reversal exchanges \(f,g\). In this frame its normal class is
\(f a+g(2b-3ta)\). One can take \(f,g\) forms of degree
\(7-\ell\le2\) with no common zero, by the first quotient
\(\mathcal O(-\ell)\) of the sextic reduction.
Only the local ratio is needed here.

Use the logarithmic chart \(x=t\exp\xi,\ y=t^3\exp\eta,\ w=t^4\).
Multiplication by \(\xi,\eta\) on the local dual polynomial is
differentiation in \(i,j\) respectively, with \(U=i+3j,\ V=3i+j\).
Thus the kernel class is represented to first order by
\[
 -8t^3 D_t,\qquad D_t=t g(t)\partial_U+f(t)\partial_V .
\]
Its pure linear representative in the logarithms already lies in the
square of the nilradical of the generic local algebra, since higher
terms do. Let
\(P_t=\sum_\rho t^{-\rho}P_\rho(U,V)\)
be the actual marked dual in the two-triangle formula.
Its degree is eight and its derivative span has dimension nine.
A homogeneous piece \(P_{t,n}\) of ordinary degree \(5\le n\le8\)
necessarily satisfies
\[
 D_t^{9-n}P_{t,n}=0. \tag{1}
\]
In fact applying \(9-n\) copies of this linear operator and
\(2n-9\) arbitrary first derivatives kills the whole polynomial,
since the corresponding generic nilpotence order is at least nine.
Taking the constant term proves (1).
More generally, for any generically curvilinear length \(m\ge2\) the
same proof gives \(D_t^{m-n}P_{t,n}=0\) for
\(\lceil m/2\rceil\le n\le m-1\).
Equivalently if \(R\) is the associated first ribbon, purity gives
\(\mathcal I_R^{m/2}\subset\mathcal I_X\) for even \(m\) and
\(\mathcal I_C\mathcal I_R^{(m-1)/2}\subset\mathcal I_X\)
for odd \(m\). This necessary bound uses only the first direction.

Assume that \(f\) vanishes simply at \(t=0\). Then
\(D_t/(tg)\) limits to \(\partial_U+\lambda\partial_V\),
\(\lambda=f'(0)/g(0)\ne0\). Call this a mixed endpoint.
In \(L=\lambda U-V,\ M=U\) that limiting derivative is
\(\partial_M\). Let \(\rho\) be the largest used weight.
The same weighted bound holds on \(P_\rho\) by taking the leading
coefficient after rescaling. Explicitly
\[
 P_\rho=\sum_{i+2j\le8} a_{ij}L^i M^j . \tag{2}
\]
This reasoning does not assert degree eight on that coefficient.
Its derivative span has dimension at most nine by specialization.
The two-triangle upper bound gives \(\rho\le35\).
The central \(6\times6\) Hankel matrix must have rank six,
so its last row forces \(\rho\ge20\).
Reversal covers a simple zero of \(g\) at infinity with the smallest
used weight in place of the largest and weights \(\rho\mapsto40-\rho\).

## 2. The finite test and its lift to characteristic zero

For each \(20\le\rho\le35\), evaluate the 25 columns of (2) on all
\[
 (U,V)=(i+3j,3i+j),\quad i,j\ge0,\quad i-j\equiv\rho\bmod4,
 \qquad U<\rho\ \text{or}\ V<40-\rho. \tag{3}
\]
By the two-triangle formula this matrix must have a nonzero kernel.
Every maximal minor has degree at most 40 in \(\lambda\). Indeed at
ordinary degree \(n\) the columns have the common factor
\(L^{n-h}\), \(h=\min(n,8-n)\), and the residual columns
\(L^{h-j}U^j\), \(0\le j\le h\), have constant nonzero change-of-basis
determinant against the full degree-\(h\) binary basis.
The wedge therefore contributes at most \((n-h)(h+1)\) to the degree.
The sum is 40.

For each weight, independent rows at \(\lambda=7\bmod p\),
\(p=65521\), pick one maximal minor. Its values at \(0,\ldots,40\)
are computed in the integers by fraction-free elimination and the
polynomial is recovered over the integers by forward differences.
After stripping exact initial powers of \(\lambda\), both endpoint
coefficients are verified to be units modulo \(p\). Thus any candidate
nonzero \(\lambda\) in characteristic zero is algebraic and a unit at
every place over \(p\). The leading vector can be normalized to be
integral with at least one unit coefficient. For this reduction one
may work over a number field, either by finite equations over the
rationals or by first descending the nonempty constructible locus
to \(\overline{\mathbf Q}\).

Reduce the stripped minor modulo \(p\), take its squarefree part
and solve the entire evaluation matrix by row operations over the
polynomial quotient, splitting factors whenever a nonzero pivot is
a zero divisor. This tests roots in the algebraic closure of the
residue field. For each root the kernel is zero or one-dimensional,
and every nonzero kernel has \(a_{80}\ne0\).
Consequently \(a_{80}\ne0\) also before reduction. Normalize it to one.

Since \(P_\rho,\partial_L P_\rho,\ldots,\partial_L^8P_\rho\)
are independent by degree, the extremal rank bound implies
\[
 \partial_M P_\rho=\sum_{d=2}^8 c_d\partial_L^d P_\rho .
 \tag{4}
\]
The first two possible derivative orders are absent by (2).
Comparing \(L^6,L^4 M\) gives
\(a_{61}=56c_2a_{80},\ 2a_{42}=30c_2a_{61}\).
The necessary quadratic equation
\(112a_{42}a_{80}=30a_{61}^2\) can be tested by gcd in each factor.
The numbers of residue-field geometric roots are

| \(\rho\) | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 to 35 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| nonzero kernel | 32 | 32 | 28 | 24 | 20 | 14 | 8 | 8 | 0 each |
| also quadratic equation | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 8 | 0 each |

No inference of existence is made from surviving roots.

To remove 26, note that \(a=y-x^3\) generates the first saturated
quotient at zero, since the kernel plane there is \(w=0\). Its eighth
power maps into the socle line with order \(D_{8,0}=2T_0\).
Under the adjunction generator, this is also the order of the
one-form on \(C\) obtained by pairing with \(a^8\).
On the generic branch the one-form is, up to nonzero constant,
\[
 t^{24}\partial_V^8P_t\,dw
   =4t^{27}\partial_V^8P_t\,dt .
\]
Indeed the logarithmic first symbol of \(a\) is
\(-8t^3\partial_V\), and on projecting to \(w=t^4\) the dualizing
functional is the coefficient relative to \(dw\). On the socle the
generic branch functional is the trace of the differential divided by
\(dw\), so the displayed conversion agrees with regular adjunction
on \(C\), including its order at zero.
Thus \(D_{8,0}=27-\rho\) by \(a_{80}=1\).
Only \(\rho=27\) survives. The multiple curve is primitive at that
point.

## 3. Expansion on the rank-nine locus

Rescale to \(\mathcal P(t)=t^{27}P_t\) and write \(P_0^*=P_{27}\).
Since the \(L^8\) coefficient is a unit in \(k[[t]]\), the nine
successive \(L\)-derivatives remain a basis of the derivative span
over \(k((t))\), with invertible coefficient matrix upon setting
\(M=0\). Thus
\[
 \mathcal P(t)=\sum_{j=0}^8 A_j(t)[s^j]
  \exp\left(Ls+M\sum_{d=1}^8 c_d(t)s^d\right). \tag{5}
\]
To see this directly, \(\partial_M\mathcal P\) is a linear combination
of these derivatives obtained by restricting to \(M=0\).
Its coefficient of the order-zero derivative is zero by degree.
The triangular system gives regular coefficients \(c_d(t)\)
and (4) gives \(c_1(0)=0\). Solving in \(M\) with initial value
\(\mathcal P(t)|_{M=0}\) proves (5), where
\(A_j(0)=j!a_{j0}\). In particular \(A_8(0)=8!\).

At order \(n>0\) the new coefficients of the seventeen unknown series
enter linearly in the equations (3) at \(\rho'=27-n\).
Let \(E_j=[s^j]\exp(Ls+M\sum c_d(0)s^d)\).
The derivative columns for \(A_j\) are \(E_j\), \(0\le j\le8\).
For the \(c_d\) they are an invertible triangular combination of
\(M E_0,\ldots,M E_7\), since their coefficient of \(M E_{8-d}\)
is \(8!\). Over every modular factor remaining at weight 27 the
ranks are 16 for \(n=1,2,3\) and 17 for \(4\le n\le22\).
These are rigorous lower bounds in characteristic zero.
In particular all terms through the last possible weight are
determined by at most three parameters of respective weights
one, two and three. Any two solutions agreeing through order three
agree everywhere. If these first three terms vanish then the sole
weight is 27, impossible for the central test.


## 4. The obstruction occurs at orders six through eight

The remaining calculation is entirely in characteristic zero.
The chosen weight-27 minor from §2, up to a nonzero rational scalar, is
\[
 (\lambda-1)^{19} h_2 h_6,\qquad h_2=\lambda^2+3,\quad
 h_6=\lambda^6-6\lambda^5+15\lambda^4-12\lambda^3
                      -9\lambda^2+18\lambda+57 .
\]
This identity is checked at all 41 interpolation arguments. At
\(\lambda=1\) the full rectangular matrix has rank 25 already modulo
65521, so only \(h_2,h_6\) need be considered.
The second script performs the following elimination separately in
each algebra \(\mathbf Q[\lambda]/h_i\). Every nonzero pivot used
is inverted by solving its rational multiplication matrix and verifying
the inverse. Thus the computations specialize to every geometric root,
without an irreducibility assumption.

Normalize \(a_{80}=1\) as in §2 and solve the leading matrix at 27.
The 24 other columns have rank 24. Recover \(A_j(0),c_d(0)\)
from the initial value and (4) at \(M=0\).
For \(n=1,2,3\) **reserve** \(x_n=[t^n]c_1(t)\)
as a free coefficient of weight \(n\), imposing every unused row on it.
For \(n\ge4\) reserve no new parameter.
Write \(X=x_1,\ Y=x_2,\ Z=x_3\).
All order-\(n\) expressions are weighted homogeneous in \(X,Y,Z\),
by (5) and induction.

Here are the matrix and recurrence used at each step so the calculation
can be reproduced independently. On a forbidden point \((u,v)\) of
weight \(27-n\), put \(L=\lambda u-v,\ M=u\). Use columns
\[
 (E_0,\ldots,E_8),\qquad
 \left(u\sum_{j=d}^8 A_j(0)E_{j-d}\right)_{d=8,7,\ldots,1}
\]
with the final column transferred to the known side for \(n=1,2,3\).
These are the linear terms from (5). The known term of order \(n\)
is obtained by setting all new coefficients to zero and evaluating
\[
 \sum_{j+d\le8}\frac{M^j L^d}{j!\,d!}\,B_{j,d}(t),\quad
 B_{0,d}=A_d,\qquad
 B_{j,d}=\sum_{k=1}^{9-j-d}c_k B_{j-1,d+k}.
\]
The recursion is multiplication by
\(\sum c_k(t)\partial_L^k\) in a divided-power basis.
Only the order-\(n\) coefficient is taken. Move it to the right,
perform row elimination once for all weight-\(n\) monomials, and
substitute the solution of the independent rows. Every leftover row
is a necessary equation \(q(X,Y,Z)=0\). Retain those equations even
when the next order is solved using the chosen independent rows alone.

The remaining 16 columns at \(n\le3\) and all 17 thereafter have full
column rank through order 17 on both factors. Up to order eight, the
numbers of nonzero leftover rows with the script's ordering are

| \(n\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| nonzero residual equations | 0 | 0 | 0 | 0 | 0 | 6 | 7 | 8 |

If \(X=Y=Z=0\), induction forces all terms through order 17 to
vanish. The center is zero, so these parameters are not all zero.
Multiply each residual equation by every monomial bringing its
weighted degree to 12. The resulting matrix on the 19 monomials has
rank 18, with the 18 columns other than \(X^{12}\) independent.
Consequently \(X\ne0\), since otherwise \(Y^6=Z^4=0\) as well.
Rescale \(t\) to normalize \(X=1\). In terms of central moments
this only multiplies entry \(j\) by \(X^{-(17-2j)}\), preserving
matrix rank by row and column scalings. The normalized kernel vector
gives \(Y,Z\) from its entries \(X^{10}Y,X^9 Z\), namely

| factor | \(Y\) | \(Z\) |
|---|---|---|
| \(h_2\) | \(-5\lambda/6\) | \((-35+3\lambda)/24\) |
| \(h_6\) | \((117+297\lambda+138\lambda^2-78\lambda^3+33\lambda^4+5\lambda^5)/192\) | \((504+363\lambda+12\lambda^2-30\lambda^3+44\lambda^4+3\lambda^5)/192\) |

## 5. Failure at the center

Restart the order recursion at this unique point, now with ordinary
scalar coefficients in the number algebra. The independent rows
determine every coefficient through order 17. All unused rows also
vanish through this order. Read off
\[
 b_j=[t^{17-2j}]\mathcal P(t)(10+2j,30-2j),\quad 0\le j\le8,
 \qquad b_9=b_{10}=0.
\]
Indeed \(\rho=10+2j\) at the central moment and the leading weight is
27. Direct elimination gives
\[
 \operatorname{rank}(b_{i+j})_{0\le i,j\le5}=4
\]
on **both** factors. The two-triangle criterion requires six.
This excludes every mixed endpoint as defined in §1, even for a
direction which varies away from that endpoint.

The obstruction uses both endpoint triangles, the actual extremal
rank bound and the actual parity of the top divisor. It does not
assert that the extremal polynomial defines a flat limit of the
original quotient, or that the continued coefficients give an
integrable polynomial of rank nine to all orders. The central rank
is already determined at order seventeen.
