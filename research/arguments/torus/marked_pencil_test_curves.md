# Actual pencil markings and stable logarithmic test curves

**Scope.** Algebraically closed field of characteristic zero. Use the local
framed chart of the homogeneous Chow factors in coordinates \([z:x:y:w]\):
\(C_i=[1:t:u_it^3:v_it^4]\), \(q_i=u_i/v_i\), \(h_i=1/v_i\), with
\(N\) distinct interior labels, positive integral cycle weights \(n_i\),
and \(m=\sum n_i\). An actual proper CI with this entire cycle has
\(ab=4m\). Distinguish the freely marked quotient, the auxiliary test curve,
and the actual equation locus. See [common ambient translations](marked_ambient_quotient_fans.md)
for the quotient fan; no new quotient is imposed here.

## Marking by a cubic realizes the Chow polynomial

### Optional symmetric physical marking

A free mark \(t_i\) gives four weight-one functions
\((A_i,B_i,C_i,D_i)=(t_i,t_i/q_i,u_it_i,u_i^2t_i/v_i)\),
with \(A_iC_i=B_iD_i\). These are coordinates on the auxiliary
two-ended line of longitudinal comparison, not four physical marks.
On \(y=x\), \(t_i^2=1/u_i\), so the common product is 1. The
involution \(\lambda\mapsto1/\lambda\) exchanges the pairs on
every component's auxiliary line; the remaining simultaneous sign
quotient gives \(2^{N-1}\) choices over the ordered distinct arrangement.
This realizes the smooth-torus chart of the involutive pointed-chain
model of [Batyrev--Blume, Def. 6.10 and Thm. 6.15](https://arxiv.org/abs/0912.2898),
not an isomorphism with the full Chow compactification.
Here \(q_i=A_i/B_i\), \(h_i=q_i A_i^2\). For the unquotiented
frame on the plane \(y=x\), the torus cuts have length \(2m\);
at a cut \([Z:1:1:W]\), \(q=1/(ZW)\) and \(h=1/(Z^3W)\).
The multiplication norm of \(T-q-Sh\) on the actual cut algebra is
\(\mathcal P_+(S,T)^2\), irrespective of nilpotents, by the trace/norm
formula with lengths. The sign choices cancel. The two-ray subdivision
from the original one-mark model is already in
[the quotient comparison](marked_ambient_quotient_fans.md).

### Residual cubic section

The plane $w=y$ meets $C_i$ in $3p_0$ and a simple point $t=q_i$. Give it the fixed factor $z^2$ and vary the cubic

$$
H_S^+=z^2(w-y)-Sx^3.
$$

On the normalization this becomes

$$
s^8t^3\big(v_i t-(u_i+S)s\big).
$$

After the endpoint contributions $3p_0+8p_\infty$ there is one point left. Its coordinate is

$$
\boxed{\tau_i^+(S)=q_i+S h_i,\qquad h_i=1/v_i.}
$$

The [residual plane Chow polynomial](chow_section_spectral_geometry.md) is therefore $\mathcal P_+(S,T)=\prod_i(T-\tau_i^+(S))^{n_i}$. The identity in ambient coordinates is

$$
z^2(Tzw-xy)-Sx^4=z^3w(T-x/z)+xH_S^+ .
$$

Equivalently project to $[z:x:w-y]$. On the open chart $z=1$ the projected curves are $w-y=t^3(v_i t-u_i)$. Three successive blowups along their common endpoint direction give the chart $S=(w-y)/t^3$. Their strict transforms there are **the very lines** $T=q_i+S h_i$, with $T=t$. The projection is generically one-to-one on each component. This explains the relation to the corresponding framed plane of moving trajectories.

For a given pair of homogeneous equations one can do this before finding a single label. Let $B_S$ be the coordinate algebra of $V(F,G,H_S^+)$ in the projective torus for general $S$. The pencil cuts $Y$ properly. At the ends the lengths are $3m,8m$, and each residual intersection has length $n_i$, by Cartier intersection with the fundamental cycle of the pure curve. This accounts for all $3ab=12m$ points. Therefore, with $M_t$ multiplication by $x/z$ in $B_S$,

$$
\mathcal P_+(S,T)=\det(TI-M_t),\qquad
d_T\log\mathcal P_+=\operatorname{Tr}\big((TI-M_t)^{-1}\big)\,dT.
$$

When $S=-u_i$ the corresponding residual point reaches $p_0$. Use polynomial continuation of the general member, since taking only the torus part after specialization would lose that point.

### The family in $\overline M_{0,N+2}$

Keep $0,\infty$ and the $N$ labels. Homogenize the moving configuration over $[\lambda:\mu]\in\mathbf P^1$ using the sections $\lambda q_i+\mu h_i$ of $\mathcal O(1)$. At the parameter infinity this uses $T/S$ as fiber coordinate. In the original cubic pencil all moving points approach $p_\infty$ there.

Together with the zero section, these are $N+1$ finite sections in the compactified total space $\mathbb F_1$, with its disjoint infinity section. Every two distinct linear sections meet transversely once. Blow up each concurrence once and stabilize. This constructs a morphism $\phi_+\colon\mathbf P^1\to\overline M_{0,N+2}$ for each fixed arrangement. In the Kapranov coordinates at infinity referenced to zero its image is

$$
\kappa_\infty\phi_+([\lambda:\mu])
       =[\lambda q_1+\mu h_1:\cdots:\lambda q_N+\mu h_N].
$$

When $q,h$ are independent this is a line and the arrangement with the zero section meets [Urzúa, Thm. 4.1 and Cor. 4.3](https://arxiv.org/abs/0910.4928)'s primitive-section hypotheses. Its lift is the strict transform of that line. If they are proportional all $u_i$ agree. The map is constant after the common factor is removed. The **framed** family still knows when all points came together. For $N=1$ the marked moduli space is a point.

The construction commutes with forgetting labels and stabilizing because it does so for general parameter, and the target is separated. It is a statement about a fixed arrangement varying in the pencil parameter. To take joint limits of configurations and pencils, keep the graph of the evaluation maps to the stable moduli spaces. Stabilization at $S=0$ alone can depend on relative rates in such a limit.

## A fixed hyperplane describes the logarithmic zeros

For $N\ge2$, forget the zero anchor and stabilize. The remaining marks are the $N$ poles and infinity. On the universal curve

$$
\pi\colon\overline M_{0,N+2}\longrightarrow\overline M_{0,N+1}
$$

the **new** label is a test point $T$. It is independent of the anchor just forgotten. Prescribe residues $(n_1,\ldots,n_N,-m)$. By the genus-zero residue sequence there is a unique such section of $\omega_\pi(\sum_i\sigma_i+\sigma_\infty)$, the cotangent line for the test label. On the smooth locus it is

$$
\Omega=\sum_i\frac{n_i\,dT}{T-\tau_i^+(S)}.
$$

The Kapranov map for the test label has coordinates $X_i=1/(T-\tau_i^+(S))$ up to common scaling, taking infinity as reference. The zero locus is therefore the pullback of a **single fixed hyperplane**

$$
\boxed{\sum_i n_i X_i=0.}
$$

The *different* Kapranov chart at infinity tests $\sum_i n_i\tau_i^+(S)=0$. These tests use different labels. In particular the unmodified $d\log$ has a pole at infinity, even if its first moment vanishes.

At any node the residue on a component is the sum of the marked residues on the far side. Both sides are nonzero and opposite, since the side away from infinity has positive mass in characteristic zero. Thus the zeros avoid the nodes and marks. A component with $k$ special points contributes $k-2$ zeros. This gives a finite flat multisection of degree $N-1$ over the stable base. Indeed it is a relative Cartier divisor nonzero on every component, has finite fibers, and is proper. Individual zeros can have monodromy.

At $S=0$ suppose $q_i=c$ on a group $I_c$ of at least two labels. The exceptional coordinate is $\xi=(T-c)/S$. On the tail the positions are $h_i$ and the differential is

$$
\Omega_c=\sum_{i\in I_c}\frac{n_i\,d\xi}{\xi-h_i}.
$$

The node at infinity has residue $-\sum_{I_c}n_i$. If $r$ is the number of distinct $q$ values, the original component supplies $r-1$ zeros, the tails supply $N-r$. When $r=1$ the original component contracts after forgetting the anchor. For $N=1$ the two-pole differential has no zeros.

On the optional $y=x$ marking cover the tail is even more concrete. Writing $\xi=c\eta$ gives

$$
\Omega_c=\sum_{i\in I_c}\frac{n_i\,d\eta}{\eta-A_i^2}.
$$

The tail sees the conditional distribution of the **squared plane markings given $q=c$**, with the sign choices canceled.

**Connection to the adjoint hyperplane.** On the normalization of the reduced arrangement, use tuples $n_i b_i\,dt/t$. The simple poles descend to dualizing differentials precisely when $\sum n_i b_i=0$, because regular functions have a common value at each shared end. For an actual nonreduced CI use finite duality and the weighted Jacobian trace representatives, rather than infer descent from the reduced normalization alone. This is the [endpoint residue criterion](quadric_pencil_endpoint_residues.md). The [marked Jacobian decomposition](marked_character_and_residual_tests.md#exact-incidence-on-the-jacobian-span) gives a precise identification of this hyperplane with a space of actual CI logarithmic adjoints, for an actual proper pair (up to common normalization: \(dw/w=4\,dt/t\) on each branch in \(z=1\)). At an ordinary zero the entries are $1/(T-q_i)$. On a tail over $c$, multiply the entries by $S$ before specializing to obtain $1/(\xi-h_i)$ in the group and zero elsewhere. The tail gives a trace adjoint supported on that group (not an assertion about a flat limit of its embedded primary scheme).

Compare the [earlier centered differential](marked_arrangement_forgetful_geometry.md#a-moving-cross-ratio-gives-the-balance-section-on-stable-curves), which instead assigns the negative residue to zero and evaluates at infinity; this is not that differential.

There is a literal induction under label addition. With the new pole at $a$ of weight $n$, the differential on a smooth fiber gains $n\,dT/(T-a)$. On the universal stable curve this term is the unique two-pole form with residues $n,-n$ at the new label and infinity, zero on components off their connecting path. Add it to the stabilized pullback of the old form. Uniqueness of the residue prescription proves the formula on every tree. The degree of the zero divisor increases by one, but its old points need not stay fixed.

## Pair the two ends

Reverse the ambient coordinates. The opposite affine parameter is $y/w=q_i/t$, and the opposite coefficients are $u_i^-=v_i^2/u_i^3$ and $v_i^-=v_i^3/u_i^4$. The corresponding cubic $H_S^-=w^2(z-x)-S y^3$ marks the opposite line at

$$
\tau_i^-(S)=q_i+S h_i^-,\qquad h_i^-=\frac{u_i^4}{v_i^3}.
$$

The two pencils give a pair of parametrized Kapranov lines or constant maps through $[q]$. With $h_i^+=h_i$ their essential compatibility is

$$
\boxed{ h_i^+h_i^-=q_i^4,\qquad
      \frac{h_i^+}{q_i}\frac{h_i^-}{q_i}=q_i^2. }
$$

On the $y=x$ cover the two velocities are $q_i A_i^2$ and $q_i^3/A_i^2$. For a fixed collision group $q_i=c$ the two exceptional sets of positions differ by the inversion $h^-\!=c^4/h^+$. Inversion also moves the pole at infinity, so one should track the distinguished negative residue when comparing differentials.

### Compatibility after forgetting the pencil coordinates

There is a short test even if we retain only $[q]$ and two unparametrized nonconstant lines $\ell_\pm$ through it in the Kapranov chart. Fix a representative $q$ with nonzero entries. Choose vectors $a,b$ so the two lines are spanned by $q,q\odot a$ and $q,q\odot b$, where $\odot$ denotes coordinatewise product.

True normalized velocities must have the form $\alpha a+\beta\mathbf1$ and $\gamma b+\delta\mathbf1$ with $\alpha\gamma\ne0$. Thus solve the linear equations

$$
q_i^2=K_{11}a_i b_i+K_{12}a_i+K_{21}b_i+K_{22}.
$$

The solution set must contain a matrix $K$ with $\det K=0$ and $K_{11}\ne0$. Conversely such a matrix factors as $(\alpha,\beta)^{\mathsf T}(\gamma,\delta)$, providing the required velocities. Take $h_i^+=q_i(\alpha a_i+\beta)$, $u_i=q_i/h_i^+$ and $v_i=1/h_i^+$. These reconstruct the two lines and spectrum. Check distinctness of the resulting $(u_i,v_i)$ if required. With column rank four the linear solution is unique when it exists, leaving the expected reciprocal scaling of velocities. This elementary rank-one test concerns realizability by **translates**. It does not assert the existence of defining surfaces. For background on coordinatewise products see [Bocci–Carlini–Kileel](https://web.math.princeton.edu/~jkileel/HadamardPublished.pdf).

## Forgetful degrees and endpoint contacts

Keeping \(0,\infty,i,j\), the cross ratio is
\(\lambda_{ij}^\pm=(h_i^\pm/h_j^\pm)(S+u_i^\pm)/(S+u_j^\pm)\).
Its degree \(d_{ij}^\pm\) is zero if the corresponding \(u^\pm\)'s agree,
one otherwise. The first local intersection is the colength of
\(((u_j-u_i)t^3,(v_j-v_i)t^4)\), and the reverse gives the opposite end.
Thus \(c_{ij}=8-d_{ij}^+-d_{ij}^-\).
For an actual pair, use the [blowup intersection calculation](../residuals/blowup_residual_geometry.md):
with normal orders \(r_i,s_i\), the intersection number \(E_i\cdot W_i\) of the exceptional divisor with
the intersection \(W_i\) of strict equations is \(4(as_i+br_i)-14r_i s_i\).
Write \((U_i,n_i-r_i s_i)\) for the part of the strict intersection
contained in the exceptional divisor, in the convention \(E|_E=(7,-1)\).
Its contribution is \(7(n_i-r_i s_i)-U_i\), while the other strict curves
contribute \(\sum_{j\ne i}n_j c_{ij}\). Substituting the cross-ratio
contact identity gives
\[
 \sum_{j\ne i} n_j(d_{ij}^++d_{ij}^-)
 =8(m-n_i)+7(n_i-r_i s_i)-U_i-4(as_i+br_i)+14r_i s_i .
\]
This is an interpretation of the blowup identity, not a stronger estimate
of the exceptional contribution.
