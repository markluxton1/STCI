# August 2026 source records · sol-high

Provisional legacy material. Scope identifiers to this particular collection. Labels, citations, open questions and verification claims are those of the historical sources. See the source manifest for original filenames and hashes.

## artifacts / ARTIFACT-20260821-001 · Problem normalization and scope boundaries

**Content**

Let S=k[x0,x1,x2,x3] and let I_C be the saturated homogeneous prime ideal of an irreducible projective curve C in P3. The question is whether ara(I_C)=2, equivalently whether homogeneous f,g in I_C can satisfy sqrt((f,g))=I_C. This is strictly weaker than I_C=(f,g), strictly stronger than the known existence of three set-theoretic equations, and is not obtained from affine-curve theorems by passing to the affine cone because the cone has dimension two.

**Epistemic status**

independently_checked

**Lifecycle status**

active

**Significance**

Prevents recurrent conflation of scheme-theoretic complete intersection, local complete intersection, three-equation bounds, affine results, and the exact projective two-equation problem.

**Assumptions**

```yaml
- k algebraically closed unless a source states otherwise
- I_C denotes the homogeneous prime ideal
```

**Support**

```yaml
- LIT-20260821-001
- LIT-20260821-005
```

**Relations**

```yaml
- type: motivates
  target: ARTIFACT-20260821-002
  explanation: The exact two-versus-three equation gap is the operational target.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-002
```

## artifacts / ARTIFACT-20260821-002 · Universal three-equation baseline

**Content**

Every curve in P3 can be cut out set-theoretically by three surfaces. Historically this is attributed to Kneser, with broader n-equation results due to Eisenbud-Evans. Thus the global arithmetic rank of I_C is at most three; the open problem asks whether it always drops to the height, namely two, for irreducible C.

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Turns the global problem into a one-equation compression problem and gives a baseline for computations.

**Assumptions**

```yaml
- projective curve in P3
```

**Support**

```yaml
- LIT-20260821-001
```

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-005
  explanation: The three-equation baseline leads to a quotient module with codepth two, but not necessarily codepth
    two for H^2_I(S).
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-002
```

## artifacts / ARTIFACT-20260821-003 · Characteristic-p evidence is a comparison laboratory, not a transfer theorem

**Content**

Positive characteristic supplies strong STCI mechanisms for affine curves and explicit projective examples such as the rational quartic. The evidence suggests studying Frobenius-induced powers, torsion, and characteristic-dependent equations. It does not by itself imply the projective characteristic-zero statement, and reduction mod p is delicate because the required equations may have unbounded degrees or depend essentially on p.

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Maintains a cross-characteristic branch without treating it as a proof strategy by default.

**Assumptions**

```yaml
- No uniform degree bound for characteristic-p equations is currently in the project state
```

**Support**

```yaml
- LIT-20260821-005
```

**Relations**

```yaml
- type: motivates
  target: ARTIFACT-20260821-008
  explanation: The rational quartic changes status with characteristic and can expose the missing mechanism.
  confidence: high
- type: resembles
  target: ARTIFACT-20260821-006
  explanation: Both Frobenius powers and APic torsion can convert a multiple of C into a Cartier/hypersurface
    section, but the connection is presently speculative.
  confidence: low
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-004 · Two equations are a complete-intersection multiple structure supported on C

**Content**

If sqrt((F_a,F_b))=I_C, then X=V(F_a,F_b) is a one-dimensional complete-intersection scheme whose reduced support is C. Conversely any complete-intersection multiple structure on C gives such a pair. For smooth C the hidden scheme may be primitive, quasi-primitive, or thick according to whether one defining surface is locally smooth along all, general, or no points of C. Bezout gives ab=m deg(C), where m is the generic multiplicity.

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Explains how two hypersurfaces evade degree/genus constraints for reduced complete intersections: they create nilpotent thickness along C.

**Assumptions**

```yaml
- C smooth for the primitive/quasi-primitive/thick taxonomy
- F_a,F_b have no other one-dimensional or zero-dimensional support set-theoretically
```

**Support**

```yaml
- LIT-20260821-002
```

**Relations**

```yaml
- type: explains
  target: ARTIFACT-20260821-007
  explanation: The twisted-cubic certificate cuts a nonreduced structure supported on the curve.
  confidence: high
- type: motivates
  target: ARTIFACT-20260821-009
  explanation: The singularity type of the two surfaces controls the possible multiple structure.
  confidence: high
- type: resembles
  target: ARTIFACT-20260821-005
  explanation: Both frameworks encode the existence of a regular sequence with the same radical, but at different
    levels.
  confidence: medium
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-005 · Exact codepth criterion and quasi-cyclicity obstruction

**Content**

Let S=k[x0,x1,x2,x3], I=I_C, and M=H^2_I(S). For a curve, the desired equality sqrt((f,g))=I is equivalent to M having I-codepth two (the higher local cohomology vanishing required by the general theorem is available in this setting as used by Hartshorne-Polini). In particular M must be quasi-cyclic: every finite subset, equivalently every pair of elements, must lie in a cyclic submodule. Failure of quasi-cyclicity would be a counterexample certificate; success is only necessary, not sufficient.

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Replaces unbounded equation search by a module property and offers a potentially finite witness of failure.

**Assumptions**

```yaml
- standard graded homogeneous coordinate ring
- local cohomology conventions of Hartshorne-Polini
```

**Support**

```yaml
- LIT-20260821-001
```

**Relations**

```yaml
- type: resembles
  target: ARTIFACT-20260821-004
  explanation: Coregular sequences are module-theoretic shadows of equations defining the same radical.
  confidence: medium
- type: motivates
  target: MOVE-20260821-004
  explanation: The rational quartic should be tested for quasi-cyclicity alongside surface torsion.
  confidence: high
- type: challenges
  target: ARTIFACT-20260821-006
  explanation: An affine complement gives only one coregular element and may not extend to a length-two sequence.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-006 · Containing-surface criterion via APic and affine complements

**Content**

For a curve C on a surface X meeting Sing(X) only finitely, C is a set-theoretic complete intersection on X exactly when r[C]=m[H] in APic(X) for some positive integers r,m. Locally, the class of C at each singular point on C must therefore be torsion. Separately, the equation of X is coregular on H^2_I(S) exactly when X minus C is affine. The latter supplies one step toward codepth two but does not imply the APic proportionality or a second coregular element.

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Connects the geometric and module frames while sharply distinguishing their strengths.

**Assumptions**

```yaml
- C meets Sing(X) at finitely many points for the cited APic criterion
- C connected for the affine-complement formulation
```

**Support**

```yaml
- LIT-20260821-001
- LIT-20260821-004
```

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-009
  explanation: If smooth surface divisor arithmetic fails, singular local class groups are the remaining geometric
    mechanism.
  confidence: high
- type: explains
  target: ARTIFACT-20260821-011
  explanation: On a smooth quadric the rational quartic class is not proportional to H, explaining unavoidable
    residual divisors.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-007 · Twisted cubic: verified two-equation certificate

**Content**

For the twisted cubic [s:t] -> [s^3:s^2t:st^2:t^3] with coordinates x,y,z,w, set q=xz-y^2 and F=z(yw-z^2)-w(xw-yz). Then sqrt((q,F)) is the twisted-cubic ideal. Verification: on the patch x=1, q gives z=y^2 and F becomes -(w-y^3)^2, so the reduced zero set is the parametrized curve. On x=0, q forces y=0 and F forces z=0, leaving only [0:0:0:1], the missing endpoint of the curve. Both forms vanish under the parametrization. The ideal of the curve still needs three quadratic generators scheme-theoretically.

**Epistemic status**

independently_checked

**Lifecycle status**

active

**Significance**

Calibrates the role of nilpotent multiplicity: a square on an affine patch removes an apparent equation after taking radicals.

**Assumptions**

```yaml
- algebraically closed field
- the patch calculation is interpreted set-theoretically
```

**Support**

```yaml
- experiments/2026-08-21-explicit-examples.md
```

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-004
  explanation: The second equation produces a nonreduced structure supported on the curve.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
