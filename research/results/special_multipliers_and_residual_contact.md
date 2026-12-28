---
id: STCI-R-0215
type: result
title: What a special multiplier must accomplish at the old residual
scope: "#scope"
statement: "#statement"
proofs:
  - name: the critical value at each marked sheet and a sum of inverse matrices
    at: "#proof"
    using: [STCI-R-0214]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# What a special multiplier must accomplish at the old residual

To change the intersection matrix one can arrange for the multiplier
to vanish precisely where the residual meets the quartic. How much
does that accomplish? With general transverse derivatives the entire
change at a point is governed by the ordinary multiplicity of the
residual there. A mate in the presence of an old residual would need
much higher contact. This separates the placement of the zeros on
the curve from the choice of an actual surface through them.

## Scope

Use [R-0214](high_order_surface_intersections.md) over an algebraically
closed field of characteristic zero. Thus \(X_0=V(F)\) is integral of
degree \(k\) and normal off the fixed smooth quartic \(C\).
The degree-\(a\) form \(J\), \(a>k\), vanishes to high order \(s\)
along \(C\) and cuts \(X_0\) properly. Let \(R\) be its linked residual
of degree \(\Delta=ka-4m\), with \(m=\sum_i f_i j_i\) the length
along \(C\) and \(j_i\) its orders upstairs. Strengthen the threshold
in the common resolution to \(sd_\ell\ge b_\ell+d_\ell+2\), using
the exceptional orders of the curve ideal and of \(F\).

Allow a special multiplier \(D\) of degree \(a-k\) subject to the
following conditions.

