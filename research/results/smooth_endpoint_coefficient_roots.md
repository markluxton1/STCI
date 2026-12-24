---
id: STCI-R-0176
type: result
title: Smooth endpoint forcing of constant coefficient schemes and fixed-test-line lengths
scope: "#scope"
statement: "#statement"
proofs:
  - name: "scheme-level endpoint forcing and opposite coefficient cutoffs"
    at: "research/arguments/torus/plane_root_survival.md#scheme-theoretic-forcing-from-smooth-endpoints"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "six primitive weight comparisons"
    at: "research/arguments/torus/plane_root_survival.md#six-primitive-comparisons-in-each-weight"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "plane Chow form and finite-coset recognition"
    at: "research/arguments/torus/plane_root_survival.md#plane-chow-form-invariant-factors-and-finite-cosets"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "fixed quartic test length and numerical gap bound"
    at: "research/arguments/torus/plane_root_survival.md#fixed-quartic-test-line-exact-colength-and-three-gaps"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Smooth endpoint forcing of constant coefficient schemes and fixed-test-line lengths

## Scope

Algebraically closed field, arbitrary characteristic unless stated
otherwise; proper degree-\((a,b)\) homogeneous CI whose entire
cycle consists of translated quartics with interior marks. Write
\(m=ab/4\) for total generic length. The following concerns the
constant coefficient schemes of actual equations, not arbitrary
moving embedded thickenings. The singleton gap bound uses
characteristic zero.

## Statement

For an equation F let \(Z_F\) be the zero scheme on the mark torus
of **all** longitudinal coefficients, and similarly for G.
The joint constant scheme is \(Z_X=Z_F\cap Z_G\). In the affine
incoming chart of the lower endpoint define
\[
 L_0(F)=
 \begin{cases}
 4m & F_y(p_0)\ne0,\\
 3m & F_y(p_0)=0,\ F_w(p_0)\ne0,\\
 3 & F\text{ singular at }p_0 .
 \end{cases}
\]
Compute \(L_\infty(F)\) in the reversed chart. If
\[
 L_0(F)+L_\infty(F)>4b,
\]
then \(Z_X=Z_F\) scheme-theoretically, even with nilpotents.
No smoothness of G is required. This is sufficient when F
has one smooth endpoint and \(a\ge6\), when its lower y-derivative
is nonzero and \(a\ge4\), or when both endpoints are smooth and
\(a\ge3\).

If F is smooth at zero and G at infinity, choose positive
integer cutoffs \(N\le L_0(F)\), \(M\le L_\infty(G)\) with
\(N+M>4\max(a,b)\). Then the first N coefficients of F and
the last M of G already cut out their joint constant scheme.
The coefficients are counted from the full homogeneous degree,
including absent slots. The proof is by formal smooth graph
factorization of the mate and degree exhaustion.
[Proof](../arguments/torus/plane_root_survival.md).

At a fixed test quartic \(V=v_0\), the gcd of both equations'
weight coefficients restricted to this mark line has root
multiplicity at \(U_i\) equal to the local generic length
\(\ell_i=\operatorname{length}(\mathcal O_{X,\eta_i}/(V-v_0))\).
It need not equal the full generic length \(n_i\).
On that line the normalized row containing a pure opposite
power of degree d becomes a polynomial \(Y(s)\), \(s=V/U\),
with exponents in \(\langle3,4\rangle\).
It is divisible by \(\prod(1-q_i s)^{\ell_i}\), with
gaps 1,2,5. In characteristic zero, for a singleton tested mark on this fixed line with
\(d\ge5\), those gaps force \(\ell\le d-3\).
This is a restricted length test, not a bound on the whole branch.
[Proof](../arguments/torus/plane_root_survival.md).

The same argument home identifies the six primitive equal
degree/weight monomial comparisons, the exact moving plane
Chow resultant which preserves full paired marks with lengths,
and the finite diagonalizable coset test, including inseparable
group schemes.

## Limitations

Smoothness of an endpoint is a condition on an actual pair.
Even when all whole translates on one surface must survive in
the mate, this does not establish that an additional mark on
the first surface exists. Neither extreme cubics nor projected
roots alone determine the coefficient scheme. Repeated moving
schemes are not recovered by the plane Chow cycle. The explicit
fixed-quartic and positive-characteristic constructions retain
their previously proved scope, and no new unconditional
characteristic-zero singleton exclusion follows.

## Review

Version-0 source `STCI-root-survival.tex`. Classical regular-local
factoriality, Cartier multiplicity and formal smooth coordinates,
rank-two Graver basis and Laurent-binomial group algebra are
used at their stated scope.
Fresh correctness independently reconstructed the endpoint formal
factorization, branch length preservation, truncation and reverse
frame, plane Chow proportionality, fixed-test-line DVR length and
semigroup coefficient bound, Graver sign chambers and finite coset
criterion. Exact replay checked the unimodular fan determinants,
primitive vectors, quartic coefficient restriction and fifth gap
coefficient. Literature, creative, constructive and editorial
comparisons retained existing fixed-carrier, prime-characteristic
and quartic–quintic proofs, and the distinction of coefficient
schemes from actual moving algebras.
The final critic checked the exact integrated scopes and proof
addresses; the corpus synthesis retains the central open
root-existence question.