```

## artifacts / ARTIFACT-20260821-008 · Rational quartic as the first unresolved laboratory

**Content**

Let C4 be parametrized by [s:t] -> [s^4:s^3t:st^3:t^4]. Its homogeneous ideal is generated by q=xw-yz, g=y^3-x^2z, h=z^3-yw^2, and r=xz^2-y^2w. It is a smooth rational curve of degree four, lies on the smooth quadric q=0 with bidegree (1,3), and is the smallest-degree curve whose STCI status is unresolved in characteristic zero. It is STCI in every positive characteristic according to Hartshorne-Polini's citation of Hartshorne 1979. It already satisfies the weaker condition that some containing surface has affine complement.

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Provides a concrete, low-degree, characteristic-sensitive test case where necessary conditions can be computed explicitly.

**Assumptions**

```yaml
- characteristic zero for the unresolved status
```

**Support**

```yaml
- LIT-20260821-001
- LIT-20260821-003
- LIT-20260821-005
- experiments/2026-08-21-explicit-examples.md
```

**Relations**

```yaml
- type: motivates
  target: ARTIFACT-20260821-009
  explanation: Its smooth-surface divisor arithmetic can be checked completely.
  confidence: high
- type: motivates
  target: ARTIFACT-20260821-011
  explanation: Natural generators permit immediate residual-component experiments.
  confidence: high
- type: challenges
  target: ARTIFACT-20260821-006
  explanation: Q minus C is affine, but C is not STCI on Q; one coregular element is not enough.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-009 · Smooth-along-C containing surfaces obey a numerical identity

**Content**

Let C be a smooth curve of degree d and genus g on an integral degree-s hypersurface X in P3 that is smooth along all of C. If another surface cuts out C set-theoretically on X, then its Cartier divisor on X is mC for some m>0, hence m[C]=t[H]. Intersecting with H and C and using adjunction gives C^2=d^2/s and therefore s(2g-2-(s-4)d)=d^2. For the rational quartic (d,g)=(4,0), this becomes s(14-4s)=16, which has no positive integer solution. Consequently, a hypothetical two-surface presentation of the rational quartic cannot have an integral reduced member smooth along the whole curve; it must exploit singular or nonreduced behavior on C.

**Epistemic status**

independently_checked

**Lifecycle status**

active

**Significance**

Eliminates every surface smooth along the entire rational quartic and focuses the problem on singular divisor-class phenomena.

**Assumptions**

```yaml
- C smooth
- X is an integral hypersurface smooth at every point of C
- the second surface has set-theoretic intersection with X equal to C
```

**Support**

```yaml
- ARTIFACT-20260821-006
- LIT-20260821-003
- LIT-20260821-004
```

**Relations**

```yaml
- type: specializes
  target: ARTIFACT-20260821-006
  explanation: On the smooth-along-C locus, APic proportionality reduces to ordinary Cartier divisor arithmetic.
  confidence: high
- type: explains
  target: ARTIFACT-20260821-011
  explanation: Residual lines on the smooth quadric reflect failure of the required divisor-class proportionality.
  confidence: high
- type: motivates
  target: MOVE-20260821-004
  explanation: The surviving cases require singular local class groups.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-010 · Initial research portfolio and bottleneck

**Content**

The central bottleneck is to control or exploit singularities of containing surfaces without assuming primitive behavior. A balanced program should retain: (i) a falsification branch testing quasi-cyclicity/codepth; (ii) a geometric branch computing APic torsion on singular surfaces through the rational quartic; (iii) a construction branch studying characteristic-p and monomial equations for transferable patterns; (iv) a verification branch checking older ACM and self-linkage claims; and (v) a later high-variance branch on symbolic powers. No branch currently deserves dominance.

**Epistemic status**

speculative

**Lifecycle status**

active

**Significance**

Prevents early lock-in and converts the literature map into bounded moves.

**Support**

```yaml
- ARTIFACT-20260821-003
- ARTIFACT-20260821-005
- ARTIFACT-20260821-006
- ARTIFACT-20260821-009
- LIT-20260821-007
```

**Relations**

```yaml
- type: motivates
  target: MOVE-20260821-004
  explanation: The next move discriminates between the APic and codepth frames on the first unresolved curve.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

## artifacts / ARTIFACT-20260821-011 · Natural quadric-cubic pairs for the rational quartic leave residual rulings

**Content**

For C4 with q=xw-yz and g=y^3-x^2z, both q and g vanish on C4, but they also vanish on the line L=(x=y=0). On the smooth quadric Q, C4 has class (1,3), while a cubic section has class (3,3); the residual divisor class is (2,0), realized here as a doubled ruling line. Similarly q and h=z^3-yw^2 contain the opposite ruling z=w=0. Therefore the most obvious low-degree pair cannot define C4 set-theoretically.

**Epistemic status**

independently_checked

**Lifecycle status**

active

**Significance**

A concrete failed construction whose geometric obstruction generalizes to every second surface paired with the smooth quadric.

**Assumptions**

```yaml
- C4 is viewed as a (1,3)-curve on Q isomorphic to P1 x P1
```

**Support**

```yaml
- ARTIFACT-20260821-008
- experiments/2026-08-21-explicit-examples.md
```

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-009
  explanation: Exhibits the residual component predicted by smooth-surface divisor arithmetic.
  confidence: high
- type: challenges
  target: ARTIFACT-20260821-006
  explanation: Shows concretely that Q minus C affine does not yield a second equation on Q.
  confidence: high
- type: motivates
  target: MOVE-20260821-004
  explanation: Suggests replacing the smooth quadric by singular containing surfaces.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
```

**Failure details**

```yaml
intended_strategy: Pair the unique quadric through C4 with a natural cubic generator.
progress: The pair vanishes on C4 and has the minimal plausible degree type (2,3).
precise_obstruction: The cubic section of Q necessarily has residual divisor class (2,0); for g it is a doubled
  ruling line.
obstruction_character: structural
learned: Any successful presentation must avoid using the smooth quadric as one of the two surfaces and must exploit
  singular surface divisor theory.
suggested_next:
- Compute APic classes on the cuspidal cubic cone
- Classify low-degree singular surfaces containing C4
```

## artifacts / ARTIFACT-20260821-012 · The cuspidal cubic cone has a non-torsion conductor defect

**Content**

Let X_g be the cubic y^3-x^2z=0 containing the rational quartic C. On w=1 its coordinate ring is A=k[z,za^2,za^3], with normalization B=k[z,za,za^2,za^3]. Using z=V^3, tau=UV^2, y=U^2V, x=U^3, the lift of C is U=V^4. Hence F=(U-V^4)^3=x-3yz+3 tau z^2-z^4 cuts out 3 C-tilde on the normalization. Since H=3R and C-tilde=4R, this realizes 3 C-tilde=4H. The conductor preimage is the double line Gamma=(x,y,tau^2). Restricting F gives -z^4(1-3 tau/z^2). Modulo pullbacks from the reduced conductor line, this has additive polar part -3 z^{-2} in W=z^{-1}k[z^{-1}], which is nonzero and torsion-free in characteristic zero. Therefore no positive multiple of 3C-4H vanishes in APic(X_g), and C is not an STCI on this cone.

**Epistemic status**

independently_checked

**Lifecycle status**

active

**Significance**

Exhibits an explicit obstruction invisible on the normalization: the divisor classes are proportional there, but the required relation fails to descend across the nonreduced conductor.

**Assumptions**

```yaml
- The base field is algebraically closed of characteristic zero
- Hartshorne-Polini's normalization-conductor exact sequence and identification of W apply
```

**Support**

```yaml
- LIT-20260821-010
- LIT-20260821-008
- experiments/2026-08-21-explicit-examples.md
```

**Relations**

```yaml
- type: specializes
  target: ARTIFACT-20260821-006
  explanation: Computes the APic proportionality obstruction on one explicit singular containing surface.
  confidence: high
- type: explains
  target: ARTIFACT-20260821-011
  explanation: The residual doubled singular line is reflected by a nonzero additive conductor class.
  confidence: medium
