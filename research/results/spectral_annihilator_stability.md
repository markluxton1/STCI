---
id: STCI-R-0108
type: result
title: Spectral stability of the nilradical annihilator
scope: "#scope"
statement: "#statement"
proofs:
  - name: residue duality and connected reduced support
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/results/whole_cycle_cofactor_and_spectral_comparison.md#review"
---

# Spectral stability of the nilradical annihilator

## Scope

Over an algebraically closed field \(k\) of characteristic zero, take an actual proper homogeneous CI \(A=k[z,w,x,y]/(F_a,G_b)\) whose entire cycle is \(\sum_i n_i[C_i]\) of interior translated quartics. Write \(B=k[z,w]\), \(K=k(z,w)\), \(D=\operatorname{Nil}(A)\), \(C=A/D\), \(Y=\operatorname{Proj}C\), \(L=\operatorname{Ann}_A D\), \(e=a+b-2\), and \(m=\sum_i n_i\). Use the actual finite free projection \(A/B\) and its residue identification \(L=C_B^*(-e)\). Let \(q=xy/(zw)\) in \(A_K\), and \(Q=\mu_q\). The values of \(q\) on reduced branches are \(q_i=u_i/v_i\); put \(M_1=\sum_i n_iq_i\) in the homogeneous mark frame of the [spectral account](../arguments/torus/annihilator_spectral_endomorphisms.md#1-the-actual-operators-and-the-three-determinant-conventions).

## Statement

There is an exact stability criterion
\[
 QL\subseteq L\quad\Longleftrightarrow\quad\text{all spectral values }q_i\text{ agree}.
\]
If they agree with \(q_0\), the action on \(L\) is scalar \(q_0\). In general, for \(s=\#\{q_i\}\), the finite graded sum \(L^{\mathrm{sp}}=\sum_{j=0}^{s-1}Q^jL\) is \(Q\)-stable in \(L_K\); it is a strict enlargement unless the original lattice is stable, and does not in general recover the full weighted characteristic polynomial of \(A_K\).

## Proof

There is an exact criterion:
\[
             QL\subseteq L
 \quad\Longleftrightarrow\quad \text{all spectral values \(q_i\) are equal}.
                                                                    \tag{AE10}
\]
Here \(QL\) is formed in \(L_K\). Indeed residue identifies
\(L=C_B^*(-e)\). If \(Q\) preserves \(L\), duality makes multiplication by
\(q\) preserve \(C_B^{**}\). Applying it to \(1\) puts
\(q\in(C_B^{**})_0=H^0(Y,\mathcal O_Y)\).
The reduced projective support \(Y\) is connected: all its translated
components pass through the same two endpoints. Since it is reduced and
proper over the algebraically closed field, this space is \(k\). Thus
all its branch values agree. Conversely, when they all equal \(q_0\),
\(q-q_0\in D_K\) annihilates \(L_K\), so \(Q\) acts as \(q_0I\) on \(L\).

On the translated interior \(q_0\ne0\), so such stability would give
\(M_1=mq_0\ne0\) in characteristic zero. This is a conditional
consequence, not an assertion that a stable actual source exists. It
explains why global stability of the annihilator cannot be adopted as a
sufficient vanishing mechanism.

One can enlarge \(L\) to the finite graded \(B\)-module
\[
 L^{\mathrm{sp}}=\sum_{j=0}^{s-1}Q^jL\subset L_K,\qquad
 s=\#\{\text{distinct }q_i\}.
\]
The squarefree polynomial \(\prod_q(T-q)\) annihilates \(Q\) on \(L_K\);
it proves finiteness and stability of this sum. The enlargement is strict exactly when the original lattice is not stable.
Its generic characteristic polynomial still has only four copies of each
full paired support value, rather than \(4n_i\). A spectral completion of
the annihilator therefore does not recover the original weighted source
characteristic polynomial or preserve its central marked maps automatically.

## Limitations

The original [spectral argument](../arguments/torus/annihilator_spectral_endomorphisms.md#4-why-the-entire-annihilator-is-generally-not-spectrally-stable) uses connected reduced projective support and residue duality, not only the characteristic polynomial. The stable lattice is not the original source algebra or its marked central maps. Stability at a single mark is conditional on actual existence of a source. It gives no universal first-moment vanishing.
