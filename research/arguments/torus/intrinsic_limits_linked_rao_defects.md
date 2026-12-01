# Actual invariant limits with two linked section defects

An actual homogeneous CI with the whole translated-quartic cycle can have the same non-ACM pure hull at both opposite intrinsic limits. The singleton construction gives a nonstandard-parity Rao-head class in both limits. The intrinsic action preserves the entire Chow cycle and the examples have zero moment.

## Scope, known theory, and question

Characteristic zero, algebraically closed field, \(S=k[z,x,y,w]\) with standard degree one and intrinsic weights \((0,1,3,4)\). The actual source has the whole translated cycle; the intrinsic action fixes the cycle including multiplicities, so the full weight-initial-ideal flat limit and its pure hull have the same Chow form and \(M_1\). Use the [ACM parity theorem](chow_acm_parity_vanishing.md), [section-parity defect](chow_section_parity_defect.md), [sign-breaking controls](sign_source_controls.md), [full-limit examples](quartic_hilbert_chow_limits.md), and [strategic queue](../../investigations/proof-audit/knowledge-gain-priorities.md#current-choice-and-reassessment). The classical inputs are weight-initial-ideal flatness with parameter saturation, residual CI liaison (locally CM curves; mutual residuals are allowed to have common support), and Hartshorne–Schenzel graded deficiency duality, as in Migliore–Nagel, [Liaison and Related Topics](https://arxiv.org/abs/math/0205161), and Migliore–Nagel, [Applications of Liaison](https://academicweb.nd.edu/~jmiglior/MN14-webpg.pdf), on liaison addition and basic double linkage. The latter suggests organizing a degeneration by linked coordinate modules; we do not assume a basic double link formula for the actual initial ideal.

Write
\[
F=x^4-z^3w,\quad G=y^4-zw^3,\quad
C_\zeta=[s^4:s^3t:\zeta st^3:t^4],\quad \zeta^4=1.
\]
The proper reduced CI \((F,G)\) is the quartet of these curves. Their degrees exhaust sixteen and the generic intersections are transverse. The spectral mark is \([\zeta:1]\); the full homogeneous factors are \([1:\zeta:1]\).

The earlier source \((F^2+z^3xG,G^2)\) has ACM pure hulls in both directions: the low-weight direction gives \((F^2,G^2)\); the other contains \(HG,G^2,F^4\), \(H=z^3x\), because \(F^4=(F^2-HG)(F^2+HG)+H^2G^2\). Generic cancellation of \(H\), a unit at every component, gives \((G,F^4)\) on the pure hull by degree exhaustion. This is a comparison of pure hulls, not full initial ideals. The new idea is to let the coefficient vanish simply on chosen support blocks.

## Two opposite pure hulls with selected normal structures

Let \(D\) be any nonempty proper union of the quartet, with \(r\) components and
\[
Q_D=\prod_{C_\zeta\subset D}(xy-\zeta zw).
\]
For \(n\ge r+4\), put \(L=4n-4-2r\) and set
\[
H_-=z^{L-1}xQ_D,\quad H_+=w^{L-1}yQ_D,\qquad
J_D=(F^n+(H_-+H_+)G,\ G^2).
\]
Both \(H\)'s have degree \(4n-4\). Their products with \(G\) have weights \(13+4r\) and \(16n-5-4r\), strictly bracketing \(4n\). The original degrees are \((4n,8)\); reducing modulo \(G\) gives \(F^n\), so this is a proper CI with cycle \(N\sum_{\zeta^4=1}[C_\zeta]\), \(N=2n\). The source has one eigen generator, so its moment zero also follows from the existing norm theorem. This is a control on actual limits, not a minimal hypothetical counterexample to UM1.

At either extreme normalize the family to \((t^e f^n+H(t)g,g^2)\), \(e>0\), in the generic normal ring with parameters \(f=F,g=G\); \(H(0)=H_-\) or \(H_+\). On \(C_\zeta\not\subset D\), \(H(0)\) is a unit. Multiplying the first equation by \(g\), then dividing by \(t^e\) in the saturated family yields \(f^ng\). Multiplying the first by \(f^n\) and subtracting the known term yields \(f^{2n}\). Thus the specialized ideal contains \((g,f^N)\), colength \(N\). On \(D\), \(H(t)=u(t)f\bmod g\) with \(u(0)\) a unit: the selected quadric cuts its corresponding component to first order on \(G\), and all other factors and the monomial multipliers are units generically. Now multiply the first by \(f^{n-1}\) and subtract \(u(t)f^ng\) to get \(f^{2n-1}\) by saturation. The special ideal contains \((fg,g^2,f^{N-1})\), again colength \(N\). Flatness with fixed cycle gives equality in each case. The pure hulls of the two limits coincide since their primary ideals at every associated generic point coincide. Denote the common pure curve by \(Y_D\). No equality of full initial ideals or their finite endpoint corrections is asserted.

The special one-sided \((8,8)\) example is \((F^2+zx(xy-zw)G,G^2)\): the high-weight limit gives this same generic description for \(D=C_1,N=4\); the low-weight limit is \((F^2,G^2)\). For the two-sided example \(D=C_1,n=5\), \(H_-=z^{13}x(xy-zw)\), \(H_+=w^{13}y(xy-zw)\), weights \(17,71\) for their products with \(G\), surrounding 20. Both pure hulls have degree 160.

The contrast occurs at fixed bidegree as well as fixed Chow form. At \(n=5\), take the empty product \(Q_D=1\), with \(H_-=z^{15}x\) and \(H_+=w^{15}y\). Their products with \(G\) have weights \(13,75\), bracketing \(20\). Both coefficients are generic units on all four curves, so the two pure hulls equal the ACM complete intersection \((G,F^{10})\). This source and the singleton source both have type \((20,8)\), the same graded Hilbert function, and cycle \(10\sum_{\zeta^4=1}[C_\zeta]\). The affine interpolation of the degree-sixteen coefficient \(H\) in \((F^5+HG,G^2)\) stays in this actual source fiber: reduction modulo \(G\) is always \(F^5\), and finite generic intersection length on each component stays ten. Thus pure-hull cohomology varies along an actual CI family with fixed Chow form and source Hilbert function.

Generic \(G\)-annihilation gives \(I_{Y_D}:G=I_D\) by purity; this alone does not guarantee the quotient by \(G\) is pure.

## Exact global graded sequence: verify endpoint lifts

Let \(V_D\) be the residual to \(D\) in the invariant CI \(W=(G,F^N)\), so \(I_{V_D}=(G,F^N):I_D\). It is pure and has generic ideals \((g,f^{N-1})\) on \(D\), \((g,f^N)\) elsewhere, by ordinary residual linkage in the generic Artinian algebras. In particular \(I_{Y_D}\subset I_{V_D}\). We now prove the stronger graded equality
\[
I_{Y_D}+(G)=I_{V_D} \tag{1}
\]
for sufficiently large \(N\) (for a singleton, already for \(N\ge4\)). This replaces the provisional endpoint/Fourier arguments in the chat with a normal-derivative lifting argument; no absence of endpoint corrections is assumed.

Take an ordinary-degree \(d\), intrinsic-weight \(j\) homogeneous polynomial \(K\in I_{V_D}\). Weight decomposition is legitimate since the ideals are invariant. If \(K\in (G)\) there is nothing to lift. Otherwise, pull its restriction to \(G\) on \(z=1\) back to the normalization \(y=t^3,w=t^4\) with \(x\) free. In this polynomial ring \(F=x^4-t^4\); the image of \(K\) is divisible by the product of its four distinct linear factors, with exponents \(N-1\) on the selected factors and \(N\) otherwise. Indeed the normalization is an isomorphism along the generic points in question, and the orders there are the defining residual orders. This product is monic in \(x\) of degree \(4N-r\) and weight \(4N-r\) for weights \(x,t=1\). Since \(K\) has \(x\)-degree at most \(d\), and all weights are nonnegative,
\[
d\ge 4N-r,\qquad j\ge 4N-r.
\]
At \(w=1\) the surface \(G=0\) has \(z=y^4\); \(F=x^4-y^{12}\). Its factors have reversed weight three, so similarly \(4d-j\ge 3(4N-r)\). The restrictions are nonzero on these charts since \(G\) is integral and \(K\notin(G)\).

At each generic component of \(D\) the conormal class of \(K\) is a scalar multiple \(c\,g\): modulo \(g\), it is divisible by \(f^{N-1}\), and \(N-1\ge2\). This coefficient is a rational section \(c\) of \(\mathcal O_D(d-4)\) on the normalization of \(D\), regular off the endpoints. Since \(F\) is independent of \(y\), in each endpoint chart compute
\[
c=(\partial_y K)/(\partial_y G)\bigm|_D.
\]
On \(z=1\) the intrinsic weight of \(\partial_yG=4y^3\) is nine, and \(\partial_y\) decreases weight by three. Thus the valuation of \(c\) on each selected branch is at least \(j-12\). On \(w=1\), the reversed weight of \(y\) is one, and the bound is \(4d-j-4\). The bounds go to infinity with \(N\). The reduced union \(D\) has finite normalization, with conductor supported at the two endpoints; any tuple vanishing to sufficiently high order on all branches at both endpoints descends to a regular section on \(D\) (also after twisting by a line bundle). For \(N\) large enough the displayed bounds ensure descent; by Serre vanishing, \(H^1(\mathcal I_D(d-4))=0\) for all \(d\ge4N-r\). Hence \(c\) is represented by a homogeneous polynomial \(P\) of degree \(d-4\).

Then \(K-GP\) vanishes on \(Y_D\) generically: on selected components it has no linear \(g\) term and is in \((fg,g^2,f^{N-1})\); off them its restriction modulo \(g\) is divisible by \(f^N\). Purity gives global membership. This proves (1) by weight decomposition. For a singleton \(D=C_\zeta\), no conductor is needed because it is smooth; already \(N=4\) gives \(j\ge15\), \(4d-j\ge45\), \(d-4\ge11\). The restriction maps on \(C_\zeta\) are surjective for degrees at least two (the exponents \(0,1,3,4\) generate all degree-\(4d\) exponents when \(d\ge2\)), so the proof holds for every \(N\ge4\). This is a statement about the pure hull; it makes no assertion about the zero-dimensional corrections in the full Hilbert limits.

Together with the colon computation, (1) proves the exact graded sequence
\[
0\longrightarrow E_D(-4)\xrightarrow{\cdot G}E_{Y_D}
 \longrightarrow E_{V_D}\longrightarrow0,\qquad E_X=S/I_X. \tag{2}
\]
In particular this proves exactness at both endpoints and for coordinate modules, not just the sheaves.

## Linked dual Rao modules

For each nonempty proper block of this quartet, the two pure hulls have the linked Rao-module description below for sufficiently large \(N\). For a singleton the parity conclusion holds for every \(N\ge4\) with the stated generic primary structures.

Define \(\mathcal R(X)=H^1_*(\mathcal I_X)=H^1_{\mathfrak m}(E_X)\). Classical CI liaison duality for the \((4,4N)\) link gives
\[
\mathcal R(V_D)=\mathcal R(D)^\vee(-4N).
\]
Here graded dual is \((M^\vee)_d=(M_{-d})^*\), and \(M(t)_d=M_{d+t}\). The twist follows from adjunction on \(W\). Apply the local cohomology sequence to (2); no \(H^0_{\mathfrak m}\) term occurs for the saturated coordinate rings. The only possible connecting map is from \(\mathcal R(V_D)\) to \(H^2_{\mathfrak m}(E_D)(-4)\); this target vanishes in all sufficiently high degrees by Serre vanishing. As \(N\) increases the source is shifted to high degrees. For \(N\) large the two finite-length Rao modules have separated supports in degree, with a gap, hence the extension splits as a graded \(S\)-module:
\[
\mathcal R(Y_D)\simeq\mathcal R(D)(-4)\oplus\mathcal R(D)^\vee(-4N). \tag{3}
\]
For a singleton, \(\mathcal R(D)=k(-1)\) and the connecting map vanishes at \(4N-1\) since \(H^1(C,\mathcal O_C(4N-5))=0\). For every \(N\ge4\), this gives \(k(-5)\oplus k(-(4N-1))\); the degree-five summand is represented by \(G s^2t^2\) under (2). Since \(G\) is even and \(s^2t^2\) is even under the intrinsic involution, it has sign \(+1\) in odd degree five, and survives in the Rao head. The \((8,8)\) one-sided example has degrees 5 and 15; the \((20,8)\) two-sided example has degrees 5 and 39. This supplies the actual-source nonstandard parity defect at both opposite limits, not just a pure scheme with a numerically compatible Hilbert polynomial.

## What liaison does and does not explain

The new generalization is a family of actual CI presentations of a single fixed Chow cycle in which an arbitrary selected reduced support block carries a low-degree defect and its linked residual carries the corresponding shifted dual defect. Equation (2) retains their coordinate multiplication and explains the cancellation by the geometry of the modification. The exact cycle relation is \([Y_D]=[D]+[V_D]=[W]\); thus \(M_1(V_D)=-M_1(D)\) because the containing invariant CI \(W\) is balanced. In particular the singleton's \(+1\) and \(-1\) contributions cancel. The cancellation is not an independent implication from the dual Rao modules.

More generally, for curves \(D,V\) directly linked by a proper CI \(W\) with entire translated cycle, the linkage exact sequence is \(0\to\mathcal Hom_W(\mathcal O_D,\mathcal O_W)\to\mathcal O_W\to\mathcal O_V\to0\). After finite projection to the generic field of \(k[z,w]\), the first term identifies with the dual of the generic algebra of \(D\) using the relative Frobenius pairing of \(W\). The two ambient multiplication operators become transposes; dualization preserves the matrix trace form \(\operatorname{Tr}(dX\wedge dY)\), not its negative. Trace additivity on invariant subspaces (adapted generic bases, using the existing gauge-independence identity for commuting coordinate operators) gives \(M_1(W)=M_1(D)+M_1(V)\). This is the cycle identity. If \(W\) is invariant ACM, the parity theorem gives balance of \(W\) and hence opposition of the two linked moments. That does not imply either individually vanishes. Applying the assertion with arbitrary actual \(W\) without knowing its balance is circular.

There is an elementary decisive limitation on any Rao-only explanation: all the smooth single translates have the same graded \(S\)-module \(k(-1)\) (even the intrinsic weight of the missing section is two), yet \(M_1(C_{[w:u:v]})=u/v\) varies. Thus neither Rao duality nor a cancellation between unmarked vector-space defects alone determines the moment. The marked section-hull coordinate multiplication is essential.

A genuine further mechanism would have to use the original actual two-equation presentation or its full degeneration, e.g. identify a balanced containing link with proportional cycle of the residual, not assume that such a link exists. No construction of such a link for an arbitrary source is supplied. We should not pursue another unmarked Rao classification. The established examples close the broad ACM/parity avoidance proposals; they do not exclude a direct source constraint on the actual multiplication or the marked Chow realization incidence. Return to the latter unless a concrete link mechanism appears.