- type: supports
  target: ARTIFACT-20260821-014
  explanation: Separates normalization proportionality from conductor descent.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
- NEIGHBORHOOD-20260821-004
```

## artifacts / ARTIFACT-20260821-013 · The ruled cubic passes local torsion but fails global normalization proportionality

**Content**

Let X_p be the ruled cubic p=xz^2-y^2w=0 containing the rational quartic C. Its singular locus is the line y=z=0, and C meets this line at its two endpoints, which are the pinch points. Thus the local APic groups along C are Z/2 and the local torsion condition is compatible with STCI. On the normalization S isomorphic to Bl_P(P^2), with class notation (a,b)=a l-b e, the hyperplane, conductor preimage, and lifted quartic have classes H=(2,1), Gamma=(1,0), and C-tilde=(2,0). The last class is the strict transform of a conic avoiding P. The equation r(2,0)=m(2,1) has no positive solution, so the necessary proportionality already fails in Pic(S), and hence C is not an STCI on X_p.

**Epistemic status**

independently_checked

**Lifecycle status**

active

**Significance**

Gives a failure mode complementary to the cuspidal cone: local singularity torsion is not sufficient when the global class on the normalization is wrong.

**Assumptions**

```yaml
- The base field is algebraically closed of characteristic zero
- The ruled cubic normalization and class notation are as in Hartshorne-Polini
```

**Support**

```yaml
- LIT-20260821-001
- LIT-20260821-010
- LIT-20260821-008
- experiments/2026-08-21-explicit-examples.md
```

**Relations**

```yaml
- type: specializes
  target: ARTIFACT-20260821-006
  explanation: Computes the APic obstruction on a ruled cubic containing the quartic.
  confidence: high
- type: resembles
  target: ARTIFACT-20260821-012
  explanation: Both eliminate explicit singular cubic surfaces, but at different stages of the normalization-conductor
    analysis.
  confidence: high
- type: supports
  target: ARTIFACT-20260821-014
  explanation: Shows that local torsion and global normalization proportionality must be tested separately.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
- NEIGHBORHOOD-20260821-004
```

## artifacts / ARTIFACT-20260821-014 · A three-stage APic sieve and its mismatch with quotient codepth

**Content**

For a smooth curve C on a nonnormal containing surface X, the APic test naturally separates into three stages: (1) proportionality of the lifted class C-tilde to the hyperplane on the normalization S; (2) torsion of the local almost-Cartier classes at points of C intersect Sing(X); and (3) vanishing, after a common multiple, of the conductor descent or gluing class. The ruled cubic fails stage (1) while satisfying the evident local torsion condition; the cuspidal cone passes stage (1) but fails stage (3) through a torsion-free additive W component. On the module side, g is individually coregular because X_g minus C is affine, whereas the ruled cubic equation p gives codepth at least two only after passing to the quotient module M/pM because X_p minus C is a modification of an affine scheme. Neither fact forces the corresponding surface equation to extend to a length-two coregular sequence. Thus affine complement, quotient codepth, and APic proportionality measure genuinely different layers.

**Epistemic status**

conditionally_derived

**Lifecycle status**

active

**Significance**

Provides a reusable diagnostic that prevents local torsion, normalization arithmetic, conductor descent, and module codepth from being conflated.

**Assumptions**

```yaml
- The APic normalization-conductor exact sequence is available for the chosen surface
- Hartshorne-Polini's coregularity and quotient-codepth results apply
```

**Support**

```yaml
- ARTIFACT-20260821-012
- ARTIFACT-20260821-013
- LIT-20260821-001
- LIT-20260821-010
```

**Relations**

```yaml
- type: generalizes
  target: ARTIFACT-20260821-006
  explanation: Refines the surface reformulation into three independently testable layers.
  confidence: high
- type: challenges
  target: FRAME-20260821-002
  explanation: Shows that favorable quotient-codepth evidence can coexist with failure for the chosen first surface
    equation.
  confidence: high
- type: motivates
  target: MOVE-20260821-005
  explanation: The next discriminating problem is to express the conductor class as a finite local-cohomology
    obstruction to extending g.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
- NEIGHBORHOOD-20260821-004
```

## frames / FRAME-20260821-001

**Interpretation**

The problem asks which complete-intersection multiple structures can be supported on a fixed reduced curve. The decisive data may be the local singularity type of the two surfaces and the filtration of the multiple structure, rather than the reduced ideal alone.

**Central structures**

```yaml
- primitive, quasi-primitive, and thick multiple structures
- normal bundle quotients
- iterated blowup invariants
- multiplicity m with ab=m deg(C)
```

**Organizing artifacts**

```yaml
- ARTIFACT-20260821-004
- ARTIFACT-20260821-007
- ARTIFACT-20260821-009
```

**Organizing neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
```

**Relevant literature**

```yaml
- LIT-20260821-002
- LIT-20260821-003
```

**Major bottlenecks**

```yaml
- Primitive restrictions do not control quasi-primitive or thick structures.
- Common singularities of both surfaces can evade current numerical bounds.
```

**Unexplained or misaligned evidence**

```yaml
- Positive-characteristic equations may correspond to multiple structures of growing or characteristic-dependent
  type.
```

**Competing frames**

```yaml
- FRAME-20260821-002
- FRAME-20260821-003
```

**Discriminating questions**

```yaml
- For the rational quartic, what multiple-structure types occur on its explicit singular containing surfaces?
- Can thick structures be detected from low symbolic powers?
```

**Changes from prior frame**

```yaml
- Initial frame; no predecessor.
```

**Evidence basis**

```yaml
- ARTIFACT-20260821-004
- ARTIFACT-20260821-007
- ARTIFACT-20260821-011
- LIT-20260821-002
- LIT-20260821-003
```

**Uncertainties**

```yaml
- Whether the primitive/quasi-primitive/thick taxonomy remains the best organizing language for singular C.
```

## frames / FRAME-20260821-002

**Interpretation**

The original question is exactly a codepth-two question for H^2_I(S). Counterexamples might be found through a finite failure of quasi-cyclicity, while constructions amount to finding a length-two coregular sequence.

**Central structures**

```yaml
- local cohomology H^2_I(S)
- coregular sequences
- codepth
- quasi-cyclic modules
- Koszul cohomology
```

**Organizing artifacts**

```yaml
- ARTIFACT-20260821-002
- ARTIFACT-20260821-005
- ARTIFACT-20260821-006
```

**Organizing neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

**Relevant literature**

```yaml
- LIT-20260821-001
- LIT-20260821-007
```

**Major bottlenecks**

```yaml
- H^2_I(S) is large and difficult to present computationally.
- Quasi-cyclicity is necessary but not sufficient.
- A coregular element supplied by an affine complement need not extend.
```

**Unexplained or misaligned evidence**

```yaml
- The rational quartic has several coregular surface equations but no known coregular pair.
```

**Competing frames**

```yaml
- FRAME-20260821-001
- FRAME-20260821-003
```

**Discriminating questions**

```yaml
- Can two explicit elements of H^2_I(S) for the rational quartic be shown not to lie in one cyclic submodule?
- Can APic torsion be translated into a coregular extension criterion?
```

**Changes from prior frame**

```yaml
- Initial frame; no predecessor.
```

**Evidence basis**

```yaml
- ARTIFACT-20260821-005
- ARTIFACT-20260821-006
- LIT-20260821-001
```

**Uncertainties**

```yaml
- Whether finite graded truncations can reliably detect non-quasi-cyclicity.
```

## frames / FRAME-20260821-003

**Interpretation**

Choose one surface X containing C. The problem becomes whether [C] is torsion modulo the hyperplane class in APic(X). Smooth surface arithmetic often forbids this, so a universal positive answer would require singular surfaces whose local class groups systematically create the needed torsion; a negative answer may come from proving no containing surface can do so.

**Central structures**

```yaml
- APic(X)
- local class groups at singularities
- normalization and conductor
- affine complement X minus C
- self-linkage
```

**Organizing artifacts**

