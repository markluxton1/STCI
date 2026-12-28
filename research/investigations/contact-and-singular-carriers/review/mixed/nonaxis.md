# Provisional check when the endpoint kernel avoids the hyperosculating plane

**Review status.** This extension has not received a complete independent proof check. It is kept for follow-up and is separate from the main conclusions.

This independent auxiliary calculation is outside the endpoint and
constant-direction proofs. It has not received a second proof review.
Use the characteristic-zero hypotheses and notation of [the endpoint audit](audit.md).
It tests the largest coefficient of the actual functional only.

If \(f(0)\ne0\), the limiting first-direction operator at zero is
\(\partial_V\). Write \(P=P_\rho\) for the largest nonzero weight
of a hypothetical sextic pair. Then \(20\le\rho\le35\) and \(P\)
has weighted degree at most eight for \(U,V\) of weights one and two.
It vanishes on the forbidden union (3) and its derivative span has
dimension at most nine.

**Result of the check.** These three conditions force \(P\in k[U]\).
Consequently the rank test on this one coefficient is exactly the
univariate condition
\[
 P(U)=\prod_{u\in S_\rho}(U-u)\,B(U),\quad
 \deg P\le8,
\]
where \(S_\rho\) consists of the distinct first coordinates of the
forbidden points. Indeed the reverse implication follows from the
univariate derivative span. The sizes are

| Weight | 20 | 21 | 22 | 23 | 24 | 25 | 26 to 31 | 32 to 35 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Distinct first coordinates | 12 | 11 | 10 | 9 | 9 | 8 | 7 | 8 |

Thus \(\rho\ge25\), with ordinary degree seven possible only for
\(26\le\rho\le31\). For degree eight, the balanced frame vector
\(b-3ta/2\) generates \(E_1\) at zero and has first symbol
\(-4t^4\partial_U\). The same differential conversion as in the
endpoint audit gives \(D_{8,0}=35-\rho\), which must be even.
For degree seven we have only \(D_{8,0}\ge36-\rho\).
Reversal gives the corresponding conclusions at infinity if
\(g(\infty)\ne0\).

## Certificate

Run `python3 -B nonaxis_check.py` here with SymPy 1.14 and assertions enabled.
The script uses exact rational arithmetic and imports only the lattice-point
enumerator from `independent_mixed.py`.

Row reduction on the 25 weighted monomials shows a nonzero candidate
has ordinary degree \(d\ge6\). Its top homogeneous form must be a pure
power. Indeed the derivative span of the top form is no larger than the
whole derivative span, by taking leading parts at each order. A non-pure
binary form has two independent first derivatives, hence the homogeneous
apolar quotient has Hilbert function two in degrees one and \(d-1\) by
the transpose catalecticants. Every intermediate value is at least two.
If one were at most one, the same bound would hold for every higher
degree, since a monomial initial ideal with at most one standard monomial
in a positive degree leaves at most one in the next degree. Thus a
non-pure top gives dimension at least \(2d>9\). The weighted bound
allows only the pure power of \(U\), excluding both degree-six lines
by their computed tops.

For each remaining degree \(d=7,8\) restrict to the affine chart with
top \(U^d\). For coefficients \(a_{ij}\) of \(P\), set
\(S_{ij}=i!j!a_{ij}\). The derivative rank is the rank of
\((S_{i+k,j+l})_{(i,j),(k,l)}\). One may discard rows and columns
outside the weighted index set since they vanish. The pure
\(U\) indices 0 through \(d\) give an invertible anti-triangular
block. Its inverse at indices \(r,s\) has entry
\[
 [x^{r+s-d}]\left(\sum_{i=0}^d S_{d-i,0}x^i\right)^{-1},
\]
using zero for negative powers. The remaining Schur complement must
have rank at most \(8-d\). For each chart with free coefficients I
verified that every \(a_{ij}^4\) for \(j>0\) reduces to zero modulo
the ideal of the corresponding minors over the rationals. This forces
all mixed and pure \(V\) terms to vanish over every characteristic-zero
extension. Fixed charts were checked by rank directly.

This single-weight result makes no assertion of a flat or complete
intersection limit, and imposes no rank bound on an individual interior
coefficient.
