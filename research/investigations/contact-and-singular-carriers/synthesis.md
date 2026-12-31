# What a pair of equations would have to do

The question is whether two homogeneous forms in four variables can cut out just the smooth quartic \(C=[s^4:s^3t:st^3:t^4]\) over an algebraically closed field of characteristic zero. **The unrestricted question remains open.** This investigation gives proposed obstructions and an equivalent construction problem. [Review scope](verification.md) matters throughout. The arguments below do not use the external computer-assisted exclusion of quintics.

## The common geometric issue

Write \(X=V(F_a,G_b)\), \(a\le b\), and suppose its reduced support is \(C\). The forms are coprime. Every positive-degree factor of either form meets the opposite equation in a nonempty curve, necessarily supported on all of \(C\). Thus an obstruction to **one factor** is useful. The complete intersection is pure and its generic length is \(m=ab/4\). Conversely for a proper pair through \(C\), this generic length exhausts the degree and suffices for sole support.

The difficulty is to realize this equality with the same two polynomials in every chart. A valuation at the generic point can account for all \(m\) there. Its leading units, denominators and gluing can still preclude those polynomials. In the other direction, finding a low-degree form of very high contact leaves a positive residual degree until equality is proved. The most useful comparisons here keep a record of the difference.

## A shared singularity is unavoidable

Suppose one generator is smooth at each point, allowing the choice to vary. Locally the ideal is then \((u,v^m)\). The entire nilpotent filtration is determined by its first line \(\mathcal O(-\ell)\). Adjunction gives
\[
        (m-1)\ell=4(a+b)-14 .
\]
The degree floor from the [carrier exclusions](../../frameworks/carrier-normalization/degree_exclusions.md) gives \(a\ge5\). The first normal sections of both equations must then be nonzero, and each surface is integral. At the zeros of the smaller first section the opposite surface is smooth. These points force a section of the actual Jacobian scheme of \(F\) by \(G\) of length
\[
             W_F=b(a^2-7a/2+4).
\]

Why is this too much? Put \(d=a-1\). Choose three general polars. Two give a complete intersection of degree \(d^2\). In that intersection the third leaves a pure common part of degree \(d^2-L\) and a finite correction. Residual duality identifies the length of the correction with \((4-d)L+2p_a(R)-2\) for the residual curve \(R\) of degree \(L>0\). An Artin reduction in two variables bounds it by \(L^2/d\). A plane section and normalization give \(L\ge d+2g\), where \(g\) is the normalized sectional genus. Consequently
\[
                   W_F\le b(d^2-L)+L^2/d .
\]
The two ends of the interval for \(L\) contradict the required length for the possible degrees, with one small refinement of the same diagram estimate. The [complete argument](polars/01-polars.md) includes the finite contribution even when the polar scheme has a large curve part. The method also gives \(a\le n^2\) for a primitive CI supported on a smooth rational space curve of degree \(n\ge4\).

Thus **some point is singular on both surfaces**. This closes the locally primitive case in the proposed argument. It goes beyond requiring the absence of a single globally smooth carrier. It leaves two different situations.

* If at least one equation has normal order one, the generic algebra is curvilinear. The Jacobian cut for that equation is proper. Precisely at shared points its length loses the [local terms](polars/shared-polar-correction.md) \(\lambda_p\). In the end-marked case of index \(r\) and complementary order \(m/r\) the loss is \((r-1)(m/r-1)\). The general formula measures a derivative image in the saturated algebra. Merely counting shared points cannot recover that length.
* If both orders are at least two, the Jacobian cut contains the curve. The strict transforms and their exceptional intersection supply a different comparison.

The [normalized adjunction calculation](carriers/normalized_contacts.md) explains another way the first situation is constrained. If the order-one carrier has degree \(a\) and its first symbol has \(s\) distinct zeros, then
\[
             g\ge 1+\frac a8(s+2-\ell).
\]
The denominator of the marked contact and the excess multiplicity of transverse conductor branches can use the same local correction. The bound uses a maximum where adding them would count the same quantity twice. For the smaller carrier with a **reduced common** first-symbol divisor, a multiple or unshared zero of its own symbol forces \(b\le4((a-1)^3+4a-7)\). If all its zeros are simple and shared, isolatedness forces normality and the least mate degree is controlled by the local indices. Powers explain why a bound on the least mate must be distinguished from a bound on a particular presentation.