```yaml
- ARTIFACT-20260821-006
- ARTIFACT-20260821-008
- ARTIFACT-20260821-009
- ARTIFACT-20260821-011
```

**Organizing neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
```

**Relevant literature**

```yaml
- LIT-20260821-003
- LIT-20260821-004
```

**Major bottlenecks**

```yaml
- One must range over all containing surfaces, with unbounded degree and potentially severe singularities.
- Local torsion is necessary but global proportionality may still fail.
```

**Unexplained or misaligned evidence**

```yaml
- The rational quartic has affine complement on a smooth quadric even though its class is non-torsion modulo H.
```

**Competing frames**

```yaml
- FRAME-20260821-001
- FRAME-20260821-002
```

**Discriminating questions**

```yaml
- What is the rational quartic's APic class on the cuspidal cubic cone?
- Which singularity groups can contribute torsion compatible with the global hyperplane class?
```

**Changes from prior frame**

```yaml
- Initial frame; no predecessor.
```

**Evidence basis**

```yaml
- ARTIFACT-20260821-006
- ARTIFACT-20260821-009
- ARTIFACT-20260821-011
- LIT-20260821-004
```

**Uncertainties**

```yaml
- Whether APic computations remain tractable beyond surfaces with ordinary or explicitly normalized singularities.
```

## frames / FRAME-20260821-004

**Interpretation**

On an explicitly normalizable nonnormal containing surface, the STCI-on-X condition should be investigated through a three-stage sieve: proportionality on the normalization, torsion of local almost-Cartier classes, and descent across the conductor. The rational quartic's cuspidal and ruled cubics prove that these stages are not interchangeable. A useful bridge to the exact codepth frame would identify conductor descent with the obstruction to extending a chosen coregular surface equation.

**Central structures**

```yaml
- Picard group of the normalization
- local APic groups
- Cartier divisors on the conductor
- additive polar parts
- extension of coregular sequences
```

**Organizing artifacts**

```yaml
- ARTIFACT-20260821-012
- ARTIFACT-20260821-013
- ARTIFACT-20260821-014
```

**Organizing neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-004
- NEIGHBORHOOD-20260821-003
```

**Relevant literature**

```yaml
- LIT-20260821-001
- LIT-20260821-008
- LIT-20260821-010
```

**Major bottlenecks**

```yaml
- The normalization-conductor exact sequence is surface-specific and may be difficult to compute in higher degree.
- No explicit dictionary between additive conductor classes and local-cohomology coregularity has yet been established.
- Eliminating one containing surface does not constrain arbitrarily high-degree alternatives.
```

**Unexplained or misaligned evidence**

```yaml
- The cuspidal cubic equation is coregular because its complement is affine, yet its APic conductor class prevents
  it from participating in any STCI presentation with that first equation.
- The ruled cubic gives favorable codepth after quotienting even though its normalization class already forbids
  STCI on that surface.
```

**Competing frames**

```yaml
- FRAME-20260821-001
- FRAME-20260821-002
```

**Discriminating questions**

```yaml
- Can the polar part -3z^{-2} be realized as a finite obstruction in H^2_I/gH^2_I?
- For which singularity types is the conductor quotient purely torsion, purely additive, or mixed?
- Can higher-degree containing surfaces be stratified by which sieve stage fails?
```

**Changes from prior frame**

```yaml
- Refines FRAME-20260821-003 by separating normalization arithmetic, local torsion, and conductor descent.
- Adds a concrete proposed bridge to the codepth frame rather than treating APic and modules as merely parallel
  reformulations.
```

**Prior frame ids**

```yaml
- FRAME-20260821-003
```

**Evidence basis**

```yaml
- ARTIFACT-20260821-012
- ARTIFACT-20260821-013
- ARTIFACT-20260821-014
- LIT-20260821-008
- LIT-20260821-010
```

**Uncertainties**

```yaml
- Whether the three-stage decomposition can be made functorial enough for families of containing surfaces.
- Whether the conductor-coregularity bridge is a theorem, an analogy, or false in this generality.
```

## literature / LIT-20260821-001 · Hartshorne-Polini: codepth and necessary conditions for space curves

**Bibliographic identity**

```yaml
authors:
- Robin Hartshorne
- Claudia Polini
title: Quasi-cyclic modules and coregular sequences
year: 2019
venue: arXiv preprint
doi_or_identifier: arXiv:1907.05472
url: https://arxiv.org/abs/1907.05472
```

**Inspection**

```yaml
level: sections and theorems
portions_inspected:
- Introduction
- Theorem 3.1
- Theorem 4.5 and Corollary 4.6
- Proposition 5.2 and Example 5.3
- Theorem 6.2 and Corollary 6.3
- Questions 7.1-7.9 and Example 7.10
access_notes: PDF text extracted locally and checked against the arXiv record.
```

**Content**

For a codimension-r projective variety, set-theoretic complete intersection is characterized by vanishing of higher local cohomology and codepth r of H^r_I(A). For curves in P3, quasi-cyclicity of H^2_I(A) is necessary. A surface equation h is coregular exactly when the complement X minus C is affine. The paper records the rational quartic as the smallest unresolved characteristic-zero example.

**Relevant results or ideas**

```yaml
- Theorem 3.1 gives the exact coregular/codepth characterization.
- Codepth at least two implies quasi-cyclicity, giving a potentially testable necessary condition.
- Proposition 5.2 identifies one coregular element with an affine complement on a containing surface.
- Corollary 6.3 shows every curve admits a containing surface for which the quotient local-cohomology module has
  codepth two; this is weaker than the desired codepth-two statement for H^2_I(A).
- The rational quartic has affirmative answers to the weaker codepth-at-least-one and affine-complement questions.
```

**Unresolved questions**

```yaml
- Is H^2_I(A) quasi-cyclic for the rational quartic?
- Can codepth fail to be two for an irreducible space curve?
- Can the affine-complement condition be strengthened using singular surface class groups?
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Provides an exact algebraic equivalence and several weaker falsifiable conditions without committing the project to equation search.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-005
  explanation: Primary source for the codepth equivalence.
  confidence: high
- type: supports
  target: ARTIFACT-20260821-008
  explanation: Primary source for the rational quartic's frontier status and affine-complement examples.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

## literature / LIT-20260821-002 · Ellia: primitive complete-intersection structures on smooth space curves

**Bibliographic identity**

```yaml
authors:
- Philippe Ellia
title: Complete intersections primitive structures on space curves
year: 2014
venue: arXiv preprint
doi_or_identifier: arXiv:1409.3801
url: https://arxiv.org/abs/1409.3801
```

**Inspection**

```yaml
level: sections and theorems
portions_inspected:
- Introduction
- Section 1 definitions and formulas (1)-(6)
- Proposition 3
- statements surrounding Theorem 15 and Corollary 16
- Remark 18
access_notes: Inspected arXiv HTML/full-text extraction.
```

**Content**

A two-surface set-theoretic presentation is equivalent to a complete-intersection multiple structure supported on C. Ellia separates primitive, quasi-primitive, and thick structures. In the primitive case, degree/genus/normal-bundle formulas leave only finitely many numerical types for a fixed smooth curve, but the resulting conditions do not exclude a single curve from being primitive STCI.

**Relevant results or ideas**

```yaml
- If X=F_a intersect F_b has support C, then deg(X)=ab=m deg(C).
- For a primitive structure of type L, 2g-2+deg(L)(m-1)=d(a+b-4).
- For a fixed smooth C, only finitely many primitive numerical types (a,b,m) are possible.
- The primitive analysis does not address quasi-primitive or thick structures and therefore cannot alone settle
  the original problem.
```

**Unresolved questions**

```yaml
- Can the rational quartic be excluded from the primitive case using stronger local singularity data?
- What invariants remain useful for quasi-primitive and thick structures?
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Makes the scheme structure hidden by the radical explicit and clarifies why singularity type is central.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-004
  explanation: Primary source for the multiple-structure reformulation and taxonomy.
  confidence: high
