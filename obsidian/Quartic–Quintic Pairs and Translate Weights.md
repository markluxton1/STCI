---
tags:
  - stci
  - quartic-quintic
  - liaison
---

# Quartic–Quintic Pairs and Translate Weights

R-0089 realizes $3[C_{1,1}]+2[C_{1,-1}]$ by a proper homogeneous quartic–quintic pair. Over an algebraically closed field of characteristic zero, R-0118 identifies its ambient diagonal orbit as the exact $(4,5)$ cycle image for pairs whose entire cycle consists of interior translates. Fixing the spectrum leaves a common scale for the two Chow factors. Fixing both factors and their weights still leaves one parameter for the embedded ideal. In the space of proper CI ideals this last fiber is a smooth $\mathbf G_m$. [R-0147, the equations and the fiber](../research/results/quartic_quintic_ideal_fiber.md)

## The actual pair and its moment

In coordinates $[z:x:y:w]=[x_0:x_1:x_2:x_3]$ set

$$
\begin{gathered}
H_U=z^2y-x^3,\qquad H_h=y^3-xw^2,\qquad
Q_\pm=xy\mp zw,\qquad D=Q_+Q_-,\\
F=zH_U-wH_h+D,\qquad
G=(x^2+yw)H_U+(y^2+zx)H_h .
\end{gathered}
$$

The quartic $F$ is integral. In Segre coordinates $[ac:ad:bc:bd]$ on $Q_+$, its restriction factors as $(bc^3-ad^3)(a^3c-b^3d)$. The two irreducible factors have classes $(1,3)$ and $(3,1)$. Neither factor alone could come from the restriction of an ambient surface of smaller positive degree, whose class on the quadric would be diagonal.

At the generic points of $C_\pm=[s^4:s^3t:st^3:\pm t^4]$ outside characteristic two, $H_U,H_h$ are independent normal parameters. Put $A_0=xz-y^2$. The relation

$$
A_0^2G\equiv -(zQ_+-H_h)H_h^2\pmod F
$$

uses the identity $xF=(xz-y^2)H_U+(z^2-xw)H_h$. Here $x,A_0$ are units and $H_h$ is a uniformizer on $F$ along each curve. The second factor gives length two at $C_-$ and at least three at $C_+$. Bézout accounts for exactly $20$ degrees and gives the entire cycle. The binary mark polynomial is $(A-B)^3(A+B)^2$, with coefficient $-1$ at $A^4B$, so $M_1=1$. Independently, on $z=w=0$ the binary forms are $(x^2y^2,y^5-x^5)$. The determinant of their two first normal rows is $x^6y+xy^6$, one tenth of the ordered binary Jacobian. Its residue is $2$, in agreement with [Endpoint Residues and Pair-Dependent Trace](Endpoint%20Residues%20and%20Pair-Dependent%20Trace.md).

The two binary forms are coprime in every characteristic and guarantee geometric properness of each fiber. The integral pair is flat over $\mathbb Z$ by the fiberwise regular sequence, or by lifting the Koszul syzygy modulo each prime to prove torsion freeness of the graded quotient. The closures of the only two generic support components both specialize to $C_{1,1}$ in characteristic two. Flatness, special-fiber purity and degree $20$ give its entire cycle $5[C_{1,1}]$. This odd-length arithmetic presentation is a control on residue characteristic.

## Actual mate weights on the displayed carriers

An entire translated mate means that the indicated ambient pair is proper and every component of its intersection is a translate. In the table $j\ge1$, $c\in k^\times$, and polynomial multiples of the carrier must have the indicated total degree.

| Fixed carrier | All entire translated mate equations | Cycles outside characteristic two |
| --- | --- | --- |
| $F$ | $cG^j+FK$, degree $5j$ | $3j[C_+]+2j[C_-]$ |
| Any $G+LF$ with $L$ linear | $cF^j+(G+LF)K$, degree $4j$ | $3j[C_+]+2j[C_-]$ |
| $G_{-1}=G(z,x,y,-w)$ outside characteristic two | Powers of the opposite quartic mate $F^-=F(z,x,y,-w)$ modulo the carrier, degree $4j$ | $2j[C_+]+3j[C_-]$ |