## An index large enough to be seen on one germ

Let \(S\) be an integral degree-\(a\) carrier, regular at the generic point of \(C\), admitting a mate. Work downstairs. Let \(r_p\) be the first positive order with principal symbolic ideal at \(p\), and \(R=\max r_p\). For a degree-minimal solution one may take a smaller carrier admitting no mate of degree \(<a\). The following statement only needs that last condition on \(S\). It allows nonnormality and arbitrary multiplicities of its first-symbol zeros.

For an integral form \(H_d\) through \(C\) of degree \(d<a\), let \(v\) be its order on \(S\) and \(k=ad-4v\). If \(k=0\) there is already a smaller mate. In the other case the [contact theorem](indices/03-contact-index.md) gives
\[
  \frac{(a-d)v}{d}\le
     \max_{p:\,r_p\nmid v}\big(r_p-(v\bmod r_p)\big).
\]
The mechanism is quite local. A principal order translates the symbolic flag. The periodic defects \(w_{i,p}\) in the line degrees are nonnegative and subadditive, and duality pairs complementary indices. The leading coefficient of \(H\) bounds \(\sum_p w_{v,p}\) by \(4k/a\). Its surface contains the **whole** order-\(v\) symbolic multiple. Comparing the genus of this multiple on the two integral surfaces bounds the cumulative defect below by \(4v(a-d)k/(ad)\). Each local cumulative term is at most \((r_p-(v\bmod r_p))w_{v,p}\) and vanishes at periods. The same residual degree occurs on both sides and can now be cancelled.

Counting sections after this contact cutoff, with the [cumulative loss retained](review/indices/cumulative-bound.md), proves
\[
                     \boxed{R>a^2/24\qquad(a\ge5).}
\]
For example, even an arbitrarily large least common multiple from many small periods cannot meet this requirement if every period is \(\le a^2/24\). A large index is necessary, and \(r_p\mid m\) by actual principality at order \(m\). Nothing here prevents a genuinely large index.

There is more structure when the first-symbol divisor of **the smaller equation itself** is reduced. Set \(U=\sum r_p\) over its zeros and \(L=1+U/a^2\). The projection of the actual CI to a line has splitting shifts \(i+j\) in the \(a\)-by-\(b\) rectangle. Projection of its symbolic flag bounds the variance of those shifts by a variance computed from the local periods. [The comparison and recovery argument](indices/04-index-concentration.md) give, with an absolute positive constant,
\[
         L^2(pL+qb-pa)\gg a\qquad(p,q>0\text{ integers},\ qb\ge pa).
\]
At fixed rational ratio, \(U\gg a^{7/3}\). Along any sequence with \(L=o(a)\), all but \(O(L)\) indices equal one value \(r\). An integral form \(H\) of degree \(D=O(L)\) has order at least \(r\) on \(S\), and
\[
           0<aD-4r=O(DL),\qquad H^{m/r}=JG+KF .
\]
The equality is an identity of homogeneous polynomials. The positive remainder in the first expression is essential. [The residual comparison](indices/residual.md) spells out what the identity requires when the order is exact, and [a provisional weighted extension](indices/arbitrary-variance.md) attempts recovery with multiple zeros. A successful obstruction would have to prevent the remaining degree from being carried by genuine residual curves, or force equality in a new contact comparison.

## One geometric construction fails even on a singular carrier

A line-swept factor would prescribe a family of binary forms by restriction of the opposite equation. After a finite cover of the ruling curve, the general line has one or two distinct marks. The two-mark alternative is incompatible with the fixed trisecants and the degrees of the secant map. In the surviving single-section model each restriction is a pure power. If the marked parameter has degree \(r\) on the curve of lines, the carrier has degree \(4r\). Several sheets over a general mark and coincident normal directions are allowed.

The [ruling reduction](scrolls/ruled.md) and [single-section proof](scrolls/all-scrolls.md) compare this pure-power identity on nearby lines. Removing the marked section from the inverse image of \(C\) leaves total residual length \(6r\) at tangencies. Except for a separately treated constant direction, the count forces an excess over twice the derivative order at some tangent. Comparing neighboring sheets there forces too many zeros in the projection to a ruling of the quadric. This excludes **every integral factor swept by lines in the given embedding**, even when singular along \(C\). It does not eliminate abstractly ruled surfaces embedded with other fiber degrees.

