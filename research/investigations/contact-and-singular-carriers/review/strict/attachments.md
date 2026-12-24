# Nonsimple attachments on a simple common vertical fiber

Provisional extension for fresh verification. Retain the equal-degree hypotheses of [vertical_rank.md](../../exceptional/vertical_rank.md), including \(e\ge2\), \(a\le4e\), and the reduced horizontal divisor \(D\). At a simple common vertical fiber \(V\) allow arbitrary intersections of \(D\) and \(V\). The general member \(S_0\) is still normal since the cut is reduced generically on both curves. At repeated common vertical fibers retain all hypotheses of [repeated_vertical_rank.md](../../exceptional/repeated_vertical_rank.md).

**Claim.** The exclusion still holds if, at each nonsimple attachment on a simple common fiber, the general member is smooth or Du Val, or the local multiple \(NV\) below is primitive. The pointwise test (A) below suffices more generally. No ADE hypothesis is imposed away from these nonsimple attachments.

## Local degrees

Fix the simple common fiber, its cycle coefficient \(w\), and set \(N=n-w\). As in the simple-fiber proof \(ND=W-wE\) is Cartier near \(V\) with degree \(e+w>0\) on it. This forces \(N>0\) since a nonpositive multiple restricts to a nonpositive divisor. Also \(NV=NE-ND\) is Cartier. At a point of attachment put
\[
 m=\operatorname{length}\mathcal O_{D\cap V,p},\qquad
 k=\operatorname{ord}_p((ND)|_V).
\]
They are positive integers with sums \(e\) and \(e+w\). If \(N=1\), then \(V\) is Cartier and smooth, hence \(S_0\) is smooth there and \(k=m\). Summing gives \(w=0\), impossible for a common fiber. Thus \(N\ge2\).

Locally write the member as \(y f(x,y)+tA(x,y,t)=0\), with \(E=(t), V=(y,t)\) and \(\operatorname{ord}_x f(x,0)=m\). The gradient order along \(V\) is \(r=\min(m,\operatorname{ord}_x A(x,0,0))\). The saturated normal relation has coefficients \((f(x,0), A(x,0,0))/x^r\), so the image of \(t\) in the free first conormal quotient vanishes to order \(m-r\). For an equation \(h\) of \(NV\), the ratio \(t^N/h\) cuts \(ND\). With \(D_{N-1}\) the local saturated top multiplication defect of \(NV\), and \(c\) the marked different of \(V\), the [power–socle identity and R-0129](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/marked_different_and_socle.md#pointwise-identity-by-the-residue-definition-of-the-different) give
\[
 k=N(m-r)+r+D_{N-1}=N(m-c)\ge m.
\]
The extra term \(N(m-r)\) comes from the actual parameter \(t\). In particular for odd \(N\), \(k-m\) is even since complementary multiplication in the Gorenstein multiple makes \(D_{N-1}\) twice the middle defect. This uses the actual local Cartier multiple and applies even when the reduced horizontal curve is singular.

## Sufficient local estimate

It suffices at each attachment to have
\[
 \mu_-\ \ge\ m(N-1)-\tfrac N2(k-m)
   =\tfrac12\big(N^2c-(N-1)(N-2)m\big).\tag{A}
\]
Summing gives precisely \(N(e-w/2)-e\) on this fiber. For \(e=2,a=8\) a simple common fiber of coefficient one would have \(N=5\), so parity contradicts \(\sum(k-m)=1\). The same numerical contradiction as in the two companion notes follows, including when repeated fibers of the reviewed type occur elsewhere.

If \(S_0\) is smooth then \(k=Nm\), giving a nonpositive bound. If \(NV\) is primitive then \(D_{N-1}=0\), so the right side of (A) is at most \(r(N-1)\). At a singular point the equation \(h\) must be smooth, since \((S_0,h)\) has a smooth local containing equation. In coordinates with \(h=u\) the member has equation \(u B+z^N v\) with \(v\) a unit, \(V=(u,z)\), and \(B|_V\) of order \(r\). Perturb it by \(\epsilon u\) in a Milnor ball. Splitting gives \(r\) disjoint \(A_{N-1}\) germs and the required negative rank, exactly as in [strict_rank.md](../../exceptional/strict_rank.md). This covers in particular \(k=m\).

For Du Val singularities use the [marked table, Djaljapayan D4, Lemma 3.2](https://arxiv.org/pdf/2612.26121#page=7) and [Jaffe, Theorem 4.1 and Propositions 5.2–5.3](https://arxiv.org/pdf/alg-geom/9410008#page=15). The hypothesis is a smooth marked curve on the normal surface, here \(V\). Since \(m\ge r\), (A) only becomes stronger on replacing \(m\) by \(r\).

* In type \(A_{q-1}^r\), \(c=r(q-r)/q\) and \(q/\gcd(q,r)\mid N\). Put \(l=Nr/q\), a positive integer. The larger target is \(r(N-1)-Nr(l-1)/2\). The inequality \(1/l\ge1-(l-1)/2\) gives this at most \(Nr/l-r=q-r\le q-1=\mu_-\).
* For either marked \(D\) family and for \(E_7\), \(r-c\ge3r/8\) and \(\mu_-\ge2r\) by the table. For the odd spin case \(D_{2h+1}\), \(r=h\ge2\) and \(r-c=(2h-1)/4\). For these rows the larger target is at most
  \[
  \max_X\tfrac12\big(-(r-c)X^2+3rX-2r\big)
     =\frac{9r^2}{8(r-c)}-r\le2r.
  \]
* The \(E_6\) row has \(r=2,c=4/3\), giving the same maximum \(19/4<6=\mu_-\). No smooth marking on \(E_8\) occurs.

Thus any escape under the remaining hypotheses needs a nonsimple attachment with a non-Du-Val, nonprimitive marked germ violating (A). A possible violation has \(m<k<3m\) since the target is nonpositive for \(k\ge3m\). For repeated fibers the assumptions concerning directions and normal derivatives are still essential to this conclusion. This argument does not treat every normal germ.
