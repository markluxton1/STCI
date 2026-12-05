# Integral numerical pullback and torsion on rational exceptional trees

**Reviewed Cartier promotion lemma (R-0137), extracted from the marked index-three argument.** This is the local algebraization step shared by the conic-bundle and adjoint-plane cases; it is not a numerical criterion for arbitrary surface singularities.

## Numerical-to-actual Cartier promotion

Let a normal algebraic surface germ over an algebraically closed field
of characteristic zero have a resolution with reduced exceptional
fiber a connected tree of smooth rational curves meeting normally.
Let \(A\) be a Weil divisor with \(mA\) Cartier for some positive \(m\).
If the numerical pullback of \(nA\) is integral, with \(n\mid m\),
then \(nA\) is Cartier.

Indeed, over the completed local base, the line bundle \(L\) of the
integral numerical pullback of \(nA\) has \(L^{m/n}\) trivial:
its power agrees with the ordinary pullback of the Cartier divisor
\(mA\). Its degrees on the exceptional tree are zero by numerical
orthogonality, so its restriction to the reduced fiber is trivial.
With a choice of power trivialization, the associated finite étale
root torsor is trivial there, since units on the connected proper
reduced tree are constants and have roots. Finite étale covers are
unchanged by nilpotent thickening
([Stacks, Tag 04DY](https://stacks.math.columbia.edu/tag/04DY)).
Thus the root trivialization extends compatibly on all infinitesimal
fibers. The theorem on formal functions and properness give actual
triviality near the exceptional fiber, as in the
[exceptional Picard criterion](ordinary_point_cartier_picard_test.md#sufficiency-at-multiplicities-two-and-three).
Pushing down the principal divisor gives Cartierness of \(nA\)
by normality. Faithful flatness transfers the Cartier property
from completion. Further resolution blowups preserving a rational
exceptional tree preserve the numerical integrality condition.

For the original application \(m=9,n=3\). This proof uses the
actual torsion supplied by \(mA\); a numerically integral
pullback alone does not give Cartierness at arbitrary singularities.
The rational tree assumption kills the degree-zero Picard
obstruction and the finite étale step retains the torsion hypothesis.

Consumers: [conic bundles](sextic_conic_bundle_marked_indices.md)
and [adjoint planes](sextic_adjoint_plane_marked_indices.md).
