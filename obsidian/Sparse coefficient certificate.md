# Sparse coefficient certificate

P-043 proves that the quartic multiplier family $F=xA+\lambda y^2q$, $G=yA+\lambda xzq$ from [Degree-four conormal rank one](Degree-four%20conormal%20rank%20one.md) has no common ancestor for $u=xz/(qB)$ and $v=yw/(qB)$ at any diagonal stage, for any $\lambda$. The calculation takes place in the larger $H^2_{(q,B)}(S)$, so it applies to the $I$-torsion submodule used in [Local cohomology and quasi-cyclicity](Local%20cohomology%20and%20quasi-cyclicity.md).

## The cycle and the boundary test

The cycle condition $Gu=Fv$ follows from the identity

$$
\begin{aligned}
xzG-ywF={}&q(\lambda x^2z^2-\lambda wy^3-x^2yz+xy^3)\\
&+B(x^2y-xy^2).
\end{aligned}
$$

An ancestor would have a homogeneous component of degree $-7$ giving both targets. After promotion to a common stage $N$, it would be represented by $h\in S_{5N-7}$, with

$$
\begin{aligned}
Fh-u_N&=q^N a+B^N b,& u_N&=xz(qB)^{N-1},\\
Gh-v_N&=q^N c+B^N d,& v_N&=yw(qB)^{N-1}.
\end{aligned}
$$

Here $a,c\in S_{3N-3}$ and $b,d\in S_{2N-3}$. Since the stage-one numerator would have degree $-2$, it suffices to consider $N\ge2$.

## Two functionals for every stage

Write $[i,j,k,l]P$ for the coefficient of $x^iy^jz^kw^l$ in $P\in S_{5N-3}$. Set

$$
\begin{aligned}
\Phi_N(P)={}&-(N-1)\lambda[2N,0,2N-2,N-1]P\\
&-\lambda[2N-1,1,2N-1,N-2]P\\
&-[2N-1,0,2N-1,N-1]P,\\[3pt]
\Psi_N(P)={}&N[2N-1,0,2N-2,N]P\\
&+[2N-2,1,2N-1,N-1]P.
\end{aligned}
$$

Both functionals annihilate the degree-$5N-3$ part of $(q^N,B^N)$. For $\Psi_N$ the $y^0$ and $y^1$ terms in $q^N$ extract the same coefficient with weights $N$ and $-N$. The other vanishings follow from monomial support at $y$-degree zero or one. Expanding the four monomials in each multiplier gives

$$
\Phi_N(Fh)+\Psi_N(Gh)=0\quad\text{for every }h\in S_{5N-7}.
$$

The three tested coefficients of $h$ cancel with weights $-\lambda(N-1)+\lambda N-\lambda$, $-1+1$ and $-\lambda+\lambda$. Meanwhile the target pair gives

$$
\Phi_N(u_N)+\Psi_N(v_N)=-1,
$$

from the $y$-free term $x^{2N-1}z^{2N-1}w^{N-1}$ of $u_N$. Applying the functionals to the boundary equations yields $0=-1$.

The certificate also satisfies $\Phi_{N+1}(qBP)=\Phi_N(P)$ and $\Psi_{N+1}(qBP)=\Psi_N(P)$ by the four-term expansion of $qB$. This checks compatibility with the direct-limit transitions. Promotion to a common finite stage suffices to apply the contradiction. All coefficient identities are integral in $\lambda$ and require no division, so the exclusion holds over every field. The coprime subfamily has $\lambda\ne0$.

## Persistence when the sources change

For [Degree-four conormal rank one](Degree-four%20conormal%20rank%20one.md#the-remaining-quartic-incidence), fix a candidate $\alpha$ and test whether both $u$ and $v$ belong to the image of the actual multiplier space under $H\mapsto H\alpha$. The degree-uniform question, KG09, asks how a separator in this formulation behaves as the source changes. For target spaces $V,V'$ with images $W\subset V$, $W'\subset V'$ and a comparison $j:V\to V'$ satisfying $j(W)\subset W'$, the kernel of the induced map on quotients is

$$
\ker(V/W\longrightarrow V'/W')=j^{-1}(W')/W.
$$

A covector on $V/W$ extends to $V'/W'$ exactly when it annihilates this kernel. For compatible injective stage models of one fixed multiplication map, $W'=j(W)$ and the kernel vanishes. If a multiplier or ancestor source grows, the new image may fill a former target class. Extending the dual argument uniformly in degree requires an actual comparison together with control of this kernel. In a family, there is a second condition at rank drops. Over a DVR, $\operatorname{Tor}_1(\operatorname{coker} L^{\mathsf t},k)$ measures which specialized annihilating covectors fail to come from a regular family for the multiplication matrix $L$. [Pinned dual persistence argument](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/local-cohomology/polynomial_duals_and_affine_pencils.md#what-persistence-of-a-two-target-dual-actually-requires)

The quadric gives a bounded comparison. Since $q$ is coregular, choose $q\alpha'=\alpha$ and pair the old multiplier $H$ with $qH$, so that $(qH)\alpha'=H\alpha$. For the quartic source, passing from degree four and order one to degree six and order two gives a five-dimensional source quotient $H^0(Q,\mathcal O_Q(4,0))$. With a coherent sequence of divided ancestors, further steps along this quadric shift preserve the resulting image. Persistence through the first step depends on the actual products of the five new directions. [Target-preserving quadric shift](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/local-cohomology/polynomial_duals_and_affine_pencils.md#a-target-preserving-quadric-shift-of-actual-contact-sources)

## Sources

- `Extraction continuation/Math Automation - Research record - P-043 an all-stage obstruction for the P-039 multiplier family.md`, “Argument and evidence in the record.”
- `_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, P-043, lines 3807–3927.
- `_sources/Extraction continuation/Math Automation/RESEARCH_REPORT.md`, §3.9 “Local cohomology.”
- Public repository at `e35c79833eae0bc40fcfb452c5f44910fec4ccc8`, `research/arguments/local-cohomology/polynomial_duals_and_affine_pencils.md`, “What persistence of a two-target dual actually requires,” and `research/investigations/proof-audit/knowledge-gain-priorities.md`, KG09. [Persistence criterion](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/local-cohomology/polynomial_duals_and_affine_pencils.md#what-persistence-of-a-two-target-dual-actually-requires) · [KG09](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/investigations/proof-audit/knowledge-gain-priorities.md#kg09-a-degree-uniform-common-ancestor-obstruction)
