---
tags:
  - stci
  - residues
  - duality
---

# Endpoint Residues and Pair-Dependent Trace

For a weighted translated cycle write $M_1=\sum_i n_iq_i$, with the ordered endpoint frame of [Translated Quadric Arrangements and Torus Incidence](Translated%20Quadric%20Arrangements%20and%20Torus%20Incidence.md). Three results have different scope. Rosenlicht's criterion governs a prescribed differential on the reduced support. Finite projection and the quadric pencil compute this same moment from an actual pair. The historical proposal UM1, that every entire translated CI has $M_1=0$, is false.

## Gluing a prescribed differential on the reduced curve

Let $Y=V(F_a,G_b)$ have entire cycle $\sum_i n_i[C_i]$, and let $X=Y_{\mathrm{red}}$ be the union of the distinct translates. Over a characteristic-zero field, the tuple on the normalization with branch differential $\omega_i=2n_iq_i\,dr_i/r_i$ has simple poles over the two endpoints and no others. Rosenlicht's test for a reduced curve asks that the sum of residues of $f\omega_i$ over each point vanish for every local regular function $f$. At a shared endpoint those functions have the same constant on all branches. The higher terms of $f$ make no contribution for simple poles. Thus

$$
\sum_i\operatorname{Res}_{p_0}\omega_i=2M_1,\qquad
\sum_i\operatorname{Res}_{p_\infty}\omega_i=-2M_1,\qquad
(\omega_i)_i\in H^0(X,\omega_X)\ \Longleftrightarrow\ M_1=0 .
$$

This is a dualizing-sheaf statement for that particular tuple. Finite duality for the closed inclusion $X\hookrightarrow Y$ identifies $\omega_X$ with $\mathcal Hom_{\mathcal O_Y}(\mathcal O_X,\omega_Y)\subset\omega_Y$. A lift with prescribed reduced branch differentials would have to lie in that annihilator. A regular dualizing section on the nonreduced CI need not have this property. The global residue theorem on each normalized branch cancels its two poles and leaves the local endpoint conditions separate. [Rosenlicht criterion in Altman–Kleiman, VIII.1.16](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/hyperelliptic-gorenstein-curves-and-logarithmic-differentials/65CD261998F6F4C3A71626FA564D16B5)

## Finite projection and the actual first jets

In coordinates $[z:x:y:w]=[x_0:x_1:x_2:x_3]$, the projection $[z:w]$ has center $L=V(z,w)$ disjoint from the translated support. For a proper CI with this entire support, its finite generic algebra has rank $ab=4m$, where $m=\sum_i n_i$. The value of $xy/(zw)$ on the residue field of the $i$th generic Artinian block is $q_i$. The field degree is four, and taking a composition series gives the multiplication trace $4n_iq_i$ on that block. Consequently

$$
\operatorname{Tr}(\mu_{xy})=4zwM_1 .
$$

Here the unnormalized expression uses the homogeneous projection coordinates. Keeping the finite algebra and its multiplication operators supplies more information than this scalar.

The mixed-jet identity reads the same moment in the central binary CI. Write

$$
F=f+zP+wQ+O((z,w)^2),\qquad
G=g+zR+wS+O((z,w)^2).
$$

The disjoint center makes $(f,g)$ a binary regular sequence. With equation order $(f,g)$ and variables $(x,y)$, normalize the residue so that the binary Jacobian has residue $ab$. The cofactor $PS-QR$ has its socle degree $a+b-2$, and

$$
\Theta=\operatorname{Res}_{f,g}(PS-QR)=2M_1.
$$

