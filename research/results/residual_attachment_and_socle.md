---
id: STCI-R-0211
type: result
title: The least possible residual attachment and its behavior under powers
scope: "#scope"
statement: "#statement"
proofs:
  - name: restriction of the linked ideal and corrected branch contacts
    at: "#proof"
    using: [STCI-R-0207, STCI-R-0209, STCI-R-0210]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# The least possible residual attachment and its behavior under powers

A second surface can leave a residual curve. How little can that
curve meet the quartic? Equality in the lower bound below has a
geometric meaning. The entire residual can be divided out **on
the first surface**, producing a mate. This makes it possible to
study the same question on pairs with positive residual degree.

## Scope

Let \(X=V(F)\subset\mathbf P^3\) be integral of degree \(a\)
through the smooth quartic \(C=[s^4:s^3t:st^3:t^4]\) over an
algebraically closed field of characteristic zero. Let \(G\) be
a homogeneous form of degree \(d\) through \(C\), nonzero on \(X\).
For \(W_r=V(F,G^r)\), let \(Z_r\) be its full \(C\)-primary
component and \(R_r\) the linked residual with no \(C\)-component.
Thus \(Z_r\) is the pure closure of the ideal of \(G^r\) at the
generic point of \(C\). Write
\[
 m=\operatorname{length}_{\eta_C}\mathcal O_{Z_1},\quad
 \Delta=ad-4m,\quad A_{p,r}=\operatorname{length}_p(C\cap R_r),
 \quad A_r=\sum_p A_{p,r}.
\]
Here \(m\ge1\), \(\deg R_r=r\Delta\), and \(C\cap R_r\) uses the
**reduced** quartic. Allow empty residuals and either degree order.
Write \(S_r=0:_{\mathcal O_{Z_r}}\mathcal I_C\) for the socle line.
All twists are ambient.

## Statement

One has the exact identity and bound
\[
 \boxed{\quad A_r-4r\Delta/a
     =\deg S_r-\big[14-4(a+4rm/a)\big]\ \ge\ 0 .\quad}          \tag{1}
\]
Equality holds precisely when \(Z_r\) is itself cut out on \(X\)
by a homogeneous form \(G_0\) of degree \(4rm/a\). In particular
that degree must be integral. Then \(G^r=G_0 H\) modulo \(F\)
with \(H|_C\ne0\), and \(H\) cuts out \(R_r\) on \(X\).

