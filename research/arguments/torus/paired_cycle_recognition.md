# Which projected tests recognize an actual cycle?

In characteristic zero start with a proper homogeneous pair and its
**entire** translated cycle. After the fixed endpoint factor is removed,
the [Chow section](chow_section_spectral_geometry.md) is
\(\prod(w_iX+u_iY+v_iW)^{n_i}\). Factorization recovers the paired
positions. Setting \((X,Y,W)=(0,-B,A)\) retains only \(q_i=u_i/v_i\)
and total mass on each ray.

## Three losses of information

* In fixed coordinates [actual octic pairs](residue_moments_and_joint_spectrum.md#first-polars-can-coincide-on-different-actual-cycles)
  have \(\xi^8=1,\rho=\pm c\) over each root, giving
  \(H=(A^8-B^8)^2,\ K=0\) and second moment \(2c^2\) per root.
  [Actual reduced quartic pairs](residue_moments_and_joint_spectrum.md#5-equal-marginal-spectra-different-actual-ci-cycles)
  with \([1\pm\xi:\xi:1],\ \xi^4+\xi^2-1=0\) have equal marginals
  but mixed sums \(\mp2\). On [two twelve-mark arrangements](framed_collision_restrictions.md#7-same-spectrum-different-realizability)
  with the same spectrum only one is realized in the stated type.
* On \(L:Au+Bv=1\), [R-0162](../../results/common_collision_restrictions.md)
  uses **cut lengths** \(e_{i,L}\) on the carrier of degree
  \(d_L=3\) for \(B=0\), 4 otherwise. For \(a\le b\), strict
  \(4\sum e_{i,L}>ad_L\) forces this factor of \(F_a\). One
  \(H(0,0)=1\) of weighted degree at most \(b\) for weights \(3,4\)
  per orientation must satisfy simultaneously
  \[
  \prod_{i\in L}(1-q_iX)^{e_{i,L}}\mid H(X^2(A+BX),X^3(A+BX)).
  \]
  When the factors with powers \(r_L\) fill \(F_a\), equality there,
  \(\sum_{i\in L}e_{i,L}=d_L b/4,\ n_i=\sum_{L\ni i}r_Le_{i,L}\)
  suffice. For mixed orientations use the two weighted systems with opposite-factor vanishings.
* [R-0089](../../results/quartic_quintic_nonzero_first_moment.md)
  refutes [universal vanishing](universal_first_moment_proof_boundary.md)
  by masses \(3,2\) at \(1,-1\), \(M_1=1\). [R-0147](../../results/quartic_quintic_ideal_fiber.md)
  determines geometric ideals over this Chow point in characteristic
  different from two, a smooth \(\mathbf G_m\) fiber in characteristic
  zero but tangent dimension at least three in characteristic three.
  The provisional [ACM argument](../../investigations/proof-audit/dec31-source-reconciliation/earlier/ACM-45.md)
  tests a singleton's triple against its linked double. A cubic through
  the triple would violate cohomology of the double. Linking just the
  reduction leaves a one-dimensional deficiency. The [alternative
  descent](../../investigations/proof-audit/source-recovery/dec07-17/notes/Quartic-quintic-descent.md)
  uses a fourth layer and Bézout instead.

## Other tests with narrower input

The following recovered claims are provisional. On the [stable test
curve](../../investigations/proof-audit/source-recovery/dec18-24/notes/STCI-hubsch-test-curves.md)
the extra point moves and the log line is \(\omega_\pi(\Sigma)\).
Global branch residues cancel between ends. Rosenlicht cancellation
is required at **each** endpoint. The [two unit cuts](../../investigations/proof-audit/source-recovery/dec18-24/notes/STCI-collision-moments.md)
on \(u=1\) have log zero 0, whereas masses \(3,2\) give \(-1/5\).
In a reduced \((6,8)\) example two poles at 1 have slopes \(1,1/2\)
and exceptional zero \(3/4\). A [smoothing](../../investigations/proof-audit/source-recovery/dec18-24/notes/STCI-smoothing-the-collisions.md)
can preserve \((q-h)(q-2h)+\lambda h=0,\ h=1/v\) without preserving
the large collisions. One still needs the other equation and properness.
In the stated [plane CI](../../investigations/proof-audit/source-recovery/dec18-24/notes/STCI-characters-and-residuals.md)
the least Jacobian representative degrees at nonzeros, ordinary and
exceptional zeros off poles are respectively \(e,e-2,e-4\),
\(e=a+b-2\).

[One coefficient](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-One-Coefficient.tex)
gives normalized \((1-T)^4\) for \(y^2(xy-zw),x^4+y^4-z^3w-zw^3\)
despite a doubled plane section. Its other test uses \(ab=4m\),
a coprime pair without component \(z=x=0\), and the **undivided**
generic \(x=tz\) resultant \(R_t\) against \(Zw+X(w-ty)+Y(w-t^4z)\).
It proposes that
\([s^{m-1}]R_t(s,(1+\rho s)\alpha,(1+\rho s)\beta)\)
vanishes identically in the free parameters precisely for \(m[C]\).
The factor order in \(Z\) is the generic length \(n_C\), otherwise
giving degree \(m-1-n_C\) in \(\rho\) for this coefficient.
For translated \((6,6)\) containing \(C\), the [three coefficients](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-Quadric-Products.tex)
\(c_1=-9,c_2=36,c_9=-1\) depend on a separate four-translate
bound and a vanishing subsum for four labels. The first two alone
leave an alternative product of modulus greater than one in every
complex embedding. The [mixed-weight test](../../investigations/proof-audit/source-recovery/dec18-24/papers/STCI-mixed-weights.tex)
for the opposite mark requires generic curvilinearity and both frames.
Its degree-\(a+b-4\) socle detector for *any* partner uses that other
component in the adjunction converse.

On \(x^4-Bz^2xy-Az^3w,\ A+B=1,\ A\ne0\), the [collision paper](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-Quartic-Collision.tex)
compares \(m/\gcd(m,10)=0\) on the cone with
\(m/\gcd(m,3)=0,\ A^m=1\) otherwise, dividing before field reduction.
In characteristic five the degree-ten mate at \((-1,2)\) can coexist
with failure on the cone.

[Relative closedness](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-Closedness.tex)
concerns realized \((4,b)\), \(b\ge4\), inside the labeled torus
quotient with repeats. For \(b\ge6\) the realized locus outside the two invariant images
is claimed finite, supported on opposite two-mark configurations.
A distinct claim excludes \(3[C],4[C]\) from projective Chow closures
even through common factors. The [complex cubic–quartic argument](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-cubic-quartic-images.pdf)
compares genus at most 17 to 19. The [punctual quartic argument](../../investigations/proof-audit/source-recovery/dec07-17/papers/STCI-punctual-quartics.pdf)
(pp. 11–14, characteristic zero) uses \(\chi_{\rm pure}=-32-k_0\)
after discarding finite torsion of length \(k_0\). Excluding actual
pairs alone cannot prove either closure statement.