- type: supports
  target: ARTIFACT-20260821-009
  explanation: Provides the numerical context for singularity-sensitive restrictions.
  confidence: medium
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
```

## literature / LIT-20260821-003 · Jaffe: iterated blowups and conditional restrictions

**Bibliographic identity**

```yaml
authors:
- David B. Jaffe
title: Applications of iterated curve blow-up to set theoretic complete intersections in P3
year: 1995
venue: Journal fur die reine und angewandte Mathematik 464
doi_or_identifier: 10.1515/crll.1995.464.1; arXiv:alg-geom/9410008
url: https://arxiv.org/abs/alg-geom/9410008
```

**Inspection**

```yaml
level: selected sections and theorems
portions_inspected:
- Introduction
- definitions of type p_i(S,C)
- Theorems 10.1 and 10.3
- Theorems 11.1, 11.8, 11.11
- Theorem 12.2
- Theorem 13.1 and rational-quartic degree list
access_notes: PDF text extracted locally.
```

**Content**

Jaffe defines numerical invariants of surface-curve pairs through repeated blowups and derives restrictions on a smooth curve that is the set-theoretic intersection of surfaces. Under hypotheses on singularities or disjoint singular loci, the results bound degrees and force linear normality or genus inequalities. For the rational quartic, a finite list of possible degree pairs is obtained under the disjoint-singular-locus hypothesis, but most cases remain unrealized or unexcluded.

**Relevant results or ideas**

```yaml
- If C is a non-complete-intersection smooth curve and Sing(S) and Sing(T) are disjoint, then both surface degrees
  are less than 2 deg(C)^4.
- For the rational quartic under that hypothesis, Jaffe lists finitely many possible degree pairs.
- When S is normal and deg(C)>deg(S), a set-theoretic presentation forces C to be linearly normal.
- The results show that common or sufficiently bad singularities are an escape hatch from many numerical obstructions.
```

**Unresolved questions**

```yaml
- Which candidate degree pairs for the rational quartic can actually occur?
- Can blowup invariants control cases where the two surfaces have common singularities on C?
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Turns singularity restrictions into computable necessary conditions and warns that unconditional degree searches miss the hardest cases.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-009
  explanation: Primary evidence that hypothetical rational-quartic presentations must exploit singularities.
  confidence: high
- type: motivates
  target: MOVE-20260821-004
  explanation: Motivates explicit study of low-degree singular containing surfaces.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
```

## literature / LIT-20260821-004 · Hartshorne-Polini: almost-Cartier divisor groups of singular surfaces

**Bibliographic identity**

```yaml
authors:
- Robin Hartshorne
- Claudia Polini
title: Divisor class groups of singular surfaces
year: 2015
venue: Transactions of the American Mathematical Society 367
doi_or_identifier: arXiv:1301.3222
url: https://arxiv.org/abs/1301.3222
```

**Inspection**

```yaml
level: section
portions_inspected:
- Section 7, especially Proposition 7.1, Corollaries 7.2 and 7.4, Proposition 7.5, Examples 7.12-7.18, Remarks
  7.19-7.21
access_notes: Full PDF available; inspection concentrated on the STCI section.
```

**Content**

For a curve C on a surface X meeting Sing(X) only finitely, C is a set-theoretic complete intersection on X exactly when rC=mH in APic(X) for some positive r,m. Local torsion at singularities is therefore necessary. On surfaces with ordinary singularities in characteristic zero, smooth STCI curves are forced into self-linkage and can meet the double locus only at pinch points. Explicit examples show torsion orders and STCI behavior can vary non-openly in algebraic families.

**Relevant results or ideas**

```yaml
- Global STCI-on-X is a torsion/proportionality condition in APic(X) modulo the hyperplane class.
- Local APic contributions distinguish curves with the same pullback class on the normalization.
- On ordinary singular surfaces in characteristic zero, the possible smooth STCI curves are rare and often self-linked.
- Torsion in multiplicative local groups can occur at roots of unity, while additive characteristic-zero pieces
  are torsion-free.
```

**Unresolved questions**

```yaml
- Compute the rational quartic's APic class on its cuspidal cubic cone and other containing surfaces.
- Identify which singularity types can supply the needed torsion without forcing residual components.
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Provides the clearest bridge between equation existence and singular surface geometry.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-006
  explanation: Primary source for the APic torsion criterion.
  confidence: high
- type: motivates
  target: MOVE-20260821-004
  explanation: Directly suggests computing local and global divisor classes for the rational quartic.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
```

## literature / LIT-20260821-005 · Characteristic-p affine theorem and the projective rational quartic

**Bibliographic identity**

```yaml
authors:
- R. C. Cowsik
- M. V. Nori
- Robin Hartshorne
title: Affine curves in characteristic p are set theoretic complete intersections; Complete intersections in characteristic
  p > 0
year: 1978
venue: Inventiones Mathematicae 45; American Journal of Mathematics 101 (1979)
doi_or_identifier: 10.1007/BF01390268; 10.2307/2373984
url: https://doi.org/10.1007/BF01390268
```

**Inspection**

```yaml
level: metadata, abstracts, and multiple primary-paper citation contexts
portions_inspected:
- Bibliographic metadata and theorem summaries
- Hartshorne-Polini Example 7.10 citation to Hartshorne 1979
- Jaffe discussion of the characteristic-p rational quartic
access_notes: The original papers were not fully inspected in this cycle.
```

**Content**

Cowsik-Nori prove that affine curves over a field of positive characteristic are set-theoretic complete intersections. Hartshorne's 1979 paper supplies positive-characteristic projective examples, including the monomial rational quartic used here. The affine theorem must not be applied to the affine cone over a projective curve without additional argument: the cone over a projective curve is a surface.

**Relevant results or ideas**

```yaml
- Positive characteristic has powerful Frobenius-based mechanisms absent in characteristic zero.
- The rational quartic is STCI in every positive characteristic according to Hartshorne-Polini's theorem-level
  citation.
- The exact characteristic-p equations and their dependence on p remain to be extracted from the original source.
```

**Unresolved questions**

```yaml
- Can the positive-characteristic equations be lifted, averaged, or interpreted through torsion in a way informative
  in characteristic zero?
- Which part of the construction fails integrally or in characteristic zero?
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Creates a controlled comparison case and prevents an affine/projective category error.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-003
  explanation: Supports the characteristic and affine/projective distinction.
  confidence: high
- type: supports
  target: ARTIFACT-20260821-008
  explanation: Supports positive-characteristic solvability of the rational quartic.
  confidence: medium
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
```

## literature / LIT-20260821-006 · Thoma and Robbiano-Valla: constructive classes and monomial curves

**Bibliographic identity**

```yaml
authors:
- Apostolos Thoma
- Lorenzo Robbiano
- Giuseppe Valla
title: On the set-theoretic complete intersection problem for monomial curves in An and Pn; On set-theoretic complete
  intersections in the projective space
year: 1993
venue: MPI preprint and earlier projective-space papers
doi_or_identifier: MPI/93-86
url: https://archive.mpim-bonn.mpg.de/948/1/preprint_1993_86.pdf
```

**Inspection**

```yaml
level: selected introduction, statements, and bibliography
portions_inspected:
- Definition and introduction
- summary of known projective cases
- construction claims
- references
access_notes: OCR quality is imperfect. Original cited papers on all ACM curves were not fully inspected.
```

**Content**

The literature develops explicit constructions for many affine and projective monomial curves and records arithmetically Cohen-Macaulay curves in P3 as a known STCI class. These techniques are valuable for positive examples but do not encompass the rational quartic, which is not arithmetically Cohen-Macaulay.

**Relevant results or ideas**

```yaml
- Large special classes admit explicit equations up to radical.
- Projective monomial behavior depends sharply on characteristic and Cohen-Macaulayness.
- Constructive extension techniques may generate test families but can bias the project toward already favorable
  combinatorics.
```

**Unresolved questions**

```yaml
- Inspect the original proof and exact hypotheses for the ACM-curve statement.
- Determine whether any constructive monomial technique degenerates to the rational quartic in characteristic
  zero.
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Supplies a positive-example base class and warns against treating monomial constructions as representative of arbitrary curves.

