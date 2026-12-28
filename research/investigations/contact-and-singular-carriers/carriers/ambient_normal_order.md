# How much ambient normal order can the actual mate acquire?

**Provisional theorem with proof, for independent review.** The reference
checkout is STCI main 1132587e7c8522d30556664d9b88dfd2c5e3aec1.
The inputs are the first-blowup comparison and classical geometry of
proper direct images and powers of ideals. This proof does not use the
new polar linkage bound or the primitive exclusion.

## 1. Statement for actual global equations

Let \(k\) be algebraically closed of characteristic zero and
\(C=[s^4:s^3t:st^3:t^4]\subset\mathbf P^3\). Let \(F\) be integral
of degree \(a\), and let \(G\) be a homogeneous form of degree \(b\)
cutting out \(C\) set-theoretically on \(S=V(F)\). The carrier may
be singular generically along \(C\). Set \(I=\mathcal I_{C/S}\),
\(\mathcal P=\mathcal I_{C/\mathbf P^3}\), \(p=\operatorname{ord}_C F\),
and \(m=ab/4\). Define
\[
 q_{\rm amb}(F,G)=\max\{q\ge0:\ G+AF\in H^0(\mathbf P^3,\mathcal P^q(b))
              \text{ for some homogeneous }A\text{ of degree }b-a\},
\]
taking only \(A=0\) for a negative degree. The pair after this
replacement generates exactly the same homogeneous ideal as before.

Choose a smooth projective model \(\pi:Y\to S\) resolving the
normalization and principalizing \(I\). Write
\[
 I\mathcal O_Y=\mathcal O_Y(-D),\qquad
 D=\sum_i e_i\Gamma_i+\sum_j z_j E_j,\qquad
 \operatorname{div}_Y(G)=\sum_i n_i\Gamma_i+\sum_j g_j E_j .
\]
The \(\Gamma_i\) map onto \(C\), the \(E_j\) map to points of \(C\),
and all displayed coefficients are positive integers. Only components
of \(D\) are listed. Sole support gives precisely the same set of
components in both divisors. In these formulas \(G\) denotes the
pulled-back section, with its local equations in downstairs frames.
Set
\[
 q_{\rm val}=\min\!\left(\min_i\frac{n_i}{e_i},
                            \min_j\frac{g_j}{z_j}\right),\qquad
 \sigma=\min\{q_{\rm val},b/3\}.
\]
An empty minimum is \(+\infty\). The first minimum is independent of
the principalizing model, since it is the supremum of the rational
numbers \(t\) for which
\(\operatorname{div}_Y(G)-tD\ge0\). Pullback and pushing down on a
common resolution preserve this condition.

**Theorem.** For every fixed \(a\) there is a finite integer \(K_a\)
depending only on \(a\) and this embedding such that
\[
 \boxed{\lfloor\sigma\rfloor-K_a\le q_{\rm amb}(F,G)
                                      \le\lfloor\sigma\rfloor.} \tag{1}
\]
There is also a \(c_a>0\), uniform over all these pairs, with
\[
 \boxed{c_a\min_i n_i\le\sigma\le\min_i n_i.}                   \tag{2}
\]
The coefficients in these bounds need not be effective from the proof.
For a fixed carrier a resolution computes the rational ratios in
\(q_{\rm val}\).

Suppose \(S\) is regular at the generic point of \(C\). There is one
inverse curve, \(e_1=1,\ n_1=m\). Write the numerical pullback of
that curve on the finite normalization as
\(\Gamma_1+\sum_j r_j E_j\). Then
\[
 q_{\rm val}=m\theta(S),\qquad
 \theta(S)=\min(1,\min_j r_j/z_j)>0.
\]
For fixed \(a\) only finitely many values of \(\theta(S)\) occur.
In particular, for any actual sequence with \(a\) fixed, the larger
degree \(b\) unbounded and the smaller symbol nonzero, one has
\[
 q_{\rm amb}(F,G)=b\min\{a\theta(S)/4,1/3\}+O_a(1).
\]
Beyond a degree depending only on \(a\), the entire zero divisor of
the smaller first symbol is common to the two equations, **with
multiplicity**, since a replacement of \(G\) can have order at least
two. If the common first-symbol divisor falls short anywhere, \(b\)
is therefore bounded in terms of \(a\) alone. This conclusion places
no bound on the multiplicities of the common divisor elsewhere.

