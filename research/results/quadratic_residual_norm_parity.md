---
id: STCI-R-0104
type: result
title: Parity of contact from a rank-two residual norm
scope: "#scope"
statement: "#statement"
proofs:
  - name: norm reduction and length additivity
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "research/investigations/proof-audit/phase-a-extraction-review.md#r-0104"
---

# Parity of contact from a rank-two residual norm

## Scope

Let \(k\) be a field of characteristic zero, \(K=k[[T,q]]\), and \(B\) a commutative \(K\)-algebra free of rank two with basis \(1,U\). Assume
\[
 B/qB \simeq k[[T]][U]/((U-a(T))(U-b(T)))
\]
with distinct \(a,b\in k[[T]]\). For \(h=P+US\in B\), assume its restriction to the branch \(U=a(T)\) is zero, its restriction to \(U=b(T)\) is nonzero, and its determinant norm is \(q^n\) times a unit for a positive odd integer \(n\).

## Statement

The contact order of \(h\) on the second branch satisfies
\[
 \operatorname{ord}_T h(b(T),0)
 \equiv \operatorname{ord}_T(b-a)\pmod 2.
\]
More precisely, if \(j=\operatorname{ord}_T S(T,0)\), then \(j\) is even and the contact order is \(\operatorname{ord}_T(b-a)+j\).

## Proof

The vanishing on the first branch gives \(P(T,0)=-a(T)S(T,0)\).
Thus on the second branch \(h=(b-a)S(T,0)\), and nonvanishing implies \(S(T,0)\ne0\).

If \(S\) is a unit, \(j=0\). Otherwise Weierstrass preparation and division give \(L=K/(S)\) finite free of rank \(j\) over \(k[[q]]\). Modulo \(S\), multiplication by \(h\) becomes scalar multiplication by \(P\) on the rank-two free algebra, so its determinant is \(P^2\). By the assumed norm identity,
\[
 P^2=q^n\cdot\text{unit}\quad\text{in }L.
\]
Both \(q\) and \(P\) are nonzerodivisors in \(L\): \(q\) by freeness, and \(P\) because \(P^2\) is a unit multiple of \(q^n\). Additivity of lengths for powers of a nonzerodivisor gives
\[
 2\operatorname{length}(L/PL)
 =\operatorname{length}(L/q^nL)=nj.
\]
Since \(n\) is odd, \(j\) is even. The branch evaluation gives the asserted order.

These are the determinant norm for finite locally free algebras ([Stacks, Lemma 31.18.6](https://stacks.math.columbia.edu/tag/0BD2)) and the standard length additivity identity ([Stacks, Lemma 10.121.1](https://stacks.math.columbia.edu/tag/02MC)). The argument is the one in R-0091 with its odd exponent written as \(n\) instead of \(7\).

## Limitations

In [the sextic application](sextic_single_spectral_quadric.md#the-local-residual-norm-forces-odd-contact), \(a=k_1T^3,\ b=k_2T^3,\ n=7\). The original argument establishes these local hypotheses from the actual carrier and entire cycle; they must not be assumed for arbitrary equation pairs. An even norm exponent gives no parity restriction by this identity. Additional components off \(q=0\) may change the norm. No extension to a different geometric degree type is claimed.