The construction attempt also separates a general issue. [Root descent](scrolls/root-descent.md) bounds a homogeneous lifting obstruction by the conductor order left after taking the marked zeros into account. [Ambient normal order](carriers/ambient_normal_order.md) shows that at fixed carrier degree the largest achievable ambient order of \(G+AF\) differs from \(\lfloor\min(q_{\rm val},b/3)\rfloor\) by a bounded amount depending on that degree. Here \(q_{\rm val}\) compares the divisors of the actual mate and the marked ideal on a common principalization. The result does not give a bound uniform in the carrier degree.

## If both surfaces are singular along the entire curve

Blow up \(C\), with exceptional product \(E\). Consider first the **whole scheme cut** on \(E\) of the individual strict transforms. If it is integral of type \((d,e)\), [R-0153](../../results/integral_exceptional_cut.md) gives equal orders \(e\), and the strict intersection has cycle \(n[D]\) with \(n=ab/(4e)-e\). Locally one equation and the \(n\)-th power of the exceptional parameter generate the strict intersection. The two restrictions are the equation of \(D\) times base multipliers with no common zero.

Simple moving zeros produce chains of negative cycles. A smooth divisor of the specified class in the blowup has finite room for those chains after the classes from the ambient space are removed. [Strict rank](exceptional/strict_rank.md) forces \(a<b\) and a positive-dimensional singular locus of the smaller strict surface at a multiplier zero, with a singular curve away from the original quartic. Varying the larger equation alone is inadequate. The contracted [moving fibers](carriers/moving-index.md) can already supply the full normalized period.

