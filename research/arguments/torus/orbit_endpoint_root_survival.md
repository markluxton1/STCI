# Endpoint candidate intersections, missing marks and cut differences

## Scope: one end is different from comparing the opposite ends

Let \(k\) be algebraically closed. Suppose the entire cycle of a
proper homogeneous CI of degrees \(a,b\) consists of
\[
 [X_{\rm proj}]=\sum_p n_p[C_p],\quad
 C_p=[s^4:s^3t:u st^3:v t^4],\quad p=(u,v)\in T=\mathbf G_m^2 .
\]
Then \(\sum n_p=ab/4\); write \(n_p=0\) at absent marks. For
the local mark-chart calculations below use \([1:t:Ut^3:Vt^4]\).
Remove each row's least longitudinal power and homogenize in
the longitudinal projective line with its own weight span, obtaining
\(P,Q\). Write \(Y=V(P,Q)\subset T\times\mathbf P^1\).
By properness on the punctured family and the two nonzero extremes,
there is no common divisor: wherever nonempty the raw intersection
is a pure Cohen–Macaulay curve. Its reduced components are the
copies of \(\mathbf P^1\) over actual marks, with multiplicities
\(n_p\), and the vertical common factors of the extreme equations
in the two distinct endpoint planes. This is the raw/saturated
distinction in [endpoint interpolation](orbit_endpoint_interpolation.md#keep-the-two-ends-of-the-same-parameter).

An isolated common zero of the two extreme rows at **one** end
lies on no vertical component there. Only a horizontal component
remains, and the endpoint cut has length \(n_p\): the cut of its
reduced component has length one. Equivalently the two specialized
rows form a regular sequence in the smooth local mark plane, and
[Stacks 00MG](https://stacks.math.columbia.edu/tag/00MG) gives
flatness of the quotient over the parameter. In contrast, comparing
both ends projects two disjoint endpoint planes onto the same
mark space; the projected curves can cross at a mark with no
horizontal component at all. The following examples retain the
entire projective CI condition, not just some torus intersection.

## Identical extreme systems and different actual translated cycles

Now take characteristic zero. Let
\[
 A=x^4-z^3w,\ C=x^4+z^3w,\quad
 B=y^4+xyw^2-2zw^3,\ D=y^4+xyw^2+2zw^3,\quad H=AC+BD .
\]
The weights are \(4,4,12,12\), respectively.
For integers \(r,s\ge1\) put
\[
 F_M=B^r(H+M),\qquad G=A^sH,\qquad M=AB\ \text{or}\ AD .
\]
These are degrees \(4(r+2),4(s+2)\); both forms are singular
at both endpoints since their terms contain at least three
factors each vanishing there. They have exactly the same extremal
forms in each construction:
\[
 \begin{array}{c|cc}
 &\text{low}&\text{high}\\
 F_M&B^rAC&B^{r+1}D\\
 G&A^{s+1}C&A^sBD .
 \end{array}
\]
Evaluate factors at \([1:1:U:V]\), denoting their Laurent equations
by lower-case \(a_0,b_0,c_0,d_0\). On the mark torus the second
low row has zero set \(AC=0\), where the first also vanishes;
the first high row has zero set \(BD=0\), where its companion
also vanishes. Intersecting these two projected sets gives the
four groups
\[
 \begin{array}{c|cc}
 &B=0&D=0\\
 A=0&V=1,\ U^4+U=2&V=1,\ U^4+U=-2\\
 C=0&V=-1,\ U^4+U=-2&V=-1,\ U^4+U=2 .
 \end{array}
\]
Each group comprises four distinct nonzero roots: a repeated
root of \(U^4+U=\pm2\) would imply \(U^3=-1/4\)
and \(3U/4=\pm2\), inconsistent in characteristic zero.
The mark curves meet transversely since \(a_0,c_0\) depend
linearly on \(V\) and the other equation has nonzero \(U\)-derivative.
For each pair of one factor of weight four and one of weight
twelve, the projective intersection is proper: on \(z=0\)
or \(w=0\) there are just the endpoints; on the other coordinate
planes the equations force the other coordinates to leave the
torus only at those endpoints. More explicitly the weight-four
factor gives \(x^4=\pm z^3w\) and \(x\ne0\) when \(zw\ne0\);
on \(y=0\) the other factor would give \(zw^3=0\).
On the torus the four simple marks give four reduced quartics,
exhausting degree sixteen. Write \([AB],[AD],[CB],[CD]\) for
these reduced intersection cycles.

The whole translated support of either \(F_M,G\) follows directly
by factoring: on \(A=0\) the first row gives \(B^{r+1}D=0\);
on \(B=0\) the second gives \(A^{s+1}C=0\).
Off \(AB=0\) the equations require \(H=M=0\): none for \(M=AB\),
and \(C=D=0\) for \(M=AD\). In particular the pairs are proper.
Intersecting products by Cartier additivity gives
\[
 [X_M]=rs[AB]+r([AB]+[CB])+s([AB]+[AD])+[V(H,M)].
\]
On \(A=0\) restrict \(H\) to \(BD\), and on \(B=0\)
or \(D=0\) restrict it to \(AC\). Thus the last term is
\(2[AB]+[AD]+[CB]\) for \(M=AB\) and
\([AB]+2[AD]+[CD]\) for \(M=AD\).
Each translate in the indicated group has the following generic length:

| \(M\) | \([AB]\) | \([AD]\) | \([CB]\) | \([CD]\) |
| --- | ---: | ---: | ---: | ---: |
| \(AB\) | \(rs+r+s+2\) | \(s+1\) | \(r+1\) | \(0\) |
| \(AD\) | \(rs+r+s+1\) | \(s+2\) | \(r\) | \(1\) |

The rows sum to \((r+2)(s+2)\), and each group has four translates,
so the obtained cycle degrees exhaust \(16(r+2)(s+2)\).
At \(r=s=1\) these are degree-144 CIs with respectively twelve
translates of lengths \(5,2,2\) by group and sixteen of lengths
\(4,3,1,1\). Four marks are removed by replacing \(AD\) with \(AB\).
Changing the scalar basis of the degree-\(4(r+2)\) generator
pencil when \(r=s\) cannot distinguish the examples: the weights
of the two low forms are \(12r+8,4r+8\), and the high weights
\(12r+24,4r+24\). They are distinct at both ends. Every nonzero
scalar combination therefore has identical extremes for the two
constructions separately. In the basis \((F_M+G,F_M-G)\)
both rows have coprime extremes \(A^{r+1}C\) and \(B^{r+1}D\)
up to sign, so neither has an invariant irreducible surface
factor, which would divide all its weight parts.

Even the projected value \(q=-1\) disappears in the first CI:
\((U,V)=(1,-1)\) belongs to the \(CD\) group and is lost;
the only other possible \(q=-1\) in the four groups,
\((-1,1)\), belongs to neither upper equation since
\(U^4+U=0\) there. The retained sign \((1,1)\) belongs
to \(AB\). There are other actual marks, so this does not
resolve the singleton question.

## The missing sign in the raw local ideals

Near \((1,-1)\) the factors \(a_0,b_0\) are units and
\(c_0,d_0\) are regular parameters: \(c_0=1+V\),
\(\partial d_0/\partial U=5\) there. After removing the initial
weights, dividing by the units and subtracting rows in the lower
chart, the local ideal is generated by
\[
 a_0c_0+t^{16}b_0d_0,\quad t^8 M(1,1,U,V).
\]
It follows that the two local ideals are exactly
\[
 I_{AB}=(c_0,t^8),\qquad
 I_{AD}=(c_0,t^8d_0)=(c_0,t^8)\cap(c_0,d_0).
\]
They share the same vertical primary component (an eightfold
endpoint curve), not the same full ideal; only the second
has the horizontal mark. At the other end the first ideal is
\((d_0,\tau^8)\), \(\tau=1/t\). The two projected curves cross
simply while their actual lifts lie in disjoint endpoint planes.
The relation seen by the full source ideal but not the scalar
pencil extremes is
\[
 A^s F_M-B^rG=A^s B^r M .
\]
Its right-hand side is a single eigenform, nonzero at the
discarded mark when \(M=AB\) and zero there for \(AD\).
For \(r=s=1\) the scalar pencil of degree-twelve generators
therefore fails to see an element of the full initial ideal.
This is consistent with the [extreme weights vs. full Hilbert limit
distinction](../../frameworks/torus-supported-boundaries/extreme_weights_and_hilbert_limits.md).

Replace \(A,B,C,D\) by their \(N\)-th powers throughout the
construction. The support argument, properness, and degree
exhaustion follow from the same factor restrictions, with cycle
coefficients multiplied by \(N^2\). The weights scale by \(N\).
The two constructions then first differ in the stripped first
row at relative order \(8N\) at either end, while the second
is unchanged. In particular **no degree-independent fixed number**
of longitudinal coefficients in these two pairs of displayed rows
at the respective ends detects all actual marks. This is not a
claim about arbitrary full initial ideals or a bound depending
on the homogeneous degrees.

## Exact local saturation and cut-difference tests

Return to arbitrary degrees and the setup of the first section.
At a candidate mark \(p\) over zero let
\(I=(P,Q)\) be the normalized ideal in
\(\mathcal O_{T\times\mathbf A^1,(p,0)}\). Then
\[
 \boxed{\,n_p=
 \operatorname{length}\big(\mathcal O_{T\times\mathbf A^1,(p,0)}
               /((I:t^\infty)+(t))\big).\,}
\]
Saturation is the schematic closure from \(t\ne0\); the raw
intersection has no embedded components, and the contraction
retains precisely its horizontal primary components, with their
generic schemes. The reduced retained curve over \(p\) cuts
\(t=0\) with length one. Since the saturation is pure of dimension
one, that Cartier cut has length \(n_p\). If the saturation is
the unit ideal the length is zero. Apply the same formula in the
opposite chart with the reverse parameter. The actual finite
endpoint schemes need not be isomorphic.

There is a useful explicit first-step test. In the local ring
write \(P=ha+tP_1,\ Q=hb+tQ_1\) where \(h\) is the gcd of the
incoming rows and \(a,b\) are coprime in the mark ring
(they need not generate the unit ideal at the mark). Then
\[
                     I:t=(P,Q,aQ_1-bP_1).
\]
One inclusion follows from \(aQ-bP=t(aQ_1-bP_1)\).
For the other, if \(tL=\lambda P+\mu Q\), reduction modulo \(t\)
gives \(h(\bar\lambda a+\bar\mu b)=0\).
In the factorial mark ring the reduced syzygy is a multiple
of \((-b,a)\). Lift that multiple, subtract the corresponding
syzygy contribution from the identity, and cancel \(t\).
Thus all elements of the colon have the stated form.
The new coefficient measures disagreement of the two first
displacements on a common divisor; thickness can require
additional colon steps. The residual scheme of \(I:t\) is
pure or empty: the quotient injects into \(\mathcal O/I\)
by multiplication by \(t\), so has no embedded associated
primes. If its specialized endpoint ideal has an isolated zero
there, the residual curve has no vertical component at that point,
so an actual horizontal mark survives, by the argument for one
end. This does not assert that one colon always removes all
endpoint contributions.

There is also an exact test avoiding explicit contraction.
Choose a general affine linear mark function \(\ell\) vanishing
at \(p\), with its line not tangent to any vertical reduced prime
through \(p\). For \(j=1,2\), let
\[
 L_j=\operatorname{length}\big(\mathcal O_{Y,(p,0)}
                                      /(\ell-t^j)\big).
\]
These cuts are proper, since \(\ell\) is nonzero on each
vertical prime and \(\ell-t^j\) cuts the horizontal copy with
order \(j\). If \(E_i\) are the reduced vertical curves and
\(e_i\) their generic lengths, the Cohen–Macaulay intersection
multiplicity formula ([Stacks 02QG, Lemma 42.3.2](https://stacks.math.columbia.edu/tag/02QG),
also [0B05](https://stacks.math.columbia.edu/tag/0B05) for the individual Cartier cuts) gives
\[
 L_j=\sum_i e_i\,\operatorname{mult}_p E_i+j n_p,\qquad
 \boxed{\,n_p=L_2-L_1.\,}
\]
Precisely the same vertical term occurs in both cuts. Consequently
the general-line vertical count is \(K_i=2L_1-L_2\).
If the quadric test \(q=1\) is horizontal (the gcd has no
marked quadric factor), choose instead \(\ell=U-V\).
This cut remains proper and the same proof gives its vertical
count \(E_i=2L_1-L_2\), with the actual line contact orders
rather than ordinary multiplicities. These vertical counts
are not fiber dimensions of the endpoint attachment module. In the missing-sign
example the two lower lengths are \(8,8\) for \(AB\) and
\(9,10\) for \(AD\). Indeed in the completed parameter ring
the general line cut, together with \(c_0=0\), eliminates
\(d_0\) as a unit times \(t^j\); in the first ideal \(t^8=0\)
and in the second \(t^{8+j}=0\). This uses the whole raw pair
in a single endpoint chart and no curvilinear or smooth-carrier
assumptions.

## Why complete fibers are not separated in these examples

The opposite quartic pencil map of [R-0172](full_finite_fiber_descent.md#two-finite-map-controls)
has values
\[
 S=1/V+\lambda q,\qquad R=Vq^4+\mu q,\quad q=U/V .
\]
Over \(SR\ne0\) it is finite flat of degree four, with coordinate
algebra over the base given by
\[
 q^4-(S-\lambda q)(R-\mu q)=0,\qquad
 V=(S-\lambda q)^{-1},\quad U=qV.
\]
Indeed the polynomial is monic of degree four; modulo \(q\)
it is \(-SR\), a unit, so \(q\) is a unit in the algebra and
both factors on the right are units too.
The trace of \(q\) is zero by its cubic coefficient, including
nonreduced fibers. If the actual torus ideal on this open
set is pulled back from the base \((t,S,R)\), its generic slice
contains the entire fibers above its downstairs support. A local
downstairs length \(n\) is pulled back to lengths \(e_i n\)
at the roots of multiplicity \(e_i\), by the flat local length
formula [Stacks 02M1](https://stacks.math.columbia.edu/tag/02M1).
This is a sufficient embedded-descent condition, which can be
tested by the [full-fiber/Fitting comparison](full_finite_fiber_descent.md#intrinsic-criterion-for-an-entire-inverse-image);
it is not forced by just knowing an arrangement's cycle.

In the two examples set \(\lambda=0,\mu=1\). In the chart \(z=1\)
divide \(A,C\) by \(w\), \(B,D\) by \(w^3\). The resulting functions
are \(S-1,S+1,R-2,R+2\) and \(w=t^4/S\) is a base unit.
Consequently both actual equations descend on this open set,
and the four mark groups above are precisely the complete
fibers over \((S,R)=(\pm1,\pm2)\).
The two signs at \(U=1\) map respectively to \((1,2)\)
and \((-1,-2)\), different fibers. The intermediate term
distinguishes two such fibers while preserving every sheet
of each kept fiber with its multiplicity. With \(\lambda=\mu=0\)
in characteristic two, \(q^4=SR\) gives a single nonzero
mark with a length-four fiber, not a characteristic-zero
singleton example.

## Provenance and remaining question

Version-0 STCI-endpoint-separation.tex, pp. 1–6.
Purity, exact closure by saturation and finite flatness use
the existing raw/saturated endpoint framework; the new
comparison is the explicit whole-arrangement examples with
identical extremes, their cut differences and arbitrarily
large generator-wise gaps. Direct exact expansion checked the
two extremes, relation \(A^sF_M-B^rG\) for \(r=s=1\),
and the squarefreeness of \(U^4+U\pm2\), with resultant values
2021 and -2075 in the two cases. The powered gaps were replayed
for \(N=1,2,3\), and the regular-parameter lengths were replayed
by exact lex elimination for \(j=1,2\); the general
multiplicity and properness calculations are by factor
restriction and degree exhaustion. The full inverse-image
principle is inherited; the examples distinguish the two
opposite signs as points in different quartic-pencil fibers.
For a hypothetical singleton with just two possible marks,
whether intermediate terms can eliminate the other while
preserving the entire projective support is still open.

For a specified smooth endpoint carrying an actual equation, the [scheme-theoretic coefficient forcing](plane_root_survival.md) gives a different sufficiently large degree/contact condition ensuring that all of that equation’s constant marks survive in its mate. It cannot establish another mark absent from its own coefficient scheme.
