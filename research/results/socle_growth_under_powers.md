---
id: STCI-R-0210
type: result
title: Pointwise comparison of leading terms computes socle growth under powers
scope: "#scope"
statement: "#statement"
proofs:
  - name: simultaneous pole orders and lifting fixed conductor jets
    at: "#proof"
    using: [STCI-R-0200, STCI-R-0207]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Pointwise comparison of leading terms computes socle growth under powers

Two local equations can have the same orders along every branch and
still differ in the behavior of their leading terms over individual
points of the quartic. The last layer must use one scalar on the base
curve at a time. Over each point the **largest required vanishing**
on any sheet determines its asymptotic cost. Here we compare that
pointwise count with the actual global last layer.

## Scope

Use [R-0207](socle_and_branch_variation.md) on one fixed integral
degree-\(a\) carrier \(X\) normal off the quartic \(C\) in
characteristic zero. At the generic point of \(C\) let \(g\) be
a parameter in \(R=\mathcal O_{X,\eta_C}\) of colength \(m\ge2\),
with orders \(n_i>0\) on all normalization branches. On the
normalization \(\nu:Y\to X\) put \(D=\sum n_i\Gamma_i\).
Take a resolution \(\pi:P\to Y\) on which the strict branches
\(\gamma_i\) are smooth and disjoint, with numerical pullback
\(D^\#\). We can include finitely many blowups over smooth points.
Require \(b=4m/a\) and \(D^\#\) integral, replacing \(g\) by a
fixed power first if necessary.

Choose a rational section \(G\) of \(\mathcal O_X(b)\) representing
\(g\) in a generic local frame. Let \(H\) be the hyperplane class,
\(A=D^\#-bH\), and write \(\ell_i\) for the nonzero rational
restriction of \(1/G\), viewed as a section of \(\mathcal O_P(A)\),
to \(\gamma_i\). Write \(e_{x/p}\) for ramification of
\(\gamma_i\to C\) at \(x\) above \(p\). Define
\[
 \alpha_p=\max_{i,x\mapsto p}\frac{-\operatorname{ord}_x(\ell_i)}{e_{x/p}},
 \qquad \sigma(g)=\sum_{p\in C}\alpha_p .
\]
The maximum can be negative. Only finitely many terms are nonzero.
Changing \(G\) by an \(R\)-unit changes the list by the divisor of
its residue in \(k(C)^*\), hence leaves the sum unchanged. Passing
to a dominating resolution pulls the orthogonal divisor back and
identifies the smooth branch models, so it also preserves the list.

## Statement

Let \(I_r\) be the pure contraction of \(g^rR\), \(S_r\) the socle
line of the resulting curve, and \(T_r=\omega_C(4-a-rb)\). Then
\[
 \boxed{\quad \delta_r=\deg S_r-\deg T_r
              = r\sigma(g)+O(1),\qquad
   \sigma(g)\ge\max_i (Ln)_i/f_i\ge n^{\mathsf T}Ln/m\ge0 .\quad} \tag{1}
\]
Here \(L\) is the corrected intersection matrix of R-0200.
The lower bound \(r\sigma(g)\le\delta_r\) holds at every positive
integer \(r\). The slope is zero precisely when \(Ln=0\) and the
normalized orders in the maximum agree on **all sheets over each
point**. A positive slope rules out every power of this particular
generic principal ideal. By R-0207 an exact zero of \(\delta_r\)
is equivalent to the pure closure being a degree-\(rb\) cut on \(X\).

## Proof

### The line to be lifted

Use the local multiplier sequence of
[R-0207](socle_and_branch_variation.md#the-leading-multipliers) with \(I_r\).
In the generic frame
\[
       h\ \longmapsto\ \lambda=hG^r\bmod\mathfrak m_R
\]
it presents \(S_r^\vee\otimes T_r\) as a fractional ideal on \(C\).
Here \(h\) is a local section of \(I_r^\vee(-rb)\). Write its image
at \(p\) as \(t^{k_{p,r}}\mathcal O_{C,p}\) for a uniformizer \(t\).
Then \(\delta_r=\sum_p k_{p,r}\). The sections \(\lambda\ell_i^r\)
must be regular on every branch near the fiber over \(p\). Thus
\[
                           k_{p,r}\ge\lceil r\alpha_p\rceil .      \tag{2}
\]

### Why all further conditions have bounded cost

Lift \(t\) to \(\mathcal O_{X,p}\) and keep this lift fixed.
Let \(c_i\) be the conductor orders of \(R\) in the semilocal
normalization. Put \(N_i=\max(1,c_i)\) and \(B=\sum N_i\gamma_i\).
We seek a section of \(\mathcal O_P(rA)\) with the same restriction
to \(B\) as the rational section \(t^k/G^r\), near the fiber of
\(\nu\pi\) over \(p\).

First take \(k=\lceil r\alpha_p\rceil\). At a point \(x\) of that
fiber on \(\gamma_i\), complete with parameters \(v\) along the
curve and \(w\) cutting it out. Trivialize \(\mathcal O_P(A)\)
there. In \(k_{\rm base}((v))[w]/(w^{N_i})\), where \(k_{\rm base}\)
is the ground field, write the coefficients of \(1/G\) and \(t\)
as \(\ell_i(1+U)\) and \(t_0(1+V)\) with \(U,V\in(w)\) fixed.
The product has leading coefficient of order
\(r\operatorname{ord}_x\ell_i+k e_{x/p}\ge0\).
Every coefficient of
\((1+U)^r(1+V)^k\) has pole order bounded independently of both
integers. In the truncated binomial expansion each term uses at most
\(N_i-1\) fixed Laurent coefficients as factors. This also works for
negative \(k\). Increasing \(k\) by a bounded constant makes all
these jets regular simultaneously. This is actual regularity on \(B\),
since [faithfully flat completion](https://stacks.math.columbia.edu/tag/00MC)
detects membership after clearing a nonzerodivisor denominator.

Second, the obstruction to lifting these jets is in
\[
                   R^1(\nu\pi)_*\mathcal O_P(rA-B).
\]
Its length is bounded independently of \(r\) by the
[exceptional-cycle estimate](branch_leading_coefficients.md#bounded-exceptional-corrections).
Indeed \(A\) is orthogonal to every contracted curve, the additional
divisor \(-B\) is fixed, and \(\nu\) is finite. The same argument
applies to the extra blowups. Thus another bounded power of \(t\)
kills the obstruction at \(p\). Denote the final exponent by \(k'\)
and a resulting lift by \(h\), viewed as a rational section of
\(\mathcal O_X(-rb)\).

At \(\eta_C\) we have
\(v_i(hG^r-t^{k'})\ge N_i\) on all branches. The difference belongs
to the conductor and has zero residue. Hence \(hG^r\in R\) with
residue \(t^{k'}|_C\). Away from \(C\) the lift is regular at
height one by normality there. Thus \(h I_r\subseteq\mathcal O_X(-rb)\)
by \(S_2\), giving the desired local multiplier.

This proves \(k_{p,r}\le\lceil r\alpha_p\rceil+O_p(1)\).
The extra costs have fixed finite support. Include the images of
exceptional curves and the images of meetings of the **full divisor**
of \(1/G\) as a rational section of \(\mathcal O_P(A)\) with any
\(\gamma_i\). Outside those points the prescribed jets at \(k=0\)
are units and the higher direct image is zero. This proves the
asymptotic formula and the exact lower bound.

### What the average misses

At each \(p\), averaging the normalized orders just over branch \(i\)
with weights \(e_{x/p}/f_i\), then summing over \(p\), gives
\(-\deg(\mathcal O_P(A)|_{\gamma_i})/f_i=(Ln)_i/f_i\).
Average further with weights \(n_i f_i/m\) to get (1).
All weights are positive. Zero slope forces Hodge equality and
equality with the maximum at each point for every sheet. Conversely
these conditions give zero slope. Since \(C\simeq\mathbf P^1\),
after a common multiple the shared degree-zero divisor on \(C\) can
be removed by one rational scalar.

## Limitations

The constants above depend on the carrier and the chosen parameter.
The proof gives no uniform estimate as the carrier changes. Bounded
\(\delta_r\) also leaves the question of a zero at a finite power.
Leading residues can differ by constants and higher unit coefficients
can affect the actual generic ideal. Conversely, on a carrier satisfying
the extra hypotheses of [R-0200](branch_leading_coefficients.md#statement),
\(Ln=0\) already produces a mate in some degree with proportional
orders. It need not have the chosen generic unit class.

Here is why the distinction matters. Replace the quartic by a **line**
for this comparison only. The lifting argument is unchanged with
\(b=m/a\) and the line's own \(\omega_C\). Take the cubic
\(x^2z=y^3\) with singular line \(x=y=0\) in coordinates \(x,y,z,w\).
The form \(x\) cuts the line with multiplicity three. On \(z=1\)
write \(x=s^3,\ y=s^2\) and choose \(G=x+y^2/z\). Generically
this gives \(g=s^3(1+s)\). Its reciprocal leading section is the
same as for \(x\), since \(x/G\) restricts to 1. Thus the slope
is zero. A degree-\(r\) cut with the prescribed ideal would have
the same normalized divisor as \(x^r\) and hence be proportional
to it on the surface, by properness of the normalization. But
\((1+s)^r\) has a nonzero linear term, impossible in the local
cusp ring \(k(C)[s^2,s^3]_{(s^2,s^3)}\). Every power misses the
specified ideal, despite the presence of a mate.

## Review

Independent checks reconstructed the residue lattice and sign, the
uniform bound for each fixed conductor jet, the exceptional lifting
estimate, the finite support using the full divisor and the equality
case of the two averages. The line comparison checks the distinction
between the numerical ray and a prescribed unit class.
