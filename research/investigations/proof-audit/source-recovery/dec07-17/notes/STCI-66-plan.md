---
title: "The balanced relation bundle for two sextics"
subtitle: "Research plan for the generically singular branch"
geometry: margin=0.91in
fontsize: 11pt
colorlinks: true
header-includes: |
  \usepackage{amsmath,amssymb}
  \setlength{\parindent}{0pt}
  \setlength{\parskip}{5pt}
---

## 1. The target and the first decision

Work over an algebraically closed field of characteristic zero. Fix
$C=[s^4:s^3t:st^3:t^4]\subset P=\mathbf P^3$, its ideal $I$, and its unique quadric $Q=x_0x_3-x_1x_2$. Write $O[d]=\mathcal O_{\mathbf P^1}(d)$ on $C$. Parentheses denote ambient twists, so $(6)$ adds 24 to the degree on $C$.

**Objective.** Decide whether a pure eightfold structure $Y$ on $C$ can be the predecessor of a complete intersection of two sextics, both singular along $C$. The target is an emptiness problem on a Hilbert scheme. Even an emptiness proof here would leave the generically curvilinear branch open.

**Established inputs.** [PR 220](https://github.com/markluxton1/STCI/pull/220) gives the unique pure predecessor, the adjugate sequence and recovery from low equations. Its [equation-bundle proof](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/penultimate_equation_bundle.md) and [reverse linkage](https://github.com/markluxton1/STCI/blob/main/research/arguments/residuals/residual_liaison.md) give the following necessary data for $J=\mathcal I_Y$:
$$
P_Y(n)=32n-111,\qquad M=J/IJ\simeq O[-24]^2\oplus O[-34].
$$
Indeed $\chi(\mathcal O_Z)=-144$ and the removed line has Euler characteristic $-33$. Every map $M\to O[-34]$ kills the two higher summands. The nonzero map is unique up to scalar. Write $q:M\twoheadrightarrow L$, $U=\ker q$, and $K=\ker(J\to L)$. The extension $Z=V(K)$ is pure of length nine at the generic point, by the exact sequence with kernel $L$ and quotient $\mathcal O_Y$.

**Working criterion.** The deductions on the next pages reduce the question on this splitting stratum to three tests:
$$
\boxed{\det\delta_q\ne0,\qquad Q^3\notin H^0(J(6)),\qquad h^0(J(6))\ge2.}
$$
The last two can be computed directly on $Y$ before constructing $Z$. The first tests the relations of $Y$. The plan is to prove that the three conditions cannot coexist on each stratum, or recover a verifiable pencil if they can. No emptiness claim is assumed.

**First calculation.** Compute the determinant and the restriction of the 23-dimensional sextic space on the same universal charts. A rank calculation at the generic member alone can miss the entire desired locus.

\newpage

## 2. Build the parameter space

**Ambient scheme.** Use $C_{[7]}=V(I^7)$ and the Hilbert scheme
$$
\mathscr H=\operatorname{Hilb}^{32n-111}(C_{[7]}).
$$
Keep pure fibers with $I^7\subset J\subset I^2$. The second inclusion means that $Y$ contains the first infinitesimal neighborhood. Impose it by flag incidence. Work first with reduced locally closed strata and geometric points.

**Why this truncation suffices.** At the generic point the transverse predecessor has embedding dimension two. Its three minimal generators follow from the prescribed rank of $M$ over the two-dimensional regular local ring. A linear generator would make the ideal a complete intersection with two generators. The Hilbert function therefore begins $(1,2)$ and each further nonzero layer costs at least one unit of length. Length eight gives $I_\eta^7\subset J_\eta$. Purity extends the inclusion globally. The inclusion $J\subset I^2$ likewise extends because $I/I^2$ is locally free. Equivalently, for an actual endpoint the removed socle lies in the square of the maximal ideal of the transverse Gorenstein algebra of length nine and embedding dimension two.

**Universal bundles.** On $C\times S$ for each family $S$, form
$$
M=J/IJ,\quad \mathcal R=\operatorname{Tor}_1^{\mathcal O_{P\times S}}
(J,\mathcal O_{C\times S}),\quad E=I/I^2=O[-7]^2.
$$
Use the relative ideal of the constant curve for $I$. Restrict a local length-one resolution of $J$ to $C\times S$. Stratify by flattening and constant rank so its kernel and cokernel are bundles commuting with base change. Retain $M$ of the displayed splitting type. For $p:C\times S\to S$, recover $U$ by evaluation from $p_*M(6)$ after untwisting. Its quotient is $L$. This avoids choosing a splitting in families.

**Balanced open.** The determinant of the ideal $J$ on each ambient fiber is trivial, since its double dual is $\mathcal O_P$. Taking determinants of the restricted resolution gives $\deg\mathcal R=\deg M=-82$. For rank two the desired open condition is exactly
$$
h^0(\mathcal R\otimes O[40])=0
\quad\Longleftrightarrow\quad \mathcal R\simeq O[-41]^2.
$$
Call this open in the splitting stratum $B$. Discard its complement by the argument on page 3. Record generic transverse Hilbert functions and the jumping divisors of the normal layers separately. Keeping these divisors allows special transverse algebras at finitely many points.

\newpage

## 3. Compute the determinant locus on B

**Intrinsic map.** Tensor $0\to K\to J\to L\to0$ with $\mathcal O_C$ in the ambient threefold. The relevant sequence is
$$
\mathcal R\xrightarrow{\delta_q} E\otimes L
\longrightarrow K/IK\longrightarrow U\longrightarrow0.
$$
A local minimal Hilbert–Burch matrix for $J$ is $3\times2$ with entries in $I$ because $M$ is free of rank three. Take its linear parts in $I/I^2$ and contract the generator index with $q$. In normal coordinates $x,y$ the resulting row consists of two linear forms. Their two coefficient columns give $\delta_q$, up to the choice of frames. This is the Tor map by lifting $J\to L$ to the Koszul resolution of $L$.

At a point the minimal generator count for $K$ is two plus the fiber dimension of $\operatorname{coker}\delta_q$, since $U$ is free. Thus the extension is locally a complete intersection precisely where this determinant is nonzero. As a function of an arbitrary quotient at a fixed point it is a quadratic form, possibly identically zero.

**Why one point suffices.** Both bundles have degree $-82$, so the determinant is a section of a degree-zero line on $\mathbf P^1$. Nonvanishing anywhere implies an isomorphism everywhere, forcing balance. On $B$ choose any fixed $c\in C$ and compute there. On a family the value lives in the line
$$
D=\left.(\det E\otimes L^2\otimes(\det\mathcal R)^{-1})\right|_{\{c\}\times B}.
$$
Its zero scheme is the bad locus. This need not be a Cartier divisor on components where the section vanishes identically.

**Family calculation.** Put $A=p_*M(6)$ and $N=p_*(L\otimes O[34])$. Up to fixed one-dimensional factors, $D=N\otimes(\det A)^{-1}$ by the restricted determinant identity. Indeed the universal ideal is canonically trivial off codimension two in the sense of determinants. Alternatively use a smooth parameter curve and extend that trivialization on the regular ambient product. On a complete smooth test curve, negative degree excludes every member, positive degree forces at least one failure, and degree zero with nontrivial line excludes every member. A positive degree alone gives no component exclusion.

**Control.** For $(x^3,y^3,x^2y^2)$ use columns $(y^2,0,-x)$ and $(0,x^2,-y)$. The determinant at $[u:v:w]$ is $w^2$. Verify invariance of its vanishing under generator and normal-coordinate changes. This is a local control only.

\newpage

## 4. Turn global lifting into a finite rank test

On $B^\circ=B\setminus V(\det\delta_q)$ we have $K/IK\simeq U$. The only remaining lifting condition is
$$
\partial_Y:H^0(U(6))\longrightarrow H^1(IK(6)),\qquad \partial_Y=0.
$$
It comes from the restriction of $K(6)$ to $C$. The source has dimension two. If both generators lift, Nakayama gives generation along $C$. A common surface factor would meet $C$ and preclude local generation of this height-two ideal. The proper sextic intersection has degree 36, already exhausted by $Z$. Purity of the complete intersection gives equality of schemes. Conversely an actual pencil supplies both lifts.

**Shorter test on the predecessor.** The [global jet calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/global_equation_jets.md) gives
$$
V=H^0(I^2(6)),\quad \dim V=23,\qquad H^0(I^3(6))=kQ^3.
$$
Since $L(6)=O[-10]$, the sextics through $Y$ and $Z$ coincide. Moreover $IK\subset I^3$. If $Q^3$ does not vanish on $Y$, the map $H^0(K(6))\to H^0(U(6))$ is injective. Hence two independent sections suffice. If $Q^3$ does vanish on $Y$, any actual pencil would contain it by equality of degree-six spaces. Its mate would cut on the smooth quadric a divisor of class $(6,6)$ supported solely on a curve of class $(1,3)$, which is impossible. This proves the working criterion.

**Family implementation.** Choose a fixed large $t$ for which the family of $\mathcal O_Y(6+t)$ has vanishing higher cohomology and base change. Multiply by a fixed linear form to power $t$ that is nonzero generically on $C$. Purity makes this injection valid on every fiber. Use the resulting bundle map
$$
\rho: V\otimes\mathcal O_B\longrightarrow \pi_*\mathcal O_Y(6+t)
$$
where $\pi$ projects the universal predecessor to $B$. Its kernel on fibers is precisely the sextics through $Y$. Seek rank at most 21 with $\rho(Q^3)\ne0$ and determinant nonzero. On this open the rank must be exactly 21 whenever the bound holds. This avoids assuming constant $h^1(IK(6))$. For intrinsic obstruction classes stratify separately by cohomology and base change for $IK(6)$.

\newpage

## 5. First strata, computations and stopping rules

**Start with the quadratic symbols.** The map $U\to\operatorname{Sym}^2 E$ on the good locus comes from $K\subset I^2$. After twisting it is a $3\times2$ matrix of binary forms of degree ten. Separate its rank over $k(C)$ from the dimension of the span of the two columns over $k$.

1. **Rank zero over $k(C)$.** Excluded for a global endpoint. Both sextics would lie in $H^0(I^3(6))=kQ^3$. The same argument excludes every constant linear dependence between columns.
2. **Rank two over $k(C)$.** Start here. Independent quadratic forms must share a linear factor, since coprime initial quadrics give transverse length four. Saturate the common factor to a line $D_0=O[-7-d]\subset E$. Then $U\to D_0\otimes E$ has determinant of degree $20-2d$, so $0\le d\le10$. Keep its full zero divisor, including collisions. Start at $d=10$, where the map is an isomorphism, then descend in $d$. These are necessary symbol conditions.
3. **Rank one over $k(C)$.** Retain two $k$-independent columns. Factor through the saturated image line and record the common vanishing divisor of both coefficients. Separate a square from a generically reduced quadratic. Do not choose a global sextic killing the leading term unless the dependence is constant.

**First experiment on every chart.** Project the two quadratic columns to the known 11-dimensional cokernel of $V\to H^0(\operatorname{Sym}^2 E(6))$. Both projections must vanish. In the $d=10$ stratum write the common factor by two coprime degree-ten binary forms. After constant basis change the columns are the products of this factor with the two frame directions of $E\otimes O[7]$. This gives 22 homogeneous linear conditions on 22 coefficients. Compute the kernel exactly and check the resultant of the two forms on that kernel. No coprime pair would exclude this entire stratum. A surviving pair is only a symbol candidate.

**Then impose the embedded conditions.** Use two charts of $C_{[7]}$ with the actual ambient transition functions. Require the proposed ideals to glue, be closed under multiplication and have pure quotient of the stated polynomial. Recover relations from the ideals, retaining enough ambient orders for $J/IJ$ and its syzygies. Compute the determinant and the 22-rowed minors of $\rho$ on the same charts. Localize at the good determinant and cover $\rho(Q^3)\ne0$ by its coordinate opens. Certify emptiness by unit ideals or a geometric contradiction. For a surviving point recover the kernel pencil and independently check properness and the residual colon. Keep unresolved components explicit.

\newpage

## 6. First result and next experiment

**Computed exclusion for $d=10$.** The 22 conditions on the preceding page have rank 18 over the rationals. Their kernel consists precisely of
$$
(f,g)=(2s,t)\,H(s^3,t^3),\qquad H\text{ a homogeneous cubic}.
$$
Every nonzero solution has a common factor of degree nine. The line inclusion would vanish somewhere on $C$, contrary to saturation. Hence the rank-two quadratic-symbol stratum with $d=10$ contains no singleton sextic CI. This is a global equation obstruction. It does not exclude local Gorenstein extensions with those symbols.

**Reproduction.** Run `python verify66.py` with SymPy. On the chart $x_0=1$ use
$$
x_1=z,\quad x_2=z^3+v,\quad x_3=z^4+u+\tfrac32 zv.
$$
The linear transition for $u,v$ to the opposite balanced frame is $z^{-7}$ times the identity, as one checks from the [two-chart formulas](https://github.com/markluxton1/STCI/blob/main/research/arguments/equations/global_equation_jets.md). The script expands all 84 monomials, annihilates orders zero and one, and takes the three quadratic coefficients in the order $u^2,uv,v^2$. It checks the degree bound ten, the source dimension 23 and image rank 22. For the left annihilator $B_2$ of this image it imposes
$$
B_2(f,g,0)^t=B_2(0,f,g)^t=0
$$
on coefficient blocks. It verifies rank 18 and four independent solutions $(2,z)z^{3i}$ for $0\le i\le3$. Homogenizing gives the formula above. Ranks persist over every characteristic-zero extension.

**Next experiment for $d=9$.** For each coprime pair of degree-nine binary forms $f,g$, take the kernel of the map on pairs $a,b$ of linear forms sending them to $B_2(fa,fb+ga,gb)^t$. This is an $11\times4$ matrix linear in the coefficients of $f,g$. Require rank at most two and two kernel vectors whose determinant is a nonzero binary quadratic. Remove the common-factor locus of $f,g$. Keep both double and distinct zeros of the determinant. If this survives, apply the embedded and lifting tests of pages 3–5. The same construction uses pairs of forms of degree $10-d$ in lower strata.

**Reference boundary.** [Franco–Kleiman–Lascu, Props. 2.1 and 2.3](https://arxiv.org/abs/math/0003075) supply linkage for the codimension-two CM residual. [Nitsure](https://arxiv.org/abs/0909.0891) treats relative Harder–Narasimhan strata for flat families of pure sheaves on projective fibers. [Elias–Homs–Mourrain](https://arxiv.org/abs/1901.04165) treat low-colength Gorenstein covers of local Artin algebras. The balanced determinant and the specific symbol test above are deductions for this plan, without a priority claim.