For a pointwise formula, now assume \(X\) normal off \(C\).
On its normalization write the divisor of \(G\) as
\(D+\mathcal R\), with \(D=\sum n_i\Gamma_i\) supported over \(C\)
and \(\mathcal R\) the remainder. Write \(\mathcal R^\#\) for its
[numerical pullback](branch_leading_coefficients.md#scope) to a
resolution with smooth disjoint strict branches
\(p_i:\gamma_i\to C\), of degrees \(f_i\). Put
\[
 \alpha_p=\max_{i,x\mapsto p}
 \frac{\operatorname{ord}_x(\mathcal R^\#|_{\gamma_i})}{e_{x/p}}
\]
where \(e_{x/p}\) is the ramification index. Then
\[
 \lceil r\alpha_p\rceil\ \le\ A_{p,r}\
 \le\ \lceil r\alpha_p\rceil+O_p(1),\qquad
 \alpha_p=\inf_{r\ge1} A_{p,r}/r .                              \tag{2}
\]
Only finitely many points contribute. These estimates fix \(X,G\).
By [the residual intersection formula](../arguments/carriers/branch_residual_comparison.md#one-residual-is-enough)
and averaging first over a branch, then over all branches,
\[
 \lim_{r\to\infty}\frac{A_r}{r}-\frac{4\Delta}{a}
 =\sum_p\alpha_p-\frac{4\Delta}{a}
 \ \ge\ \max_i\frac{(Ln)_i}{f_i}
 \ \ge\ \frac{n^{\mathsf T}Ln}{m}\ \ge\ 0 .                     \tag{3}
\]
Here \(L_{ij}=16f_i f_j/a-M_i\cdot M_j\) for the corrected
inverse curves \(M_i\). Thus equality in the limit forces \(Ln=0\).
If the resolved normalization also has irregularity zero, this
supplies a mate with proportional orders in some degree by
[R-0200](branch_leading_coefficients.md#recovering-the-equation).
The specified primary component still needs (1) at finite \(r\).

## Proof

### Reading the socle from the attachment

Let \(I=\mathcal I_{Z_r/X},\,K=\mathcal I_{C/X},\,J=I:K\).
As in [the multiplier sequence](socle_and_branch_variation.md#the-leading-multipliers),
dualizing the socle sequence gives
\[
 I^\vee(-rd)/J^\vee(-rd)
       \simeq S_r^\vee\otimes\omega_C(4-a-rd).
\]
Multiplication by \(G^r\) identifies \(I^\vee(-rd)\) with
\((G^r):I=\mathcal I_{R_r/X}\). Restricting the latter to functions
on \(C\) has image \(\mathcal I_{C\cap R_r/C}\). Its kernel in
\(I^\vee(-rd)\) is exactly \(J^\vee(-rd)\). They agree generically
since there the quotient is the residue of the multiplier times
\(G^r\), and both quotients are torsion-free on \(C\). Hence
\[
                S_r=\omega_C(4-a-rd)(C\cap R_r).
\]
This is the same attachment as the
[equation-module torsion plus determinant](../arguments/residuals/residual_capacity_and_constructions.md#4-identification-with-the-actual-attachment-divisor).
Taking degrees gives the identity in (1).

For \(rm=1\), \(Z_r=C\) and \(J=\mathcal O_X\) in the sequence.
The right side of (1) is \(4a-14+16/a>0\) since \(a\ge2\).
For \(rm\ge2\), let \(l\le a\) be the actual least equation degree of \(Z_r\).
By [the least-surface bound](least_surface_socle_bound.md#statement),
\[
        A_r-4r\Delta/a\ \ge\
                  4(a-l)\left(1-\frac{4rm}{al}\right)\ \ge0 .
\]
Indeed for \(l<a\), integrality of \(X\) makes a least equation
cut it properly, so \(al\ge4rm\). At equality, if \(l=a\), the
least-surface theorem completes \(F\) to a defining pair. If
\(l<a\), then \(al=4rm\) and the cut by a least equation contains
\(Z_r\) with the same degree. Purity of that cut gives equality
of schemes. Conversely if \(Z_r\) is cut out by \(G_0\), divide
\(G^r\) by that Cartier equation on \(X\). The quotient is a
section of \(\mathcal O_X(rd-4rm/a)\), hence lifts to a homogeneous
form, and is a unit generically on \(C\). The colon identifies its
divisor with \(R_r\), giving equality in (1).

### Passing to powers

For multiples of a common denominator with \(rm\ge2\) apply the
[fixed-jet lifting proof](socle_growth_under_powers.md#why-all-further-conditions-have-bounded-cost)
to \(G\) with its actual degree \(d\). Use
\(D^\#-dH\) in place of \(D^\#-bH\). Orthogonality to the exceptional
curves still holds. The divisor of \(1/G\) in this rational line
bundle is \(-\mathcal R^\#\). The local exponent of the image line
is exactly \(A_{p,r}\) by the restriction calculation above. Thus
the estimate of (2) holds on these multiples.

In height one the residual ideal is the unit ideal at \(\eta_C\)
and \((G^r)\) elsewhere. Membership in the colon can be checked
there since the target \((G^r)\) is Cartier on an \(S_2\) surface.
This gives both \(\mathcal I_{R_{r+s}/X}\subseteq\mathcal I_{R_r/X}\)
and \(\mathcal I_{R_r/X}\mathcal I_{R_s/X}
\subseteq\mathcal I_{R_{r+s}/X}\). Thus \(A_{p,r}\) is nondecreasing
and subadditive. Sandwiching between consecutive divisible powers
gives the bounded error at every \(r\). Subadditivity gives the
infimum and the exact lower bound. The support lies in \(C\cap R_1\).
For (3) use weights \(e_{x/p}/f_i\) on each fiber of each branch
and \(n_i f_i/m\) across branches, as in
[the two averages](socle_growth_under_powers.md#what-the-average-misses).

## Information lost when counting attachment

Take \(G\) general in an [auxiliary pencil](branch_pencil_variation.md#scope)
spanned by \(P,Q\) with equal positive branch orders. On each
\(\gamma_i\), let \(B_i\) be the common part of
\(\mathcal R_P^\#|_{\gamma_i}\) and \(\mathcal R_Q^\#|_{\gamma_i}\).
These can be rational divisors. Let \(\varphi_i\) be the leading
ratio \(P/Q\) and \(W_i\subset C\times\mathbf P^1\) the reduced
image of \((p_i,\varphi_i)\). Then
\[
 \sum_p\alpha_p=
 \sum_p\max_{i,x\mapsto p}\frac{\operatorname{ord}_x B_i}{e_{x/p}}
       +\sum_{W\ \mathrm{distinct}}\deg(W\to\mathbf P^1),        \tag{4}
\]
with constant maps contributing zero.

Indeed the difference of the two corrected divisors restricts to
\(\operatorname{div}(\varphi_i)\). For \(G=P-tQ\), the divisor on
the branch therefore consists of \(B_i\) and the fiber over \(t\)
of \(\varphi_i\). A general \(t\) avoids constants, ramification,
singularities and intersections of distinct images, and values over
the projections of the fixed supports. The moving zeros are simple
and unramified over \(C\). Two of them count just once in the maximum
if they lie over the same point of \(C\). These coincidences come
precisely from covers of, or repetitions of, the same image \(W\).
This proves (4) without powering the pencil.

## Limitations

Thus marked attachment sees fixed zeros but can lose whole sheets
of moving zeros. The pencil inequality keeps their degrees with
their branch weights, while ignoring fixed zeros. Neither measurement
can be substituted for the other. A [change of branch fields visible
to the ratio](../arguments/carriers/common_zeros_and_branch_fields.md)
can change the moving attachment while keeping every \(u_i\) fixed.
The lower bound controls attachment
given residual degree. It supplies no positive lower bound on the
residual degree by itself.

Integrality also matters. On the smooth containing quadric \(Q=V(q)\)
write \(C\) of type \((1,3)\). Choose a cubic \(G_0\) cutting
\(C\) plus a divisor of type \((2,0)\) by restriction from space.
Take \(F=qL\) for a general linear form \(L\), and \(G=G_0^m\).
The primary part is \(mC\) on \(Q\) by purity. Its socle is
\(\mathcal O_C(-(m-1)C)\) on that quadric, of degree \(6-6m\).
The attachment identity, which follows from linkage also on this
reducible hypersurface, gives \(A_1=6m+4\). Here \(\Delta=5m\),
so for \(m>6\) the inequality fails.

For an arbitrary hypersurface the [ambient product test](factoring_on_the_full_attachment.md)
detects factorization directly. For the same embedded primary
part compare the [canonical degree](canonical_degree_and_attachment.md)
and [prescribed singularity formulas](moving_prescribed_singularities.md).

## Review

Independent reconstruction checked the relative colon and the
torsion-free image, both alternatives in the least-degree argument,
the finite-power equality and factorization, the conductor estimate
for arbitrary denominators, subadditivity and the count of distinct
moving images. The reducible comparison uses linkage and the
socle of a Cartier multiple on a smooth quadric.