**Relations**

```yaml
- type: motivates
  target: ARTIFACT-20260821-010
  explanation: Motivates maintaining a construction branch alongside obstruction branches.
  confidence: medium
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
```

## literature / LIT-20260821-007 · Symbolic Rees algebras as a sufficient but non-diagnostic route

**Bibliographic identity**

```yaml
authors:
- Clare D'Cruz
- Mousumi Mandal
- J. K. Verma
- Eloisa Grifo
- Craig Huneke
- Vasudevan Mukundan
title: Symbolic Rees algebras and set-theoretic complete intersections; Symbolic Rees algebras
year: 2023
venue: Journal of Algebra 630; survey arXiv:2012.01617
doi_or_identifier: 10.1016/j.jalgebra.2023.04.011; arXiv:2012.01617
url: https://arxiv.org/abs/2210.05886
```

**Inspection**

```yaml
level: abstract, introduction, and survey sections
portions_inspected:
- Abstract and introduction of the 2023 paper
- survey discussion of space monomial curves and non-Noetherian symbolic Rees algebras
access_notes: Not inspected as a direct projective-space theorem.
```

**Content**

Finite generation of a symbolic Rees algebra can imply set-theoretic complete-intersection conclusions in important affine height-(d-1) settings and yields constructive information for special homogeneous ideals. But some space monomial curve primes have non-Noetherian symbolic Rees algebras while the curves are independently known to be STCI. Therefore non-Noetherianity is not a counterexample certificate.

**Relevant results or ideas**

```yaml
- Symbolic powers can encode equations and multiplicity structures.
- Noetherian symbolic Rees algebra is a useful sufficient mechanism in its scope.
- Failure of finite generation does not imply failure of STCI.
```

**Unresolved questions**

```yaml
- Which symbolic-power signatures correlate with codepth or APic torsion for projective space curves?
- Can bounded symbolic-degree searches be useful for the rational quartic even without finite generation?
```

**Epistemic status**

literature_supported

**Lifecycle status**

peripheral

**Significance**

A useful construction and experiment source, but currently weak as an obstruction framework for the central projective problem.

**Relations**

```yaml
- type: resembles
  target: ARTIFACT-20260821-004
  explanation: Both encode nonreduced structures supported on a reduced curve, but via different algebraic packages.
  confidence: medium
- type: motivates
  target: ARTIFACT-20260821-010
  explanation: Suggests a bounded symbolic-power experiment branch.
  confidence: low
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-002
```

## literature / LIT-20260821-008 · Craighero-Gattazzo: no smooth rational quartic is STCI on a cubic surface

**Bibliographic identity**

```yaml
authors:
- P. C. Craighero
- R. Gattazzo
title: No rational nonsingular quartic curve C_4 in P^3 can be set-theoretic complete intersection on a cubic
  surface
year: 1989
venue: Rendiconti del Seminario Matematico della Universita di Padova 81, 171-192
doi_or_identifier: EuDML 108133; NUMDAM RSMUP_1989__81__171_0
url: https://www.numdam.org/item/RSMUP_1989__81__171_0.pdf
```

**Inspection**

```yaml
level: theorem and relevant propositions
portions_inspected:
- Introduction and notation
- Proposition 2 on cubic cones
- The final theorem and its case division
- Remark 3 on exceptional rulings
access_notes: Full PDF inspected through NUMDAM text extraction; OCR is imperfect but the theorem statement and
  proof structure are clear.
```

**Content**

Over an algebraically closed field of characteristic zero, a nonsingular rational quartic curve is not a set-theoretic complete intersection on any reduced irreducible cubic surface containing it. The proof divides cubic surfaces into those nonsingular in codimension one, cones, ruled cubics of general type, and Cayley-type ruled cubics. In the cone case the quartic must pass through the vertex, and projection from the vertex would give an impossible birational map from a rational curve to an elliptic plane cubic. For ruled cubics, exceptional rulings meeting the quartic more often than the generic ruling drive the obstruction.

**Relevant results or ideas**

```yaml
- The entire degree-three containing-surface stratum is excluded, not merely the two explicit cubics computed
  in this move.
- The proof uses different geometry for cones and ruled surfaces, consonant with the two different APic failure
  modes found explicitly.
- The exceptional-ruling heuristic was suggested by the authors as potentially useful on higher-degree ruled surfaces.
```

**Unresolved questions**

```yaml
- Can the classical exceptional-ruling argument be reformulated uniformly in normalization-conductor or local-cohomology
  language?
- Which parts survive for degree at least four or in positive characteristic?
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Closes all cubic surfaces for the rational-quartic laboratory and independently corroborates the two explicit obstructions.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-012
  explanation: Its cone case independently implies non-STCI on the cuspidal cubic cone.
  confidence: high
- type: supports
  target: ARTIFACT-20260821-013
  explanation: Its ruled-cubic cases independently imply non-STCI on the explicit ruled cubic.
  confidence: high
- type: motivates
  target: ARTIFACT-20260821-014
  explanation: The classical case split invites a modern invariant-based comparison.
  confidence: medium
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
- NEIGHBORHOOD-20260821-004
```

## literature / LIT-20260821-009 · Thoma: characteristic-zero binomial pairs do not solve the rational quartic

**Bibliographic identity**

```yaml
authors:
- Apostolos Thoma
title: Ideal theoretic complete intersections in P^3_k
year: 1989
venue: Proceedings of the American Mathematical Society 107(2), 341-345
doi_or_identifier: 10.1090/S0002-9939-1989-0984817-6
url: https://doi.org/10.1090/S0002-9939-1989-0984817-6
```

**Inspection**

```yaml
level: abstract, introduction, and main criterion
portions_inspected:
- Abstract
- Introduction
- Theorems 2.1 and 2.2
- related AMS record for monomial curves on binomial surfaces
access_notes: The article text was inspected through an author-uploaded scan; bibliographic metadata and the companion
  article were checked against the AMS issue record.
```

**Content**

For projective monomial curves in P^3 over an algebraically closed field of characteristic zero, being a set-theoretic complete intersection on two binomial surfaces is equivalent to being an ideal-theoretic complete intersection. The rational quartic has a four-generator prime ideal and is not an ideal-theoretic complete intersection, so no pair of binomial surfaces can solve it. A companion result states that the twisted cubic is the only smooth monomial curve that is an STCI on a binomial surface in characteristic zero. In positive characteristic, Moh's theorem gives the sharply different affirmative behavior for monomial curves.

**Relevant results or ideas**

```yaml
- Restricting equation search to binomials is provably incomplete for the characteristic-zero rational quartic
  problem.
- The toric symmetry of the curve does not imply a toric two-equation presentation.
- The characteristic boundary agrees with the modern statement that the rational quartic is STCI in positive characteristic
  but unresolved in characteristic zero.
```

**Unresolved questions**

```yaml
- Can non-binomial perturbations of toric containing surfaces exploit conductor data unavailable to binomial pairs?
- Is there a module-theoretic signature of Thoma's binomial obstruction?
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Closes a natural but overly narrow equation-search strategy and records a precise characteristic-sensitive boundary.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-011
  explanation: The residual lines in the most natural binomial pairs are instances of a general characteristic-zero
    limitation on binomial pairs.
  confidence: medium
- type: challenges
  target: ARTIFACT-20260821-008
  explanation: Its toric appearance is not by itself a promising source of a two-binomial presentation.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-003
```

## literature / LIT-20260821-010 · Hartshorne-Polini: normalization and conductor groups for the two cubic models

**Bibliographic identity**

```yaml
authors:
- Robin Hartshorne
- Claudia Polini
title: Divisor class groups of singular surfaces
year: 2015
venue: Transactions of the American Mathematical Society 367
doi_or_identifier: arXiv:1301.3222
url: https://arxiv.org/abs/1301.3222
```

**Inspection**

