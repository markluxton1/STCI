---
id: STCI-R-0223
type: result
title: Canonical degree at the attachment and its change under specialization
scope: "#scope"
statement: "#statement"
proofs:
  - name: a determinant on the socle, linkage, and base change of the equation module
    at: "#proof"
    using: [STCI-R-0217, STCI-R-0221]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---

# Canonical degree at the attachment and its change under specialization

The residual meets both the reduced curve and its thickening.
The difference between the two counts, weighted by the generic
thickness, belongs to the **embedded thickening alone**. It measures
where its dualizing module needs extra generators. In a family the
change can be read in the equations along the fixed curve, even
when no residual is specified.

## Scope

Let \(Y\subset\mathbf P^3\) be pure with cycle \(r[C]\) for a
smooth integral curve \(C\) over an algebraically closed field,
\(r\ge1\). Assume \(Y\) is generically Gorenstein. Denote its
socle line \(0:_{\mathcal O_Y}\mathcal I_C\) by \(S_Y\). Define
a divisor \(B(Y)\) on \(C\) by the local minima
\[
 B_p(Y)=\min_h \operatorname{length}_p(\omega_Y/h\mathcal O_Y)
\]
over local sections generating the dualizing module at the
generic point. This is the one-dimensional canonical degree of
[Ghezzi, Goto, Hong and Vasconcelos, Theorem 2.2 and Definition 2.3](https://arxiv.org/pdf/1701.05592#page=3).
It vanishes exactly where \(Y\) is Gorenstein. Below, lengths of
finite intersections on a multiple curve are recorded point by
point on its reduction. The collision application uses the fixed
quartic in characteristic zero.

## Statement

**With a residual.** Suppose \(W=V(F,G)\) is a proper complete
intersection with full primary part \(Y\) on \(C\) and residual
\(D\) having no common component with \(Y\). Put \(A=C\cap D\)
and write \(H\) for the divisor of lengths of \(Y\cap D\). Then
\[
                         B(Y)=rA-H .                             \tag{1}
\]
If \(D\) is smooth at an attachment, \(B_p(Y)>0\) there precisely
when both surfaces are singular at that point. No smoothness of
\(D\) is needed for (1).

**In a family.** Take a flat embedded family \(\mathcal Y\)
over \(V=k[[\pi]]\) with both fibers as above on the same \(C\),
of constant \(r\), without requiring any pair. Use \(0,\eta\)
for the special and generic points. Put
\[
 M=\mathcal I_{\mathcal Y}/\mathcal I_{C_V}\mathcal I_{\mathcal Y},
 \qquad J=\operatorname{div}_{\rm length}(M[\pi]).
\]
Here \(M[\pi]\) is the kernel of multiplication by \(\pi\).
It has finite length. With limit meaning closure of a horizontal
divisor and restriction to the special fiber,
\[
                B(Y_0)=\lim B(Y_\eta)+rJ .                       \tag{2}
\]
Equivalently \(J\) measures how much the specialization of the
relative socle misses in the special socle. In particular the
change is pointwise divisible by \(r\) after allowing contributing
points to coalesce.

If in addition \(\mathcal Y\) comes from a family of proper
pairs whose residual stays smooth and distinct from \(C\)
with no shared component on either fiber, then
\[
          H_{\rm special}=\lim H_\eta,\qquad
          A_{\rm special}=\lim A_\eta+J .                         \tag{2a}
\]
Thus the new contribution requires an actual increase of marked
contact. The multiplicity \(r\) stays fixed here.

**At the last collision.** Take the
[one-unit family](moving_predecessor_and_attachment.md#scope)
and assume the final complete intersection is generically
curvilinear. Here \(r=m-1\) is the length on \(C\) before the
collision, \(Y_0\) is the final predecessor and \(v\) is the
first displacement of the moving residual. Write \(A_0,H_0\)
for the limits of the two attachments. Then
\[
 \begin{aligned}
 B(Y_0)&=r Z(v)-H_0
        =\text{zero divisor of the top normal multiplication},\\
 J&=Z(v)-A_0 .
 \end{aligned}                                                   \tag{3}
\]
Thus the common singularities of the limiting pair have two
possible sources, inherited canonical degree and a failure of
socle base change. The formula adds their multiplicities pointwise.

## Proof

### A determinant computing canonical degree

Complete at a closed point, lift a parameter \(z\) on \(C\), and
write \(R=k[[z]],\ U=\mathcal O_Y^{\wedge},\ K=\operatorname{Hom}_R(U,R)\).
Purity makes \(U\) free of rank \(r\) over \(R\), and \(K\) is
a canonical module. The socle is a saturated line in \(U\).
For a generator \(s\) choose \(h_*\in K\) with \(h_*(s)=1\).
It generates generically since every nonzero ideal in the
generic local Gorenstein algebra meets its socle. For \(h\in K\)
the determinant of the map \(U\to K,\ x\mapsto xh\) satisfies
\[
                 \det(m_h)=\det(m_{h_*})\,h(s)^r .              \tag{4}
\]
Indeed over the fraction field write \(h=xh_*\). The residue
of \(x\) is \(h(s)\), and the nilpotent part contributes nothing
to the determinant of multiplication. This proves the minimum
formula with \(h_*\), including the assertion about vanishing.
The minimum is detected on the residue of the functional on the
saturated socle, so it can also be achieved before completion.

To compare with the usual canonical degree, identify \(K\)
generically with \(U\) via \(h_*\) and clear denominators by a
power of \(z\). This realizes \(K\) as a canonical ideal. The
image of \(h_*\) generates its reduction on \(C\), hence generates
a reduction of the ideal since the nilradical is nilpotent.
Indeed each element differs from a multiple of this generator
by a nilpotent. The canonical degree is the colength of this
principal reduction in the canonical ideal, as claimed.

For example the total degree obeys
\[
                   \deg B(Y)=2p_a(Y)-2+r(2-2g(C)+\deg S_Y).
\]
Take a generically generating section of \(\omega_Y(n)\) for
large \(n\). Its total colength is \(2p_a(Y)-2+rn\deg C\)
by duality. Its restriction to the socle is a section of
\(\omega_C(n)\otimes S_Y^{-1}\) by finite duality. Subtract
\(r\) times the degree of that divisor using (4).

### Reading it on the two curves

By linkage the image \(K=\mathcal I_D\mathcal O_Y\) is locally
a canonical ideal of \(Y\). Indeed the kernel of restriction from
\(\mathcal I_D\) is \(\mathcal I_W\) by purity, and
\(\mathcal I_D/\mathcal I_W\) is the dualizing module of \(Y\)
up to a twist. Choose \(h\in K\) generating the image on \(C\).
Multiplication by \(h\) on \(\mathcal O_Y\) has determinant
of order \(rA_p\) by the same nilpotent calculation. Subtract
the length \(H_p\) of \(\mathcal O_Y/K\). This gives the minimum
in (1) since changing the generator can only increase the order.

If \(D\) is smooth at \(p\), write \(F,G\) in its two local
equations. Reducing the presentation
\(\mathcal I_D/(F,G)\) modulo the maximal ideal shows that
the number of generators of \(K\) is two minus the rank of the
two normal derivatives there. At an attachment that rank is
at most one. This proves the assertion about common singularities.
Off the attachment \(Y=W\) locally.

### Specialization without a chosen pair

Now take \(R=k[[z,\pi]]\) and use the relative \(U,K\). A power
of the ideal of the fixed curve vanishes on the family by flatness
and the generic inclusion. This makes \(U\) finite over \(R\),
and lifting a basis modulo \(\pi\) gives freeness by flatness.
The relative socle \(S\) is the kernel of simultaneous multiplication
by two normal coordinates \(U\to U^2\). It is a free line over
\(R\) by the depth lemma and regularity of \(R\). Its quotient
in \(U\) is torsion-free. Thus a generator \(s\) is primitive
in \(U\) at every height-one prime. In particular its reduction
is a nonzero multiple of the special socle generator \(s_0\).

Over the fraction field the argument for (4) gives
\[
                        \det(m_h)=c\,h(s)^r
\]
with \(c\) independent of \(h\). At every height-one prime
one can choose \(h\) with \(h(s)\) a unit. Thus \(c\in R\) by
normality. The special fiber is generically Gorenstein, so
\(\pi\nmid c\). The divisor of \(c\) off \(\pi=0\) gives the canonical
degree by (4). Indeed there the socle is primitive, so the
ideal generated by all the determinants is \((c)\).
This computation commutes with passage to the completed germ
(use the coefficients of the determinant in a variable functional).
Taking the horizontal closure amounts to saturating by \(\pi\),
which also commutes with flat completion. Since \((c)\) is already
saturated, the specialization length is the order of \(c\bmod\pi\),
counting all incoming points with residue degrees. Reducing the identity
modulo \(\pi\) proves (2) with \(J_p\) the order of the multiple
relating \(s\bmod\pi\) to \(s_0\).

To identify this order take a local free resolution
\(0\to L\to E\to\mathcal I_{\mathcal Y}\to0\), which exists
by relative Cohen–Macaulayness in codimension two. Restrict to
\(C_V\). The kernel of \(L|_{C_V}\to E|_{C_V}\) is
\(S\otimes\det N^\vee\), where \(N^\vee\) is the conormal
bundle of \(C\). This is the second Tor of \(\mathcal O_{\mathcal Y}\)
with \(\mathcal O_{C_V}\), computed by the two normal equations.
The cokernel is \(M\). Reducing the two-term complex modulo
\(\pi\) gives
\[
 0\longrightarrow (S/\pi S)\otimes\det N^\vee
 \longrightarrow S_{Y_0}\otimes\det N^\vee
 \longrightarrow M[\pi]\longrightarrow0 .
\]
The first map is an isomorphism generically. This proves the
identification and finiteness of \(J\).

### Specialization in a proper pair

While the residual is smooth and distinct on both fibers,
the determinant of the two normal derivatives cuts the full
attachment on the smooth relative residual by [linkage](../arguments/residuals/moving_quartic_tangent.md#a-finite-condition-on-the-residual).
It is a nonzerodivisor on both fibers. Its zero scheme is finite
flat over the trait, so the length cycles specialize. Recording
them on the fixed curve gives the first equality of (2a). The
second follows from (1) and (2). This argument requires the
smooth relative residual, with \(\mathcal Y\) its relative link.

At the last collision, generic curvilinearity of the special
pair gives a generically Gorenstein predecessor by deleting
the socle. [The relative equations](moving_predecessor_and_attachment.md#the-failure-of-flatness)
give \(J=Z(v)-A_0\). Apply (1) to the generic fiber and (2) to
the primary family. This gives \(B(Y_0)=rZ(v)-H_0\).
The [top multiplication formula](limiting_attachment_and_top_multiplication.md#statement)
identifies the right side with the stated divisor.

## Limitations

For a smooth residual with total full attachment length below
\(r\), every attachment must be singular on both surfaces,
since \(r A_p>H_p\) there. A family with Gorenstein primary part
on the generic fiber can leave only multiples of \(r\) in the
special canonical degree. The change in (2) is automatic under
its hypotheses. The geometric question is which such changes
two actual equations permit. A predecessor with higher generic
socle rank falls outside (2). The
[layerwise formula](../arguments/residuals/layerwise_attachment_and_triples.md#layerwise-attachment-duality-on-a-non-gorenstein-primary-component)
retains additional information about individual layers when
the generic algebra is curvilinear.

## Review

Independent reconstructions checked the reduction of the canonical
ideal, the determinant over the two-dimensional parameter ring,
the socle specialization map and the link interpretation. A
separate calculation recovers (3) directly on the last pair.
Multiplication by a generator of the first saturated normal
layer maps its predecessor to the canonical module, the ideal
of the reduced curve in the pair. On the saturated layers the
orders of the diagonal maps telescope to the order of the top
power. Changing the first symbol by a factor of order \(j\)
increases the colength by \(rj\).

## Rank-changing comparison

The constant-\(r\) and generically Gorenstein hypotheses in (2) are
essential. In the [provisional sextic comparison](../arguments/residuals/primary_specialization.md#the-sextic-comparison),
the flat old length-five primary part can specialize into a rank-two socle,
whereas the full special primary part has length six with two ruling lines
still residual. Neither replaces the other in this formula. The
[last-quartic converse](moving_predecessor_and_attachment.md#starting-with-a-family-of-primary-parts)
is a separate result for a supplied pure-primary family.