* \(X'=V(DF+J)\) is integral and normal off \(C\).
* The \(n=4(a-k)\) zeros of \(D|_C\) are simple. They lie in the open
  where the old transverse resolution and its branch covers are
  regular as in R-0214. They **can** be points of \(C\cap R\).

At a zero \(p\), for each geometric sheet \(\alpha\), take parameters
\(t=D,u,w\) as in R-0214, with \(u=0\) the old strict surface and
\(w=0\) the exceptional divisor. Use local frames. Write \(e\) for
the sheet's order of the curve ideal and \(r=(Uj)_\alpha-c_\alpha\)
as there. In these parameters the new strict equation is
\[
        f=tu+w^r A(t,w)+u w^{e+1}B(t,u,w),\qquad r\ge e+2 .
\]
Let \(t_*(w),u_*(w)\) solve \(f_t=f_u=0\) through the origin.
Define
\[
       l_{p,\alpha}=\operatorname{ord}_w f(t_*,u_*,w)-r,
                   \qquad l_p=\sum_\alpha l_{p,\alpha}.
\]
These numbers measure extra length in the resolution chains at \(p\).

## Statement

The numbers are finite and nonnegative. A sheet contributes positively
exactly when the old residual passes through its point over \(p\).
With the matrix \(W=\operatorname{diag}(Uj)-Q\) of R-0214 put
\(W_p=W+\operatorname{diag}(l_{p,\alpha})\). Then
\[
           B'=B_0-\sum_{p:D(p)=0} U^{\mathsf T}W_p^{-1}U .        \tag{1}
\]
Here and below the sum runs along \(C\). In particular if \(X'\)
admits **any** mate then
\[
   \sum_p\frac{1}{m+l_p}\ \le\ \frac{4n}{ka},
       \qquad \boxed{\quad\sum_p l_p\ \ge\ (a-k)\Delta .\quad}    \tag{2}
\]
Equality in the second inequality requires every \(l_p=\Delta/4\),
a mate direction in the kernel of \(L_0\), and the vectors
\(Uj+(l_{p,\alpha})_\alpha\) all equal to the same multiple of the
lifted mate direction.

For \(a-k\ge3\) and **general normal derivatives** after fixing
\(D|_C\), the local computation gives
\[
                   l_p=\operatorname{mult}_p R,\qquad
                   \sum_p l_p\le 3\Delta .                       \tag{3}
\]
Here the multiplicity is for the actual residual cycle in space.
It can differ both from the multiplicity on the smooth surface
above it and from the length of the attachment to \(C\). Thus when
\(a-k>3\) and \(\Delta>0\), placing even all the possible zeros on
the attachment, with these derivatives, cannot produce a mate.
The assertion about mates is conditional on the stated surface
hypotheses. No existence of a multiplier producing them is assumed.

## Proof

### The extra length

The equation follows by restricting the divided high term to \(u=0\)
and lifting, as in R-0214. Now \(A\) need not be a unit. On the old
strict surface it cuts out the residual after the branch factor
\(w^{(Uj)_\alpha}\) is removed. Over the chosen open the strict
surface is finite over \(X_0\) near \(C\), giving its normalization
there.

The formal implicit function theorem applies since \(tu\) has
invertible Hessian in those variables at the origin. In particular
\[
                 t_*\in(w^{e+1}),\qquad u_*\in(w^r).
\]
Translate by this solution. After subtracting the critical value
the equation becomes \(tu+w(t,u)^2\) in ideal notation, with the
same axes modulo \(w\). More explicitly an error
\(w^q(tP+uQ)\) with \(P,Q\in(t,u)\) can be absorbed by replacing
\(u,t\) by \(u+w^qP,t+w^qQ\), leaving an error in
\(w^{2q}(t,u)^2\). Iteration converges. If the critical value
vanished identically, the singular locus would contain the formal
curve \(t=u=0\) leaving \(w=0\). This is impossible since off the
exceptional locus the surface has only isolated singularities, so
near this point a power of \(w\) belongs to the Jacobian ideal.

Modulo \(w^{r+1}\) the critical value equals \(w^r A(0,0)\).
After absorbing a unit we therefore have the model
\(tu+w^{r+l_{p,\alpha}}=0\), preserving the two marked axes.
The chain length is intrinsic. One can resolve this model by successive
point blowups, which commute with completion. Blowing up the origin
lowers the exponent by two in the \(w\)-chart and gives smooth end
charts, with one exceptional conic when the exponent is two and two
lines otherwise. The intervening chain and the divisor of \(w\) are
the ones in R-0214. Thus precisely the extra lengths enter the
diagonal of the inverse block there. This proves (1).

### How large a change is needed

For a positive vector \(x\) write \(M=f^{\mathsf T}x\).
Since \(\mathbf 1^{\mathsf T} W_p\mathbf 1=m+l_p\),
Cauchy–Schwarz gives
\[
 (Ux)^{\mathsf T}W_p^{-1}Ux\ge M^2/(m+l_p).
\]
Using (1) yields
\[
 x^{\mathsf T}L'x\ge x^{\mathsf T}L_0x+
          M^2\left(\sum_p\frac{1}{m+l_p}-\frac{4n}{ka}\right).
\]
A mate has \(L'x=0\). The first inequality of (2) follows by Hodge
index. Since the harmonic mean is at most the arithmetic mean,
\(m+\sum_p l_p/n\ge ka/4\). This gives the second. Equality forces
all \(l_p\) equal, \(L_0x=0\) and equality in each matrix inequality,
so \(Ux=(M/(m+l_p))W_p\mathbf 1\), as claimed.

### Why general normal derivatives only see ordinary multiplicity

On the old strict surface near a sheet take \(z\) induced by a fixed
ambient parameter along \(C\), and \(w\) as before. The two ambient
normal coordinates pull back to multiples of \(w^e\), at least one
with a unit coefficient, by principalization. Write the old residual
equation as \(A_0(z,w)\). Give \(z,w\) weights \(e,1\), and let \(b\)
be the minimum weight of a nonzero term of \(A_0\). On \(u=0\),
\(t=D\) has initial weighted part \(\lambda z+\mu w^e\),
with \(\lambda\ne0\) fixed and \(\mu\) general. Indeed one may
add forms of degree \(a-k\) through \(C\), whose first normal terms
generate by [cubic generation](connected_normal_directions.md#proof).
There are just finitely many bad coefficients per sheet, so general
derivatives work at all of them simultaneously.

In the coordinates \(t,w\) the residual equation \(A(t,w)\)
therefore has weight \(b\) and \(A(0,w)\) has order exactly \(b\).
With \(t_*\) of order at least \(e+1\), the same holds for
\(A(t_*,w)\). Moreover \(f_t=0\) gives
\(\operatorname{ord}_w u_*\ge r+\max(0,b-e)\). By \(f_u=0\)
the critical value equals
\[
           w^r A(t_*,w)-u_*^2 w^{e+1} B_u(t_*,u_*,w).
\]
The second term has strictly higher order than \(r+b\), proving
\(l_{p,\alpha}=b\).

The same weighted substitution computes the order of intersection
of the lifted residual with a general ambient plane through \(p\).
In particular this calculation uses the weight \(e\) even for a
smooth branch of the lifted residual. Over a good point all inverse
points occur on the sheets in the calculation. The strict residual
cycle pushes forward to \([R]\) since the map is an isomorphism at
the generic points of those components by normality off \(C\).
The projection formula for this plane cut therefore identifies
the sum with \(\operatorname{mult}_p R\). Finally a general
cubic through \(C\) avoids all components of \(R\) and has local
intersection at least the multiplicity at every chosen point.
Bézout gives (3).

### What the placement of the zeros already decides

Let \(h\) be the number of zeros on the old residual. For
\(\Delta>0\) a mate requires
\[
                          h>\frac{n\Delta}{ka}.                  \tag{4}
\]
Indeed (2) first forces \(h>0\), then the untouched summands alone
give \((n-h)/m<4n/(ka)\). Thus for \(J=G^N\) from a fixed pair
with positive residual, **no special transverse derivatives** can
give a mate for large \(N\) under the simple-zero and good-fiber
hypotheses. The available attachment points are fixed and finite,
while \(\Delta/(ka)\) stays positive and constant.

More precisely write \(q_0=n\Delta/(ka)\). Subtract the first
inequality in (2) from \(n/m\) and multiply by \(m\). Then
\[
       \sum_{p:l_p>0}\frac{l_p}{m+l_p}\ \ge\ q_0,\qquad
       \sum_p l_p\ \ge\ \frac{m h q_0}{h-q_0}.                    \tag{5}
\]
The second bound uses concavity of \(z/(m+z)\) on the \(h\)
positive terms. At \(h=n\) it recovers (2). For \(h<n\) it is
strictly stronger. A high order at one point has limited effect
on the first sum, no matter how high it becomes.

One can keep track of the individual sheets as well. Let \(T_p\)
index those untouched by the residual. The quadratic contribution of
\(W_p^{-1}\) is at least
\[
               (Ux)_{T_p}^{\mathsf T}W_{T_p,T_p}^{-1}(Ux)_{T_p},
\]
taken as zero for an empty set. Indeed in
\(\max_v(2v^{\mathsf T}Ux-v^{\mathsf T}W_pv)\) restrict \(v\) to
these coordinates. This lower bound is independent of how large
the added orders are elsewhere.

## Limitations

Special normal derivatives can force cancellation of the first
weighted part and make (3) inapplicable. The orders must then be
computed with one and the same \(D\), including its higher terms.
Equations (1)–(2) give targets for that interpolation question.
They do not bound its cost for arbitrary special multipliers, for
multiple zeros on \(C\), or for zeros at bad fibers of the old
resolution. An upper estimate on a class of changes of surface
would still require a separate argument to cover all prospective pairs.

## Review

Independent reconstruction covered the critical section and relative
coordinate change, the finite exponent, the matrix comparison and
both averaging steps. The derivative estimate allows arbitrarily
large weighted residual order. Generation is used pointwise with
simultaneous finite avoidance, without assuming independent prescription
of the derivatives. Formula (4) uses only the untouched summands.
