# The residual plane, its Poisson boundary, and actual source markings

The polynomial calculations work over an algebraically closed field of
characteristic zero; take \(k=\mathbf C\) for the cited Poisson-Hilbert
theorems. This comparison specifies a boundary that meets the actual
endpoint cluster. It also proves that even constant derived boundary data
of one plane section does not force the required marked-form nullity.

## A specified plane and anticanonical divisor

Use the fixed plane
\[
 \Pi=V(x_1-x_0),\qquad [w:u:v]=[x_0:x_2:x_3].
\]
On its torus the paired configuration form comes from
\[
 \omega=d\log(w/v)\wedge d(u/v).
\]
On \(v=1\) this is \(dw\wedge du/w\). On \(w=1\), with
\(r=u/w,t=v/w\), it is \(dr\wedge dt/t^2\). Hence its polar divisor
is exactly
\[
                       D=L_w+2L_v,
 \qquad L_w=V(w),\quad L_v=V(v),                              \tag{PB1}
\]
an anticanonical divisor. Its inverse is a regular Poisson bivector.
The double pole means that ordinary holomorphic-form or reduced-boundary
logarithmic arguments cannot be applied to \(\omega\) unchanged.

For an actual homogeneous CI \(Z\) with entire translated cycle
\(\sum_i n_i[C_{[w_i:u_i:v_i]}]\), \(\sum n_i=m\), its plane
section is a length-\(4m\) plane CI. The plane contains no support
component. On the normalization of each quartic,
\(x_1-x_0=w_i s^3(t-s)\); Cartier intersection multiplicities therefore
give the disjoint decomposition
\[
 \Sigma=Z\cap\Pi=\eta\sqcup\xi,\qquad
 \ell\eta=m,\quad\ell\xi=3m.                                \tag{PB2}
\]
The residual piece \(\eta\) lies in the torus, with length \(n_i\)
at \([w_i:u_i:v_i]\); \(\xi\) is supported at \([0:0:1]\).
The entire section misses \(L_v\). Thus the relevant endpoint boundary
is locally the **smooth reduced** line \(w=0\), despite (PB1) being
globally nonreduced. This is a specified fiber of the
[existing longitudinal plane-pencil construction](plane_pencil_equation_bundles.md#1-the-projective-completion-of-transverse-slices).

On an actual source stratum where the residual cycle has multiplicities
\(n_i\), the residual Hilbert form pulls back as
\[
 \theta=\sum_i n_i\,d\log(w_i/v_i)\wedge d(u_i/v_i).
\]
Set \(\alpha_i=w_i/v_i,q_i=u_i/v_i\). Simultaneous paired scaling
has vector field \(V=\sum\alpha_i\partial_{\alpha_i}\), with
\(\iota_V\theta=dM_1\). On an ambient-action-stable actual image,
nullity of this one contraction implies \(M_1=0\) by also evaluating
on simultaneous spectral scaling. Full isotropy is stronger than needed.

## What the boundary literature supplies

Bottacin, [*Poisson structures on Hilbert schemes of points of a surface
and integrable systems*, Proposition 3.1 and Lemma 3.2](https://www.math.unipd.it/users/~bottacin/papers/hilbert.pdf),
constructs the Hilbert Poisson structure and describes its anchor kernel
using the ideal map and boundary Tor. Matviichuk--Pym--Schedler,
[*Holonomic Poisson geometry of Hilbert schemes*, Theorem 1.1 and §3.2](https://arxiv.org/pdf/2212.14763),
permit a nonreduced anticanonical divisor in the boundary groupoid and
leaf comparison. Their later global reduced-divisor deformation results
have a stronger hypothesis, not supplied by (PB1).

The actual plane CI supplies its restricted Koszul resolution on \(D\).
For the residual piece, \(L i_D^*O_\eta=0\), while
\(L i_D^*I_\eta\simeq O_D\); these are different objects. The
endpoint piece supplies the nontrivial boundary data. The one-shifted
Lagrangian **restriction morphism** in MPS Lemma 3.1 does not make an
arbitrary source image isotropic in its classical symplectic leaf.
The following plane-family calculation demonstrates the distinction.

## Constant derived boundary data still permit a nonzero form

Over \(R=k[\alpha^{\pm1},\beta^{\pm1},\lambda]\), take
\[
 \Sigma_{\alpha,\lambda,\beta}
 =V\bigl(w^3(w-\alpha v),\ u^4+\lambda wu^3-\beta wv^3\bigr).
                                                               \tag{PB3}
\]
These are proper plane CIs of type \((4,4)\), uniformly missing
\(v=0\): there the equations force \(w=u=0\), not a projective
point. On \(v=1\), Chinese remainders for \(w^3\) and \(w-\alpha\)
give a finite flat splitting with algebras
\[
 O_\xi=R[w,u]/(w^3,u^4+\lambda wu^3-\beta w),\qquad
 O_\eta=R[u]/(u^4+\lambda\alpha u^3-\beta\alpha).
\]
The ranks are twelve and four. In fact
\[
 O_\xi\simeq R[u]/(u^{12}),\qquad
 w=u^4/(\beta-\lambda u^3).
\]
The denominator is a unit in this nilpotent algebra. Thus the endpoint
is uniformly curvilinear with boundary contact length four.

The written local Koszul pair restricted to \(w=0\) has constant
row \((0,u^4)\) and column \((u^4,0)\), up to the fixed sign
convention. Since the section misses \(L_v\), its derived boundary
structure-sheaf object is supported near this one point and is constant
throughout the family. The corresponding boundary ideal object, with
its canonical map, likewise has constant type.

On the distinct-root open of the residual quartic, every residual mark
has \(w/v=\alpha\), and its spectral roots satisfy
\[
 \sum_{i=1}^4q_i=-\lambda\alpha,
 \qquad
 \theta=\sum_i d\log\alpha\wedge dq_i
        =-d\alpha\wedge d\lambda\ne0.                       \tag{PB4}
\]
The family is stable under simultaneous paired scaling
\((\alpha,\lambda,\beta)\mapsto(c\alpha,\lambda/c,\beta/c)\).
Its contraction is \(d(-\lambda\alpha)\), also nonzero. Thus plane-CI
type, the correct residual/endpoint length split, and constant derived
boundary data do not imply even the single required nullity.

This is a plane-family control, not an actual full-support lift by two
homogeneous equations in \(\mathbf P^3\). The missing information is
the coupling of these plane sections through the **same global equations**.
Any proposed boundary comparison must distinguish (PB3) from that more
restricted source. The whole longitudinal plane pencil and its actual
degree-labelled Koszul maps are a concrete place to seek that comparison;
ordinary generator-bundle triviality is already insufficient by the
[existing first-jet transition analysis](plane_pencil_equation_bundles.md#9-closure-of-the-transition-comparison-and-its-precise-limit).

## Review and use

Independent reconstruction on November 30, 2026 checked the polar divisor,
the Cartier-intersection length split, finite flatness and the uniform
Chinese-remainder decomposition in (PB3), the constant restricted complex,
and the nonzero form and its source scope. The primary literature's
nonreduced-boundary scope and distinction between shifted Lagrangian
restriction and ordinary source isotropy were separately checked.
The [literature review](../../literature/full_support_compatibility_review.md)
compares this route with the exact residual-equation complexes.
