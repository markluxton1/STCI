---
id: STCI-R-0156
type: result
title: Signed common-quadric cut and two-slice component budgets
scope: "#scope"
statement: "#statement"
proofs:
  - name: signed cycle and vertical-primary slice comparison
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Signed common-quadric cut and two-slice component budgets

## Scope

Use the [common-quadric arc setup](../arguments/equations/common_quadric_higher_cancellation.md): characteristic zero, fixed quartic on its unique quadric, generically proper homogeneous pair through the quartic, special pair \(QA,QB\) with coprime ambient cofactors and nonzero restrictions. First normal cancellation vanishes and finite separation order is \(n=N+1\ge2\).
For an integral component on the quadric let \(k,p,y,r\) be its multiplicities in the restriction gcd, first pole divisor, cofactor cycle and saturated special cycle, respectively.

## Statement

The signed separation cycle is \( [X_0]=[Y]+\operatorname{div}_Q(\kappa_n) \), where \(Y=V(A,B)\) and \(\kappa_n\) is the first nonzero separation coefficient on the formal sheet.
\[
 Np+r-j_D\le y,\quad r\ge y-Np-\lfloor N/2\rfloor(k-p).
\]
Here \(j_D\le r\) is the generic length of the horizontal special scheme cut by the quadric along \(D\). If \(r=0\), the sharper interval is
\(Np+(k-p)\le y\le Np+\lfloor N/2\rfloor(k-p)\).
In particular full poles disappear only when \(y=Nk\). If \(r=0,k-p=e>0\), and the first nonregular higher coefficient in the regularized graph has order \(s\) and pole order \(b_s\), then with \(j=\lfloor N/s\rfloor\) one has \(jb_s\le y-Np\le je\).
A singleton special cycle of multiplicity \(m=ab/4\) would require the cofactor cycle to be supported on the quadric in class \((m-d,3m-d)\), where \(d=a+b-2\). Thus \(m<d\) excludes such a limit in this scope at every separation order, and the componentwise constraints give further exclusions when \(m\ge d\).

## Proof

The [complete signed-cut and slice proof](../arguments/equations/common_quadric_higher_cancellation.md#first-displacement-annihilator-and-signed-cut)
uses the first nonzero separation coefficient on a formal sheet and the resultant product formula to obtain the signed cycle. On the full vertical primary component the two ordinary slices have torsion lengths measured by maximal minors of multiplication by the two normal parameters. Their valuation difference records the pole valuation times \(N\); the first irregular higher coefficient bounds the remaining deficit. The two inequalities follow by comparing with the cofactor and horizontal slices; the nested regular-sequence determinant also bounds the retained horizontal contact. Applying the signed cycle to singleton support gives the claimed effective cofactor class.

## Review

The signed cycle and Smith-minor comparison for the two slices were independently reconstructed, together with the refined first irregular coefficient bound and homogeneous controls in the [proof](../arguments/equations/common_quadric_higher_cancellation.md#scope-and-source).
The separate determinant-module bound retaining \(j_D\) was independently reconstructed in the December 23 reconciliation, including horizontal components and zero first displacement. These are component budgets, not an assertion that poles must persist or a description of the full higher resultant graph.

## Limitations

Zero restrictions, common ambient cofactors, and full higher graph schemes are outside the stated result.
