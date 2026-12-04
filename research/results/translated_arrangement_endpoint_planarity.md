---
id: STCI-R-0105
type: result
title: Formal planarity criterion at the endpoints of a translated arrangement
scope: "#scope"
statement: "#statement"
proofs:
  - name: lowest normal coefficients and explicit smooth equations
    at: "#proof"
    using: []
    review:
      state: accepted
      basis: inherited
      at: "research/investigations/proof-audit/phase-a-extraction-review.md#r-0105"
---

# Formal planarity criterion at the endpoints of a translated arrangement

## Scope

Over an algebraically closed field of arbitrary characteristic, take distinct translated quartics
\[
 C_i=[s^4:s^3t:u_i st^3:v_i t^4],\quad (u_i,v_i)\in(\mathbf G_m)^2.
\]
Give their union the reduced structure. An endpoint germ is planar if its union is contained in a smooth formal surface in the completed ambient threefold. At the opposite endpoint use \((\alpha_i,\beta_i)=(v_i^2/u_i^3,v_i^3/u_i^4)\).

## Statement

The germ at \(p_0\) is planar if and only if either all
\(u_i=U\), or \(v_i=A+Bu_i\) for all \(i\). At \(p_\infty\) the
same alternatives hold for \((\alpha_i,\beta_i)\).

## Proof

At \(p_0\), put \((r,y,z)=(x_1/x_0,x_2/x_0,x_3/x_0)\).
A smooth formal equation \(F\) vanishing on every
\((r,u_i r^3,v_i r^4)\) has zero \(r\)-linear coefficient. Write
its remaining linear part as \(by+cz\), where \((b,c)\ne(0,0)\).
If \(b\ne0\), the coefficient of \(r^3\) in each restriction is
\(bu_i+q\), with one common scalar \(q\); all \(u_i\) agree.
If \(b=0\), then \(c\ne0\), and the coefficient of \(r^4\) is
\(cv_i+eu_i+f\); this is the asserted affine relation. Conversely,
the equations \(y-Ur^3\) and \(z-Ar^4-Bry\) are smooth common
surface equations in the respective cases. At infinity the branch
coordinates are \((w,\alpha_i w^3,\beta_i w^4)\), giving the same
proof. \(\square\)

## Limitations

This is a local statement, without a global CI assumption. The [two-endpoint consequences](../arguments/torus/arrangement_strata_and_orders.md#2-intrinsic-endpoint-planarity-and-the-four-component-threshold) impose additional restrictions on distinct reduced arrangements. This does not say that repeated cycles on a common quadric are scheme-theoretic CIs or that formal surface equations globalize.
