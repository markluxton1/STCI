# Rectangular powers and the choice of predecessor

## A fixed predecessor

In a commutative ring let \(F,G\) be a regular sequence, \(I=(F,G)\),
and fix an ideal \(J\supseteq I\). Set
\[
 P=(F^r,G^s),\qquad \Delta=F^{r-1}G^{s-1},\qquad r,s\ge1 .
\]
The determinant–colon identities of
[Simon–Strooker, Proposition 1.2](https://arxiv.org/pdf/math/0703880#page=4)
apply to the diagonal change of sequence from \(I\) to \(P\) since the
powers are again regular. They give
\[
 P:I=P+(\Delta),\qquad P:\Delta=I .
\]
Every element of \(P:J\) belongs to \(P:I\), hence has the form
\(\Delta x\bmod P\). It kills \(J\) modulo \(P\) precisely when
\(xJ\subseteq I\). Thus
\[
 \boxed{P:J=P+\Delta(I:J).}
\]
For homogeneous forms of degrees \(a,b\), multiplication by \(\Delta\)
identifies \((I:J)/I\) with \((P:J)/P\), raising degrees by
\((r-1)a+(s-1)b\). This also computes the sheaf colon locally.
No Cohen–Macaulay assumption on \(J\) enters the formula. Interpreting
the colon as a direct link requires the corresponding unmixedness and
[liaison hypotheses](https://arxiv.org/abs/math/0205161). It can still
have support on the mark.

## The full primary part varies

For a proper pair in projective three-space the full isolated primary
part along an integral curve \(C\) in its support is obtained by
localization at the generic point and contraction. Apply that operation
to **each** \(P\). Generic lengths scale by \(rs\), but the resulting
primary ideal can change, and need not contain \(I\). Linking that
part inside \(P\) leaves the other primary parts by unmixedness.
Neither its attachment nor its multiplication is computed by fixing
the original \(J\).

Compare [once linkage and saturation](../residuals/formal_residual_visibility.md#4-saturation-extracts-residual-germs-linkage-requires-a-different-choice),
[whole polarized cuts](../equations/polarized_sections.md#whole-surfaces-and-whole-cuts)
and [primary specialization](../residuals/primary_specialization.md).
The [fixed-predecessor calculation](../../investigations/proof-audit/dec31-source-reconciliation/reviews/STCI-formal-neighborhood-program-review.md#24-fixed-predecessor-residual-towers-exact-standard-formula)
also separates recovery from the full equations from reconstruction
using only selected jets.