For the first two rows the characteristic-two cycle is $5j[C_{1,1}]$. On $F$, the distinct torus weights of its three summands force $U=1,V=\pm1$ on any contained translate. Outside characteristic two a smooth quartic residual on $Q_-$ misses $C_+$ and meets $C_-$ in contact length ten, including non-simple contacts in characteristic five. A mate with weights $(r,s)$ and degree $b$ thus satisfies $10s=4b$ and $r+s=b$. In characteristic two the order of a degree-one rational section constructed from two coprime mate degrees would force a plane through $C$, which is impossible. For each allowed degree, the ratio of two candidate sections with the same divisor extends as a unit by the $S_2$ property and is constant by projectivity.

For the opposite realizations use the pencil

$$
G_\lambda=(x^2+\lambda yw)H_U+(y^2+zx)H_h.
$$

Outside characteristic two the only translates on any of its members are $C_\pm$. Restriction to $Q_\pm$ yields $C_\pm$ and two degree-three ruling graphs, counted with multiplicity. Each such twisted cubic has torus contact five with the corresponding quartic. If $\lambda\ne\pm1$, the carrier is smooth at both curves' torus points. A degree-$d$ mate with weights $r_+,r_-$ would satisfy $5r_\pm\le3d$ by restriction to these cubics. This is incompatible with $4(r_++r_-)=5d$. At $\lambda=1$ the mate is $F$ and at $\lambda=-1$ it is $F^-$, via $w\mapsto-w$. The characteristic-zero fixed-$G$ proof can also read the weight ratio from an infinite-order marked divisor class on a smooth plane cubic. Changing the quintic generator to $G+LF$ can change the degree of the residual plane curve even though the CI stays the same.

