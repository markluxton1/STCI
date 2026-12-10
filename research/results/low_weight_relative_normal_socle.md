---
id: STCI-R-0142
type: result
title: Low-degree normal socle and relative equation cancellations over a DVR
scope: "#scope"
statement: "#statement"
proofs:
  - name: two multiples in the first normal relation
    at: "#proof"
    using: [STCI-R-0065]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# Low-degree normal socle over a DVR

## Scope

Let \(B=k[[t]],\ R=B[[x,y]],\ I=(x,y)\), and let \(J=(f,g)\subset I\) be a regular-sequence ideal. Work in any characteristic with the complete normal filtration of [R-0065](normal_koszul_comparison_defect.md). Write \(S=B[X,Y]\), \(H=\operatorname{in}_I J\) for the full initial ideal and \(A=S/H\). Suppose the generic normal algebra \(A_\eta\) is a graded binary complete intersection of degrees \(p\le q\) and length \(pq\ge3\). The marked generic component can have other components elsewhere in the actual intersection.

## Statement

Write \(\operatorname{Soc}(A)=0:_A(X,Y)\). Its degrees \(j<p\) vanish. When \(p<q\), its degree \(p\) also vanishes. Thus the relative comparison defect \(\Delta=\operatorname{in}_I(IJ)/S_+H\) vanishes through weight \(p+2\) for \(p=q\), and through weight \(p+3\) for \(p<q\). In particular \(\Delta_n=0\) for \(n\le4\).

## Proof

The generic socle is concentrated in degree \(p+q-2\), by the socle formula for a graded Artin complete intersection. For \(j<p\) the submodule \(H_j\subset S_j\) is generically zero and hence zero. Thus \(A_j\) is free and its generically zero socle is zero.

Suppose \(p<q\), so \(q\ge3\) and the degree-\(p\) socle is generically zero as well. The line \((H_p)_\eta\) has a primitive generator \(h\) over the DVR after saturation. Write \(H_p=aBh\) for \(0\ne a\in B\). Both actual generators have order at least \(p\). Changing them by an invertible matrix over \(B\), arrange that \(f_p=ah\) and \(g\in I^{p+1}\). An equation \(Uf+Vg\in I^{p+1}\) forces \(U\in I\). Consequently
\[
H_{p+1}=ahS_1+B g_{p+1}
\]
where \(g_{p+1}\) may be zero. For \(p=1\) one can take \(h=X\) by choosing a normal frame.

The torsion in \(A_p\) consists of classes \(ch\) with \(c\) taken modulo \(a\). If such a class is in the socle, then modulo \(a\) both \(chX\) and \(chY\) lie in the cyclic span of \(g_{p+1}\). For a nonunit \(a\), multiplication by the primitive \(h\) is injective over \((B/a)[X,Y]\). Indeed a nonzero polynomial of least coefficient valuation \(v<\operatorname{ord}_t(a)\) still has a nonzero product in valuation \(v\), by reduction to the polynomial ring over \(k\). Thus for \(c\ne0\bmod a\) the two products span two independent copies of \((\bar c)\). Such a module needs two generators, whereas every submodule of a cyclic module over \(B/a\) is cyclic. This rules out the class. When \(a\) is a unit \(A_p\) is already torsion-free.

In a normal frame \(E_1^{2,j+2}=\operatorname{Soc}(A)_j\). A loss in weight \(n\) comes from \(j+2+r=n\) on some page \(r\ge1\). The asserted bounds follow from the vanishing source degrees. [Normal Koszul comparison](normal_koszul_comparison_defect.md#statement)

## Limitations

The bound controls incoming sources only in the stated degrees. The generic length assumption is needed when identifying which degrees lie below the generic socle.

## Review

The reconstruction checks the DVR choice of the first equation, the full degree-\(p+1\) relation space, injectivity modulo a nonunit and the two Koszul weight shifts. It allows torsion in ordinary normal layers.
