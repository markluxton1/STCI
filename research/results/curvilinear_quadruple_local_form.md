---
id: STCI-R-0097
type: result
title: Local form and fixed first-symbol divisor of a quasiprimitive lci quadruple
scope: "#scope"
statement: "#statement"
proofs:
  - name: rank-four Frobenius pairing and exact ambient normal forms
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/arguments/normal-geometry/quartic_pair_obstruction.md#4-direct-blowups-and-the-global-contradiction"
---

# Local form and fixed first-symbol divisor of a quasiprimitive lci quadruple

## Scope

Let \(C\) be a smooth integral curve in a smooth threefold over an
algebraically closed field with two invertible. Let \(Z\) be an actual
lci with sole reduced support \(C\), and generic transverse algebra
\(k(C)[y]/(y^4)\). Use the saturated nilpotent-power filtration
\(N_i=\mathcal O_Z\cap(y^i)\mathcal O_{Z,\eta_C}\); its quotients
\(E_i=N_i/N_{i+1}\), \(0\le i\le3\), are line bundles on \(C\):
saturation makes the quotients torsion-free and the generic length-four
algebra gives their ranks.
Put \(L=E_1\), \(E=I_C/I_C^2\), and \(M=\ker(E\twoheadrightarrow L)\).
Let \(D\) be the zero divisor of the generically nonzero multiplication
\(L^2\to E_2\).

## Statement

The saturated multiplication \(LE_2\to E_3\) is perfect everywhere.
In particular \(E_2=L^2(D)\) and \(E_3=L^3(D)\).
Over the completed curve parameter ring \(R=k[[t]]\), the actual
algebra at a closed point has the form

\[
R[x,y]/(x^2,y^2-a(t)x),\qquad \operatorname{ord}_t a=\operatorname{mult}_pD.
\]

At a defect this is the exact ambient completed two-equation ideal;
at a primitive point the ambient ideal is instead \((m,l^4)\).
For any actual local generator pair its first symbols in the kernel
line \(M\) have common vanishing divisor exactly \(D\).

## Proof

Complete at a point of the support, choose a lift of a parameter \(t\), and put \(R=k[[t]]\). The completed algebra \(B\) is finite over \(R\) because its special fiber is Artinian; the parameter is a nonzerodivisor by Cohen--Macaulayness. Thus \(B\) is free of rank four. This local coefficient ring does not assert a global retraction to \(C\).

Choose a saturated basis \(1,y,x,z\), of respective filtration weights \(0,1,2,3\), and write \(yx=cz\). All products of weight at least four vanish. A relative Frobenius functional \(\lambda:B\to R\) exists because \(B\) is finite flat Gorenstein. The determinant of its multiplication-pairing matrix is
\[
c^2\lambda(z)^4.
\]
It is a unit. Thus \(c\) is a unit, proving that \(E_1E_2\to E_3\) is perfect, including at defects. Take \(z=xy\) and write \(y^2=a(t)x+b(t)xy\). Replacing \(y\) by \(y-bx/2\) yields
\[
B=R[x,y]/(x^2,y^2-a(t)x),\qquad \operatorname{ord}_t(a)=d_p:=\operatorname{mult}_pD.
\tag{2}
\]
The four displayed basis elements prove this is an algebra isomorphism, not merely a list of relations. They also prove the bundle identities: the zero divisor of \(L^2\to E_2\) is exactly \(D\), while \(L E_2\to E_3\) is perfect.

If \(d_p>0\), the images of \(t,x,y\) are independent modulo the square of the maximal ideal. Their lifts are regular ambient parameters; the ambient completed ideal is exactly
\[
I_Z=(x^2,y^2-a(t)x)\subset k[[t,x,y]].
\tag{3}
\]
Indeed the surjection from this power-series quotient sends its free \(R\)-basis to a basis of \(B\). If \(d_p=0\), eliminate \(x\) instead: the ambient ideal is \((m,l^4)\). Applying the two-parameter defect model at a primitive point would be incorrect.

For the actual pair of local generators, its first symbols have common divisor exactly D. At a defect, express the actual two generators in the minimal generators of (3). The coefficient matrix is invertible. Their first symbols are the coefficients of \(y^2-ax\), restricted to \(C\), times \(-a\bar x\); these coefficients generate the unit ideal. The common vanishing order is therefore \(d_p\). At a primitive point the same argument with \((m,l^4)\) gives no common zero.


## Limitations

The local normal form uses two invertible and the generic curvilinear
length-four hypothesis. It does not follow from length four alone.
The global pencil degree and exceptional-rank bound in
[R-0022](quartic_44_filtered_exclusion.md) require further geometric
hypotheses. A local choice of parameter or basis does not give a global
retraction or global splitting.