```yaml
level: examples and exact sequences
portions_inspected:
- Theorem 5.1
- Proposition 5.4 and Note 5.5
- Example 5.6(e)
- Examples 6.3, 6.8, and 6.9
- Example 7.12 and Remark 7.11
access_notes: Full arXiv PDF re-inspected locally; this record complements LIT-20260821-004, whose original inspection
  focused on Section 7.
```

**Content**

For a double line in characteristic zero, the nilpotent Cartier-divisor contribution is the additive vector space W=y^{-1}k[y^{-1}], hence torsion-free. For the cone over a plane cuspidal cubic, the normalization is the cone over the twisted cubic; the inverse image of the singular line is a planar double line, Pic(X) maps isomorphically to Pic(S), and APic(X) fits into an exact sequence with Pic(S), the conductor quotient Cart(Gamma)/Cart(L), and local class group Z/3 at the vertex. For the ordinary ruled cubic, the normalization is a cubic scroll and local APic at pinch points is Z/2. Example 7.12 shows that a smooth STCI on that ruled cubic must be a twisted cubic.

**Relevant results or ideas**

```yaml
- Additive conductor components cannot be killed by taking multiples in characteristic zero.
- The cuspidal cone separates normalization class arithmetic from conductor descent.
- The ruled cubic separates local pinch-point torsion from global Picard proportionality.
```

**Unresolved questions**

```yaml
- Compute analogous conductor polar parts for higher-degree nonnormal containing surfaces.
- Translate the conductor quotient into local-cohomology or coregularity data.
```

**Epistemic status**

literature_supported

**Lifecycle status**

active

**Significance**

Supplies the exact structural groups needed for the explicit calculations in MOVE-20260821-004.

**Relations**

```yaml
- type: supports
  target: ARTIFACT-20260821-012
  explanation: Identifies the double-line additive group and the cuspidal-cone exact sequence.
  confidence: high
- type: supports
  target: ARTIFACT-20260821-013
  explanation: Identifies the ruled-cubic normalization and pinch-point local groups.
  confidence: high
- type: specializes
  target: LIT-20260821-004
  explanation: Records source portions newly relevant to the explicit rational-quartic move.
  confidence: high
```

**Conceptual neighborhoods**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-003
- NEIGHBORHOOD-20260821-004
```

## literature / LITSEARCH-20260821-001

**Reason for search**

Initialize literature memory for the characteristic-zero two-surface problem and identify reliable entry points for multiple structures, local cohomology, singular surfaces, explicit examples, and symbolic powers.

**Knowledge gap**

The repository had no prior source records. Needed theorem-level confirmation of the open status, the smallest unresolved example, known general bounds, and frameworks that yield necessary or sufficient conditions.

**Frame or trigger**

Project initialization with no incumbent frame.

**References found**

```yaml
- LIT-20260821-001
- LIT-20260821-002
- LIT-20260821-003
- LIT-20260821-004
- LIT-20260821-005
- LIT-20260821-006
- LIT-20260821-007
```

**Negative findings**

```yaml
- No primary source resolving the characteristic-zero problem or the rational quartic was found under the recorded
  searches; this is search-limited, not a claim of exhaustive nonexistence.
- The characteristic-p affine theorem of Cowsik-Nori does not directly apply to a projective curve in P3 by taking
  its affine cone, since the cone has dimension two.
- Finite generation of a symbolic Rees algebra is not a necessary condition for a curve to be a set-theoretic
  complete intersection.
```

**Terminology learned**

```yaml
- arithmetic rank
- coregular sequence
- codepth
- quasi-cyclic module
- primitive, quasi-primitive, and thick multiple structure
- almost-Cartier divisor class group APic
- self-linked curve
- modification of an affine
```

**New gaps**

```yaml
- Obtain and inspect the original Hartshorne 1979 construction for the rational quartic in every positive characteristic.
- Inspect the exact scope and proof of the older claim that arithmetically Cohen-Macaulay curves in P3 are set-theoretic
  complete intersections.
