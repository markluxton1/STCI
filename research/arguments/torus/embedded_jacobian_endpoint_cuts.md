# Embedded Jacobian cuts and their endpoint socle schemes

*Rational quartic STCI · Algebraically closed field of characteristic zero · Arbitrary degrees*

Sources: December 18–23 notes **STCI-adjoints-and-endpoint-cuts.md**
and **STCI-endpoints-by-determinants.md**. The
[common determinant frames and moment tests](endpoint_determinant_triples.md#1-one-common-normalization),
[endpoint different calculation](chow_endpoint_different.md#weighted-trace-and-the-different)
and [actual Jacobian character test](marked_character_and_residual_tests.md#exact-incidence-on-the-jacobian-span)
are the established inputs. Here the full-support different is refined
to an active subset with a varying embedded cut. The log normal determinant
is a specific Fitting scheme in either endpoint plane. The embedded cut,
unlike its abstract endpoint torsion, retains the CI.

## 1. Fixing the equation and the two ends

Use coordinates $[z:x:y:w]$ and a proper scheme-theoretic complete intersection $Z=V(F_a,G_b)$, $a\le b$, with entire cycle
$$
[Z]=\sum_{i=1}^N n_i[C_i],\qquad
C_i=\overline{\{[1:t_i:u_i t_i^3:v_i t_i^4]\}},\qquad
u_i v_i\ne0 .
$$
The translates are distinct. Put $m=\sum n_i=ab/4$, $d=a+b-4$, $e=d+2$, $f=zw$ and $A=k[z,x,y,w]/(F,G)$. We impose no condition on the transverse Hilbert functions. The two points are $p_0=[1:0:0:0]$ and $p_\infty=[0:0:0:1]$.

Write $\xi_i$ for the generic point of $C_i$. The following inputs explain the role of the two equations.

- [Regular immersion adjunction](https://stacks.math.columbia.edu/tag/0BR0) identifies $\omega_Z(-d)$ with $\mathcal O_Z$ using a frame $\theta$ fixed by the ordered equations and ambient coordinates. The Koszul resolution gives $A_j=H^0(Z,\mathcal O_Z(j))$ for $j\ge0$.
- Projection to $[z:w]$ is finite flat, since its center misses $Z$ and $Z$ is a pure complete intersection. Over $k[z,w]$ the ring $A$ is graded free of rank $ab$. By the [finite CI different/trace identity](chow_endpoint_different.md#weighted-trace-and-the-different) and [base change](https://stacks.math.columbia.edu/tag/0FKD) the same frame gives a degree-$(-e)$ functional $\lambda$ with perfect pairing $\lambda(gh)$ and $\lambda(Jg)=\operatorname{Tr}(g)$, where $J=F_xG_y-F_yG_x$.
- Let $J_i\in A_e$ represent $n_i$ times the trace from the reduced branch $C_i$ under this pairing. These traces are integral and graded (the base $k[z,w]$ is normal), and the field extension on a reduced branch has degree four. This does not require the individual reduced homogeneous coordinate rings to be free over $k[z,w]$. On either affine projection chart the reduced branch is finite free of rank four over the base affine line, so its trace specializes there. A composition series on each generic Artin factor gives $J=\sum_i J_i$, $\lambda(J_i)=4n_i$, and $I_{C_i}J_i=0$. This last equality follows by pairing with every element of $A$.

For $\rho\in k^N$ put
$$
J_\rho=\sum_i\rho_iJ_i,\qquad n(\rho)=\sum_i n_i\rho_i .
$$
Under [closed-immersion duality](https://stacks.math.columbia.edu/tag/0E33), $\theta J_\rho$ has branch tuple $f\eta_\rho$ where
$$
\eta_\rho=\left(4n_i\rho_i\,\frac{dt_i}{t_i}\right)_i.
$$
Indeed the reduced trace corresponds to the differential of the branch projection $w/z=v_i t_i^4$. The factor $f$ clears both endpoint poles. All divisions by $f$ on $Z$ below use that $f$ is a nonzerodivisor.

## 2. One fixed socle line controls the entire motion

Write $E_0=Z\cap V(w)$ and $E_\infty=Z\cap V(z)$. Each is a plane CI of length $ab$ supported at its corresponding endpoint. Write $A_p=H^0(E_p,\mathcal O_{E_p})$, using $z=1$ at $p_0$ and $w=1$ at $p_\infty$ to trivialize twists.

The image $j_p$ of $J$ in $A_p$ is the plane Jacobian determinant. It spans the socle $L_p=\operatorname{Ann}_{A_p}(\mathfrak m_p)$ by the Artin CI trace formula in characteristic zero. See [Kass–Wickelgren, Remark 3 and Lemma 4](https://arxiv.org/pdf/1608.05669) for the Scheja–Storch formula.

At **both** endpoints one has
$$
\boxed{\quad J_\rho|_{E_p}=\frac{n(\rho)}{m}\,j_p .\quad} \tag{1}
$$
This follows by specializing the perfect pairing: the weighted branch
trace on a local endpoint fiber is $4n_i$ times evaluation at the
common point, while the full trace is $ab$ times that evaluation.
Thus pairing with all elements gives (1).

**Independent equation-level proof.** The branch normalization and the
same factor at both endpoints also follow from the
[Scheja–Storch formula](https://arxiv.org/pdf/1608.05669#page=6). At an isolated rational zero of two plane equations, write $(f,g)^t=M(X,Y)^t$ in centered affine coordinates. In the local algebra of length $l$, the class of $\det M$ generates the socle and the Jacobian equals $l\det M$. In characteristic zero this also shows independence of the presentation.

On $z=1$, use the dehomogenized $F,G$ and write
$$
U_i=y-u_ix^3,\qquad V_i=w-v_ix^4,\qquad
\begin{pmatrix} F\\G \end{pmatrix}=M_i\begin{pmatrix}U_i\\V_i\end{pmatrix},\qquad
\Delta_i=\det M_i\bmod(F,G).
$$
Such a matrix exists since $F,G$ vanish on $C_i$. Its adjugate gives $U_i\Delta_i=V_i\Delta_i=0$. Changing a row by a multiple of $(-V_i,U_i)$ changes the determinant by a multiple of the other equation, so the class is intrinsic to these ordered pairs.

Take $J=F_xG_y-F_yG_x$. Its piece on branch $i$ is
$$
\boxed{J_i=4n_i v_i x^3\Delta_i,\qquad J=\sum_i J_i.} \tag{J}
$$
Indeed, slice by a general $w=c$. At $x=\alpha$ on $C_i$ the local length is $n_i$ since the slice is transverse to the reduced branch and we are over the flat locus of its thickening. The determinant expressing $(U_i,V_i)$ in the centered plane coordinates $(x-\alpha,y-u_i\alpha^3)$ has value $4v_i\alpha^3$. Here $(U_i,V_i)$ generates the local maximal ideal, so only that value matters when multiplying $\Delta_i$. Apply the plane formula to the composite matrix. Every other $\Delta_j$ vanishes there. This proves the displayed Jacobian identity on the generic Artin factors, hence on $Z$ by purity.

### The special-slice determinant

This time the matrix is
$$
\begin{pmatrix}U_i\\V_i\end{pmatrix}=
\begin{pmatrix}-u_i x^2&1\\-v_i x^3&0\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}.
$$
Consequently **every** $v_i x^3\Delta_i$ is the same distinguished socle generator $\epsilon_0$ of the plane intersection $E_0=Z\cap V(w)$. Its length is $ab$. For $J_\rho=\sum_i\rho_iJ_i$ we get
$$
J_\rho|_{E_0}=4\Big(\sum_i n_i\rho_i\Big)\epsilon_0,\qquad
J|_{E_0}=ab\,\epsilon_0.
$$

At $w=1$ use $y$ as parameter and the ordered equations
$(z-v_i^-y^4,x-u_i^-y^3)$, with $v_i^-=v_i^3/u_i^4$ and $u_i^-=v_i^2/u_i^3$. Their determinants in the $(x,y)$ plane are again $4v_i^-y^3$ on the general slice and $v_i^-y^3$ at $z=0$. The local $J_i$ are the same degree-$e$ sections by their restrictions to
the generic Artin factors. This independently proves (1) at either end.

The determinants generate exactly the annihilator of the corresponding
branch ideal by the [Scheja--Storch lemma for nested regular sequences,
Kuhn--Mallory--Thatte--Wickelgren, Lemma 2.1](https://arxiv.org/pdf/2111.06848#page=2).
They are those of the [existing frame owner](endpoint_determinant_triples.md#1-one-common-normalization).
The special-slice calculation explains the distinction between
the four orders of the endpoint plane and the three orders of the
derivative of the projection. Applying the general-slice calculation to
the other coordinate projections gives, on $z=1$,
$$
dF\wedge dG=\sum_i n_i\Delta_i\,dU_i\wedge dV_i
\quad\text{in }\Omega^2_{\mathbf A^3}|_Z .
$$
For the $dy\wedge dw$ and $dx\wedge dw$ coefficients the centered
slice determinants are respectively $1$ (projection to $x$) and
$-3u_it^2$ (projection to $y$). The identities on general slices
extend by purity. In particular with $K_\rho=\sum_i n_i\rho_i\Delta_i$,
$xJ_\rho=4wK_\rho$. For a singleton the full wedge generates the
residual ideal $(\Delta_1)$ by Scheja--Storch; the projection minor
only generates $t^3(\Delta_1)$.

This also gives the global equivalence
$$
n(\rho)=0\quad\Longleftrightarrow\quad J_\rho=fH_\rho,\qquad H_\rho\in A_d. \tag{2}
$$
Vanishing on $E_0\amalg E_\infty=V_Z(f)$ permits division on $Z$, and the Koszul resolution lifts the quotient. The adjoint class is unique modulo the equations.

## 3. The log normal determinant as a degeneracy scheme in projective space

On a smooth test curve let the punctures be the finite $\tau_i$ and infinity. For the plus pencil $\tau_i=u_i/v_i+S/v_i$. On any stable test family $\pi:\mathcal C\to B$ with $N\ge2$ let $\mathcal L=\omega_\pi(\Sigma)$. By [Keel–Tevelev, §2](https://arxiv.org/pdf/math/0507093), the character sections $\alpha_i$ of $\mathcal L$ have residues $+1$ at $i$ and $-1$ at infinity. On a smooth affine fiber they are $dT/(T-\tau_i)$. Put
$$
\Omega_n=\sum_i n_i\alpha_i,\qquad D=V(\Omega_n),\qquad
\mathbf J=\sum_i J_i\boxtimes\alpha_i
\quad\text{on } Z\times\mathcal C.
$$
Thus $\mathbf J$ is a section of $\mathcal O_Z(e)\boxtimes\mathcal L$. In a local frame of $\mathcal L$ its coefficient is $J_\rho$ for the tuple of coefficients of the $\alpha_i$. This construction keeps the equation homogeneous even at a pole of the affine expression.

**One can start with the polynomials.** On the plus pencil at a finite nonpole the coefficient $J(T)$ of $\mathbf J$ in the frame $dT$ is the unique solution in $A_e$ of
$$
\left(z^3w\,T-z^2xy-Sx^4\right)J(T)=z^3w\,J .
$$
Indeed the multiplier acts on $J_i$ as $z^3w(T-\tau_i)$ since the ideal of $C_i$ kills $J_i$. It is regular on $A$ since it misses every generic point. Thus $J(T)=\sum_i J_i/(T-\tau_i)$. The equation in the graded ring determines the moving cut without first decomposing $J$ into its summands. This argument retains the assumption of entirely translated support.

Let $\mathscr B=V(\mathbf J)$ inside $Z\times\mathcal C$, and let $M_p$ be the pushforward to $\mathcal C$ of the structure sheaf of its intersection with $E_p\times\mathcal C$. Formula (1) gives $\mathbf J|_{E_p\times\mathcal C}=j_p\boxtimes\Omega_n/m$. Since the ideal generated by $j_p$ is a line, there is a canonical exact sequence of modules
$$
\boxed{
0\longrightarrow L_p\otimes\mathcal O_D
\longrightarrow M_p
\longrightarrow (A_p/L_p)\otimes\mathcal O_{\mathcal C}
\longrightarrow0 .} \tag{3}
$$
Consequently $\operatorname{Fitt}_{ab-1}(M_p)=\mathcal I_D$ by the [presentation formula for Fitting ideals](https://stacks.math.columbia.edu/tag/0C3C). After restriction to a test-curve fiber and completion at a zero of
order $h$, the module in its local parameter $s$ is
$$
k[[s]]^{ab-1}\oplus k[[s]]/(s^h).
$$
The dimension after reduction modulo $s$ increases by one; the torsion
length remembers the vanishing order.

For comparison, put $V=k^N$, $U=\ker n$, and take the logarithmic normal quotient $\mathcal N_{\log}=(V\otimes\mathcal O_{\mathcal C})/\mathcal L^{-1}$, where the inclusion dualizes evaluation of the $\alpha_i$.
They generate $\mathcal L$: on each stable component choose a
finite flag and a label beyond it, yielding a nonvanishing section
at ordinary points, and at marked points or nodes use a section
with nonzero residue. The composition $\mathcal L^{-1}\to V\otimes\mathcal O_{\mathcal C}\xrightarrow{n}\mathcal O_{\mathcal C}$ is $\Omega_n$. Thus $\gamma:U\otimes\mathcal O_{\mathcal C}\to\mathcal N_{\log}$ has cokernel $\mathcal O_D$. Formula (3) places precisely that cokernel, tensored with the fixed socle line, in each endpoint cut. Counting the two ends separately would count the same condition twice.

On a stable component place the direction toward infinity at infinity. For each finite flag at position $a$, let $I_a$ consist of labels beyond it. The coordinates $\rho_i$ in the frame $dT$ are $1/(T-a)$ on $I_a$ and zero for labels outside the descendant branches. This follows from opposite node residues. In particular the formula works on an exceptional component in its own coordinate. Positive weights ensure that no mark or node is a log zero.

## 4. Where is the extra dimension coming from?

Fix $\rho\ne0$. Write $I=\{i:\rho_i\ne0\}$, $r=|I|$, $Y=\bigcup_{i\in I}C_i$ with reduced structure, and $R$ for its residual in $Z$. Define two cuts, the second only for a balanced tuple,
$$
B_\rho=V_Z(J_\rho),\qquad B'_\rho=V_Z(H_\rho)\quad(n(\rho)=0).
$$
A nonzero generic socle element has annihilator the maximal ideal. On the other components these sections vanish generically. Since $Z$ is pure, the annihilator in $\mathcal O_Z$ of either section is exactly $\mathcal I_{Y/Z}$. Thus
$$
\begin{aligned}
\mathcal I_{B_\rho}/\mathcal I_Z&\simeq\mathcal O_Y(-e),\\
\mathcal I_{B'_\rho}/\mathcal I_Z&\simeq\mathcal O_Y(-d).
\end{aligned} \tag{4}
$$
Here ideals without a relative subscript are sheaves on $\mathbf P^3$. Both cuts have the same pure one-dimensional part $R$ (the subscheme given by removing the finite-length torsion of their structure sheaves), possibly empty. At a participating component the generic length drops from $n_i$ to $n_i-1$, and at all other components it stays unchanged.

For fixed $I$ the first cuts form a flat family as $[\rho]$ varies with that support. Indeed the universal inclusion in $\mathcal O_Z$ has source $\mathcal O_Y(-e)$ tensored with the parameter tautological line, and is injective on every fiber. Apply the [fiberwise flatness criterion](https://stacks.math.columbia.edu/tag/00ME). The same holds for the balanced cuts with $d$ in place of $e$. If $I$ shrinks the pure curve degree changes, so this does not assert flatness across a change of support.

By the [Noether linkage sequence, Proposition 2.3](https://arxiv.org/pdf/math/0003075), $\mathcal I_R/\mathcal I_Z=\omega_Y(-d)$. This applies to the pure, locally Cohen–Macaulay curve $Y$ inside a codimension-two CI. It also follows directly by finite duality, including for $Y=Z$ and $R$ empty. In the local endpoint frames the kernels of the surjections from the cut structure sheaves to $\mathcal O_R$ are
$$
Q_p=\omega_{Y,p}/\mathcal O_{Y,p} f\eta_\rho,\qquad
Q'_p=\omega_{Y,p}/\mathcal O_{Y,p}\eta_\rho
\quad\text{when balanced}. \tag{5}
$$
They vanish away from the endpoints. At a point of $R$ these are the embedded finite-length parts. If $R$ is empty they are the entire local algebras as modules.

Let $\delta_p$ be the delta invariant of **$Y$** at the end. The lengths are
$$
\boxed{
\ell Q_p=2\delta_p+3r,\qquad
\ell Q'_p=2\delta_p-r.} \tag{6}
$$

To check the first formula put $A'=\widehat{\mathcal O}_{Y,p}$, $\widetilde A'=\bigoplus_{i\in I}k[[t_i']]$ in local uniformizers. The normalization differential module $\widetilde\omega$ embeds in $\omega_{Y,p}$ by [finite-morphism duality](https://stacks.math.columbia.edu/tag/0AWZ): over the shared tangent parameter DVR, the canonical modules are the duals of the corresponding finite free lattices (times the parameter differential), and restriction along $A'\subset\widetilde A'$ gives the normalization inclusion of the dualizing modules. Its colength is $\delta_p$ by transpose invariance of determinant valuation. The tuple $f\eta_\rho$ has order three on each participating branch, so $\widetilde A' f\eta_\rho$ has colength $3r$ in $\widetilde\omega$. Replacing $\widetilde A'$ by $A'$ costs another $\delta_p$. For the second formula the difference in length is $\ell(A'/fA')=4r$ because $f$ has order four on each branch. Globally at a zero the comparison is
$$
0\to\mathcal O_{Y\cap V(f)}(-d)\to\mathcal O_{B_\rho}
\to\mathcal O_{B'_\rho}\to0 .
$$

**An independent determinant filtration.** At the plus end
write $D_0=k[[x]]$, $E=\widehat{\mathcal O}_{Z,p_0}$,
$B=\widehat{\mathcal O}_{Y,p_0}\subset D_0^r$,
$\delta=\ell(D_0^r/B)$, $M=\operatorname{Ann}_E\ker(E\to B)$,
and $L=\bigoplus_{i\in I} D_0\Delta_i$.
Independence follows on the generic factors. By definition $M$
cuts out the pure residual; the quotient $E/M$ is $D_0$-torsion-free,
since $x$ is regular on $E$. The kernel of $E/(J_\rho)\to E/M$
is $M/EJ_\rho$ and has filtration
$$
EJ_\rho\ \subset\ x^3L\ \subset\ L\ \subset\ M,\qquad
\text{successive lengths}\quad\delta,\ 3r,\ \delta .
$$
In the basis $4n_i\rho_i v_i x^3\Delta_i$ of $x^3L$, the first
submodule is exactly $B$. The middle length follows directly.
For the last, $E$ is finite free over $D_0$ by purity and finiteness
of the tangent projection. Choose a $D_0$-linear functional
$\lambda$ nonzero on the socle modulo $x$. The multiplication
pairing is perfect modulo $x$ (the fiber is an Artin local CI)
and hence over $D_0$. It identifies $M$ with $B^\vee$:
an annihilator element corresponds precisely to a functional
factoring through $B$, by perfectness. Each $\Delta_i$ corresponds
to evaluation on its branch multiplied by the unit
$\lambda(\Delta_i)$, since modulo $x$ all $\Delta_i$ become the
same socle generator. Thus $L\subset M$ is dual to
$B\subset D_0^r$, of colength $\delta$ by DVR duality.
This is the active-branch version of the
[endpoint different](chow_endpoint_different.md#weighted-trace-and-the-different).
At balance, divide the generator by $w$ (equivalently by $f$
in the chart); the resulting cyclic module is isomorphic to $B$
and removes $\ell(B/wB)=4r$ from the length. The minus endpoint
has the same proof. No splitting of the filtration is needed.

**The total length in the first formula stays constant.** To see what changes, multiply the sequence $0\to\mathcal O_Y(-e)\to\mathcal O_Z\to\mathcal O_{B_\rho}\to0$ by $f$ and take the kernel and cokernel. In local frames at either end this gives
$$
0\to Q_p[f]\to A'/fA'\xrightarrow{\,J_\rho\,} A_p
\to\mathcal O_{B_\rho,p}/f\to0,
$$
where $Q_p[f]$ is the subspace killed by $f$. Here $f$ is regular on the pure residual whenever present. The middle map factors through evaluation at $p$ followed by multiplication by $n(\rho)j_p/m$. Thus
$$
\begin{array}{c|cc}
 &n(\rho)\ne0&n(\rho)=0\\ \hline
\ell Q_p[f]&4r-1&4r\\
\ell(\mathcal O_{B_\rho,p}/f)&ab-1&ab
\end{array}
$$
The extra dimension is the constant class in $A'/fA'$, the common value on all branches. All classes with zero constant term already map to zero. This is the local geometric meaning of residue cancellation.

## 5. How much of the pair survives?

In arbitrary degrees, (4) gives
$$
H^0(\mathcal I_{B_\rho}(j))=H^0(\mathcal I_Z(j))\quad (j<e).
$$
Indeed $\mathcal O_Y(j-e)$ has no section for $j<e$ since it is negative on every reduced component. In degree $e$ exactly one new class occurs, namely $[J_\rho]$, since $Y$ is connected. Likewise $B'_\rho$ first adds $[H_\rho]$ in degree $d$. This uses the saturated ideals of the embedded schemes.

**The embedded $B_\rho$ recovers $Z$ for all degrees in this problem.** Each generator has degree at least three. No plane contains a translate. On the unique smooth quadric $xy=qzw$ of one translate, every other translate that lies on it has $u/v=q$; in the Segre matrix $\left(\begin{smallmatrix}z&x\\y/q&w\end{smallmatrix}\right)$ the two ruling maps have degrees $3$ and $1$ (the rank-one parameter matrix is $(s^3,vt^3)^\mathsf{t}(s,t)$). Thus all such translates have the same ruling class $(1,3)$ after the same choice of order of the rulings. A complementary surface of degree $b$ would have to cut a divisor of class $(b,b)$ supported on such curves, which is impossible. This argument also excludes a quadric of a translate as a factor of either generator. Thus $e>\max(a,b)$ and the equations of $B_\rho$ of degrees below $e$ generate the ideal of $Z$. The degree $e$ is taken as known. This recovers the ideal up to changes of presentation of the pair. For $B'_\rho$ the same direct argument works if $\min(a,b)>4$.

For fixed $Z$ the embedded $B_\rho$ also recovers the projective tuple by its single new degree-$e$ class. More locally, the ideal of the cut in $Z$ at **one** shared endpoint determines this tuple. Two generators of the same nonzero principal ideal over a local ring differ by a unit (a nonunit multiplier would force the ideal to vanish by Nakayama). Under (5) their branch expressions have the same scalar ratio at the endpoint because that unit has one common value there. Thus the nonzero leading coefficients $4n_i\rho_i$ determine $[\rho]$ after undoing the common choices of frames.

On a smooth test fiber this is particularly transparent. Allow the finite positions to vary freely, retain infinity, and distinguish one log zero $\zeta$. Up to affine equivalence, put $\zeta=0$. Then $\tau_i=-1/\rho_i$, so the space of such pointed configurations is the open in $\mathbf P(\ker n)$ where all entries are nonzero and pairwise distinct. This is a statement about the universal test configurations. The actual quartic pencil traces only its specified locus there. On each fixed-support family the pure residual stays fixed, so the change of the embedded cuts is concentrated at the ends.

### The divided cut when the participating curves are given

There is also a uniform recovery with the smaller cut $B'_\rho$ and the marked reduced union $Y$. In every degree for which the cut exists,
$$
\boxed{\dim_k\operatorname{Hom}_{\mathbf P^3}
(\mathcal I_{B'_\rho},\mathcal O_Y(-d))=1.} \tag{7}
$$
The kernel of any nonzero map is $\mathcal I_Z$. The following proof explains why the degree cutoff in the preceding paragraph causes no ambiguity with these inputs.

Let $\phi$ be such a map. Its values on $F,G$ are sections $s,t$ of $\mathcal O_Y(4-b),\mathcal O_Y(4-a)$ respectively. At any simple participating component both values vanish generically since $H_\rho$ is a unit there and $F,G$ vanish on that component.

We use one fact about small-degree generators. Any generator of degree at most four has normal order one at the generic point of each $C_i$. Double vanishing would force the restriction to its quadric to contain $2C_i$. Subtracting $(2,6)$ from the bidegree of the restriction forces the quadric to be a factor, already excluded above. The same argument applies to any nonzero constant combination of equal-degree generators of degree at most four, since it extends to an invertible change of the ordered generator pair. This is the ruling bidegree argument, not an assumption of a smooth carrier surface.

At a repeated participating component where $F$ has normal order one, the ambient generic two-dimensional regular local ring modulo $F$ is a DVR. Modulo $F$, the orders of $G$ and of the ideal of $B'_\rho$ are $n_i$ and $n_i-1$. Thus locally
$$
G\in(F)+\mathfrak m_{\xi_i}\mathcal I_{B'_\rho,\xi_i}.
$$
In particular $t(\xi_i)=c_i s(\xi_i)$ for the residue-field scalar $c_i$ expressing this relation. Since $\mathcal I_{B'_\rho,\xi_i}\subset\mathfrak m_{\xi_i}$, the conormal rows have the same relation.

Suppose $s\ne0$. Then $b\le4$, hence $b=4$ because $a,b\ge3$, $4\mid ab$, and there are at least two participating components. Now $s$ is a nonzero constant, so all participating components repeat. There are at least two of them, forcing $ab/4\ge4$ and $a=b=4$. Thus $t$ too is constant. The relation above makes $G-(t/s)F$ double along a participating component, contradicting the quadric argument. Therefore $s=0$.

If $t\ne0$, then $a\le4$ and $F$ has order one. The same local relation forces $t$ to vanish generically on every repeated participating component. It already vanishes on every simple one, so reducedness gives $t=0$. This proves that $\phi$ kills $\mathcal I_Z$. It factors through the quotient $\mathcal O_Y(-d)$ in (4), whose global endomorphisms are scalars. This proves (7).

## 6. The singleton and the precise limitation

A singleton has $\delta_p=0$ and $r=1$ at each end. The cut by $J$ has one fewer generic layer and a length-three module at either endpoint, with local form $k[[t]]/(t^3)$. This comes from the projection ramification. It distinguishes the cut by one Jacobian minor from the vanishing scheme of the full ambient wedge $dF\wedge dG$.

A nonzero balanced tuple would require the four-dimensional $Q_p[f]$ in the table above, while $Q_p$ has length three. This is the same fact as the nonzero residue of $m\,d\log(T-\tau_1)$ on the two-puncture test curve. Its log normal rank is zero and the stable universal family with only two marks is unavailable.

The log zero divisor alone does not supply $B_\rho$. Formula (5) makes the limitation explicit. The abstract module depends on the reduced union, the endpoint function and the weighted tuple, while the map from the actual residual ideal into this module uses the embedding of the residual in projective space. Recovering a CI from an embedded cut is a conditional statement. No additional exclusion of singleton support follows from these length identities.
