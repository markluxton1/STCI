# From the predecessor to the cubic ruling

## Assessment

No previously open bidegree has been closed here, and no stronger general bound on the total contact of arbitrary proper pairs was established. The most useful product is a family of controls separating necessary conditions that looked likely to imply one another. The second is a quantitative distinction between uniqueness of a tower and containment by a surface. Treat the deductions as research notes pending independent proof review. No priority claim is intended.

Work over an algebraically closed field of characteristic zero with $C=[s^4:s^3t:st^3:t^4]$. The original surface degrees are $a,b$ and the normal orders are $r,s$. In the tower discussion only, $e$ is the fiber degree of the common direction curve on the exceptional divisor. The diagonal test family has $r=s=e$, $a=b=4e$.

## 1. Baseline and corrections

- [PR 220](https://github.com/markluxton1/STCI/pull/220) already gave the fixed-degree reverse linkage and equation bundle. [R-0077](https://github.com/markluxton1/STCI/blob/main/research/results/connected_normal_directions.md) and the [blow-up inequality](https://github.com/markluxton1/STCI/blob/main/research/arguments/residuals/blowup_residual_geometry.md) already constrain common directions. The [global jets argument](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/global_equation_jets.md) explicitly excludes two generically singular sextics. I missed this in the original review. The sextic search was redundant.
- The [actual-CI bridge](https://github.com/markluxton1/STCI/blob/main/research/results/actual_ci_smooth_root_bridge.md) and [spectral Picard criterion](https://github.com/markluxton1/STCI/blob/main/research/results/spectral_root_picard_criterion.md) already separate a graded relation, an embedded Cartier lift and an actual pair. Their hypotheses matter. The later tower arguments in this thread assume a smooth integral full direction curve and a compatible Cartier tower. No reduction of all STCIs to this situation was proved.
- Three corrections carry forward. A section on a moving direction curve need not extend over the exceptional surface. A unique next Cartier lift does not force a surface with additional vertical fibers to contain it. Failure of a sufficient interpolation test does not imply actual failure of continuation.

## 2. Short deductions worth retaining

**Predecessor.** If a pure predecessor $Y$ of generic length $m-1$ admits a singleton CI endpoint of degrees $a,b\ge4$, then $ab=4m$ and $p_a(Y)=2(m-2)(a+b-4)$. This follows by subtracting the Euler characteristic of the socle line of degree $14-4(a+b)$ from that of the CI. Thus the Hilbert polynomial fixes the unordered bidegree. Every map from the endpoint ideal to a line of at most this degree vanishes by the two generator degrees. The minimum line quotient of the torsion-free restriction of $\mathcal I_Y$ is simple and its kernel in $\mathcal I_Y$ recovers the endpoint. This is conditional reconstruction. In the rank-three splitting case retain the Tor determinant as a local CI test, subject to the stated bundle hypotheses. It does not supply homogeneous generators.

**Why first symbols run out.** Write $a=3r+i$, $b=3s+j$. The existing numerical inequality reads $5rs-5rj-5si-7ij\le0$. If both margins are at most one and both orders at least two, only $(2,2)$ and $(2,3)$ up to order survive the weakest inequality. They require both margins one, giving products 49 and 70, impossible. An order-one row with margin at most one is already excluded by the low-degree results. Hence at least one row has unrestricted leading symbol by the [symbol theorem](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/diagonal_and_transverse_contact.md). This concerns an individual leading symbol, not simultaneous higher jets.

**Integral direction.** If the entire scheme $W\cap E$ is integral of class $(d,e)$ and the proper strict intersection $W$ is supported on it, the residual symbols after removing it have no common zeros. Put $A=4a-7r$, $B=4b-7s$. The cycle formulas give $ne=ab/4-rs$, $nd=7ab/4+7rs-4(as+br)$ for $[W]=n[D]$. Substitution gives $d/e<A/r,B/s$ by positivity of $2a^2-7ar+8r^2$ and its counterpart. Thus $A>d,B>d$ and disjointness gives $(A-d)(s-e)+(B-d)(r-e)=0$, forcing $r=s=e$. Locally one strict equation cuts out $D$ on $E$, and the other restricts on that surface to a unit times $t^n$, where $t$ defines $E$. Comparing conormal determinants gives
$$\mathcal O_D(A+B-d-7n,r+s-e+n)\simeq\mathcal O_D.$$
For $d>0$ the second entry is positive, so the first is negative by degree zero. The trivializing section cannot extend as a section of this line bundle on $E$. The attempted ambient vanishing proof fails exactly there.

## 3. Main positive results to review

**Auxiliary degree.** For $D$ smooth integral, $0\le d<7e$, distinct from the quadric section, let $D_i$ be a prescribed embedded Cartier tower. Put $j=\lfloor2de/(7e-d)\rfloor+1$. For a surface of exact order $e$ containing $D_j$ on the blow-up, allowing vertical residual fibers, the working bounds are
$$\max(3e,\lceil(7e+d)/4\rceil)\le c_j\le 3(e+j)-2.$$
A degree-$c$ auxiliary surface adds $\ell=4c-7e-d$ vertical fibers. Its next difference bundle has degree $2de-i(7e-d)+e\ell$. Thus automatic containment by negativity requires $4ce<(e+i)(7e-d)$. In the diagonal family the approximation estimate can beat $4e$ while this inequality remains impossible at $j$. The two thresholds answer different questions.

**Vertical freedom.** With leading symbol fixed, write the attainable departures as $b_0+T_i$. Continuing means $-b_0\in T_i$. Residue relations constrain the intrinsic principal parts, and homogeneous corrections using powers of the quadric bound the remaining quotient. In the range of the vertical-fibers note, only the restriction to $kU$ is needed, where $U=D\cap S_Q$ and $k=\max(0,3(e+i)+2-c)$. The fourfold bound is one step, not a fixed cutoff as $i$ grows. The residual-sequence method uses the distinct trace on $D_i\cap 4Q'$.

**Opposite controls.** For $e=3v+2$, $v\ge2$, two distinct terminal complete intersections on the quadric of type $(e,3e)$ twice share the same $2e$ marked points, local length $3e$ and smooth torsion-compatible direction curve. The first tangent evaluation kernels split as $(-(e-1),-(3e+1))$ and $(-2e,-2e)$. Both admit actual ambient pairs through $1+\lfloor e/7\rfloor$. They have different terminal schemes and only finite verified agreement in the ambient space. Duality identifies an interpolation failure with an extra equation of the complementary degree, but cannot force either outcome. This is a counterexample to a proposed implication, not to the STCI conjecture.

## 4. A sharper stopping point for the two controls

This check uses the **stronger** identity $\mathcal O_D(e,-e)\simeq\mathcal O_D$ satisfied by the constructed controls. The necessary singleton identity only gives its fourth power. Let $U$ be the diagonal cut, $B_i=\mathcal O_D(e-7i,e+i)$. The obstruction space for prolonging a fixed embedded Cartier lift with specified next trace is $H^1(B_i(-U))$. By adjunction its dual is $H^0(\mathcal O_D(7i-1,-i-1))$. For $7i\le e$ this is zero by restriction from $E$.

For $e<7i\le2e$, use the strong identity once. The dual becomes $H^0(\mathcal O_D(7i-e-1,e-i-1))$. Both entries are between zero and $e-1$. Restriction from $E$ is an isomorphism on sections since subtracting $(e,e)$ makes both entries negative, killing $H^0,H^1$. The same calculation without the trace uses $(7i-e-2,e-i-2)$, allowing first entry $-1$. Therefore
$$
h^1(B_i(-U))=(7i-e)(e-i),\qquad
h^1(B_i)=(7i-e-1)(e-i-1).
$$
If an unmarked lift exists, the attainable next trace corrections have codimension **$6i-1$** in the $2e$-dimensional space of corrections at the marks, by the restriction exact sequence. This is a statement for a fixed previous lift. It does not decide whether the particular desired correction lies in the image or whether changing the earlier lift can remove the obstruction. These dimensions are the same for both controls.

**Decision gate.** A worthwhile continuation must evaluate the affine obstruction or control its variation over earlier lifts. The first test is $i=\lfloor e/7\rfloor+1$. Separate existence of an unmarked lift from compatibility with the prescribed trace. If the result is just a nonzero obstruction group or failure for a single chosen lift, do not expand into degree-by-degree work. An exclusion for these controls alone still needs a bridge to arbitrary direction schemes, including repeated and reducible roots and order-one carriers.

## 5. Retention

Keep the proof notes on the auxiliary minimum, vertical fibers, quadric continuation, ruling tangents and terminal controls. Fold the short deductions above into the appropriate existing arguments after review. Retire the sextic search and the initial obstruction plan as active work. The determinant script may remain as a regression check. No original files need to be deleted. The attached bundle includes the five later notes and this review. It is a research handoff, not a replacement for reviewed repository results.