A different strict-rank application does not require integral whole cut.
Suppose the full generic ordinary normal initial ideal is a binary CI of
coprime **forms** of degrees \(2\le e<s\), and the actual degree-\(e\)
first kernel in \(\operatorname{Sym}^e N_C^*\) is a line subbundle.
[R-0093](../../results/local_exact_order_normal_flatness.md) supplies
fiberwise coprime initial generators; the root is reduced (possibly
reducible) by the root obstructions used in the
[extended strict-rank argument](exceptional/strict_rank.md#a-broader-application-to-saturated-first-relations).
Local lifting and division give \((h,t^{s-e})\) along the full root,
and both displayed orders equal \(e\). The rank comparison again forces
\(a<b\) and a positive-dimensional singular locus of the smaller strict
carrier through a multiplier zero, with a singular curve downstairs
distinct from \(C\). This is an independently locally reviewed investigation
deduction, not a cataloged Result; see the [review](review/strict/review.md).
The separate signature bound, repeated multiplier and singular-cut
conclusions in the next paragraph require their own additional hypotheses.
An arbitrary exceptional union or nonreduced cut does not satisfy either
application merely by having the same cycle.

The [meromorphic comparison](exceptional/meromorphic-splitting.md) varies the smaller equation while tracking the possible loss along singular curves. The [signature estimate](exceptional/collar-signature.md) saves enough to force \(3e\le a<19e\) and a repeated root of the smaller multiplier. [Strict adjunction](exceptional/strict_adjunction.md), [the polar estimate](exceptional/strict_polars.md) and [the smooth-cut argument](exceptional/smooth-cut.md) also force \(D\) to be singular. The last step uses plane monodromy in the remaining numerical case. These deductions require both orders at least two and integrality of the full cut. A generically integral cut with additional points, a union of sections and vertical fibers, or a nonreduced cut need their own analysis.

For **equal degrees** a separate [derivative argument](review/strict/horizontal_derivatives.md) applies when the minimum normal order is \(e\ge2\), \(a\le4e\), and the full generic ordinary initial ideal is a binary CI of coprime forms of degrees \(e,e+n\), \(e(e+n)=a^2/4\). Divide both equations by the common order on the blowup. Either some repeated horizontal component is generically singular on every pencil member, or at a repeated common multiplier fiber both next normal coefficients vanish at least twice at the same attachment, including identically zero coefficients. This allows ramification and collisions. It locates the obstruction to extending the rank count. The generic initial-CI condition is a real restriction.

## An exact construction problem on the space of planes

Let \(Z\) parametrize a plane and one of its intersections with \(C\), let \(D\) mark tangencies, and put \(\sigma=a+b-4\ge0\). For \(4\mid ab\) the [potential theorem](projection/hyperplane-potential.md) asks for a nonzero homogeneous function \(U\) of degree \(\sigma\), regular on \(Z\setminus D\), with trace zero over planes. Differentiate in the plane coefficients while moving the chosen simple root. The criterion is
\[
        F_a(\partial)U=G_b(\partial)U=0,\qquad \gcd(F_a,G_b)=1 .
\]
It is equivalent to existence of the given pair with sole support, and the full annihilator is then \((F,G)\). The least allowed order measures the last nonzero nilpotent power. [Special pencils](projection/pencil-order.md) see the value of the corresponding saturated top tensor at a contact. The method applies to both generic embedding dimensions. It does not supply the required coprime operators. A regular degree-eight potential can even have [twenty sextic annihilators all divisible by a cubic](review/projection/top-derivative.md#a-potential-with-twenty-sextic-annihilators-sharing-a-cubic).

## A test where the descriptions meet

For two sextics the [established reduction](../../arguments/carriers/sextic_pair_reduction.md) forces generic algebra \(k(C)[v]/(v^9)\), first quotient \(\mathcal O(-\ell)\), \(5\le\ell\le7\), and \(D_8=2D_4,\ 2D_2\le D_4\). The \(D_i\) are the actual divisors of multiplication into the saturated layers.

| Row | What the investigation finds |
| --- | --- |
| \(\ell=5\) | [The common divisor on the quadric and the vertical lower bound](sextics/more-sextic-exclusions.md) are incompatible, even for positive \(D_2\). |
| \(\ell=6,\ D_2=0\) | [Fifth-order compatibility](sextics/sextic-principal-parts.md) forces a contradiction on both triple charts. This covers the general normal Du Val pencil sector in the cited reduction. |
| \(\ell=7\) | The two coordinate axes fail [the extremal test](sextics/weights/axis-endpoint.md). In the open orbit the actual triple determines rational coefficients and the [weighted functional](sextics/weights/fixed-direction.md) must satisfy incompatible homogeneous equations. The finite ranks used there were independently reproduced at another prime. |
| \(\ell=6,\ D_2>0\) | **Open.** The direction has degree one and avoids the two forbidden endpoint incidences. The possibilities have \(\deg D_2=1,2,3\). |

Thus a sextic pair would have to live on one moving row. In the [continuation calculation](sextics/moving/continuation.md) the 360-dimensional space of regular trace-free potentials is represented by the two-triangle coefficients. The first-direction constraint leaves 50 unknown coefficients subject to 66 equations. A nonzero maximal minor rules out the general direction. A special direction can lose rank in reduction. The actual top polynomial must be a fourth power times a square, and the next two coefficients must satisfy a common quadratic identity. Imposing all these requirements over the rank-drop locus remains unfinished.

## What would change the answer

1. **On a generically regular smaller carrier**, determine whether the residual of the recovered low-degree form can support the coefficient of the actual power identity. The local period and its conductor correction can now be read against that same residual. In the absence of index concentration, the missing ingredient is a comparison that controls several genuinely large local contributions simultaneously.
2. **For two generically singular equations**, compare the derivative orders at a multiple attachment with the conductor of the nonisolated singular curve through it. A method retaining negative cycles in that situation could reach cases beyond the integral-cut calculation. It must also allow initial ideals with more than two generators.
3. **For a direct construction**, the most economical positive certificate remains a coprime pair of annihilators of the prescribed degree sum. The moving sextic row is a concrete place to compare its equations with true higher graph coefficients. Any successful candidate must pass the global apolar test. Even a complete exclusion at \((6,6)\) would leave arbitrary degrees open.

The common lesson is that high contact, a large period and an abundant kernel are compatible with missing the global equations. The improvements here come from comparing two quantities that the same equations have to realize, with the finite errors retained. The remaining work is to make such a comparison decisive in the presence of repeated singularities or to realize it by an actual construction.
