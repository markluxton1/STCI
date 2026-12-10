# From Actual Equations to Chow Cycles

For a proper pair, the ideal defines an embedded curve with its local multiplication and global sections. Its Chow point records the weighted cycle. Projecting that cycle to the quadric pencil retains the weights only after grouping all curves on the same quadric. These operations answer different realization questions. [Chow Resultants and Schubert Pencils](Chow%20Resultants%20and%20Schubert%20Pencils.md) relates the full cycle to the universal-line resultant. The examples here describe what a single spectral coordinate loses and what joint projection can recover.

## A finite spectral algebra

For the actual quartic–quintic pair with cycle $3[C_{1,1}]+2[C_{1,-1}]$, projection from the disjoint line $V(z,w)$ gives a finite flat map $[z:w]$ of degree twenty. On each normalized quartic its degree is four, with total ramification at the endpoints. On the open with $zw\ne0$, multiplication by $q=xy/(zw)$ has characteristic polynomial $((T-1)^3(T+1)^2)^4$. The fourth power is longitudinal degree, and the exponents three and two are transverse lengths. In particular the first spectral moment is one. See [Quartic–Quintic Pairs and Translate Weights](Quartic%E2%80%93Quintic%20Pairs%20and%20Translate%20Weights.md) and [Endpoint Residues and Pair-Dependent Trace](Endpoint%20Residues%20and%20Pair-Dependent%20Trace.md).

## Paired point projections retain the source

Each endpoint projection gives the same reduced cusp for the two opposite signs. Keep the two values on the same point together and use
$$
[z:x:y:w]\longmapsto([X:Y:W],[Z:X':Y'])=([x:y:w],[z:x:y]).
$$
The image satisfies $XY'=YX'$. Away from $V(x,y)$ the map identifies the ambient open with the incidence open where both shared pairs of coordinates are nonzero. Rescale them to match to reconstruct the point and its embedded ideal. Purity of the CI then recovers the original embedded curve by schematic closure across the two endpoints.

There are three contact measurements in this example. In $z=1$, the original reduced branches $y=r^3,w=\pm r^4$ meet with length four. In the literal paired image, $r=x/z$, $Y=y/x$, $W=w/x$ and the branches $Y=r^2,W=\pm r^3$ meet with length three. The normalized cusp targets instead give two transverse graphs, with parameters $(w/y,x/z)=(\pm r,r)$. The completed ring of the actual paired image at that end is
$$
k[\![r,W]\!]/\big((W-r^3)^3(W+r^3)^2\big).
$$
Pull back the two equations, divide by the exceptional powers, and saturate to take closure off the endpoint. The strict quartic carrier is smooth there, and the mate has the two indicated divisorial orders. This gives a concrete comparison of thickening, reduced contact, and contact after normalization.

## Section matching goes beyond the spectrum

At the two ends the raw forms of a single degree-$d$ section satisfy $f_0=(rW)^d f_\infty$ on the overlap, since $w/z=rW$. To compare strict equations first restore the powers that were removed. Both end conditions must come from one homogeneous section with the same coefficients.

For instance use the four marks $q_i^4=1$. The arrangement $(U_i,V_i)=(q_i,1)$ occurs as a reduced $(4,4)$ complete intersection. The arrangement
$$
 (U_i,V_i)=\left(\frac{q_i}{1-2q_i},\frac{1}{1-2q_i}\right)
$$
has the same spectral polynomial, but lies on $V=1+2U$. In the characteristic-zero reduced quartic classification the line $V=A+BU$ must satisfy $e_2-Be_3+B^2e_4=0$ for realization in this bidegree, with $e_j$ the elementary symmetric functions of the marks. The value here is $-4$. Thus even the full one-variable polynomial can miss an obstruction in the homogeneous equation spaces. Compare [Translated Quadric Arrangements and Torus Incidence](Translated%20Quadric%20Arrangements%20and%20Torus%20Incidence.md) and the two different collisions in [Collision Families and Complete Intersection Limits](Collision%20Families%20and%20Complete%20Intersection%20Limits.md).

## A plane through both ends remembers both coordinates

In the generic plane $y=\tau x$ the residual intersection with $C_{U_i,V_i}$ away from the fixed line consists of the two points $\Delta_i$ with $x^2=(\tau/U_i)z^2$, $w=(V_i/U_i^2)\tau^2z$. Work in characteristic zero. On an integral degree-$a$ carrier regular at the marks, suppose the generic plane section left after removing the fixed line is geometrically integral and reduced. On its normalization, with hyperplane class $H$, an actual mate of degree $b$ and weights $n_i$ gives
$$
 bH\sim \sum_i n_i\Delta_i+\sum_P\alpha_P P,\qquad \alpha_P\ge0 .
$$
Here $P$ lies above an endpoint and the degree of the last sum is $b(a/2-e)$, with $e$ the fixed-line multiplicity. This gives a Picard relation that includes both translate coordinates and accounts for the endpoint orders. On the explicit quintic the residual plane cubic is smooth and constrains all mate weights. In general, solving a relation on the generic plane still leaves effectivity, vertical corrections, and extension of an actual section.

## Sources

- Checkpoint · `Chow Forms and Cross-Ratio Geometry.md`.
- Checkpoint · `STCI-context/Third Pass - Quartic limit, collision and gluing source context.md`.
- Paired projections, overlap of homogeneous sections, and the generic-plane comparison. [Actual pair to Chow transfers](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/actual_pair_to_chow_transfers.md)
- What the spectral coordinate and actual source retain. [Problem framing and proof routes](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/problem_framing_and_proof_routes.md) · [Quartic Chow pencil classification](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/quartic_chow_pencil_classification.md)
