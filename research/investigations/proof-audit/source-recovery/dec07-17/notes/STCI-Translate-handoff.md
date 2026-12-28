# STCI · Moduli of translated quartics

**Handoff for a fresh chat · 14 December 2026**

The immediate question is whether the ordered $(4,6)$ open below is schön in its specified embedding when the **relative positions themselves degenerate**. The latest proof covers all weights projecting to zero in the relative position torus. The broader goal is a moduli theory of intersections, regardless of whether it resolves the rational quartic STCI problem.

## What to read

- **STCI-Translate-collisions.pdf** is the current working note. Read pp. 8–11 for the components and pp. 12–15 for the precise open, embedding and partial compactification. Pages 2–7 give the complete $(4,4)$ calculation.
- **STCI-Translate-locus.pdf** gives the motivation, the $(3,4)$ model, the invariant pencil reconstruction and the unordered quotient. Its coefficient quotient and the later ordered surface answer different questions.
- The archive includes both TeX sources and **verify_translate_collisions.py**. Run it with Python 3 and SymPy. Its exact checks passed with SymPy 1.14.0. They cover polynomial identities, local coefficients, incidences and fan arithmetic. The geometric proofs are in the notes.

## Why we changed the moduli problem

We began with the graph of the Chow intersection map for surfaces in $\mathbf P^3$ modulo the diagonal torus. We want natural boundaries, an intrinsic family without a chosen point, and compatibility across degrees. The $(1,2)$ study of coefficient, polar and resultant discriminants is parked. Its last separate note is *STCI-Simultaneous-discriminants*. The present problem starts on the output cycle side.

Work over an algebraically closed field of characteristic zero with trivial valuation. Write

$$
C_{u,v}=[s^4:s^3t:u st^3:v t^4],\quad C=C_{1,1},\quad
T=(\mathbf G_m)^4/\mathbf G_m,\quad H=\operatorname{diag}(1,z,z^3,z^4).
$$

The stabilizer of $C$ in $T$ is $H$. Put $S=T/H\simeq(\mathbf G_m)^2$, $4m=ab$, and $L_m=S^m/S_{\rm diag}$. Retain both characters $q_i=u_i/v_i$ and $p_i=1/v_i$, each tuple up to its own common scale. Labels count occurrences, including repetitions.

Project result R-0074 identifies effective cycles with literal full column-weight Chow polytope $mP_C$ as sums of $m$ translates. Inside $L_m$ ask which configurations come from **proper homogeneous complete intersections** of degrees $(a,b)$. The identity represents the full collision. Its actual realization is the STCI question in that bidegree.

Keep three distinctions in view.

- A Chow cycle records multiplicities. Different embedded ideals can give the same cycle.
- The closure of the distinct-translate locus can miss actual realizations.
- Singular intersection fibers are allowed. Schönness tests smoothness of the initial schemes of the chosen moduli space in its specified torus.

## Current conclusions and scope

These are working deductions in the attached notes using [project results at the cited revision](https://github.com/markluxton1/STCI/tree/0026455b175a388342b817b5544e461bc6291e79/research). The deductions have not been independently reviewed here.

- $(3,4)$ gives an ordered $M_{0,4}$ for each endpoint orientation, with pair collisions in the interior.
- $(4,4)$ gives a hübsch ordered invariant surface plus **three isolated exceptional points** of type $2+2$. The surface has a 20-ray log canonical fan with 30 maximal cones. Its smooth refinement is a K3 surface with 26 boundary curves. The invariant family descends to an associated $\mathbf P^3$-bundle. All six pair-collision curves remain inside the open.
- $(4,5)$ gives ten isolated ordered $3+2$ points by R-0118. Centering is not universal.
- For $(4,d)$, $d\ge6$, the closure of the distinct locus has two normal components exchanged by $p\mapsto q^4/p$. R-0087 and the spectral inverse account for all actual cycles with at least three supports. On each component singularity means that the opposite endpoint marks are collinear, equivalently the distinct supports fit in an invariant cubic or quartic section of the same oriented quartic. Extra two-support realizations require separate treatment.

## Exact restart point for $(4,6)$

On the plus component $V=X_6^+$ put $P(T)=\prod_i(1-q_iT)=1+\sum_{j=1}^6c_jT^j$ and use

$$
c_1=0,\qquad \lambda=-c_5/(2c_6),\qquad
c_2+\lambda c_3+\lambda^2c_4-\lambda^4c_6=0,\qquad [p]=[1-\lambda q].
$$

With $X(T)=T^2(T-\lambda)$ write $P=1+aX+bTX+cX^2$. The singular locus consists of doubled cubic sections, 15 punctured lines with 15 triple points. Blowing up their reduced union resolves $V$. The exceptional fibers are complete. Removing just the singular curves also fails to give an affine open.

Take $U=V\setminus\{b=0\}$, where $b=c_4-\lambda^2 c_6$. This deletes sums of two invariant cubic sections and retains some collisions. Recording $b$ alone gives a singular initial scheme. Instead normalize $q_6=1$, set $T_i=1/q_i$ and use the graph of all 15 divided differences in $L_6\times(\mathbf G_m)^{15}$,

$$
W_{ij}=T_i^2+T_iT_j+T_j^2-\lambda(T_i+T_j),\qquad i<j.
$$

The 25-ray fan with 105 maximal cones recovers the blowup **over $L_6$**. Every initial scheme with zero weight on $L_6$ is smooth. The remaining question concerns nonzero projected weights, including simultaneous changes of positions and divided differences. Full schönness of this graph is open in these notes.

Before new derivations, check the current repository and literature for the strongest applicable results and their hypotheses. Distinguish established inputs, deductions and gaps. Favor geometric explanations and preserve the separate goal of recovering embedded intersections.