- Trace post-2019 citations to Hartshorne-Polini beyond general web indexing.
- Determine whether the rational quartic's local cohomology module is known to be quasi-cyclic.
```

**Search limitations**

```yaml
- Several older journal papers were accessible only through metadata, abstracts, citation contexts, or OCR snippets.
- No MathSciNet or zbMATH authenticated search was available.
- The post-2019 citation search was broad but not exhaustive.
```

**Conclusion**

The open status is well supported through 2019 primary literature and later source checks. The rational quartic is the right first laboratory. Three mature frameworks coexist, but none currently yields a decisive obstruction in the singular case.

**Follow up**

```yaml
- Run a focused citation-chain search from Hartshorne-Polini 2019 and Jaffe 1995.
- Inspect original characteristic-p constructions separately from the characteristic-zero program.
- Search the surface-singularity/APic literature after the first explicit rational-quartic surface calculations.
```

## literature / LITSEARCH-20260821-002

**Reason for search**

After recalling the project's stored literature and deriving two explicit cubic-surface obstructions, determine whether those cases or the monomial nature of the rational quartic were already covered by sharper published results.

**Knowledge gap**

Whether all cubic containing surfaces are excluded, and whether a two-binomial presentation remains possible in characteristic zero.

**Frame or trigger**

FRAME-20260821-003; explicit conductor and normalization computations

**Prior searches recalled**

```yaml
- LITSEARCH-20260821-001
```

**Prior literature recalled**

```yaml
- LIT-20260821-001
- LIT-20260821-003
- LIT-20260821-004
- LIT-20260821-010
```

**References found**

```yaml
- LIT-20260821-008
- LIT-20260821-009
```

**Negative findings**

```yaml
- No overlooked two-binomial characteristic-zero construction exists for the rational quartic.
- The cached Jaffe arXiv PDF is the 1995 iterated-blowup paper, not the 1989 Math. Ann. paper cited for cones.
```

**Terminology learned**

```yaml
- cubic ruled surface of general type
- Cayley-type ruled cubic
- binomial set-theoretic complete intersection
```

**New gaps**

```yaml
- Obtain and inspect the exact Jaffe 1989 theorem if its invariant formulation becomes necessary.
- Inspect the 1986 proof excluding two quartic surfaces when the degree-four frontier is selected.
```

**Search limitations**

```yaml
- OCR in the 1989 NUMDAM scan suppresses some displayed formulas.
- The Thoma article was read from a secondary-hosted author scan, with metadata checked against AMS.
```

**Conclusion**

The degree-three surface stratum and the two-binomial strategy are both closed in characteristic zero. The explicit APic computations remain useful as a modern explanation of distinct failure mechanisms rather than as new non-STCI cases.

**Follow up**

```yaml
- Translate the conductor defect into coregularity language.
- Queue a separate reconstruction of the degree-four obstruction literature.
```

## neighborhoods / NEIGHBORHOOD-20260821-001 · Multiple structures, divisor classes, and surface singularities

**Members**

```yaml
- ARTIFACT-20260821-004
- ARTIFACT-20260821-006
- ARTIFACT-20260821-007
- ARTIFACT-20260821-009
- LIT-20260821-002
- LIT-20260821-003
- LIT-20260821-004
```

**Explanation**

These records treat a two-equation presentation as a complete-intersection thickening supported on C and ask how a containing surface's Cartier or almost-Cartier divisor group permits a multiple of C to become a hypersurface section. The higher-order connection is not reducible to pairwise logical implication because normal-bundle data, global class proportionality, and local singularity torsion interact simultaneously.

**Interpretive status**

supported

**Lifecycle status**

active

**Source artifacts**

```yaml
- ARTIFACT-20260821-004
- ARTIFACT-20260821-006
- ARTIFACT-20260821-009
```

**Notes**

This neighborhood contains both construction and obstruction mechanisms. Primitive-case restrictions should not be silently extended to thick structures.

## neighborhoods / NEIGHBORHOOD-20260821-002 · Arithmetic rank through local cohomology and symbolic powers

**Members**

```yaml
- ARTIFACT-20260821-001
- ARTIFACT-20260821-002
- ARTIFACT-20260821-005
- ARTIFACT-20260821-006
- LIT-20260821-001
- LIT-20260821-007
```

**Explanation**

These records replace or approximate equation existence by module and filtration data: codepth is equivalent, quasi-cyclicity is necessary, an affine complement supplies one coregular element, and symbolic powers can sometimes construct equations. The neighborhood preserves the fact that these implications have different strengths.

**Interpretive status**

supported

**Lifecycle status**

active

**Source artifacts**

```yaml
- ARTIFACT-20260821-005
- LIT-20260821-001
```

**Notes**

A priority experiment is to seek finite witnesses against quasi-cyclicity for the rational quartic.

## neighborhoods / NEIGHBORHOOD-20260821-003 · Rational quartic laboratory across characteristic, surfaces, and modules

**Members**

```yaml
- ARTIFACT-20260821-003
- ARTIFACT-20260821-004
- ARTIFACT-20260821-005
- ARTIFACT-20260821-006
- ARTIFACT-20260821-008
- ARTIFACT-20260821-009
- ARTIFACT-20260821-011
- LIT-20260821-001
- LIT-20260821-003
- LIT-20260821-005
- MOVE-20260821-004
```

**Explanation**

The rational quartic simultaneously exhibits positive-characteristic solvability, characteristic-zero uncertainty, affine complements on containing surfaces, failure on the smooth quadric, and unavoidable singularity dependence. It is therefore the first place to compare the active frames on common evidence.

**Interpretive status**

supported

**Lifecycle status**

active

**Source artifacts**

```yaml
- ARTIFACT-20260821-008
- ARTIFACT-20260821-009
- ARTIFACT-20260821-011
```

**Notes**

Do not infer that failure of natural low-degree pairs predicts a negative answer; the unresolved presentations may have high degree and severe common singularities.

## neighborhoods / NEIGHBORHOOD-20260821-004 · Normalization, local torsion, and conductor descent as separate APic layers

**Members**

```yaml
- ARTIFACT-20260821-006
- ARTIFACT-20260821-012
- ARTIFACT-20260821-013
- ARTIFACT-20260821-014
- LIT-20260821-008
- LIT-20260821-010
- FRAME-20260821-004
- MOVE-20260821-005
```

**Explanation**

The two explicit cubic surfaces show that APic proportionality is not a single undifferentiated torsion test. The lifted divisor class, local singularity classes, and conductor gluing class can succeed or fail independently, and their relationship to coregularity remains only partially understood.

**Interpretive status**

supported

**Lifecycle status**

active

**Source artifacts**

```yaml
- ARTIFACT-20260821-012
- ARTIFACT-20260821-013
- ARTIFACT-20260821-014
```

**Notes**

The three-stage sieve is a working organization, not a theorem asserted for every singular surface without hypotheses on normalization and conductor.

## runs / EVENT-20260821-001

**Outcome**

Started literature recall and baseline search without an incumbent frame.

**Evidence**

```yaml
- PROJ-20260821-001
```

**Summary**

Initialized the first lead cycle from an empty mathematical research state.

## runs / EVENT-20260821-002

**Outcome**

A fresh external search was justified by a documented knowledge gap.

**Evidence**

```yaml
- PROJ-20260821-001
- research-state did not exist before initialization
```

**Summary**

Inspected project literature memory and found no prior records.

## runs / EVENT-20260821-003

**Outcome**

Established a conservative baseline and a verification backlog for older sources.

**Evidence**

```yaml
- LITSEARCH-20260821-001
- LIT-20260821-001
- LIT-20260821-002
- LIT-20260821-003
- LIT-20260821-004
- LIT-20260821-005
- LIT-20260821-006
- LIT-20260821-007
```

**Summary**

Completed the first source search and recorded seven literature artifacts.

## runs / EVENT-20260821-004

**Outcome**

The smooth quadric was eliminated as a possible member of a rational-quartic STCI pair.

**Evidence**

```yaml
- experiments/2026-08-21-explicit-examples.md
- ARTIFACT-20260821-011
```

**Summary**

Verified the twisted-cubic certificate and recorded a structural failure of natural rational-quartic pairs.

## runs / EVENT-20260821-005

**Outcome**

Selected singular-surface APic versus codepth analysis as the next discriminating move.

**Evidence**

```yaml
- NEIGHBORHOOD-20260821-001
- NEIGHBORHOOD-20260821-002
- NEIGHBORHOOD-20260821-003
```

**Summary**

Created three competing initial frames and integrated them around the rational quartic.

## runs / EVENT-20260821-006

**Outcome**

Research state is ready for a successor or for execution of MOVE-20260821-004. No artifact status promotions or reinterpretations were needed because all artifacts were created in this cycle.

**Evidence**

```yaml
- ARTIFACT-20260821-009
- ARTIFACT-20260821-010
- MOVE-20260821-004
```

**Summary**

Integrated the initial literature, conceptual, and experimental moves into a durable research frontier.

## runs / EVENT-20260821-007

**Outcome**

Focused on the cuspidal cubic cone y^3-x^2z=0 and the ruled cubic xz^2-y^2w=0.

**Evidence**

```yaml
- MOVE-20260821-004
- ARTIFACT-20260821-011
```

**Summary**

Started the selected comparison of the rational quartic on two singular cubic containing surfaces.

## runs / EVENT-20260821-008

**Outcome**

Recovered the torsion-free additive conductor group W, the cuspidal-cone exact sequence, and the ruled-cubic normalization and pinch-point classes.

**Evidence**

```yaml
- LIT-20260821-010
```

**Summary**

Recalled and re-inspected the stored Hartshorne-Polini source before conducting any new external search.

## runs / EVENT-20260821-009

**Outcome**

Located the theorem excluding every cubic containing surface and a theorem excluding every two-binomial presentation for the rational quartic in characteristic zero.

**Evidence**

```yaml
- LITSEARCH-20260821-002
- LIT-20260821-008
- LIT-20260821-009
```

**Summary**

Searched for prior all-cubic and monomial-pair results after the explicit calculations exposed the relevant vocabulary.

## runs / EVENT-20260821-010

**Outcome**

The cuspidal cone is recorded as a conductor-descent failure; the ruled cubic as a normalization-proportionality failure; the module comparison remains conditional.

**Evidence**

```yaml
- experiments/2026-08-21-explicit-examples.md
- LIT-20260821-008
- LIT-20260821-010
```

**Summary**

Created durable records for two complementary cubic-surface obstructions and their cross-frame interpretation.

## runs / EVENT-20260821-011

**Outcome**

The cyclic-cover identity, ruled-cubic singular line, Picard classes, and non-STCI conclusions agree across computation and literature.

**Evidence**

```yaml
- experiments/explicit_examples.py
- experiments/2026-08-21-explicit-examples.md
- LIT-20260821-008
- LIT-20260821-010
```

**Summary**

Cross-checked the explicit formulas against symbolic identities, Hartshorne-Polini's exact sequences, and the independent all-cubic theorem.

## runs / EVENT-20260821-012

**Outcome**

MOVE-20260821-004 is completed; MOVE-20260821-005 is selected next; degree-four literature reconstruction is queued as MOVE-20260821-006.

**Evidence**

```yaml
- ARTIFACT-20260821-012
- ARTIFACT-20260821-013
- ARTIFACT-20260821-014
- LIT-20260821-008
```

**Summary**

Completed the two-surface APic comparison and selected a bounded bridge problem as the next move.

## runs / EVENT-20260821-013

**Outcome**

The older frame remains preserved; FRAME-20260821-004 is a derived refinement rather than a replacement.

**Evidence**

```yaml
- FRAME-20260821-004
- NEIGHBORHOOD-20260821-004
```

**Summary**

Created a refined APic frame separating normalization proportionality, local torsion, and conductor descent.

## tasks / MOVE-20260821-004

**Completion summary**

The rational quartic was analyzed on the cuspidal cubic cone and an ordinary ruled cubic. The first passes normalization proportionality but has a non-torsion additive conductor defect; the second passes the local pinch-point torsion test but fails global normalization proportionality. Literature search then located the stronger theorem excluding every cubic containing surface. The comparison was related to affine complements and quotient codepth.
