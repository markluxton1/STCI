# Degree-four conormal rank one

Degree four is the first possible equal multiplier degree for the two classes in [Local cohomology and quasi-cyclicity](Local%20cohomology%20and%20quasi-cyclicity.md). The archive's P-039 gives a coprime family with a nonconstant ratio of first symbols, a case excluded for cubics. P-043 eliminates that family by the full multiplication equations. The later public proof reduces the remaining degree-four problem to a finite incidence.

## P-039 and the failure of the cubic shortcut

On the affine chart

$$
x=1,\quad y=t,\quad z=t^3+a,\quad w=t^4+ta+b,
$$

one has $A=a$ and $q=b$. The degree-four first-symbol image in the basis $(A,q)$ has dimension $17$. A row $(r,\kappa)$ belongs to this image exactly as recorded in the sparse description

$$
r\in\operatorname{span}_k\{1,t,t^3,t^4,t^6,t^7,t^9,t^{10}\},
\qquad \deg\kappa\le9,\qquad \kappa_9=-2r_{10},
$$

where subscripts indicate coefficients. Two such rows are dependent exactly when their wedge vanishes. The ratio-$t$ slice alone has dimension $12$ before projectivizing. The concrete family is

$$
F_\lambda=xA+\lambda y^2q,\qquad G_\lambda=yA+\lambda xzq.
$$

Its rows are $(1,\lambda t^2)$ and $(t,\lambda t^3)=t(1,\lambda t^2)$, so the ratio is nonconstant. To check ambient coprimality for $\lambda\ne0$, use

$$
xzF_\lambda-y^2G_\lambda=A^2,\qquad
-yF_\lambda+xG_\lambda=\lambda Aq.
$$

Any common irreducible divisor divides $A$ by the first identity. Subtracting $xA$ from $F_\lambda$ forces it to divide $y^2q$, while $\gcd(A,yq)=1$. Moreover, the first row is outside the seven-dimensional cubic first-symbol image for $\lambda\ne0$. Thus the pair has conormal rank one while remaining ambient-coprime, and the symbol ratio gives no reduction to a lower-degree common factor.

The archive records an exact saturation check at diagonal stage $N=2$ that left $N=3$ as the first potentially populated stage before the family was excluded. [Sparse coefficient certificate](Sparse%20coefficient%20certificate.md) gives the subsequent all-stage argument for every $\lambda$.

## The remaining quartic incidence

The pinned public proof works over an algebraically closed field of characteristic zero. A quartic ancestor pair must be ambient-coprime, since canceling a common factor would give a pair of degree at most three. Bézout and the characteristic-zero $(4,4)$ STCI exclusion bound the generic transverse length by three. The order reduction then puts every candidate ancestor in the $30$-dimensional space $(0:_M I^4)_{-7}$, of exact principal-part order four. At the fixed diagonal Čech stage $N=4$, the numerator lies in $S_{13}$ and satisfies $I^4h\subset(q^4,B^4)$. The annihilation condition selects the correct ancestor space within the full stage quotient. [Finite order-four reduction](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/local-cohomology/direction_and_apolarity.md#uniform-finite-reduction-for-the-remaining-degree-four-locus)

In the balanced normal frame $V=z-t^3$, $U=w-t^4-\tfrac32 tV$ on $x=1$, the top symbol is a pure cubic in divided-power coordinates, with entries $h p^i r^{3-i}$, $0\le i\le3$. Here $(p,r)$ is a primitive binary direction of degree $e\le2$ and $h$ has degree $7-3e$. The common first-normal form is $m=rU-pV$ and its quadratic residue moment satisfies $\mu_2(m^2)=0$. R-0071 excludes $e=0,2$, and $e=1$ with either component vanishing at a toric endpoint. The remaining normalized directions are

$$
p=1+t,\qquad r=b+ct,\qquad bc(b-c)\ne0,
\qquad b=2\ \text{or}\ P_{12}(b,c)=0.
$$

The exact six-by-six determinant of the top equations and first three quadratic-moment coefficients defines $P_{12}$. Along the resulting line and curve, the incidence retains the full top-and-quadratic kernel in $(h_0,\ldots,h_4,\ell)$, with $\ell$ the coefficient for the one-dimensional lift kernel. For each candidate $\alpha$, both actual target equations $L_\alpha(F)=u$ and $L_\alpha(G)=v$ must hold in the $74$-row tensor, with each quartic coming from the $18$-dimensional source $I_4$. [R-0071, remaining interface](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/quartic_ancestor_direction_reduction.md#remaining-interface)

The saturated annihilator of $\alpha$ defines a quadruple whose successive layers after $\mathcal O_{C_0}$ are $L,L^2(D_2),L^3(D_3)$, with $L=\mathcal O_{\mathbb P^1}(e-7)$. The remaining defect degrees $d_i=\deg D_i$ are $d_2\in\{2,3,4\}$ and $d_3=4$, with separately excluded algebraic and quadric-direction fibers removed. Its quotient by the socle is the canonical triple. [Primitive Triples and Quadratic Normal Transitions](Primitive%20Triples%20and%20Quadratic%20Normal%20Transitions.md) explains the corresponding use of successive line-bundle layers for embedded multiple curves. [Socle and defect calculation](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/local-cohomology/local_cohomology_conormal_geometry.md#2-the-socle-pencil-forces-the-top-divisor-to-be-an-actual-defect)

For a hypothetical quartic ancestor pair the generic transverse length is exactly three, and the effective residual cycle has degree $16-3\cdot4=4$. The fixed-quartic carrier theorem addresses the case of sole support on $C_0$. Resolving the finite incidence would settle multiplier degree four. The separate degree-uniform question requires control as the actual sources, order and multiplier degree change. See [Sparse coefficient certificate](Sparse%20coefficient%20certificate.md#persistence-when-the-sources-change) and [Open questions and proof boundaries](Open%20questions%20and%20proof%20boundaries.md). [Generic length calculation](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/local-cohomology/direction_and_apolarity.md#2026-10-05-localcoh-generic-length)

## Sources

- `Extraction continuation/Math Automation - Research record - P-039 degree-four conormal rank one does not force a common factor.md`, claim ledger and “Argument and evidence in the record.”
- `_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, P-039, lines 3514–3589, and P-043, lines 3807–3927.
- Public repository at `e35c79833eae0bc40fcfb452c5f44910fec4ccc8`, `research/frameworks/local-cohomology/open_quartic_ancestors.md`, “Quartic common ancestors in local cohomology,” and `research/results/quartic_ancestor_direction_reduction.md`, R-0071, “The finite top and lower tests” and “Remaining interface.” [Pinned quartic problem](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/frameworks/local-cohomology/open_quartic_ancestors.md) [R-0071](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/quartic_ancestor_direction_reduction.md)
- `research/arguments/local-cohomology/direction_and_apolarity.md` at the same commit, “Uniform finite reduction for the remaining degree-four locus” and “A quartic ancestor forces a curvilinear triple and a degree-four residual cycle.” [Direction and apolarity](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/local-cohomology/direction_and_apolarity.md)
- `research/arguments/local-cohomology/local_cohomology_conormal_geometry.md` at the same commit, “The socle pencil forces the top divisor to be an actual defect” and “Intrinsic conormal splitting required by every common quartic ancestor.” [Conormal geometry](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/local-cohomology/local_cohomology_conormal_geometry.md)