When there is one inverse curve of residue degree \(f\), possibly on
a generically singular surface, the same conclusion about a finite
set of positive rational slopes holds using \(n_1=m/f\) and \(e_1\)
in the formula for \(q_{\rm val}\). For several inverse curves,
bounded \(q_{\rm amb}\) and unbounded \(b\) force at least one
bounded branch order \(n_i\) by (2). That conclusion concerns the
minimum and does not specify a branch uniformly over different carriers.

These are statements about the best representative of a given
homogeneous mate. They do not construct a mate from the numerical
data, bound the least mate degree in general, or make any assertion
about lifting a section that does not already descend to \(S\).

## 2. The two upper bounds and the global lifting step

The coefficientwise inequality
\(\operatorname{div}_Y(G)\ge qD\) for an ambient representative
of order \(q\) is the branchwise first-blowup argument N3 in
[the numerical pullback proof](https://github.com/markluxton1/STCI/blob/1132587e7c8522d30556664d9b88dfd2c5e3aec1/research/arguments/carriers/numerical_surface_pullback.md#branch-valuations-and-the-actual-first-blowup).
Indeed any representative pulls back to the same section on \(Y\).
The second upper bound comes from the smooth quadric \(Q\) with
\(C\) of class \((1,3)\). The representative cannot be divisible
by \(Q\), since then \(S\cap Q\) would have reduced support \(C\).
Its class \((a,a)\) on \(Q\) cannot be a multiple of \((1,3)\).
The nonzero restriction of a degree-\(b\) representative of order
\(q\) therefore leaves an effective divisor of class
\((b-q,b-3q)\) on \(Q\). Hence \(3q\le b\).

For any \(q\ge1\) the ambient restriction sequence is
\[
 0\longrightarrow \mathcal P^{\max(0,q-p)}(b-a)
    \xrightarrow{\cdot F}\mathcal P^q(b)
    \longrightarrow I^q(b)\longrightarrow0 .                 \tag{3}
\]
At a point of \(C\), the graded ring of the ambient marked ideal
is a polynomial ring over the local ring of \(C\). It is a domain.
The initial form of \(F\) in order \(p\) is nonzero as a local
section there, even at a point where its coefficients vanish in the
residue field. Orders add in this graded domain, proving the colon
used in (3). Outside \(C\) there is no colon condition.

The quadric gives
\[
 0\to\mathcal P^{j-1}(v-2)\xrightarrow{\cdot Q}
      \mathcal P^j(v)\to \mathcal O_Q(v-j,v-3j)\to0
 \quad(j\ge1).
\]
Induction and cohomology on \(\mathbf P^1\times\mathbf P^1\)
give \(H^1(\mathcal P^j(v))=0\) for \(v\ge3j-1\).
Consequently \(G|_S\in H^0(I^q(b))\) gives a global homogeneous
representative of order \(q\) whenever
\(b-a\ge 3\max(0,q-p)-1\). For \(q\le p\) there is no degree
condition since line bundles on \(\mathbf P^3\) have no first
cohomology. If \(3q\le b\), reducing \(q\) by at most \(a\)
and taking zero if necessary always suffices for this lifting step.
The difference of the lift from \(G\) vanishes on the integral
hypersurface, hence is a global polynomial multiple of \(F\).

## 3. From resolved divisibility to ordinary powers

We prove the bounded loss uniformly in the carrier, including
nonnormal carriers. The needed assertion is
\[
 \boxed{\ \mathcal O_S\ \cap\
    \pi_*\mathcal O_Y(-jD)\ \subseteq\
                I^{\max(0,j-B_a)}\quad(j\ge0).\ }             \tag{4}
\]
Take the intersection inside \(\pi_*\mathcal O_Y\). For an individual
carrier this is the usual bounded difference between powers and
their integral closures. The proof below also explains why the
bound can be taken uniformly as \(S\) varies with \(a\) fixed.

First work on the affine chart \(x_0\ne0\) or \(x_3\ne0\) on \(S\),
with coordinate ring \(A\). These two charts cover \(C\), and in
each one \(I=(u,v)\) since the quartic is a graph over its parameter.
For example on \(x_0=1\) one can use \(x_2-x_1^3,x_3-x_1^4\).
Write \(Y_A\) for the preimage of this chart. The two generators
give a morphism
\[
 \gamma:Y_A\longrightarrow\mathbf P^1_A,\qquad
 \gamma^*\mathcal O(1)=\mathcal O_{Y_A}(-D).
\]
It is proper by properness over \(A\) and separation of the target.
Set \(M=\gamma_*\mathcal O_{Y_A}\) and
\(A'=\Gamma(Y_A,\mathcal O_{Y_A})\). The former is coherent and
the latter is a finite \(A\)-module containing \(A\) by birationality.
See [proper direct images](https://stacks.math.columbia.edu/tag/02O3).

Choose a quotient \(\mathcal O(-c)^{N}\twoheadrightarrow M\)
with \(c\ge0\), and a quotient \(\mathcal O(-e)^{N'}\)
onto its kernel. Such presentations exist by
[coherent sheaves on projective space](https://stacks.math.columbia.edu/tag/01YR).
For \(j\ge\max(c,e)\) the kernel twisted by \(j\) has no first
cohomology since it is a quotient of \(\mathcal O(j-e)^{N'}\)
and a relative projective line over an affine base has no second
cohomology. Taking global sections, then using projection formula,
expresses every section of \(\mathcal O_{Y_A}(-jD)\) as a sum of
degree-\((j-c)\) products in \(u,v\) times sections of
\(\mathcal O_{Y_A}(-cD)\). In the ring \(A'\) this gives
\[
 \Gamma(Y_A,\mathcal O(-jD))\subset I^{j-c}A'.
\]
The [Artin–Rees lemma](https://stacks.math.columbia.edu/tag/00IN)
on \(A\subset A'\) gives some \(c'\) such that
\(A\cap I^{j-c}A'\subseteq I^{j-c-c'}A\) when \(j\ge c+c'\).
This proves (4) on the chart for \(B_a\ge\max(e,c+c')\) for a
single carrier. Crucially the last intersection accounts for the
possible failure of normality of \(A\).

## 4. Uniformity as the carrier varies

We supply details because a fixed-ring Artin–Rees theorem alone gives
no uniformity over varying equations.

Consider the finite type parameter space over \(\mathbf Q\) of
geometrically integral degree-\(a\) hypersurfaces containing the fixed
quartic. The conditions are given by a linear system and deletion of
the closed images of products of lower-degree forms. It is enough
to construct uniform bounds over a dense open in each irreducible
closed subfamily, allowing a finite extension of its generic field
and a finite surjective cover after shrinking. Noetherian induction
then gives a finite list of bounds. All conclusions are checked on
geometric fibers, so such a cover does not restrict the pairs.

Over a geometric generic point blow up \(I\) and resolve that
projective surface, resolving the marked divisor as well. This gives
a smooth projective \(Y\), birational over \(S\), and the divisor
\(D\) above. Surface resolution suffices, since the ideal is invertible
after its blowup. See [resolution of surfaces](https://stacks.math.columbia.edu/tag/0ADX).
All equations, components of \(D\), and their finite presentation data
are defined over some finite extension of the generic field. Spread
them over a dense open on a finite cover as above. Shrinking preserves
smooth geometrically integral fibers of \(Y\) and the labeled curves,
properness, and birationality. More explicitly, use projective
presentations for \(Y\) and the curves, keep the isomorphism over a
dense open in \(S\) meeting every fiber, and discard the images of
the closed bad loci for smoothness, for the invertible ideal identity
and for the chosen normal crossings description. These loci miss
the generic fiber. Equality of the image of the pulled-back generators
with \(\mathcal O(-D)\) spreads by their factorizations and the
surjectivity of the divided generators. The latter remains a
surjection on every fiber. Intersection numbers and mapping degrees
on the labeled curves are constant after shrinking, for instance by
flatness and constancy of the Hilbert polynomials with the relevant
line bundles. Thus a curve component maps onto \(C\) or to a point
as on the generic fiber. The coefficients \(e_i,z_j\) and the
intersection matrices are fixed. This argument needs no assumption
that the set of carriers admitting a mate is constructible.

For clarity, work over one of these integral affine parameter opens
\(T\), shrinking further when necessary. Use the same letters
\(A,Y_A,\gamma,M,A'\) for the objects over \(T\) on one affine chart.
They can be taken flat over \(T\) by
[generic flatness](https://stacks.math.columbia.edu/tag/0529).
The formation of \(M\) and \(A'\) commutes with passage to every
geometric fiber after shrinking. Here is one direct verification.
Use the two standard affine opens on \(\mathbf P^1_A\), and use the
affine base for \(A'\). On each preimage a finite affine Čech cover
computes cohomology since the schemes are separated. The terms are
flat over \(T\) since the source is flat over \(T\). The finitely
many cohomology modules are finite over their respective affine
base rings by properness. Shrink using generic flatness so these
modules are flat over \(T\) as well. A bounded complex of flat
modules with flat cohomology commutes in cohomology with arbitrary
base change, by descending induction on cycles and boundaries.
The affine Čech cover base changes to the corresponding affine cover
of each geometric fiber. This proves the assertion, including the
identifications of the maps of structure sheaves. The two quotient
presentations of \(M\) used in §3 therefore give the same \(c,e\)
on the fibers. Flatness of \(M\) over \(T\) preserves the exact
sequence defining the kernel.

Finally, put \(P=A'/A\). Shrink so \(P\) and
\(\operatorname{gr}_I P\) are flat over \(T\). The latter is a
finite module over the finite type algebra
\(\operatorname{gr}_I A\), so this is one application of generic
flatness for all powers at once. Each \(P/I^jP\) is then flat over
\(T\) by its finite filtration. For every geometric fiber \(t\),
\[
 (A_t\cap I_t^j A'_t)\ \subseteq\ I_t^{j-c'}A_t
 \qquad(j\ge c')
\]
with the same ordinary Artin–Rees constant \(c'\) as on the total
chart. Indeed the kernel of \(A\to A'/I^j A'\) is
\(A\cap I^j A'\), and its cokernel is \(P/I^jP\).
Flatness of the cokernel shows the specialized kernel is the image
of the specialization of the old kernel, by splitting into the two
short exact sequences through the image. Flatness of \(P\) preserves
the inclusion \(A_t\subset A'_t\). This proves the uniform assertion.
The two affine charts cover every mark, completing (4).

Now take \(j=\lfloor q_{\rm val}\rfloor\). The pulled-back divisor of
\(G\) dominates \(jD\), so (4) puts its actual restriction in the
ordinary ideal power with a loss at most \(B_a\). Cap the desired
order by \(\lfloor b/3\rfloor\), and apply (3) at a loss of at most
\(a\) further steps. Thus \(K_a=B_a+a\) works in (1).


## 5. Branch orders and positivity of the slopes

On a principalizing model from §4 let \(M=(-E_j E_l)_{j,l}\) and
\(v_i=(\Gamma_i E_j)_j\). The matrix \(M\) is positive definite by
factorization through the finite normalization and negative definiteness
of its exceptional intersection form. Its inverse is nonnegative,
strictly positive on each connected block. Intersecting the actual
divisor of \(G\) with \(E_j\) gives
\[
 (g_j)_j=\sum_i n_i M^{-1}v_i .                                \tag{5}
\]
Every row on the right has a positive coefficient. Otherwise the
corresponding exceptional curve would have \(g_j=0\), impossible
since \(G\) vanishes at its image. Equivalently every relevant
exceptional block meets a horizontal branch. This deduction does
use the actual mate.

For each of the finitely many resolution data sets in §4, let \(c\)
be the minimum of the numbers \(1/e_i\) and the nonzero row sums
of the matrix with entries \((M^{-1}v_i)_j/z_j\). Thus \(c>0\)
and \(q_{\rm val}\ge c\min_i n_i\) for the fibers admitting a mate.
Writing \(f_i=\deg(\Gamma_i\to C)\), projection of the divisor
gives \(\sum_i f_i n_i=ab/4\). Hence \(b/3\ge(4/(3a))\min_i n_i\).
Taking the minimum with \(4/(3a)\) and over the finite list proves
the lower bound in (2). Its upper bound follows by using an \(i\)
of minimal \(n_i\) and \(e_i\ge1\). For a single branch, (5)
identifies \(g_j/n_1\) with the numerical pullback coefficients
\(r_j\). The asserted finiteness and the formulas for a single branch
follow. For a generically regular carrier write the scalar first
symbols as \(f,g\) in their common saturated line. A representative
of order at least two satisfies \(g+(A|_C)f=0\).
Thus \(\operatorname{div}\gcd(f,g)=\operatorname{div}(f)\),
with the same convention when \(g=0\).

A numerical check links the ratio in (1) with the first-symbol
degree. For a generically regular carrier put \(h_j=-D E_j\),
nonnegative by relative generation of \(\mathcal O_Y(-D)\).
The vertical coefficients of the exceptional section in the blowup
of \(\mathbf P^3\) along \(C\) give
\(\sum_j z_j h_j=4a-14+\ell\), the degree of the scalar first
symbol. Indeed each fiber over a zero of this symbol occurs in the
exceptional section with its order there. On \(Y\) the components
over that fiber push down with degrees \(h_j\) since the exceptional
normal bundle restricts to \(\mathcal O(-1)\) on the fiber.
Also \(D\Gamma_1=\ell\) by the free first conormal quotient, whereas
\(D(\Gamma_1+\sum_j r_j E_j)=16/a\) by numerical pullback.
Consequently
\[
 \theta(S)\le\frac{\ell-16/a}{4a-14+\ell}
 \quad\text{when }4a-14+\ell>0.
\]
This is just the weighted average of the vertical ratios. The minimum
can be stricter. See the first-graph identities N6–N7 in the source in §2.

## 6. For a fixed pair, powers have an eventually periodic bounded error

The proof of (1) applies to each actual mate separately. The next
claim concerns only the sequence of powers of a single one. There
exists a bounded sequence of nonnegative integers \(e(k)\), eventually
periodic, with
\[
 q_{\rm amb}(F,G^k)=\lfloor k\sigma\rfloor-e(k)\qquad (k\ge1). \tag{6}
\]
In particular it is the actual best homogeneous representatives of
these powers that have limiting order \(\sigma\) per power.

First, the homogeneous powers of the ideal \(P\) of \(C\) in the
polynomial ring are saturated. For completeness take any degree \(v\)
form vanishing to sheaf order \(j\ge1\). If \(v<3j\), its restriction
to \(Q\) vanishes and after division by the quadric its order is at
least \(j-1\). Otherwise the restriction, divided by the section
of \(jC\) on \(Q\), lies in \(H^0(\mathcal O_Q(v-j,v-3j))\).
The restrictions of cubics in \(P\), divided by the equation of \(C\)
on \(Q\), span \(H^0(\mathcal O_Q(2,0))\), by the quadric sequence
with \(j=1\). Products of \(j\) of them span the sections of
\(\mathcal O_Q(2j,0)\). Multiplying by restrictions of forms of
degree \(v-3j\) spans the required space, by monomials on the two
factors and surjectivity of ambient restriction to \(Q\).
Subtract such a product sum and divide the remainder by the quadric.
Induction gives membership in \(P^j\), including the case \(v<3j\).
Conversely homogeneous ideal powers always impose the indicated sheaf
order. This proves the stated equality for all degrees.

Write \(A_0=k[x_0,x_1,x_2,x_3]/(F)\), \(J=PA_0\), \(g\) the class
of \(G\), and \(\mathcal R=A_0[JT]\subset A_0[T]\) its Rees algebra.
The saturation proved above gives
\[
 q_{\rm amb}(F,G^k)=\max\{j:g^k\in J^j\}.
\]
Indeed membership lifts to a homogeneous element of \(P^j\) in the
same degree, and its difference from \(G^k\) is a homogeneous multiple
of \(F\). Equation (1) already bounds \(e(k)\) between zero and \(K_a\)
since \(\sigma\) scales by \(k\).

Choose \(L>0\) with \(L\sigma\) integral. The element
\(X=g^L T^{L\sigma}\) of the fraction field of \(\mathcal R\) is
integral over \(\mathcal R\). To see it, take a nonzero \(c\in J^{K_a}\).
The bounded-error assertion gives \(cX^j\in\mathcal R\) for all
\(j\ge0\). Hence \(\mathcal R[X]\subset c^{-1}\mathcal R\)
is a finite module by Noetherianity, proving integrality.
This also identifies the limiting rational order with the usual
asymptotic Samuel function for this ideal and element.

For \(0\le r<L\) and \(0\le d\le K_a\), put
\(y=g^r T^{\lfloor r\sigma\rfloor-d}\), allowing a negative exponent
in the fraction field. For \(k=Lj+r\) sufficiently large the inequality
\(e(k)\le d\) is equivalent to \(yX^j\in\mathcal R\).
The sequence of the classes of these elements in the finite module
\[
 (\mathcal R+y\mathcal R[X])/\mathcal R
\]
satisfies a monic linear recurrence over \(\mathcal R\), by an integral
equation for \(X\). No multiplication by \(X\) on the quotient module
is needed.

For such a recurrence in a finite module over a Noetherian
\(\mathbf Q\)-algebra the set of zero indices is eventually periodic.
Here is a reduction to the field case of
[Skolem–Mahler–Lech, e.g. Theorem 5.1 in Adamczewski–Bell](https://adamczewski.perso.math.cnrs.fr/Chapter25.pdf#page=18).
Take a finite prime filtration. In the outer quotient \(R/\mathfrak p\),
pass to its fraction field and apply the field theorem. On each infinite
arithmetic progression of zero indices for that quotient, the restricted
sequence lies in the preceding submodule and again satisfies a monic
linear recurrence by Cayley–Hamilton on the power of the companion
matrix. Induct on the filtration. The finitely many exceptional indices
do not affect eventual periodicity. Applying this to the finitely
many \(r,d\) proves (6). Neither the onset nor the period in (6)
is claimed to be uniform as the pair varies.

## 7. Interpretation and scope of the literature comparison

The underlying fixed-ring themes are the asymptotic Samuel function,
Rees valuations and comparison of integral closures with ordinary powers.
The geometry here uses the smaller carrier ideal \(I_{C/S}\). The
ambient full CI ideal has different Rees valuations. The uniform
symbolic topology problem discussed by
[Huneke–Katz, Question 1.1](https://link.springer.com/article/10.1007/s40306-024-00526-8)
fixes a ring and varies primes. Our argument holds the embedding and
carrier degree fixed, varies the hypersurface, and uses actual
pullback divisors plus two-generator charts. It does not assume a
general symbolic containment theorem for nonnormal rings.
The regularity slope in §2 is also compatible with the classical
[linear bound for powers of homogeneous ideals](https://www.cambridge.org/core/journals/compositio-mathematica/article/asymptotic-behaviour-of-the-castelnuovomumford-regularity/7E2D2E8E560B9815DC41F9379D70CD4D).
Here the quadric sequence supplies the degree threshold directly.

A high-order representative is compatible with a very long CI on a
fixed carrier. Once one actual mate exists its powers already give
unbounded mate degrees. Neither (1) nor (6) turns a generic valuation
test into exact membership at the endpoint \(\lfloor\sigma\rfloor\),
and the finite set of slopes is not a finite list of possible mate
degrees.
