# The low-degree surfaces and the gluing class

**Main result.** For a subcanonical candidate, one good member of the cubic pencil detects the complete-intersection locus by interpolation on a finite scheme. The quadric gives the same test whenever it has first order on the candidate. Varying the surface gives a way to recover the same least jump divisor from different residual curves. The last section gives a direct calculation of the gluing term from relations on the two endpoint charts.

## 1. The residual scheme

Work over an algebraically closed field of characteristic zero. Let $C=[s^4:s^3t:st^3:t^4]$ in coordinates $[z:x:y:w]$. Let $X$ be a locally complete intersection supported on $C$, generically curvilinear of multiplicity $m=ab/4$, $4\le a\le b$. Put $\sigma=a+b-4$. Write $I=\mathcal I_C$, $J=\mathcal I_X$, $\mathcal N=I/J$, and $T=\operatorname{Ann}_X\mathcal N$. The penultimate curve $Y=X:C$ has $\mathcal O_Y=\mathcal O_X/T$.

For §§1–3 assume **full subcanonicity**, $\omega_X\simeq\mathcal O_X(\sigma)$. By finite duality this implies $T=\omega_C(-\sigma)$. The converse needs a separate test on $X$. We use $H$ for the hyperplane class on a surface and write $\mathcal O_{\mathbf P^1}(j)$ for degree $j$ on the parametrizing line.

Take a surface $S=(P=0)$ of degree $e\ge2$ containing $C$, smooth along $C$, whose equation has nonzero linear term on the generic transverse algebra of $X$. On $S$, remove one copy of $C$ from the restricted ideal of $X$ by writing
$$
J\mathcal O_S=\mathcal O_S(-C)\mathcal I_{Z_S/S}.
$$
The order-one condition makes $Z_S$ finite. Keep its full scheme structure. Locally, if $h$ cuts out $C$ on $S$ and two local generators of $J$ restrict to $h r,h s$, the residual ideal is $(r,s)$.

**One-surface criterion.** Set
$$
\mathcal R_d(S)=H^0(S,\mathcal I_{Z_S/S}(dH-C)).
$$
Then
$$
\boxed{X\text{ is CI}(a,b)\quad\Longleftrightarrow\quad
\mathcal R_{a-1}(S)=0.}
\tag{1}
$$
For $Q=xy-zw=0$ and $C$ of type $(1,3)$, the test is whether a curve of bidegree $(a-2,a-4)$ contains $Z_Q$. Such a curve excludes the CI. It may itself contain a copy of $C$.

### Why this works

Multiplication by $P$ on $\mathcal O_X$ has kernel $T$. This holds generically by order one and everywhere by purity. In particular $J:P=J:I$. For $d\le a$ a section in $\mathcal R_d(S)$ multiplied by the defining section of $C$ lifts from $S$ to an ambient form $D$ of degree $d$, by the hypersurface sequence. On $X$ it satisfies
$$
D|_X=P\,p,\qquad p\in H^0(Y,\mathcal O_Y(d-e)).
\tag{2}
$$
Local divisibility follows from the definition of $Z_S$. Uniqueness modulo $T$ makes the quotients glue.