The spectral–Jacobian identity underlying the calculation is $xy\,M_{12}=2zw\,M_{03}$ in the actual CI ring, where $M_{ij}=F_iG_j-F_jG_i$. On each generic local block $M_{12}$ generates the socle and $M_{03}=(q_i/2)M_{12}$ as a socle multiple. Purity extends the identity globally. Thus the first-jet residue uses the pair for its computation and descends to a scalar of the weighted spectral cycle under the entire translated support hypothesis. An arbitrary lower-degree Euler–Jacobi vanishing does not apply to this critical degree. [Finite CI residue and trace](https://arxiv.org/abs/alg-geom/9404011)

## The exact response on the quadric pencil

Put $H(1,\tau)=\prod_i(1-\tau q_i)^{n_i}$ and

$$
\Phi(\tau)=-\frac{d}{d\tau}\log H(1,\tau)
           =\sum_i\frac{n_iq_i}{1-\tau q_i}.
$$

Restrict the same equations to $Q_\tau=V(zw-\tau xy)$ at an unused value, meaning $1-\tau q_i\ne0$ for every $i$. For $\tau\ne0$ this is a smooth quadric, and the finite intersection has length $ab$ at each endpoint. With the residue orientation $dx\wedge dy$ on $z=1$ and $-dx\wedge dy$ on $w=1$, the two nonzero response functions at $p_0$ are

$$
R_0(M_{03};\tau)=2\Phi(\tau),\qquad
R_0(M_{12};\tau)=ab+4\tau\Phi(\tau).
$$

The four other ambient minors have zero endpoint residue. At $p_\infty$ all six responses are the negatives of those at $p_0$. This follows from residue transitivity along the degree-four projection and the field traces of the normalized quartic parameters. It accounts for arbitrary generic multiplicities before passing to the reduced residue fields. The identities extend to the reducible member $\tau=0$, which is smooth at both cuts.

The intrinsic Jacobian of the moving restricted pair satisfies $J_\tau=M_{12}-2\tau M_{03}$ on the endpoint intersection algebra. Its residue is the fixed length $ab$. The ambient $M_{12}$ response has derivative $4M_1$ at zero. Global reciprocity cancels the two endpoint functions, including their derivatives of all orders. Vanishing at a specified single endpoint is the extra condition.

At $\tau=0$ a section of degree $a+b-2$ on $Q_0=V(zw)$ with class $M_{03}$ at $p_0$ and zero at $p_\infty$ exists precisely when $PS-QR\in(f,g)$ in that degree. On the two planes the representative mismatch along $L$ is $PS-QR$, and adding $F,G$ multiples removes exactly that binary ideal. Equivalently the prescribed one-sided section exists when $\Theta=0$. The full endpoint Artin cuts give the stronger-looking form $M_{03}\in(F,G,zw-\tau xy)$ exactly when $\Phi(\tau)=0$. In each local cut the ambient minor has socle class $(2\Phi(\tau)/ab)J_{\tau}$, in the local plane orientation. The zeros of the response are therefore the permitted unused cuts. With $r$ distinct finite nonzero marks there are $r-1$ such critical values counted with multiplicity, since the numerator of $\Phi$ has degree $r-1$ and is nonzero at each marked pole. Membership of the distinguished cut $\tau=0$ requires actual balance.

## The corrected claim and the scope of trace tests

The 26 November Chow Page states UM1 as an unproved compatibility step. R-0089 supplies a proper $(4,5)$ pair of entire cycle $3[C_{1,1}]+2[C_{1,-1}]$, with $M_1=1$ and $\Theta=2$. The endpoint responses satisfy reciprocity, while the critical-degree one-sided separation fails. Reduction of the same integral equations in characteristic two gives $5[C_{1,1}]$ as its entire cycle. See [Quartic–Quintic Pairs and Translate Weights](Quartic%E2%80%93Quintic%20Pairs%20and%20Translate%20Weights.md) for the equations, properness and exact mate constraints.

The December recovery supplement, DR18, also records a **replacement endpoint trace** reported to vanish for actual CI pairs and to depend on their defining equations. The supplement gives neither its formula nor the proof or full hypotheses. Its arrangement-intrinsic recovery was still a goal. The verified marked finite trace, mixed residue and one-endpoint response above give nonzero values on R-0089, so none can be identified with a universally vanishing replacement on the recovered evidence.

The [missing-coefficient determinant](../research/arguments/torus/opposite_endpoint_moment_compatibility.md#2-exact-factorization-of-the-missing-coefficient-determinant) can also vanish on sources with a noncyclic generic endpoint algebra. In the rank-$m$ generic endpoint algebra let $D_0$ be the determinant of the columns $1,q,\ldots,q^{m-1}$ and $D_1$ the determinant with the last column replaced by $q^m$. Cayley–Hamilton gives $D_1=M_1D_0$. The extra zeros occur when $q$ fails to generate the algebra. At both generic endpoints of R-0089, $q$ generates the algebra $K[T]/((T-1)^3(T+1)^2)$, with $K$ the corresponding completed longitudinal fraction field. Thus $D_1=D_0\ne0$. In characteristic zero, the verified [pullback of the Hilbert-scheme symplectic form](../research/arguments/torus/chow_hilbert_symplectic_form.md#1-an-exact-pullback-formula) along the projection-family map is $2M_1\,dz\wedge dw$ and has exactly the moment's vanishing locus on entire translated CI sources. [Quartic–quintic calculation](../research/arguments/torus/opposite_endpoint_moment_compatibility.md#the-quarticquintic-counterexample-has-full-evaluation-rank)

There are proved **scoped** vanishing mechanisms. Let $R$ be the residual to the reduced support in the original CI, defined by $(F,G):I_X$, and suppose $a\le b$. If $H^1(R,\mathcal O_R(b-4))=0$, linkage gives $(I_X)_a=(F,G)_a$. The original degree-$a$ equation for $a<b$, or the degree-$a$ pencil for $a=b$, then has the torus symmetry of $X$. In the entire translated-cycle setting this forces $M_1=0$ in characteristic different from two. The hypothesis concerns the actual linked residual.

In characteristic zero the paired endpoint separator gives one sufficient bound. If the primary pieces of $R$ have generic nilpotence indices $d_i\le n_i-1$ and $d=\sum_i d_i>0$, it suffices that $4(b-4)\ge7(d-1)-1$. For a target normalized to $C_{1,1}$, the balanced conormal frames have common transition $r^{-7}$. A residual branch sharing the two cubic parameters has opposite sign in its quartic parameter. Its common cubic supplies one balanced frame direction at $p_0$ and the complementary direction at $p_\infty$. Using those factors on complementary monomial powers lowers the two-end separator cost, and the indicated degree makes $H^1$ of the successive conormal layers vanish. This argument uses quotients of the actual residual layers and allows punctual torsion. The use of actual residual layers is essential to the symmetry argument.

The raw arrangement identity extends polynomially to collisions. An actual ideal in a cycle fiber and its pair-dependent attachment maps still require the comparisons in [From Actual Equations to Chow Cycles](From%20Actual%20Equations%20to%20Chow%20Cycles.md) and [Collision Families and Complete Intersection Limits](Collision%20Families%20and%20Complete%20Intersection%20Limits.md). Coalescence of the two simple poles to a double pole in [Multiplicative to Additive Degeneration](Multiplicative%20to%20Additive%20Degeneration.md) gives a model for changing the principal parts. Its compatibility with the annihilator and residue data of general translated CIs is open.

## Sources

- `Mathematical Research Notes/Chow Forms and Cross-Ratio Geometry.md`, reduced-curve residue criterion. Companion Page
- `Mathematical Research Notes/STCI-context/Pages - STCI crossover source passages.md`, Chow Page blocks 68–79 and degeneration Page correction block 47. November framework · December correction
- `Mathematical Research Notes/_project/recovery-log.md`, DR18 entry, and `Mathematical Research Notes/STCI-context/STCI context in projective symmetry.md`, DS14. December recovery supplement, DR18, lines 247–253
- `research/arguments/torus/spectral_jacobian_first_jet_bridge.md`, finite projection, spectral identity and normalized binary pairing. [Pinned argument](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/spectral_jacobian_first_jet_bridge.md)
- `research/arguments/torus/quadric_pencil_endpoint_residues.md`, both endpoint orientations, moving Jacobian, critical-degree section and unused cuts. [Pinned argument](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/quadric_pencil_endpoint_residues.md)
- `research/arguments/torus/chow_moment_residual_speciality.md` and `research/arguments/torus/paired_conormal_endpoint_separation.md`, actual linkage criterion and the paired separator bound. [Residual speciality](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/chow_moment_residual_speciality.md) · [Paired conormal proof](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/torus/paired_conormal_endpoint_separation.md)
- `research/results/quartic_quintic_nonzero_first_moment.md`, R-0089, source of the exact pair and the independent binary residue check. [Pinned result](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/results/quartic_quintic_nonzero_first_moment.md)
