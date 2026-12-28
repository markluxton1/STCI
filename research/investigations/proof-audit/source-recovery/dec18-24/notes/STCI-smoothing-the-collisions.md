# What survives when the large collisions disappear?

*Rational quartic STCI · Companion to STCI-collision-moments.md · Characteristic zero*

The last restriction test was most effective when a collision forced a surface factor. That concentrates attention on a special locus. We can move off this locus **within the very same sextic–octic family**. All the large collisions disappear while an equation relating the exceptional zeros survives.

## 1. Geometry already available

For $C_{u,v}=[1:t:ut^3:vt^4]$ write $q=u/v$, $h=1/v$. The moving section
$$
 T=q+Sh\quad\Longleftrightarrow\quad vT-S-u=0
$$
is a line in the parameter plane. Thus $[1:u:v]$ is its dual point up to a fixed projectivity. The opposite pencil uses $(\alpha,\beta)=(v^2/u^3,v^3/u^4)$ in place of $(u,v)$.

Three inputs delimit the question.

* [Urzúa, Theorem 4.1 and Corollary 4.3](https://arxiv.org/pdf/0910.4928) give the Kapranov line model for primitive arrangements of $d\ge3$ sections over $(\mathbf P^1,\mathcal O(1))$ with no common intersection.
* The project's [reduced realization criterion, §3](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/transverse_chow_moment_realization.md) already tests all the paired points together. For $ab/4$ distinct interior translates of weight one, the two oriented evaluation kernels must admit coprime lifts of the required degrees. A degree-$d$ generator of weight $d$ has a normalized equation in the first plane supported on $u^i v^j$ with $3i+4j\le d$. Reversing coordinates gives the other system. These linear systems include irreducible curves.
* In classical projective duality, points on a smooth conic represent tangents to the dual conic. For the log bundle of the moving lines alone over $\mathbf C$, this is the exceptional case in [Dolgachev–Kapranov, §§6–7, Theorem 7.2](https://arxiv.org/pdf/alg-geom/9210001). With at least seven plane lines in general position, two configurations giving isomorphic logarithmic bundles must coincide or be tangent to a common conic. That theorem concerns the bundle. Here we keep the particular differential, the labeling, and the pencil frame.

A line in the dual plane describes concurrency. A conic which splits into two lines describes two pencils of concurrent lines. Smoothing that conic changes the incidence geometry. Does the complete intersection survive, and what happens to its logarithmic zeros?

## 2. Deform the pair, before choosing any marks

Take the original pair and add one term to each member.
$$
\begin{aligned}
 F_\lambda&=(x^3-z^2y)(2x^3-z^2y)+\lambda z^3x^2w,\\
 G_\lambda&=(y^4-13xyw^2+12zw^3)(y^4-14xyw^2+12zw^3)
                 +\lambda z^2w^6.
\end{aligned}
$$
Both additions have the original degrees and torus weights. On the open torus divide by $x^6$ and $y^8$, respectively, giving
$$
 f_\lambda=(u-1)(u-2)+\lambda v,\qquad
 g_\lambda=(1-13\alpha+12\beta)(1-14\alpha+12\beta)+\lambda\beta^2 .
$$

At zero, the first dual conic is the union $u=1$ and $u=2$. On each line the second equation cuts the two triples $u q^3-jq+12=0$ for $j=13,14$. Each cubic has three simple nonzero real roots and the two triples on a given line are disjoint. These are twelve transverse intersections on the orbit torus. The sextic has only the two indicated cubic factors, neither dividing the octic.

For $\lambda\ne0$ the symmetric matrices of the homogenized conics have determinants $-\lambda^2/4$ and $-\lambda/4$. Hence both conics are smooth. No three distinct marks on either conic are collinear, so no three moving labels in either pencil can collide.

The twelve transverse intersections persist for sufficiently small real $\lambda$, by the implicit function theorem. Coprimeness is open, and twelve degree-four curves exhaust the intersection degree $48$. This proves the deformation stays in the reduced CI locus locally. The corresponding geometric statement holds for general $\lambda$ over an algebraically closed field of characteristic zero.

At $\lambda=1/10000$ all twelve are real, the two lists of slopes are individually distinct, and each of $u,\alpha,q$ separates the labels. Thus every pair collides at a finite nonzero parameter away from the anchors. There are 66 pairwise collision points in each pencil. The short check at the end uses rational arithmetic.

## 3. The surviving relation on exceptional zeros

In the first frame $u=q/h$ and $v=1/h$. The conic becomes
$$
 (q-h)(q-2h)+\lambda h=0.
$$
At a two-label collision $(S,T)$, substitute $q=T-Sh$. The slopes $h_i,h_j$ are the two roots of
$$
 (S+1)(S+2)h^2+\bigl(\lambda-(2S+3)T\bigr)h+T^2=0 .
$$
The leading coefficient cannot vanish at a finite double collision on the smooth conic, since the corresponding line cannot be contained in the conic.

Use the exceptional coordinate $\xi=(T'-T)/(S'-S)$. The two residues are one, so the exceptional zero of $d\log$ is $\xi_{ij}=(h_i+h_j)/2$. Vieta gives
$$
 \boxed{(2S+3)T-2(S+1)(S+2)\xi_{ij}=\lambda.}
$$
Every pair gives the same parameter. For a geometric reading, a chord of the conic in $(q,h)$ has midpoint $(T-S\xi_{ij},\xi_{ij})$. The derivative of the conic equation along the chord vanishes there. This reading uses the affine frame. The exceptional component with two poles and one node is a rigid three-pointed line in isolation.

**What the equality certifies.** Write $C_\lambda(q,h)=(q-h)(q-2h)+\lambda h$. The displayed test is exactly
$$
 \frac{C_\lambda(q_i,h_i)-C_\lambda(q_j,h_j)}{h_i-h_j}=0.
$$
On a connected graph of such pairs it identifies one common level of $C_\lambda$. To certify level zero, evaluate at one mark. One still needs the opposite equation and properness. The zero relation reorganizes information from the entire framed configuration.

**Why this generalizes.** For any homogeneous pair with translated support, each torus weight piece separately vanishes on that support. A polynomial $f(u,v)$ of ordinary degree $r$ in such a piece gives the polynomial $h^r f(q/h,1/h)$ in the dual plane. On the chord $q=T-Sh$ its roots include all the participating slopes. For a conic, two labels fill the degree. Higher degrees can leave additional roots. A missing restriction from a single chord can therefore be a projection effect even for a reduced intersection.

## 4. A different loss in the nonreduced problem

In the earlier simultaneous divisibility test, when every visible cut length is one, asking a common $H$ to work on every collision line says exactly that $H$ vanishes at the opposite points of the covered labels. Indeed, $\psi_L(1/q_i)=(\alpha_i,\beta_i)$ and the $q_i$ are distinct within $L$. Repeating the simple tests cannot create a condition on the embedded multiplicities.

The actual [quartic–quintic pair R-0089](https://github.com/markluxton1/STCI/blob/main/research/results/quartic_quintic_nonzero_first_moment.md) has weights $3,2$ at $(u,v)=(1,1),(1,-1)$. The [varying first-order kernel calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/endpoint_torus_weight_relations.md#a-moving-ci-with-strict-inequality) shows that a fixed smooth transverse slice at either point has generic cut length one. For the common line $u=1$ one can see this immediately from the quartic's restriction, after removing $t^3$,
$$
 t^5(1-v^2)(1-t^5 v).
$$
It has simple zeros at both signs over $k(t)$. The differential for the two cuts has zero $0$. The actual cycle differential on the same exceptional curve is
$$
 \left(\frac3{\xi-1}+\frac2{\xi+1}\right)d\xi,
$$
with zero $-1/5$. Thus one loses actual cycle information by substituting the fixed cuts.

There is another distinction. The full framed moving logarithmic differential recovers every $(q_i,h_i,n_i)$ by its poles and residues over $k(S)$. But [Stickelberger's theorem, Cox Theorem 1.2 and equations (1.2)–(1.3)](https://arxiv.org/pdf/2007.12573) says that multiplication on a finite algebra has characteristic polynomial and trace determined by the point values and local lengths. These scalar traces forget the nilpotent multiplication. Thus reconstructing a cycle and deciding whether a suitable homogeneous thickening exists are separate tasks. For a singleton the ordinary two-pole differential has no zeros for every multiplicity. A cycle obstruction could still rule the singleton out, but it must derive a requirement for additional support from the equations.

## Exact check for the deformation

The following SymPy check eliminates $v$ by the sextic. Each resultant in $z$ records one list of values on the twelve roots. Squarefreeness checks separation of the labels.

```python
import sympy as sp

u, z = sp.symbols("u z")
lam = sp.Rational(1, 10000)
v = -(u-1)*(u-2)/lam
alpha, beta = v**2/u**3, v**3/u**4
g = (1-13*alpha+12*beta)*(1-14*alpha+12*beta)+lam*beta**2
p = sp.Poly(sp.cancel(u**8*g), u)
assert p.degree() == 12 and p.is_sqf and p.count_roots() == 12
assert sp.gcd(p.as_expr(), u*v) == 1
for num, den in [(u,v), (1,v), (u**4,v**3), (v**2,u**3)]:
    result = sp.Poly(sp.resultant(p.as_expr(), num-z*den, u), z)
    assert result.degree() == 12 and result.is_sqf
```
