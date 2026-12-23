# Recovering the downstairs index from the entire symbolic multiplication flag

See the [related proof context](normal_carrier_symbolic_torsion.md). For a fixed order-one quadric section C+R, [R-0168](../../results/fixed_quadric_symbolic_growth.md) realizes the same saturated defect as the residual scheme length ell_{n,p}=n b_p+d_{n,p}; the resulting Cartier-period slope is the Hodge intersection C.R.

The [actual almost-Cartier power theorem](normal_carrier_symbolic_torsion.md#normality-is-unnecessary-the-actual-almost-cartier-power-theorem) already works on nonnormal
carriers regular at the generic point of the support. Its top-power
identity is not an open problem. The point here is to recover the actual
local index from *one* existing thickening's saturated multiplication
profile and the first normal symbol of the carrier, rather than assume the index as an input. The underlying divisor
algebra is the S2 generalized-divisor theory of
[Hartshorne, *Generalized Divisors and Biliaison*, §2](https://arxiv.org/abs/math/0301162);
the complementary pairings are the quasiprimitive case of
[Manolache, *Gorenstein multiple structures on smooth algebraic varieties*,
§2, theorem and Remark 2](https://arxiv.org/abs/0706.2204).
The ordinary-versus-saturated defect comparison is a different question
from the filtered-equation defect R-0030.

### An exact complementary-product criterion

Let \(S=\mathcal O_{X,P}\) be an integral hypersurface surface local
ring, \(C\) a smooth curve through \(P\), \(\mathfrak p\) its prime, and
\(S_{\mathfrak p}\) regular. Suppose \(nC\) is an actual effective
Cartier divisor with equation \(h\), \(n\ge2\). Put
\[
 I_i=S\cap\mathfrak p^iS_{\mathfrak p},\quad I_0=S,\quad
 E_i=I_i/I_{i+1},\quad L=E_1.
\]
These are symbolic ideals on the actual downstairs carrier, not on
its normalization. The quotients \(S/I_i\) are pure because \(I_i\)
is primary; \(E_i\) is a free rank-one \(S/\mathfrak p\)-module
because it is a torsion-free subsheaf of \(S/I_{i+1}\) supported on the
smooth curve. Multiplication gives \(E_i=L^i(D_i)\) through its actual
nonzero map from \(L^i\); put \(d_i=\operatorname{mult}_P D_i\) and
\(d_0=d_1=0\). The saturated flag of \(W_n=V(h)\) gives precisely
these \(E_i\) for \(0\le i<n\). The additional layer \(E_n\) is on
the carrier itself.

Let \(r\) be the actual local almost-Cartier index; \(r\mid n\).
Then for \(0\le j\le n\),
\[
 r\mid j\quad\Longleftrightarrow\quad
 E_j\otimes E_{n-j}\longrightarrow E_n\text{ is an isomorphism}
 \quad\Longleftrightarrow\quad d_j+d_{n-j}=d_n.       \tag{IX1}
\]
To prove this, \(I_n=(h)\) by purity of the Cartier divisor and
agreement at the generic point. S2 extension from height one gives
\(I_{n+1}=h\mathfrak p\), just as in the above-linked nonnormal power theorem. If the product map is surjective, then
\(I_jI_{n-j}+h\mathfrak p=hS\); Nakayama gives
\(I_jI_{n-j}=hS\). Thus \(I_j\) is an invertible fractional ideal
with inverse \(h^{-1}I_{n-j}\); over the local ring it is principal.
Conversely, if \(I_j=(f)\), its actual divisor is \(jC\), so
\(fI_{n-j}=I_n\) by the same S2 argument and multiplication on
the layers is onto. Finally the length of the product cokernel is
\(d_n-d_j-d_{n-j}\) by associativity of the three maps from powers
of \(L\). This proves IX1, including \(j=0,n\).
The index criterion itself requires no characteristic-zero Jacobian
theorem.

### Reading the index from a length-n lci thickening and the carrier symbol

Assume characteristic zero for the following use of the existing
relative Jacobian identity. Let \(A=A_{F,P}\) denote the vanishing
order of the first normal symbol of the carrier after saturating its
direction. The saturated top defect \(d_{n-1}\) is the ordinary
top-power/socle defect \(D_{n,P}\) in the earlier power theorem.
Choose an ambient normal parameter \(z\) lifting a generator of
\(L\). Because \(I_n=(h)\), \(E_n\) has generator \(h\), and
\(d_n=\operatorname{ord}_P((z^n/h)|_C)\). The [relative Jacobian computation (11)](normal_carrier_symbolic_torsion.md#normality-is-unnecessary-the-actual-almost-cartier-power-theorem), now for the actual length \(n\),
gives
\[
 d_n=A+d_{n-1}.
\]
Perfect complementary saturated multiplication for \(W_n\) gives
\(d_i+d_{n-1-i}=d_{n-1}\) for \(0\le i<n\).
This is precisely the quasiprimitive Gorenstein duality, not the
rank-two generic binary CI hypothesis of R-0092. Consequently IX1
can be rewritten using only the saturated layers of \(W_n\) and the
actual first symbol of the carrier:
\[
 \boxed{r\mid j\quad\Longleftrightarrow\quad d_j-d_{j-1}=A}
 \qquad(1\le j\le n).                              \tag{IX2}
\]
Here the final increment is defined using the displayed expression
for \(d_n\), and so equals \(A\). Each increment lies between 0 and
\(A\): the lower bound comes from multiplication by \(L\), the
upper from the effective complementary-product defect in IX1.
If \(A=0\), the carrier is smooth at \(P\), and \(r=1\).
Otherwise the first increment attaining \(A\) is the exact index.
The full sequence of increments is periodic with period \(r\) by
\(I_{i+r}=h_rI_i\) for a generator \(h_r\) of the actual
Cartier ideal \(I_r\): the resulting isomorphisms of symbolic layers
give \(d_{i+r}=d_i+d_r\). Summation recovers the existing formula
\(D_{n,P}=(n/r-1)A+(n/r)D_{r,P}\); the new use is the converse
detection of \(r\) from the individual steps.

No assumption on normalization, conductor invertibility, or singularities
away from C enters this argument. It does not compute the saturated
layers of a hypothetical STCI, and is not a new degree exclusion.
If the carrier is singular at the generic point of C, the rank-one
DVR symbolic flag and actual almost-Cartier index used here need not
exist. In that sector the full primary ideals and generic conductor
membership must replace the single symbolic valuation; IX1--IX2 are
not asserted there.
