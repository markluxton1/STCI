# Sextic pairs: curvilinear profiles, nonreduced defects, and index-nine geometry

For fixed \(C_0=[s^4:s^3t:st^3:t^4]\), in characteristic zero or \(p\ge7\), consider any proper sextic pair \(V(F_6,G_6)\) with reduced support \(C_0\), **without** assuming integral/normal equations or prescribed initial symbols. The reductions below apply to every such pair but do not exclude them all. In characteristic zero, the separate [ADE carrier reduction](sextic_ade_reduction.md#sextic-pairs-with-an-ade-pencil-carrier) gives \(L=\mathcal O(-6)\), \(D_2=0\) for a general pencil carrier with only rational double points. These deductions alone leave the non-ADE and primitive-triple cases.

## Which sextic question is being tested

Here both degrees are six. The [incidence comparison](sextic_incidence.md)
ties the saturated layers to the residual gcd bound of ten, the separate
mixed-order and ADE hypotheses, and the provisional moving-direction and
trace tests. Neither an all-mate exclusion for a fixed sextic nor the
impurity of a full torus limit decides this incidence.

## Why every pair is generically curvilinear

Put \(q=x_0x_3-x_1x_2\). The containing smooth quadric \(Q=V(q)\)
cannot divide either equation:
the other equation would restrict to a divisor of class \((6,6)\)
supported on the unbalanced \((1,3)\) curve. For either sextic of generic
normal order \(r\), its nonzero restriction to \(Q\) contains the curve
equation to at least power \(r\). The residual class has second component
at most \(6-3r\), so \(r\le2\). Equality of ambient normal order and
restricted multiplicity is not required here.

The [graph bound](../residuals/blowup_residual_geometry.md#5-integer-strengthening-usefulness-region-and-exact-limitations)
excludes orders \((2,2)\): its value
\(K=16(12+12)-7\cdot36-28\cdot4=20\) gives residual degree
\(\delta\ge4\). Its proof applies in odd characteristic with the
balanced normal bundle. Thus at least one equation has generic normal
order one. The generic transverse algebra is consequently
\(k(C_0)[v]/(v^9)\), because \(ab=36=4\cdot9\).

For characteristic-zero exact orders \((1,2)\), the [exceptional order reduction](sextic_exceptional_order_histories.md) excludes the axis and degree-five defects from actual pairs in this order stratum. The degree-five example below remains a genuine triple-level possibility, not an actual mixed-order lift.

## The complete necessary divisor profile

Apply the saturated filtration and actual perfect multiplication pairings
in [the curvilinear filtration proof](../normal-geometry/curvilinear_genus_and_defects.md).
For the successive line-bundle quotients of that filtration, write
\(E_i=L^i(D_i)\), \(0\le i\le8\), with
\(D_0=D_1=0\). Adjunction and the conormal quotient give
\[
 E_8=\mathcal O_{\mathbf P^1}(-34),\qquad
 \mathcal O(-7)^2\twoheadrightarrow L.
\]
If \(L=\mathcal O(-l)\), then \(l\le7\), while
\(\deg D_8=8l-34\ge0\). Hence \(l\in\{5,6,7\}\).
The actual self-pairing \(E_4^{\otimes2}\simeq E_8\) gives
\(D_8=2T\) as divisors, where \(T=D_4\). With \(A=D_2,B=D_3\),
the entire sequence must be
\[
 (D_0,\ldots,D_8)=(0,0,A,B,T,2T-B,2T-A,2T,2T).
\]
All its effectivity and superadditivity conditions are equivalent to
\[
 \boxed{0\le A\le B\le T,\qquad 2A\le T,\qquad A+2B\le2T.}
\]
These are coefficientwise divisor inequalities, not only degree bounds.
Completeness follows by checking the unordered pairs \(i,j\ge2\) with
\(i+j\le8\); pairs involving index one give monotonicity, and the
remaining pairs give exactly the displayed conditions or complementary
equalities.

The [pointwise torsion identity](../normal-geometry/curvilinear_genus_and_defects.md#5-complete-intersection-duality-fixes-a-top-divisor)
therefore gives the following necessary
rows for the **ordinary** nilradical filtration:

| First quotient \(L\) | \(\deg T\) | Total ordinary-layer torsion length |
|---|---:|---:|
| \(\mathcal O(-5)\) | 3 | 27 |
| \(\mathcal O(-6)\) | 7 | 63 |
| \(\mathcal O(-7)\) | 11 | 99 |

More precisely, if \(B_j\) is the divisor of local torsion lengths in
\(J^j/J^{j+1}\), where \(J\) is the nilradical of \(\mathcal O_Z\),
then \(\sum_j B_j=9T\) as effective divisors. The support
of \(T\) is exactly where the thickening is not locally contained in a
smooth surface along \(C_0\). Indeed locally primitive structure has
all multiplication divisors zero; conversely \(D_8=0\) forces every
\(D_i=0\), and a lift of a generator of \(L\) then generates the
nilradical by descending the saturated flag. In particular every candidate
has a nonempty finite nonprimitive locus, although its generic transverse
algebra is curvilinear. The number of its distinct points is at most
\(\deg T\) in the corresponding row.

For the relative comparison of normal equations, the [length-nine restriction](../../results/small_length_relative_equation_defect.md#transverse-specialization-and-projective-scope) leaves only \(d_1:E_1^{2,4}\to Q_5\), supported on \(D_2=A\). At a point where \(A=0\) the quadratic coefficient of a normal parameter transverse to \(L\) is regular. Subtracting that multiple of the square of a generator of \(L\) lifts the parameter to generic order three. Thus the relative equation defect vanishes there, including everywhere in the characteristic-zero general-ADE-carrier case. The ordinary-layer torsion can still have divisor \(9T\).

In characteristic zero, at a common triple point where a tangent cubic is smooth in the direction of \(C_0\), contact two gives \((A_p,B_p,T_p)=(1,1,2)\) and a relative equation defect of length one. A flex gives \((0,2,2)\) and zero defect. Each uses two units of \(T\), so the three rows allow at most one, three or five such points in total, respectively. As \(\deg T\) is odd in every row, some nonprimitive point lies outside this tangent-pencil criterion. [Tangent-pencil proof and local Cartier indices](../../results/triple_point_tangent_pencil_defect.md#cartier-index-and-saturated-layers)

This uses the characteristic-free Frobenius-functional and lattice proofs;
it does not divide by nine or assume the ordinary layers are locally free.
Independent reconstruction checked the all-pair order reduction, the
odd-characteristic graph input, the complete divisor inequalities and
pointwise torsion identity. No degree enumeration or incidence computation
was performed. These three rows do not classify actual embedded structures:
divisor realizability, homogeneous equation lifts and sole support still
have to be established or excluded. In particular the unrestricted
\((6,6)\) question remains open.

### The normal profile from cuts by powers of the occupied quadric

Stay in characteristic zero. The equation \(q\) of the containing quadric
has order one in the length-nine generic algebra of a hypothetical
sole-support pair, by the [sextic quadric theorem](../../results/sextic_single_spectral_quadric.md#limitations).
Write \(\Theta\) for the zero divisor of its first normal class,
the nonzero map \(\mathcal O_C(-2)\to L\). Its degree is \(8-l\).
For \(1\le k\le8\) let \(\Delta_k\) be the divisor of lengths of the
maximal zero-dimensional subsheaf of \(\mathcal O_Z/(q^k)\). These are
invariants of the embedded scheme with its marked quadric. They use the
actual cut by the nonreduced surface \(q^k=0\).

The first saturated symbol of \(q^k\) is multiplication of the \(k\)-th
power of the first symbol of \(q\) into \(L^k(D_k)\). Its zero divisor
is \(k\Theta+D_k\). Substitution into
[CF1](../normal-geometry/curvilinear_genus_and_defects.md#determinant-of-a-cartier-cut)
and \(D_i+D_{8-i}=2T\) gives the pointwise identity
\[
 \Delta_k=k(9-k)\Theta+2kT-2\sum_{i<k}D_i.
\]
In particular \(\Delta_k=\Delta_{9-k}\), and every point length in every
cut is even. The first four cuts give
\[
\begin{aligned}
\Delta_1&=8\Theta+2T, &\Delta_2&=14\Theta+4T,\\
\Delta_3&=18\Theta+6T-2A, &\Delta_4&=20\Theta+8T-2A-2B.
\end{aligned}
\]
Thus \(\Theta=\Delta_1-\Delta_2/2\); then \(\Delta_1\) recovers \(T\)
and \(\Delta_3,\Delta_4\) recover \(A,B\). The four cuts recover the
full saturated divisor profile, with \(l=8-\deg\Theta\). Already
\(\deg\Delta_2=44+2l\) distinguishes the three rows by lengths
\(54,56,58\).

The first cut has a separate interpretation using only the restrictions
of the equations to the reduced quadric. Dividing each by the equation
of \(C\) leaves a proper finite intersection of two \((5,3)\) divisors.
Its length divisor is \(\Delta_1\) by the residual interpretation of
CF2. At a primitive point the residual length is a multiple of eight.
In particular the residual scheme with lengths fifteen at both
endpoints in the [scalar feasibility example](../torus/marked_first_moment_feasibility.md#what-the-equations-can-test-before-factoring-the-cycle)
cannot lift to a sole-support sextic CI, even though those restrictions
and both scalar values are attainable by a proper pair with residual
support. This is a restriction on lifts of the inherited same-quadric
data. It leaves open which other residual schemes and higher cuts
can be realized by one sextic pencil.

The doubled quadric also retains the actual first normal rows. If
\(E\) is the divisor \(R\cap C\) of the ordinary residual scheme on
the curve, these rows give \(E=\Theta+B_1\) with \(B_1\) the common
first-normal zero divisor. The [even residual example](../torus/marked_first_moment_feasibility.md#an-even-residual-scheme-excluded-by-the-first-normal-symbols)
passes the pointwise numerical profiles of both cuts for suitable
proper lifts, but this relation excludes every sole-support lift.
For a fixed residual scheme the [general two-cut screen](sextic_residual_two_cuts.md)
leaves at most seven allocations of \(\Theta\) to test. It records the
local shape at smooth points, the defect at simple common zeros, and
the two punctual pieces of the doubled cut. A family passes the length
and first-normal tests with a single multiple common zero. For the
variant realizing all six simple germs, the [length-eighteen calculation](sextic_residual_two_cuts.md#the-length-eighteen-point-forbids-a-local-length-nine-completion)
excludes even a formal local CI completion at the multiple point. The
transverse length-nine condition forces a nonzero cubic coefficient on
the generic branch. The [general cubic and slice criterion](sextic_cubic_compatibility.md)
gives the corresponding divisibility test for arbitrary aligned doubled
cuts. The pencil with residual lengths \(14,14,2\) passes this local
test at both multiple points and matches the exact simple germ at the
third point. The [global moving-symbol bound](sextic_pencil_ramification.md#retired-lift-example-and-redundant-moving-bound)
excludes a sole-support lift of this gcd-degree-seven pencil.

## The constant-direction triple and its actual defects

The \(L=\mathcal O(-7)\) row has the additional necessary restriction
\[
 \boxed{l=7\quad\Longrightarrow\quad 2\le\deg A\le5.}
\]
Indeed if \(A=D_2=0\), multiplication \(L^{\otimes2}\to E_2\)
is an isomorphism everywhere. In the quotient by the saturated third
ideal \(P_3\), a local lift \(v\) of a generator of \(L\) then gives
the basis \(1,v,v^2\) over a completed curve parameter ring, with
\(v^3=0\). Thus \(\mathcal O_Z/P_3\) is an embedded primitive triple,
including at defective points of the original length-nine structure.
For \(l=7\), the fixed-curve
[P-010 cocycle](../normal-geometry/formal-normal-intersection.md#higher-initial-ideals-and-embedded-thickenings)
excludes this triple in characteristic zero and every \(p>3\): its
\(-3/8\) coefficient, and the missing quotient line's \(3z^{-5}\)
class, remain nonzero. The upper bound follows from \(2A\le T\).
Independent reconstruction verified the saturated-quotient argument and
the exact positive-characteristic scope of the existing cocycle. No
reducedness of a defect divisor is needed for this restriction.

The improvement from nonzero \(A\) to \(\deg A\ge2\), and precise
small-degree support conditions, reuse the
[constant-direction apolar calculation](../local-cohomology/direction_and_apolarity.md#constant-directions-require-a-prescribed-common-scalar-divisor).
Here its defect is exactly \(A=D_2\). To see this, in the saturated
triple put \(N=P_1/P_3\) and \(Q=P_2/P_3\). Then
\[
 N/Q=L,\qquad Q=L^2(A),\qquad NQ=0.
\]
Thus \(N^2\) is the image of \(L^2\to Q\), and
\(\operatorname{tors}(N/N^2)=Q/N^2\) has divisor \(A\). This
identifies the first ordinary torsion of the triple with the second
saturated multiplication defect of the length-nine structure. It assumes
neither that the triple is a complete intersection nor that it is primitive.

When \(l=7\), the saturated direction is constant. In the balanced
frame write its kernel line \(m=u+\theta v\), with
\(z=x_1/x_0\) on the curve. The necessary pole-annihilation condition is
\[
 h_A h_\theta=0\quad\text{in }H^1(\mathcal O(\deg A-7)),\qquad
 h_\theta=3\left(\theta^3z^{-5}-\frac12\theta^2z^{-4}
                 +\frac14\theta z^{-3}-\frac18z^{-2}\right),
\]
where \(h_A\) is a binary form defining \(A\). The missing direction
\(m=v\) has class \(3z^{-5}\). The accepted matrices have no
degree-one annihilator. Combining their kernels with the actual-pole
argument below gives the following restrictions, where \(p_0,p_\infty\)
are the two fixed parameter endpoints:

| Degree and direction | Necessary divisor \(A\) |
|---|---|
| Degree two, \(\theta=0\) | \(2p_0\) |
| Degree two, missing direction \(m=v\) | \(2p_\infty\) |
| Degree three, \(\theta\ne0\) | \(p_0+p_\infty+p_\theta\), with \(z(p_\theta)=-2\theta\) |
| Degree three or four, either axis direction | Impossible for an actual defect divisor |
| Degree five, \(\theta=0\) | The annihilator condition holds and \(2p_0\nleq A\) |
| Degree five, missing direction \(m=v\) | The annihilator condition holds and \(2p_\infty\nleq A\) |

No degree-two divisor is possible in a mixed direction. In that direction
the three degree-three points are distinct. These are necessary support
conditions, not global sextic realizability claims.

The [symbolic-triple certificate](normal_carrier_symbolic_torsion.md#a-symbolic-triple-defect-certificate-for-unrestricted-normal-carriers)
already proves this pole argument for pure triples with these first two
relation sheaves. The saturated quotient here has the same sheaves. In
characteristic zero it is also \(\mathcal O_S/\mathcal O_S(-3C_0)\)
on a normal pencil carrier, by the divisorial-layer identification below.
The direct triple argument does not need that carrier interpretation.
After removing the nonzero scalar three, the degree-one matrix has fixed
minor \(-1/64\), the mixed degree-two matrix has minor
\(-\theta^4/32\), and the degree-three kernel uses only powers of two
in denominators. Together with the already valid fixed-curve transition
formula, this extends the same restrictions to every \(p\ge7\).
Independent reconstruction checked the defect identification, reuse of the
pure-triple pole condition, kernels and characteristic extension. The
existing [exact verifier](https://github.com/markluxton1/STCI/blob/201b487300dd1b27395dc729d854bd72720839e1/research/computations/verify_localcoh_constant_direction_apolar.py)
is supporting evidence for the unchanged matrices; no rerun is needed
for the displayed minor and kernel argument.

The distinction between an allowed pole bound and the **actual** defect
strengthens the axis rows. Work locally over \(R=k[[t]]\), in normal
coordinates \(m,v\) adapted to the first direction. Generically the
triple ideal is \((m-\beta v^2,v^3)\). Purity makes the actual ideal
its contraction from the generic fiber. If
\(\beta=t^{-e}\gamma\), with \(e>0\) and \(\gamma\in R^\times\),
that contraction is
\[
 (t^em-\gamma v^2,mv,m^2,v^3).
\]
Its image algebra has basis \(1,v,t^{-e}v^2\). Thus the actual second
defect coefficient is precisely \(e\), the pole order of \(\beta\).
If \(\beta\) is regular the coefficient is zero. Extra common vanishing
in a chosen relation disappears on contraction and cannot add a defect.

For the finite axis, a correction with poles bounded by \(2p_0\)
already exists. If \(2p_0\le A\) and \(\deg A\le5\), it is also
admissible with bound \(A\). Any two such corrections differ by
\(H^0(\mathcal O(A-7))=0\). Therefore the actual correction still has
pole divisor exactly \(2p_0\), and \(A=2p_0\). The missing axis has
the identical argument with \(p_\infty\). The axis annihilator kernels
in degrees three and four all contain the corresponding doubled endpoint,
so neither degree can occur as an actual defect.

Degree five has a genuine triple-level escape. For the finite axis,
annihilation in \(H^1(\mathcal O(-2))\) requires only \(d_1=0\)
for \(h_A(z)=\sum_{i=0}^5d_i z^i\). Thus \(A=5p_\infty\), whose
affine defining form is constant, is allowed and does not contain
\(2p_0\). With the \(\mathcal O(-7)\) transition, corrections
\(\beta_0=0,\ \beta_\infty=(3/8)z^5\) have exact pole divisor
\(5p_\infty\); contracting their generic triple ideals gives a pure
embedded triple with that defect. This constructs a triple, without a
claim that it extends to a sextic pair.

Independent reconstruction accepted the actual-pole identification and
uniqueness argument and checked the degree-five escape. These statements
hold in characteristic zero and \(p\ge7\); they do not rely on a
positive-characteristic normal-pencil or surface classification theorem.

## A normal pencil carrier in characteristic zero

In characteristic zero the reduction can retain an actual normal carrier.
Every nonzero pencil member \(H=\alpha F+\beta G\) is integral. Choose
an independent pencil mate \(K\); then \((H,K)=(F,G)\). If an irreducible
factor of \(H\) has degree \(d\), its proper intersection with \(K\)
is a nonempty curve supported on \(C_0\), hence \(4\mid6d\). Thus
\(d\) is even. Degree two is impossible by the quadric argument above,
so every factor has degree at least four. A sextic can have only one such
factor, with multiplicity one. This also rules out nonreduced pencil members.

By [Kleiman's characteristic-zero Bertini corollary, §5](https://numdam.org/item/CM_1974__28_3_287_0.pdf),
a general pencil member is smooth off its base support \(C_0\). At the
generic point of \(C_0\), its first normal symbol is nonzero for all but
at most one pencil parameter, since the two original symbols are not both
zero. Such a member is smooth at the generic point of \(C_0\), so any
remaining singularities form a finite subset of \(C_0\). The integral
hypersurface is Cohen–Macaulay and regular in codimension one, hence normal.
Two independent members in this open set give the same original thick
intersection with both carriers normal.

On either such normal sextic \(S\), the mate cuts the Cartier divisor
\[
 9C_0\sim6H_S,\qquad C_0^2=\frac{16}{6}=\frac83.
\]
This is exactly the **Hodge equality** in the
[all-degree normal-carrier existence theorem](normal_carrier_divisor_geometry.md#1-a-mate-is-equivalent-to-hodge-index-equality-on-a-normal-hypersurface),
not merely a necessary numerical approximation.
Let \(R\) be the lcm of the actual on-curve Cartier indices.
The [exact local-index theorem](normal_carrier_symbolic_torsion.md#3-exact-index-formula-on-every-normal-c0-carrier)
gives \(R\mid9\), \(6\mid16R\), and
\[
 t=\frac{R}{\gcd(R,3)},\qquad b_{\min}=2t.
\]
Thus \(3\mid R\). If \(R=3\), then \(t=1\) and an
actual quadric mate exists, impossible by the unique-quadric
class calculation. Therefore
\[
 \boxed{R=9,\qquad b_{\min}=6,\qquad
 \Delta=3[C_0]-2[H_S]\in\operatorname{Cl}(S)
 \text{ has exact order }3.}
\]
Since each \(r_P\mid9\), at least one singular point
**on \(C_0\)** has actual local index nine. No
ADE hypothesis or singularity classification is used.
The nonzero class \(\Delta\) forces the **connected
quasi-étale triple cover** studied below. This is the
sextic specialization of the same index/torsion mechanism
that forces a double cover for normal \((5,8)\) candidates.

The [unified all-degree normal replacement](normal_carrier_divisor_geometry.md#47-unequal-degree-pairs-can-acquire-an-actual-normal-carrier) (independently reconstructed on November 23, 2026 at its linked owner) explains why this normality argument is not limited to sextics or to degrees below ten. The present independently reviewed special proof is retained; its graph-bound input remains essential to the unconditional (6,6) reduction.

The equal-degree normal-pencil reduction is indispensable:
the Hodge/index criterion applies to this chosen normal
sextic member, not to every possible special member
or to a generic-singular carrier in arbitrary degree.
Independent reconstruction of the original pencil reduction accepted
factor support, repeated factors, Bertini's exact use, Serre's
normality criterion and the nonzero order-three class. The present
replacement of the **index calculation** is a direct application
of the independently reviewed all-degree normal-carrier theorem;
no new sextic classification is inferred. It leaves
an actual normal sextic with an index-nine point and one of the defect
profiles above as the remaining characteristic-zero target. It does not
classify the singularities or exclude that target. In particular, no
positive-characteristic Bertini conclusion or index-nine necessity is being
deduced from this paragraph; the earlier three-row reduction has its own
separately verified characteristic scope.

## Exact global invariants of the order-three cover

Continue in characteristic zero with a normal pencil carrier \(S\).
Let \(a_2=\deg A=\deg D_2\) and \(t=\deg T=4l-17\).
The connected normal cyclic cover \(\pi:Y\to S\) associated with
\(\Delta=3C_0-2H_S\) has
\[
 \boxed{K_Y^2=72,\qquad
 \chi(\mathcal O_Y)=6l-21-2a_2,\qquad
 q(Y)\ge\max\{0,32-6l+2a_2\}.}
\]
These statements concern the normal covering surface itself, not a
resolution. No rational-singularity or ADE hypothesis is imposed.

**Use the general cyclic-cover Euler identity**, rather than a
separate sextic computation. The
[all-degree normal-carrier formula (CE1)--(CE4)](normal_carrier_divisor_geometry.md#35-a-single-cyclic-cover-euler-formula-for-all-normal-carrier-degrees)
applies with
\[
 (a,\mu,v,t_{\mathrm{cover}})=(6,3,2,3),\qquad
 \Delta=3C_0-2H_S,\qquad 9C_0\sim6H_S.
\]
Here \(t_{\mathrm{cover}}=3\) is the torsion order;
it must not be confused with the divisor degree
\(t=\deg T=4l-17\) used above. The normalized
Kummer cover has the **exact** decomposition
\[
 \pi_*\mathcal O_Y
 =\mathcal O_S\oplus\mathcal O_S(\Delta)
                  \oplus\mathcal O_S(2\Delta).
\]
This is the normal cyclic-cover construction of
[Ambro, §4, Lemmas 4.1--4.2](https://arxiv.org/abs/1310.3951),
not an unnormalized formal root cover.

The key point is that the reflexive divisorial layers
\(I_i=\mathcal O_S(-iC_0)\) satisfy
\(I_i/I_{i+1}=E_i\), with **no extra punctual term**:
the quotient is pure of generic rank one on the smooth
\(C_0\), hence a line bundle. Using
\[
 \chi(\mathcal O_S(nH_S))=3n^2-6n+11,\qquad
 \chi(E_i(nH_S))=-il+\deg D_i+4n+1,
\]
with the exact saturated profile
\((D_0,\ldots,D_8)=(0,0,A,B,T,2T-B,2T-A,2T,2T)\),
the general identity gives
\[
 \chi(\mathcal O_S(\Delta))
 =\chi(\mathcal O_S(2\Delta))=3l-16-a_2,
 \qquad
 \chi(\mathcal O_Y)=6l-21-2a_2.
\]
This **replaces** the two separate
degree-six eigensheaf Euler calculations:
it is the specialization of the same formula
that applies to normal quintic double covers.
No ADE hypothesis is needed.
The cover is étale in codimension one. The resulting equality
\(\omega_Y=\pi^*\omega_S\) extends across the remaining finite set
by reflexivity. Since \(\omega_S=\mathcal O_S(2H_S)\), the cover is
Gorenstein with ample Cartier canonical divisor and
\(K_Y^2=3(2H_S)^2=72\).

Neither nonzero torsion class \(\Delta\) nor \(2\Delta\) has a
nonzero section: such a section would give an effective Weil divisor
of intersection zero with the ample \(H_S\), forcing the class to
be trivial. Hence \(h^0(\mathcal O_Y)=1\). Pullback injects the ten
canonical sections of \(S\) into those of \(Y\), and Serre duality
on the normal Cohen–Macaulay surface gives
\(q(Y)=1+p_g(Y)-\chi(\mathcal O_Y)\ge11-\chi(\mathcal O_Y)\).

For \(l=5\), the possibilities \(a_2=0,1\) force \(q(Y)\ge2,4\),
respectively. For \(l=6,a_2=3\), they force \(q(Y)\ge2\).
These are genuine global constraints, but no incompatible upper bound
on \(q(Y)\) has been obtained. In particular a smooth-surface or
rational-singularity inequality must not be applied to \(Y\) without
establishing its hypotheses.

Independent reconstruction accepted the original divisorial-layer identification,
both Euler values, exact normalized-cover eigensheaves, canonical
pullback and irregularity bound. It covered arbitrary normal singularities
and retained the distinction between \(Y\) and a resolution. This is
reviewed necessary evidence, not an exclusion of the cover.

## The common first-normal divisor must be nonreduced

The [uniform reduced-gcd ADE and rank test](normal_carrier_divisor_geometry.md#reduced-common-first-normal-divisor-a-uniform-marked-ade-and-rank-test) extracts the general mechanism below in arbitrary degrees, including new congruence consequences. That extension was independently reconstructed on November 23, 2026 at its linked owner; this previously reviewed proof remains the actual sextic exclusion.

In characteristic zero, **no supported sextic pair has reduced common
first-normal divisor**. This is a restriction on every pair, rather than
an assumption that its original carriers have ADE singularities.

The conormal quotient has kernel
\[
 0\longrightarrow M=\mathcal O(l-14)
 \longrightarrow N_{C_0}^*=\mathcal O(-7)^2
 \longrightarrow L=\mathcal O(-l)\longrightarrow0.
\]
The first symbols of the two sextics are sections \(f,g\) of
\(M(24)=\mathcal O(l+10)\), not both zero. Let \(B_1\) be their
common zero divisor, of degree \(\beta\). This includes the case in
which one symbol is zero. Its support is exactly the nonprimitive locus:
away from it one equation is smooth along the curve and the supported
intersection is locally a primitive length-nine structure.

Suppose \(B_1\) is reduced. After removing it, the two symbols give a
basepoint-free pencil on \(\mathcal O(l+10-\beta)\). If that degree
is positive, characteristic-zero separability makes a general member's
moving zeros simple and disjoint from \(B_1\). A general coefficient
also avoids cancellation at its finitely many fixed zeros. If the residual
degree is zero, the full zero divisor is just \(B_1\), still reduced.
Choose such a pencil member in the normal, off-curve smooth open set
established above. Its singularities are precisely its first-symbol zeros.

At a simple symbol zero the quadratic term contains a nonzero product of
the curve parameter and a normal parameter. The Hessian has rank at least
two; isolation of the singularity then gives an \(A_{r-1}\) singularity.
The marked smooth curve has end distance one, because its first-symbol
torsion length is one. The local marked classification in
[Ellia, Definition 8 and Lemma 10](https://arxiv.org/html/1409.3801)
therefore gives coordinates
\[
 S:(tu-w^r=0),\qquad C_0:(u,w)=0.
\]
Here the curve's Cartier index is \(r\). The actual mate cuts \(9C_0\),
so \(r\mid9\), and the completed intersection ideal is
\((tu-w^r,u^{9/r})\), up to units and changing the mate modulo the
carrier. At a fixed point of \(B_1\), the mate is also singular, so
\(r\ne9\); singularity of the carrier excludes \(r=1\). Thus every
fixed point is marked \(A_2\), with completed pair
\((tu-w^3,u^3)\). At a moving zero outside \(B_1\), an independent
mate is smooth, giving marked \(A_8\) and a locally primitive structure.
This uses the local classification, not a global theorem assuming that
the whole multiple curve is primitive.

At a fixed point the saturated multiplication divisors have coefficients
\((D_i)_P=\lfloor i/3\rfloor\). Consequently \(T_P=1\) and
\((D_2)_P=0\). All defects vanish elsewhere. In particular
\[
 T=B_1,\qquad \beta=4l-17,\qquad
 N=l+10-\beta=27-3l,
\]
where \(N\) counts moving \(A_8\) points. The residual degree-zero
case would give \(l=9\), which is unavailable. The remaining counts are

| \(l\) | Fixed \(A_2\) points | Moving \(A_8\) points | Exceptional root rank |
|---:|---:|---:|---:|
| 5 | 3 | 12 | 102 |
| 6 | 7 | 9 | 86 |
| 7 | 11 | 6 | 70 |

These are all the singularities of the chosen carrier. Its minimal
resolution has \(K^2=24,p_g=10,q=0,c_2=108,h^{1,1}=86\), the usual
sextic invariants, since every singularity is a rational double point.
The negative-definite exceptional root lattices are independent of the
positive-square hyperplane class, so their rank is at most 85. This excludes
the first two rows.

In the last row \(L=\mathcal O(-7)\) and \(D_2=0\), contradicting
the necessary nonzero-second-defect restriction proved above. Concretely,
at a fixed point the saturated third ideal is \(P_3=(u)\): its quotient
is \(k[[t,w]]/(w^3)\), torsion free over \(k[[t]]\), with the correct
generic stalk. Elsewhere the length-nine structure is already primitive.
Thus \(\mathcal O_Z/P_3\) is the forbidden embedded primitive triple
of type \(\mathcal O(-7)\). The quotient uses the **saturated** third
ideal, not the ordinary cube of the nilradical.

Independent reconstruction accepted the simple-zero reduction, marked
local classification, exhaustion of singularities, defect counts, Hodge
rank bound and actual saturated primitive triple. The conclusion is that
\(B_1\) must have at least one point of multiplicity at least two.
It does not exclude a pair with such a nonreduced divisor, and no
positive-characteristic Hodge argument is asserted.

## A local nonreduced control with a non-ADE carrier

The remaining nonreduced case is compatible with finite flat local
complete-intersection data. Over \(R=k[[t]]\), in characteristic zero
or \(p\ge7\), consider
\[
 B=R[[u,v]]/(t^2u+v^3,u^3).
\]
It is free of rank nine over \(R\), with basis \(u^iv^j\),
\(0\le i,j\le2\), and generic fiber \(k((t))[v]/(v^9)\).
For its nilradical \(J=(u,v)\),
\[
 J/J^2=Rv\oplus(R/(t^2))u,\qquad B_1=2[0],\qquad
 D_i=2\lfloor i/3\rfloor[0].
\]
Hence \(D_2=0,T=D_4=2[0],D_8=4[0]\); total ordinary-layer torsion
has length \(9\deg T=18\). The actual socle is \(Ru^2v^2\), whereas
the ordinary top power is \(Rv^8=t^4Ru^2v^2\). The latter is not the
saturated socle lattice.

For \(\lambda\ne0\), the carrier
\(t^2u+v^3+\lambda u^3=0\) is the cone over a smooth plane cubic:
its three partial derivatives have no common projective zero in these
characteristics. It is normal with a simple elliptic vertex, not an ADE
singularity. The smooth ruling \(C=(u,v)\) satisfies
\(\operatorname{div}(u)=3C\). Blowing up the vertex gives the cubic
exceptional curve \(E\) with \(E^2=-3\), and the strict transform of
\(C\) meets it once. If \(nC\) were Cartier, its pullback would have
intersection zero with \(E\), forcing \(3\mid n\). Thus the actual
Cartier index is three. Its mate \(u^3\) cuts exactly \(9C\), and
the pair defines the same algebra \(B\).

Independent reconstruction verified freeness, the first-layer defect,
socle and carrier index; the displayed lattice distinguishes ordinary
powers from their saturations. This supplies a local control for the
nonreduced case and the failure of an automatic ADE assertion. It is not
a global sextic construction. The related earlier family
\((t^a x-y^2,x^3)\) is retained in
[quasiprimitive residual cycles](../residuals/quasiprimitive_residual_cycles.md).

## A positive second defect is locally realizable

The necessary \(D_2\ne0\) in the \(l=7\) row cannot be excluded
from finite flatness, the complete-intersection property and sole reduced
support alone. In characteristic zero or \(p\ge7\), put
\[
\begin{aligned}
 R&=k[[t]],\qquad D=t^4+v,\\
 G&=Du+tv^2,\\
 F&=u^4-v^5+t^5u^3-2t^6u^2v-3t^3uv^3,\\
 B&=R[[u,v]]/(F,G).
\end{aligned}
\]
This is a finite flat rank-nine complete intersection with reduced support
\(C=\operatorname{Spec}R\) and generic fiber \(k((t))[v]/(v^9)\).
Its exact saturated multiplication-divisor profile is
\[
 \boxed{(D_0,\ldots,D_8)=(0,0,3,4,6,8,9,12,12)[0].}
\]
In particular \(D_2=3[0]\), \(T=6[0]\), and the total ordinary-layer
torsion has length 54. The common first-normal divisor is \(B_1=4[0]\).
This example distinguishes \(B_1\), \(D_2\) and \(T\) concretely.

For verification, on the generic fiber substitute
\(u=-tv^2/D\). Exact expansion gives
\[
 D^4F=-v^9.
\]
Equivalently \(D^4F+v^9\) is a multiple of \(G\) in the polynomial
ring; the remainder vanishes identically. Thus \(v\) is nilpotent on
the generic fiber, \(D\) is invertible there, and that fiber is exactly
the asserted curvilinear algebra, with no additional generic support.
At \(t=0\) the ideal is \((uv,u^4-v^5)\), of colength nine with basis
\[
 1,u,u^2,u^3,u^4,v,v^2,v^3,v^4.
\]
This makes \(B\) finite over the complete ring \(R\). The two defining
equations and \(t\) form a system of parameters in the regular
three-dimensional ambient ring; hence they form a regular sequence.
In particular \(B\) is a complete intersection and \(t\) is a
nonzerodivisor, proving \(R\)-freeness of rank nine. Injection into the
generic fiber shows \(u,v\) are nilpotent, while \(B/(u,v)=R\),
proving the sole reduced support assertion.

An adapted basis gives the complete saturated flag without an assumed
monomial-generation rule:
\[
\begin{array}{c|l|l}
 i&b_i\text{ in }B&b_i\text{ on the generic fiber}\\ \hline
 0&1&1\\
 1&v&v\\
 2&u&-tv^2/D\\
 3&v^2+t^3u&v^3/D\\
 4&u^2&t^2v^4/D^2\\
 5&v^3-t^4b_3-t^2u^2&v^5/D^2\\
 6&u^3&-t^3v^6/D^3\\
 7&v^4-t^6u^2-2t^4b_5+tu^3&v^7/D^3\\
 8&u^4&t^4v^8/D^4
\end{array}
\]
Their reductions are the displayed special-fiber basis in a different
order, so they form an \(R\)-basis. Their distinct first generic
orders imply
\(B\cap v^iB_{k((t))}=\sum_{j\ge i}Rb_j\).
The leading coefficients have \(t\)-valuations
\((0,0,-3,-4,-6,-8,-9,-12,-12)\). Since \(v\) generates the first
quotient, these are exactly the negatives of the multiplication-divisor
coefficients asserted above.

The carrier is already normal and ADE. Indeed the coordinate change
\[
 V=v+t^4,\qquad U=u+tV-2t^5
\]
gives \(G=UV+t^9\), an \(A_8\) surface, and the marked smooth curve
has \(U=-t^5,V=t^4\). Its first symbol is \(t^4u\), whereas \(F\)
has no linear normal term. The curve therefore occupies an interior
marked position, rather than the end-position model used in the reduced
common-divisor proof.

Independent reconstruction accepted the exact elimination, finite flat
complete-intersection and support assertions, adapted basis, full divisor
profile and carrier coordinate change. The algebraic identities also
passed direct exact coefficient checks. This is a local counterexample to
an automatic zero-second-defect assertion, not an embedded global sextic
pair or a realization of a full global divisor profile. A global obstruction
must use additional embedding or equation information.

The [paired-secant comparison](../torus/paired_secant_resultants.md#the-sextic-eighth-power-and-parity-tests) identifies the actual vertical multiplicity divisor with \(2D_4\) pointwise, and, when the secant residual cut is finite, gives its adjusted length divisor \(8\Theta_K+2D_4\). The zero secant resultant alternative remains open.
