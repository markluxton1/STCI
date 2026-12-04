---
id: STCI-R-0114
type: result
title: Normalized Hodge matrix and actual almost-Cartier mate monoid
scope: "#scope"
statement: "#statement"
supersedes: [STCI-R-0113]
proofs:
  - name: Hodge index, actual local Cartierness and Picard saturation
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/carriers/fixed_carrier_descent_and_cartier_models.md#the-normalized-hodge-matrix-and-downstairs-almost-cartier-indices"
---

# Normalized Hodge matrix and actual almost-Cartier mate monoid

## Scope

Let \(X\subset\mathbf P^3\) be an **integral, possibly nonnormal** degree-\(a\)
hypersurface over an algebraically closed field. Let \(C_i\) be distinct
integral curves of degree \(e_i\), with \(X\) regular at each generic point.
They define almost-Cartier divisors (Cartier off a finite set), with strict
transforms \(\Gamma_i\) on the finite normalization \(\nu:S\to X\).
Let \(H=\mathcal O_X(1)\). Take \(H_S=\nu^*H\), so \(H_S^2=a,\ H_S\cdot\Gamma_i=e_i\).
Using Mumford numerical pullback on a resolution of the normal surface \(S\),
put
\[
 D(n)=\sum_i n_i C_i,\qquad
 Q^{\nu}_{ij}=\Gamma_i\cdot\Gamma_j-e_i e_j/a.
\]
This rational Gram matrix is negative semidefinite by Hodge index.

## Statement

**Exact criterion (AC1).** The actual supported mate multiplicity monoid on
\(X\), including zero, is
\[
 M_X=\{\,n\in\mathbf Z_{\ge0}^s:Q^\nu n=0,\ 
          [D(n)]_P=0\text{ in }\operatorname{APic}(\mathcal O_{X,P})
          \text{ for every }P\,\}.
 \tag{AC1}
\]
Only the finitely many singular points on the curves need checking.
The degree of the mate, when \(n\ne0\), is necessarily
\(b=\sum_i e_i n_i/a\), automatically integral.


For a single degree-\(e\) curve, define \(R_X\) as the lcm of the orders of
its local almost-Cartier classes, allowing infinity for a nontorsion
class. Write \(\gamma=\Gamma^2\) for Mumford's numerical square. Then
\[
 \boxed{C\text{ has a mate on }X\ \Longleftrightarrow\
 R_X<\infty\quad\text{and}\quad\gamma=e^2/a .} \tag{AC2}
\]
When these conditions hold,
\[
 R_X C\sim(eR_X/a)H,\qquad
 m_{\min}=R_X,\qquad b_{\min}=eR_X/a,\qquad a\mid eR_X . \tag{AC3}
\]
All mate degrees are positive multiples of \(b_{\min}\). In particular
the [minimum actual-carrier compression](../arguments/carriers/fixed_carrier_descent_and_cartier_models.md#canonical-compression-on-a-minimum-actual-carrier) is AC3 followed by
minimality: \(b_{\min}\ge a\) forces \(R_X\ge a^2/e\).
This does not require rationality or smoothness of the support; all that
is needed for AC1--AC3 is regularity of \(X\) at its generic point.
Normality is one way to ensure this hypothesis. The characteristic-zero
low-degree exclusions retain their original scope.

## Proof

### Established inputs

The
class-group criterion in [Hartshorne--Polini, Proposition 7.1 and Lemma 7.6,
*Divisors class groups of singular surfaces*](https://arxiv.org/abs/1301.3222)
already works on nonnormal carriers in characteristic zero. Their Lemma 7.6
is precisely hyperplane saturation, not merely torsion-freeness of Picard.
[Česnavičius--Scholze, Corollary 7.2.3](https://annals.math.princeton.edu/2024/199-1/p02)
and [Cotner--Zavyalov, Theorem 1.1.8](https://www.cambridge.org/core/journals/compositio-mathematica/article/lefschetz-theorems-in-flat-cohomology-and-applications/8556201EDB51D7F2F76F5950A800CD64)
give the needed Picard saturation and trivial numerically trivial Picard scheme
in arbitrary characteristic for any projective complete intersection of
dimension at least two.

### Exact multiplicity monoid

Proof. The local-to-global almost-Cartier sequence (Hartshorne--Polini,
Proposition 2.2(c)) identifies the kernel of local classes with
\(\operatorname{Pic}(X)\). For an actual divisor this means that \(D(n)\)
is Cartier, not that its numerical pullback has integral coefficients.
Its effectivity extends from codimension one by \(S_2\); a local defining
rational function regular in codimension one is regular on the whole
local ring. Its support is exactly the selected curves by purity of an
effective Cartier divisor. The normalization pullback has Weil divisor
\(\sum_i n_i\Gamma_i\), since \(\nu\) is an isomorphism at the marked generic
points and finite elsewhere. In particular, no extra isolated inverse
points over the selected support can occur when its positive combination
is Cartier. The equation \(Q^\nu n=0\) says that this Cartier pullback is
numerically proportional to \(H_S\). After clearing the denominator,
\[
 \nu^*(aD(n)-(\sum_i e_i n_i)H)
\]
is numerically trivial. Finite surjective pullback of line bundles detects
numerical triviality: each integral curve downstairs is dominated by an
integral curve upstairs, and intersection degrees scale by its mapping
degree. Thus the Cartier difference downstairs is numerically trivial,
hence trivial by the complete-intersection Picard theorem. Hyperplane
saturation then implies \(D(n)\sim bH\) with \(b\) an integer.
The canonical section lifts from \(X\) by the hypersurface restriction
sequence. Conversely an actual mate gives both the Cartier relation and
the normalized numerical ray. This proves AC1.

The singleton formula (AC2)--(AC3) is obtained by taking a single strict transform and requiring its coefficient to be a multiple of the least common multiple of the actual local almost-Cartier orders. The source's proof gives the exact integral hyperplane multiple by saturation, rather than only a rational numerical direction.

## Limitations

The carrier must be regular at each marked generic point; the entirely-thick generic case is not covered. The local condition is imposed on the total actual downstairs divisor, not on each summand independently or only on the normalized numerical pullback. The [source comparison](../arguments/carriers/fixed_carrier_descent_and_cartier_models.md#the-normalized-hodge-matrix-and-downstairs-almost-cartier-indices) retains the separate normalization/conductor two-order formula, line-bundle versus section descent, and local socle applications. [R-0113](normal_carrier_hodge_and_exact_index.md) is the normal singleton case; [R-0003](fixed_carrier_conductor_criterion.md) remains needed for arbitrary full inverse supports.

## Supersession

For a normal hypersurface the normalization is the identity and the actual almost-Cartier orders are precisely the local Cartier indices of the Weil divisor. Taking one marked curve recovers the Hodge equality, numerical equivalence and exact multiplicity and mate-degree assertions of R-0113, in every characteristic. Its primitive Weil-class order follows from (AC3) and the degree relation. Retain R-0113 as the focused normal singleton corollary and its explicit proof route; the present result records the broader existing theorem rather than a new generalization. In the normal case the primitive class \(\mu C-vH\) has order \(R/\mu\), because \(j(\mu C-vH)\) is principal exactly when \(R\mid j\mu\), and \(\mu\mid R\).
