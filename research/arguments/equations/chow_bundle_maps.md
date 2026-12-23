# Exact Chow bundle maps and ambient equations

This is reviewed mathematics for an algebraically closed field
of any characteristic. It clarifies the prescribed bundle types in the
[global Chow-resultant criterion](global_equations_and_constructions.md#p-033-the-global-chow-resultant-certificate).
It gives neither a new supported pair nor an exclusion of all such pairs.

The companion [full Chow-polytope rigidity proof](chow_polytope_rigidity.md) classifies certain effective cycles from their full column-weight polytope in every characteristic. It is a cycle-level constraint, not a construction of any of the bundle maps below.

## A general Hom identity on the Grassmannian

Let \(G=\operatorname{Gr}(2,V)\), with \(\dim V\ge3\) and tautological
rank-two bundle \(S\). For integers \(r,s\ge0\),
\[
\operatorname{Hom}_G(\operatorname{Sym}^r S^\vee,
                     \operatorname{Sym}^s S^\vee)
\simeq H^0(\mathbf P(V),\mathcal O(s-r)).
\]
For \(s\ge r\), a global form acts by multiplication after restriction
to each line. For \(s<r\), both sides vanish.

To prove surjectivity, use the point-line incidence variety with projections
\(\pi\) to \(G\) and \(q\) to \(\mathbf P(V)\). Evaluation gives
\[
\pi^*\operatorname{Sym}^r S^\vee\longrightarrow q^*\mathcal O(r).
\]
A fiber of \(q\) is \(\mathbf P^{\dim V-2}\). On this fiber,
\(\pi^*S^\vee\simeq\mathcal O\oplus\mathcal O(1)\), with evaluation
onto the trivial summand. Its symmetric-power evaluation kernel is
\(\bigoplus_{j=1}^r\mathcal O(j)\). A proposed bundle map followed by
target evaluation kills this kernel: on each positive-dimensional point
fiber there are no maps \(\mathcal O(j)\to\mathcal O\) for \(j>0\).
It therefore factors through a map
\(q^*\mathcal O(r)\to q^*\mathcal O(s)\). Since \(q_*\mathcal O=\mathcal O\),
this factor is a global form of degree \(s-r\). Evaluation at all points
of each line identifies the original map with multiplication by that form,
and also proves uniqueness. The fiber splitting and vanishing argument
uses no characteristic-zero decomposition of representations.

## The prescribed Sylvester bundles already retain the equations

For positive \(a,b\), every global map
\[
\operatorname{Sym}^{b-1}S^\vee\oplus
\operatorname{Sym}^{a-1}S^\vee
\longrightarrow\operatorname{Sym}^{a+b-1}S^\vee
\]
is uniquely the Sylvester map of two global forms of degrees \(a,b\).
Thus, once these exact source and target bundles are imposed, there is no
additional independent multiplication-block or global-section lifting
condition. Constructing such a map with determinant a nonzero pure power
of the prescribed curve's Chow form is still the original existence problem.
The [resultant criterion](global_equations_and_constructions.md#p-033-the-global-chow-resultant-certificate)
retains properness, degree divisibility and the exact cycle interpretation.

Arbitrary linear determinants have different scope. The full Chow complex
can recover more than its determinant, which records the associated cycle;
see [Eisenbud–Schreyer, Proposition 1.3 and Theorem 1.4](https://arxiv.org/pdf/math/0111040).
Their Theorem 0.2 and curve constructions in Theorem 4.3 and Proposition 4.4
already give a linear determinant for \(C_0\): the line bundle
\(\mathcal O_{\mathbf P^1}(3)\), after twisting by
\(\mathcal O_{C_0}(-1)=\mathcal O_{\mathbf P^1}(-4)\), is acyclic.
Direct sums give every positive Chow power. The resulting bundle maps are
\[
\mathcal O_G(-1)^{4m}\longrightarrow\mathcal O_G^{4m},
\]
rather than the prescribed symmetric-power bundles. They represent sheaves
on the reduced curve, and do not construct the desired embedded
complete-intersection thickening.

The elementary Hom proof, exact bundle consequence and primary-source
applications received independent review in the final source checkpoint
`57fb49bc41a40a0eca766f6640a49b36e97ef078`. That follow-up closes the earlier
source's audit gap. The present consolidation retains their full scope;
result records are unchanged.


## The explicit quartic Bézout representation

**Scope:** classical binary resultant specialized to the fixed parametrization; recovered from the 28 November 2026 Chow-form discussion. The matrix gives a concrete Chow-coordinate model and an incidence-length interpretation.

A line is the intersection of independent planes with coefficient rows \(a,b\). Use **dual** Plücker coordinates \(p_{ij}=a_i b_j-a_j b_i\), rather than the primal coordinates of a basis of the line. Pull back to the normalization:
\[
 f=a_0s^4+a_1s^3t+a_2st^3+a_3t^4,\qquad
 g=b_0s^4+b_1s^3t+b_2st^3+b_3t^4.
\]
Their binary resultant is the Chow form \(R_C\), up to the fixed scalar convention. The parametrization is a closed immersion, so no generic covering-degree factor is needed. Dehomogenize with \(s=1\), and define the Bézoutian by
\[
 \frac{f(1,X)g(1,Y)-f(1,Y)g(1,X)}{Y-X}
 =(1,X,X^2,X^3)M_C(1,Y,Y^2,Y^3)^{\mathsf T}.
\]
Expansion gives
\[
 M_C=\begin{pmatrix}
 p_{01}&0&p_{02}&p_{03}\\
 0&p_{02}&p_{03}+p_{12}&p_{13}\\
 p_{02}&p_{03}+p_{12}&p_{13}&0\\
 p_{03}&p_{13}&0&p_{23}
 \end{pmatrix},\qquad R_C=\det M_C.
\]
The identity is homogeneous: the binary Bézoutian is obtained by dividing the alternating numerator by the bracket of the two binary variables. Thus roots at infinity are retained. The classical determinant/resultant identity fixes the sign in degree four with the above convention (evaluate on \(f=s^4,g=t^4\)). For \(C_{u,v}\), replace \(p_{ij}\) by \(d_i d_jp_{ij}\) with \(d=(1,1,u,v)\).

For any line, let \(h=\gcd(f,g)\) as homogeneous binary forms and \(e=\deg h\). Then \(\operatorname{corank}M_C=e=\operatorname{length}(C\cap\ell)\), counting tangent contact and roots at infinity, not merely distinct points. Indeed the Bézoutian factors as \(h(X)h(Y)\) times the degree-\((4-e)\) Bézoutian for the coprime quotients; multiplication by \(h\) on binary forms is injective, and the latter Bézoutian is nonsingular by the resultant identity. This works in any characteristic. The matrix is a section of the appropriate twisted symmetric bilinear form on binary cubics; the projective class of its determinant is independent of the choice of plane basis. In particular rank at most two detects secant/tangent incidence, while the full matrix retains more linear algebra than its determinant. Corank does not measure the generic multiplicity of an embedded CI along \(C\).

Classical inputs and extensions: [Sturmfels, Chow forms and the Grassmannian](https://math.berkeley.edu/~bernd/chowforms.pdf) (Proposition 1.2 illustrates the binary Bézout construction on the twisted cubic); [Ćurgus–Dijksma, A proof of the main theorem on Bezoutians](https://faculty.curgus.wwu.edu/Papers/BezoutianNote3.pdf) for the classical nullity theorem (the homogeneous argument above also handles infinity). See also Eisenbud–Schreyer in the preceding section for the general Chow complex and linear determinant. For a general integral curve one uses the incidence divisor on the Grassmannian or a Chow complex, not a presumed rational parametrization.

The determinant is a degree-four Plücker polynomial; its powers have block-diagonal determinantal representations, but the preceding Sylvester bundle criterion requires the actual multiplication maps of global ambient equations. This is precisely the gap between representing a cycle and realizing it. Compare the [complementary restrictions](../torus/transverse_chow_product_models.md) for tests of the same polynomial on smaller Grassmannian surfaces.

## Consolidated historical source: `research/supplements/CHOW_PENCIL_MULTIPLICITY_TESTS.md`

# A Chow-pencil multiplicity test and its limitation

Work over an algebraically closed field with the fixed embedded quartic \(C_0=[s^4:s^3t:st^3:t^4]\). The [global Chow-resultant certificate](global_equations_and_constructions.md#the-chow-form-as-a-global-cycle-detector) says that a proper degree-\((4,5)\) pair with sole support \(C_0\) has line resultant proportional to the fifth power of its Chow form. Restricting to one explicit pencil gives useful family exclusions, but a single pencil does not test every possible residual curve.

This proof preserves the former P-036 argument independently of the stronger carrier exclusion. Its exact linear source dimensions and explicit polynomial identities are supported by [the retained checker](https://github.com/markluxton1/STCI/blob/5484e6f7760cee5f5512c01529856910007151e7/research/computations/verify_chow_pencil_45.py); the written multiplicity and irreducibility arguments supply their geometric meaning. The monomial source spaces and resultant/corank family exclusions below work in every characteristic: their dimension proofs use distinct monomials with coefficients one, and the valuation proof uses no division. The explicit irreducible one-pencil survivor uses invertibility of two, so that illustration is asserted only in characteristic different from two. Neither statement extends the full characteristic-zero quartic-carrier exclusion to positive characteristic.

## The exact pencil, source spaces and valuation contradiction

For

\[
 q=x_0x_3-x_1x_2,\quad
 A=x_0^2x_2-x_1^3,\quad
 B=x_0x_2^2-x_1^2x_3,\quad
 D=x_2^3-x_1x_3^2,
\]

consider the Schubert pencil

\[
 L_{[\beta:\gamma]}:\quad x_1=0,\quad
 \gamma x_3-\beta x_0=0,
\]

parametrized by

\[
 [x_0:x_1:x_2:x_3]=[\gamma U:0:V:\beta U].
\]

The only nonzero Pluecker coordinates are
\(p_{01}=\beta\) and \(p_{13}=\gamma\).  Substitution into the exact Chow quartic, or direct computation of
\(\operatorname{Res}(s^3t,\gamma t^4-\beta s^4)\), gives

\[
 \operatorname{Ch}_{C_0}|_L=-\beta\gamma^3.
\]

Consequently any degree-\((4,5)\) pair supported on \(C_0\) must satisfy

\[
 \operatorname{Res}_{U,V}(F|_L,G|_L)
 =\mu\beta^5\gamma^{15},\qquad \mu\ne0.
\]

Monomial restrictions in degrees four and five span all binary monomials of the corresponding degree on \(C\). Consequently restriction has dimensions seventeen and twenty-one, respectively, giving

\[
 \dim I_{C_0}(4)=18,\qquad \dim I_{C_0}(5)=35,
\]

and the stronger intersections

\[
\begin{aligned}
 J_4&=I_{C_0}(4)\cap(x_1,x_2x_3,x_3^2)_4,
 &\dim J_4&=13,\\
 J_5&=I_{C_0}(5)\cap(x_1,x_3^2,x_2^2x_3)_5,
 &\dim J_5&=28.
\end{aligned}
\]

For the first dimension, the quotient by
\((x_1,x_2x_3,x_3^2)\) has degree-four basis

\[
 x_0^4,\ x_0^3x_2,\ x_0^2x_2^2,\ x_0x_2^3,\ x_2^4,\ x_0^3x_3.
\]

The image of \(I_{C_0}(4)\) is the five-dimensional hyperplane omitting
\(x_0^4\), with representatives
\(x_0A,x_0B,x_0D,x_2D,x_0^2q\).  This gives \(18-5=13\).
Similarly, the quotient by \((x_1,x_3^2,x_2^2x_3)\) has eight degree-five
basis monomials, and the image of \(I_{C_0}(5)\) is the seven-dimensional
hyperplane omitting \(x_0^5\), with representatives

\[
 x_0^2A,\ x_0^2B,\ x_0^2D,\ x_0x_2D,\ x_2^2D,\ x_0^3q,\ x_0^2x_2q.
\]

Hence \(\dim J_5=35-7=28\).

If \(F\in J_4\), then \(F|_L=\beta\widehat F\), and at \(\beta=0\) the
residual form \(\widehat F\) is divisible by \(V\).  Since
\(F|_{L_0}=0\), support equality would force \(G|_{L_0}=cV^5\).
Scaling the quartic contributes \(\beta^5\) to the resultant, while the
shared residual \(V\)-root contributes at least one more order.  Thus the
resultant has \(\beta\)-order at least six, not five.

If \(G\in J_5\), write \(G|_L=\beta\widehat G\).  At \(\beta=0\),
\(\widehat G\) is divisible by \(V^2\), while support equality forces
\(F|_{L_0}=cV^4\).  Scaling the quintic contributes \(\beta^4\), and the
specialized Sylvester matrix has corank at least two, so the residual
determinant contributes at least two further orders.  Again the total
\(\beta\)-order is at least six.  Therefore no member of \(J_4\) or \(J_5\)
can occur in a \((4,5)\) pair.  In particular, the simpler contained spaces
\(I_4\cap(x_1,x_3^2)\) and \(I_5\cap(x_1,x_3^2)\), of dimensions 10 and 25,
remain excluded, as does the whole family

\[
 F=x_1A+\kappa q^2
\]

against every quintic mate, without the regular-ratio assumption
used by the regular-ratio finite-jet argument.  The involution

\[
 (x_0,x_1,x_2,x_3)\longmapsto(x_3,x_2,x_1,x_0)
\]

gives the symmetric excluded spaces

\[
 I_4\cap(x_2,x_0x_1,x_0^2)_4,\qquad
 I_5\cap(x_2,x_0^2,x_0x_1^2)_5,
\]

again of dimensions 13 and 28, including
\(F=x_2D+\kappa q^2\).

One pencil is nevertheless not exhaustive.  The explicit forms

\[
\begin{aligned}
F={}&x_0^3x_2-x_0^3x_3+x_0^2x_1x_2-x_0x_1^3
      -x_1^2x_3^2+x_1x_2^3,\\
G={}&x_0^4x_2-x_0^4x_3+x_0^3x_1x_2-x_0^2x_1^3\\
   &-x_1x_2^2x_3^2-x_1x_2x_3^3+x_2^5+x_2^4x_3
\end{aligned}
\]

both lie in \(I_{C_0}\). On the displayed pencil their restrictions are
\[
F|_L=\gamma^3U^3(V-\beta U),\qquad
G|_L=\gamma^4U^4(V-\beta U)+V^4(V+\beta U).
\]
Multiplicativity of the binary resultant, evaluation at \(U=0\) and \(V=\beta U\), and the scaling factor \(\gamma^{15}\) give exactly

\[
 -2\beta^5\gamma^{15}.
\]

The quartic \(F\) is absolutely irreducible when two is invertible: as a
quadratic in \(x_3\), its discriminant has odd degree three in \(x_2\) over
\(\overline{k}(x_0,x_1)\), and so is not a square.  Yet on the
coordinate-reversed pencil both restricted forms share the projective factor
\(U\), and the homogeneous resultant is identically zero.  This pair is a
route-limitation certificate, not an STCI candidate.

For comparison,

\[
 \dim(I_4\cap(x_1,x_3)_4)=14,\qquad
 \dim(I_5\cap(x_1,x_3)_5)=30.
\]

If both members lie in these spaces, both contain the line
\(V(x_1,x_3)\), and their restricted binary forms share the factor \(U\);
the resultant is identically zero.  This simultaneous case is therefore a
common-line exclusion, not merely a lower bound on \(\beta\)-adic order.

The exact script `computations/verify_chow_pencil_45.py` checks the dimensions,
the stronger monomial-ideal intersections, the Chow restriction, the
coefficient-factor claims, and the explicit one-pencil survivor and reversed
failure.  Passing one pencil is only necessary; this is a family exclusion, while the independent [multiple-structure proof](../residuals/quasiprimitive_multiplicity_five.md) closes the degree pair in characteristic zero. It does not prove unrestricted STCI nonexistence.

For degree-\((a,b)\) pairs through a smooth \((1,3)\) curve, the
[clean common-quadric boundary](common_quadric_chow_boundary.md) determines
the full saturated special ideal and its residual source whenever the
cofactor restrictions are a regular sequence. The
[local resultant graph](common_quadric_resultant_blowup.md) is the ordinary
blowup on the clean open and also every stratum with restriction-gcd second degree zero, including higher-order arcs. For other strata the [signed cut and component budgets](common_quadric_higher_cancellation.md) and [simultaneous pole interpolation](common_quadric_pole_interpolation.md) constrain specified limits, without a global graph classification.