In the larger $(\lambda,L)$ family $G_\lambda+LF$, the endpoint restriction below gives at most one realized direction of weights on an integral member. For a given degree and cycle, the projective bundle of nonzero mate restrictions has a Chow map. Its fixed-cycle fibers project to closed loci on the integral-carrier open. The two opposite realizations make each such locus proper in the mixed family, so its geometric generic member has no entire translated mate in any degree. In characteristic zero a quartic mate occurs exactly for $\lambda=1$ with any $L$, or $(\lambda,L)=(-1,0)$. At other special parameters with $L\ne0$, the first possible mate degree is eight and existence is open. [Mixed quintic proof](../research/arguments/torus/quintic_mate_family.md#quartic-mates-in-the-mixed-family) · [Chow Resultants and Schubert Pencils](Chow%20Resultants%20and%20Schubert%20Pencils.md)

### Contact at both endpoints bounds a singleton mate

Assume characteristic different from two. If a degree-$d$ mate on a degree-$a$ surface through $C_+\cup C_-$ cuts only $mC_+$, then $ad=4m$. Its restriction to $C_-$ has degree $4d=16m/a$. On any smooth carrier chart after a partial modification, contact $h$ of the two strict curves forces vanishing order at least $mh$ on the strict $C_-$. The pulled-back section is divisible by the $m$th power of the strict $C_+$ equation there. This comparison works even if the carrier is nonnormal elsewhere.

For every $G_\lambda+LF$, after two point blowups at $p_0$ use coordinates $x=t,\ y=t^2Y,\ w=t^2W$. Dividing the equation by its exact exceptional power gives a nonzero $Y$-derivative at the common origin. The strict branches on the smooth carrier chart have $Y=t,\ W=\pm t^2$, so their contact is two. Reversing the charts gives contact two at $p_\infty$. The total $4$ exceeds $16/5$, ruling out a singleton mate on this family in every degree. Generic regularity at both branches and section division then force all successful weight vectors on a fixed integral member onto one ray. Two nonproportional vectors would give a ratio of sections vanishing on just one branch, hence a singleton mate. In particular the known mate $F$ determines all weights on each $G+LF$.

For an arbitrary quintic $H$ through the same marked pair, write it locally at $p_0$ as $H=uA+(v^2-t^8)B$ with $u=y-t^3,\ v=w$, and put $r_0=\min(4,\operatorname{ord}_t A(t,0,0))$. Use the reversed definition for $r_\infty$. Marked charts give contact at least $4-r_0$ and $4-r_\infty$. Hence a singleton mate requires $r_0+r_\infty\ge5$. These jet conditions place the carrier in the union of the four codimension-five linear spaces $r_0\ge i,\ r_\infty\ge5-i$ for $1\le i\le4$ in the full quintic system through the pair. They are necessary conditions for a singleton on this marked pair.

## Why the other $(4,5)$ weight profile is impossible

The partition and carrier reductions in the proof of R-0118 leave $(3,2)$ and $(4,1)$ on the opposite pair. For $(4,1)$ the reduced union has genus seven, since its two normalized rational branches meet with length four at both ends. Its algebraic link in the $(4,5)$ CI would be a pure triple of degree twelve on $C_+$ with arithmetic genus seventeen. The quartic is generically regular along $C_+$ by its quadric restriction. Thus the residual triple is generically curvilinear.

In the balanced conormal bundle of the quartic, the first torsion-free layer of that triple has degree $-7+d$ with $d\ge0$. The genus formula $17=19-3d-\tau$ with $\tau\ge0$ the total ordinary torsion length forces $d=0$. A constant conormal direction and the quartic's allowed symbol weights then reduce its equation to $wH_U-zH_h+D$ up to scalar and diagonal normalization. Its local equation at the marked endpoint is of type $A_7$. Both branches meet the fourth component of its minimal resolution transversely. A Cartier divisor of weights $(4,1)$ would have exceptional coefficient vector $5A_7^{-1}e_4$, whose first entry is $5/2$. This violates integral Cartier pullback, proving the exclusion. See [Linkage and Specialization of Actual Ideals](Linkage%20and%20Specialization%20of%20Actual%20Ideals.md) for the related distinction between geometric support and the actual residual schemes.

## What the coordinate-stratum graph records

For the displayed $(F,G)$, the strict intersection of the two individual surfaces on the coordinate-stratum model has six degrees $(17,17,20,10,17,17)$ in edge order $01,02,03,12,13,23$. The branches contribute $5(1,3,4,2,3,1)$. The additional curves have weights $2,12$ on edges $13,23$ at $p_0$ and $2,12$ on edges $02,01$ at $p_\infty$. The degree-four longitudinal projection contracts these curves.

On the flag at $p_0$ the strict CI ideal is $(u,t^{12}(S-t)^3(S+t)^2)$. With $a=S-t,b=S+t$, blowing up the reduced center $(u,ab)$ gives weak ideal $(U,t^{12}a^2b)$ on $u=abU$ and a principal ideal on the opposite chart with ambient equation $uV=S^2-t^2$. Before the flag modification the reduced-center chart is $uV=w^2-t^8$. The reduced center records branch contact. The weights of the strict pair, including the coefficient twelve, use the actual equations. [Collision Families and Complete Intersection Limits](Collision%20Families%20and%20Complete%20Intersection%20Limits.md) compares the same distinction under moving parameters.

## Sources

- `Mathematical Research Notes/STCI-context/Pages - STCI crossover source passages.md`, degeneration Page block 47, the historical report of the corrected moment claim. Companion Page
- `research/results/quartic_quintic_nonzero_first_moment.md`, R-0089, explicit pair, arithmetic specialization and fixed-quartic mates. [Pinned result](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/quartic_quintic_nonzero_first_moment.md)
- `research/results/quartic_quintic_cycle_image.md` and `research/arguments/torus/quartic_quintic_cycle_classification.md`, R-0118, liaison and local Cartier parity. [Pinned result](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/quartic_quintic_cycle_image.md) · [Pinned proof](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/quartic_quintic_cycle_classification.md)
- `research/arguments/torus/quintic_mate_family.md` and `research/arguments/torus/quintic_endpoint_contact.md`, fixed-cycle incidence, both opposite weights, and contact restrictions. [Mate family](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/quintic_mate_family.md) · [Endpoint proof](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/quintic_endpoint_contact.md)
- `research/arguments/torus/translated_quadric_collision_controls.md`, §7, flag and six-degree computation. [Pinned comparison](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/translated_quadric_collision_controls.md#7-independent-dictionary-check-on-the-known-quarticquintic-pair)
