---
id: STCI-R-0143
type: result
title: High-weight equation comparison in a curvilinear multiple curve
scope: "#scope"
statement: "#statement"
proofs:
  - name: reduction by a tangent parameter and the last ordinary layer
    at: "#proof"
    using: [STCI-R-0030]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# High-weight equations in a curvilinear multiple curve

## Scope

Let \(B=k[[t]]\) in any characteristic, \(R=B[[x,y]],\ I=(x,y)\). Let \(J\subset I\) be a regular-sequence pair with sole support \(\sqrt J=I\) and \(M=R/J\) finite free over \(B\). Suppose the generic algebra is \(k((t))[z]/(z^\ell)\), \(\ell\ge2\). Write \(K=IM,\ S=\operatorname{gr}_I R,\ H=\operatorname{in}_I J,\ A=S/H,\ Q=H/S_+H\). Use the [full equation comparison](local_filtration_comparison_defect.md).

## Statement

Choose normal parameters \(x,y\) so that \(X\) spans the saturated generic linear relation and \(y\) generates \(K_\eta\). Put \(e=\lceil\ell/2\rceil\). For \(n\ge e+1\),
\[
IJ\cap I^n= I(J\cap I^{n-1}),\qquad \Delta_n=0.
\]
More generally, if a normal coordinate \(x\) can be chosen with \(x_\eta\in K_\eta^\nu\) for \(\nu\ge2\) and \(y\) still generates \(K_\eta\), the same equality holds with \(e=\lceil\ell/\nu\rceil\).

The last possible equation has \(Q_\ell=S_\ell/XS_{\ell-1}\), a free line, and \(Q_n=0\) for \(n>\ell\). Intermediate ordinary layers may have torsion.

## Proof

The kernel line in \(S_1\otimes_B k((t))\) extends to a primitive line over the DVR, which supplies the chosen frame. For \(x_\eta\in K_\eta^\nu\), take \(e=\lceil\ell/\nu\rceil\), using \(\nu=2\) in the original frame. Both \(x^e=0\) and \(K^\ell=0\) in \(M\) by flatness. Every normal monomial of degree \(q\ge e\) is zero or divisible by \(y\). Hence
\[
K^q=yK^{q-1}\quad(q\ge e),\qquad
\operatorname{Ann}_M(y)=\operatorname{Ann}_M(K).
\]
The annihilators agree generically since \(y\) generates \(K_\eta\), and \(M\) embeds in its generic fiber.

For \(h\in IJ\cap I^n\), write \(h=xP+yQ'=x\alpha+y\beta\) with \(P,Q'\in J\), \(\alpha,\beta\in I^{n-1}\). Regularity of \(x,y\) gives \(\alpha-P=yv,\ \beta-Q'=-xv\) for some \(v\in R\). In \(M\), \(yv\in K^{n-1}=yK^{n-2}\). Choose \(w\in I^{n-2}\) with \(y(v-w)=0\) in \(M\). The annihilator equality gives \(x(v-w)=0\) there too. Now \(\alpha-yw,\ \beta+xw\) are in \(J\cap I^{n-1}\) and still express \(h\). This proves the ideal equality. Taking symbols gives \(\operatorname{in}_I(IJ)_n=(S_+H)_n\).

The same multiplication explains the lift on Koszul cycles. If \(v\in K^j\) represents a class killed by \(X,Y\) in \(A_j\) and \(j+2\ge e\), then \(yv\in K^{j+2}=yK^{j+1}\). Subtract an element of \(K^{j+1}\) to obtain a representative in \(\operatorname{Ann}_M(y)=\operatorname{Ann}_M(K)\). It represents an actual degree-two Koszul cycle. The ideal equality above also controls high *target* weights even for differentials from lower source weights.

Finally \(A_{\ell-1}=K^{\ell-1}\subset M\) is torsion-free, so \(H_{\ell-1}\) is saturated in \(S_{\ell-1}\). Its generic fiber is \(XS_{\ell-2,\eta}\), since the full generic initial ideal is \((X,Y^\ell)\). The saturated module with this fiber is \(XS_{\ell-2}\). Together with \(H_\ell=S_\ell\), this gives \(Q_\ell=S_\ell/S_1 H_{\ell-1}\) as stated and makes higher generators redundant. This is the top ordinary power used in the [socle budget](full_conormal_socle_budget.md).

## Limitations

The bound uses a single parameter generating the generic nilradical. The equality compares ordinary equations over the curve. Computing the defect on an actual transverse slice also requires control of base change.

## Review

The reconstruction checks the primitive normal frame, transfer of nilpotence by flatness, correction of both coefficients by the same ambient Koszul syzygy, and saturation of the last kernel. The high-weight equality uses only \(n\ge2\), \(K^{n-1}=yK^{n-2}\), and the displayed annihilator equality once the normal parameters have been chosen.