The coefficient $p$ lifts to $\mathcal O_X(d-e)$. Indeed, by [duality on proper curves](https://stacks.math.columbia.edu/tag/0E31), the obstruction is zero if
$$
H^0(X,\mathcal O_X(\sigma-d+e))\longrightarrow
H^0(C,\mathcal O_C(\sigma-d+e))
$$
is surjective. The exponent is at least $b+e-4\ge2$. Products of the four coordinates span every binary form in each such twist, since the pairwise sums of $0,1,3,4$ fill $0,\ldots,8$, and the higher sums stay full.

For an actual CI every section on $X$ lifts to an ambient form by Koszul. Thus subtracting $P$ times an ambient lift in (2) shows that **every residual section comes from an actual equation of $X$ of the same degree** for $d\le a$. There are no such equations below $a$.

Conversely, if $X$ is not a CI, subcanonicity forces an equation of degree below $a$. Here are the classical inputs. [Hartshorne–Serre, Arrondo Theorem 1](https://arxiv.org/pdf/math/0610015#page=3) applies to this codimension-two lci since $\det N_X=\mathcal O_X(a+b)$ and $H^2(\mathbf P^3,\mathcal O(-a-b))=0$. It gives a bundle $\mathcal E$ of rank two with a section cutting out $X$, $c_1=a+b$, $c_2=ab$. Its discriminant $c_1^2-4c_2=(b-a)^2$ excludes stability by the [strict discriminant inequality, Valabrega–Valenzano §2](https://riviste.unime.it/index.php/AAPP/it/article/download/C1A0901002/264#page=6). The maximal $t$ with a section of $\mathcal E(-t)$ satisfies $t\ge(a+b)/2$. The zero set of a corresponding section has no divisor, so $(t-a)(t-b)=c_2(\mathcal E(-t))\ge0$, giving $t\ge b$. Equality would split the bundle by a nowhere vanishing section and $H^1(\mathcal O(b-a))=0$. Thus $t>b$ and $\mathcal E\to J(a+b)$ yields the desired equation.

Choose a least-degree equation $F$ of $X$. If divisible by $P$, then $F/P$ vanishes on $Y$. It also vanishes on $X$ since $\deg T(j)=14-4(a+b)+4j<0$ for $j<a$. This contradicts minimality. Therefore $F|_S$ gives a nonzero residual section. Multiplying up to degree $a-1$ proves (1).

### Why the length count alone stops short

Suppose the quadric is eligible. The [saturated multiplication determinant](https://github.com/markluxton1/STCI/blob/main/research/arguments/residuals/quasiprimitive_residual_cycles.md) gives the local length
$$
\ell_p(Z_Q)=(m-1)\operatorname{ord}_p(\lambda_Q)+\operatorname{mult}_pD_{m-1}.
$$
Indeed multiplication by $Q$ on the saturated layers from indices $0,\ldots,m-2$ to $1,\ldots,m-1$ is triangular in adapted local bases. The diagonal valuations are $\operatorname{ord}_p(\lambda_Q)+\operatorname{mult}_p(D_{i+1}-D_i)$. The torsion in its cokernel is the kernel of $\mathcal O_{X\cap Q}\to\mathcal O_C$, which is $\mathcal O_{Z_Q}(-C)$. Summing gives
$$
\ell(Z_Q)=2ab-4(a+b)+6
=2(a-1)(a-3)+2(b-a)(a-2).
$$
The section space of bidegree $(a-2,a-4)$ has dimension $(a-1)(a-3)$. Even when $a=b$, the residual has twice that length. Any argument forcing a section must exploit dependence among the conditions imposed by the residual scheme.

## 2. What all the surfaces have to agree on

Let $L=\mathcal O_{\mathbf P^1}(-w_0)$ be the first saturated layer and $R=\ker(N_C^\vee\to L)=\mathcal O_{\mathbf P^1}(w_0-14)$. The subscript distinguishes $w_0$ from the projective coordinate $w$. The first normal symbols of local equations of $X$ generate $R(-B)$, where $\beta=\deg B$. The actual equation bundle and its extension class are
$$
0\to K=L\otimes T(B)\to E=J/IJ\to R(-B)\to0,\qquad
\xi\in H^1(K\otimes R^{-1}(B)).
\tag{3}
$$
Write $\rho$ for the least degree of a nonzero binary form killing $\xi$ by multiplication and $\mu=\beta+\rho$ for the minimum next jump. These agree using the line-quotient description of pure quasiprimitive extensions in [Bănică–Forster, Proposition 3.7](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf#page=11). A kernel line in $E$ mapping to $R(-B)$ with divisor $D$ splits (3) after pullback by $R(-B-D)$. A lift with minimal $\deg D$ is already saturated. Multiplying the socle by $L$ gives $K(-B)$ by the determinant identity of [Djaljapayan, Proposition 2.4](https://hexagonmath.org/pdf/2612.05475v1#page=3).

Write $\lambda_P\in H^0(C,L(e))$ for the first term of $P$ on $X$. The trace on the reduced curve of the finite residual scheme is exactly
$$
Z_S\cap C = B+\operatorname{div}(\lambda_P)
\quad\text{as a divisor on } C.
\tag{4}
$$
Indeed the residual generators restricted to $C$ are the images of the first symbols of $J$ in $N_{C/S}^\vee$. The map $R\to N_{C/S}^\vee$ vanishes precisely along $\operatorname{div}(\lambda_P)$, by taking the determinant with the first normal symbol of $P$. Smoothness along $C$ ensures that the symbol of $P$ is nowhere zero as a conormal vector.

Now restrict each residual section $r\in\mathcal R_d(S)$ to $C$ and divide out (4). With $s_B$ a defining section of $B$, this gives a binary form
$$
f_r=\frac{r|_C}{s_B\lambda_P},\qquad
\deg f_r=4d+w_0-14-\beta.
$$
This uses $C^2=14-4e$ on $S$, by adjunction. All identifications are canonical up to a common scalar for the surface.

**The common constraint is $f_r\xi=0$ for every $d\le a$.** In (2) choose the lift of $p$ on $X$ and lift it locally to ambient functions $\widetilde p$. Then $D-P\widetilde p$ belongs locally to $J$. These local equations agree modulo $IJ$ since the differences of the lifts belong to $J$ and $P\in I$. They give a global section of $E(d)$ with image $f_r$ in $R(-B)(d)$. The boundary of (3) is multiplication by $\xi$, proving the claim.

In particular a residual section at $d=a-1$ which does not vanish identically on $C$ gives
$$
\mu\le4a+w_0-18.
$$
This excludes both CI values $4a+w_0-14$ and $4b+w_0-14$. If that section contains $C$, (1) still excludes the CI but this particular bound on $\mu$ need not follow.

### Reading the minimum divisor across surfaces

For $a<b$ suppose the degree-$a$ equation $F$ has nonzero first symbol. On a CI every degree-$a$ residual system is a line, by (2) and the absence of smaller equations. Each nonzero residual member $r_S$ therefore satisfies
$$
\operatorname{div}(r_S|_C)-\operatorname{div}(\lambda_P)
=B+\operatorname{div}(f_F).
\tag{5}
$$
The right side is precisely the jump divisor of the minimum continuation retaining $F$, by the local socle determinant identity. The moving zeros on the left come from the test surface. The remaining divisor is independent of it.

If the smaller equation has zero first symbol, every degree-$a$ residual section contains $C$, and the first nonzero normalized image occurs at $b$. Indeed (2) and the lifting argument still work through $d=b$ since $a+e-4\ge2$, and multiples of $F$ have zero symbol. For $a=b$ the normalized image at $a$ is the common span of the two divided symbols, a pencil unless they are proportional.

## 3. Why the two ends suffice

Take $Q=xy-zw$, $H_+=z^2y-x^3$, $H_-=y^3-xw^2$. On $z\ne0$, $Q,H_+$ generate $I$, and on $w\ne0$, $Q,H_-$ do. The identity
$$
z^2H_--y^2H_+=x(xy+zw)Q
\tag{6}
$$
shows that the cubics give independent conormal directions on the interior of $C$. Thus at most one pencil member has identically zero first term on $X$. The cubics $\alpha H_++\gamma H_-$ with $\alpha\gamma\ne0$ are smooth by their four partial derivatives. Hence a general member always supplies the required test, even when $Q$ is tangent.

The members of the two quartic nets that vanish on the singleton give the spaces
$$
\langle xH_+,z^2Q\rangle,\qquad
\langle yH_-,w^2Q\rangle.
$$
This is also visible in our [endpoint determinant calculation](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/endpoint_determinant_triples.md). They supply no independent local generators once multiplication by the marked coordinates is retained. Each individual space is singular at its opposite endpoint. The smooth-surface argument should not be applied there without a correction. The cubic charts avoid both problems.

The finite schemes themselves are linked. As an $\mathcal O_Y$-module $\mathcal N$ is generically a line. Multiplication by $P$ gives an injection $\mathcal O_Y(-e)\to\mathcal N$, with finite cokernel. The annihilator of the cokernel on $Y$ is $\mathcal I_{Z_S/Y}$, since the corresponding ambient colon is $(J,P):I$. Evaluation at $P$ identifies
$$
\mathcal H om_Y(\mathcal N,\mathcal O_Y)\simeq\mathcal I_{Z_S/Y}(e).
$$
Indeed $q$ is in the annihilator exactly when $q\mathcal N\subset P\mathcal O_Y$ locally, which defines division by $P$ there. Conversely a homomorphism with value $q$ on $P$ has this property by checking at the generic point and using purity. Away from the nonprimitive points this simply says that the residuals in the cubic pencil are the fibers of $[H_+:H_-]$ on $Y$ after canceling a common generator of $\mathcal N$, wherever that pencil has no base point.

## 4. Computing the whole gluing term on the two charts

Here the top socle condition suffices. Use the actual restricted multiplications on $X$, including their change of coordinates. Define
$$
N=2(a+b)+w_0-14-\beta .
$$
If $N\le0$, (3) splits by cohomology on $\mathbf P^1$ and $\rho=0$. Otherwise twist $E$ by $\mathcal O_{\mathbf P^1}(2(a+b)-1)$ to obtain
$$
0\longrightarrow\mathcal O_{\mathbf P^1}(-N-1)
\longrightarrow\widehat E
\longrightarrow\mathcal O_{\mathbf P^1}(N-1)
\longrightarrow0.
$$
Its boundary map is a symmetric pairing on the binary forms of degree $N-1$ by Serre duality, with value $\langle\xi,fg\rangle$ on $f,g$. **Its rank is exactly $\rho$.** Indeed write $\widehat E=\mathcal O(j-1)\oplus\mathcal O(-j-1)$ with $j\ge0$. The first summand maps nontrivially to the quotient, since it has larger degree than the kernel. The first possible killing degree is therefore $N-j$, while the kernel of the boundary has dimension $h^0(\widehat E)=j$. This proves the rank formula. For a CI on the branch $\beta\le4a+w_0-14$ the required corank is $2(b-a)$.

### How to form the pairing without the pair of equations

On $z=1$, put $q=Q$, $h=H_+$. Compute local relations $(u,v)$ with $uq+vh=0$ on $X$ modulo multiples of $(-h,q)$. This is $E$ on the chart, since the [Koszul resolution](https://stacks.math.columbia.edu/tag/062D) computes
$\operatorname{Tor}_1^{\mathbf P^3}(\mathcal O_C,\mathcal O_X)=J/IJ$.
Use the same construction on $w=1$ with $q'=Q/w^2$ and $j'=H_-/w^3$. In the first chart the transition is
$$
\binom{q'}{j'}=
\begin{pmatrix}w^{-2}&0\\x(xy+w)w^{-3}&y^2w^{-3}\end{pmatrix}
\binom{q}{h} .
$$
Its entries must be taken in $\mathcal O_X$ before taking homology. Keeping only their restrictions to $C$ loses the extension information.

Lift $f$ on the first chart and $g$ on the second to local sections of $\widehat E$. Express them in a common frame on the overlap using the displayed transition and the line twist. Their wedge is a meromorphic differential because $\det\widehat E=\omega_C$. Its residue at the first endpoint is the pairing, up to the fixed sign convention. To see this, subtract a lift of $f$ on the second chart. The discarded wedge is regular on the second affine chart and has zero residue at the first endpoint. What remains is the Čech boundary of $f$ paired with $g$. In terms of relation rows, their determinant is in the socle by the [Scheja–Storch determinant lemma](https://arxiv.org/pdf/2111.06848#page=2), so this wedge is computed by the same last-layer multiplication as in (3).

## What is still missing

The surface criterion moves the problem to whether the actual finite residual scheme admits a curve of class $(a-1)H-C$ through it. The length of the residual alone cannot check such interpolation. Formula (5) identifies a shared constraint as the cubic moves, while the endpoint pairing determines the obstruction for a specified embedded $X$. No argument here forces the forbidden residual curve, or the wrong pairing rank, on every candidate.

