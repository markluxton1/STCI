# What a second support contributes to the endpoint pairing

Work over an algebraically closed field of characteristic zero. In the marked incidence space, retain the embedded primary curves, their intersections and the ambient coordinate series. The two points of the Chow quotient alone forget much of this information.

**Main comparison.** A separate support prescribes a splitting of an equation bundle over a finite divisor at the two ends. A further thickening of the same support has to give a splitting on the whole reduced curve after allowing the new first-symbol zeros. There is also a numerical difference in the Hilbert polynomials of the marked pieces. For a pair with a smooth local carrier at each endpoint, this difference forces embedded points in both marked limits of any collision to a generically curvilinear singleton of the same bidegree. Their lengths agree point by point.

This is a conditional comparison of two loci. It makes no assumption that a singleton is smoothable to two translates or that such a family exists.

## Inputs and scope

Write $C=[s^4:s^3t:st^3:t^4]$ in coordinates $[z:x:y:w]$. The interior translates are $C_{u,v}=[s^4:s^3t:ust^3:vt^4]$ with $uv\ne0$. Set
$$
m=ab/4,\qquad \sigma=a+b-4,\qquad t_*=4\sigma+2=4(a+b)-14.
$$
Here $a\le b$ and $m$ is integral. Ambient twists use the hyperplane bundle, of degree four on $C$. Write $\mathcal O(j)$ for degree $j$ on the parametrizing line when there is no scheme subscript.

The main inputs are the following.

- [Franco–Kleiman–Lascu, Propositions 2.1 and 2.3](https://arxiv.org/pdf/math/0003075#page=3) give linkage and the identification of the ideal of the residual with the dualizing sheaf twisted by $-\sigma$ for a Cohen–Macaulay subcurve of a complete intersection. Common components are allowed.
- [Bănică–Forster, §3, especially Proposition 3.7](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf#page=11) give the saturated layers and the quotient description of embedded quasiprimitive extensions. The complementary product isomorphisms in the Gorenstein case are recorded in [our extension argument](https://github.com/markluxton1/STCI/blob/main/research/arguments/normal-geometry/quasiprimitive_lci_extensions.md). See also [Djaljapayan, Proposition 2.1](https://hexagonmath.org/pdf/2612.05475v1#page=2) in the generically smooth carrier setting.
- [Djaljapayan, Lemma 2.1 and Theorem 1.1](https://arxiv.org/pdf/2612.26121) give the balanced normal bundle and the degree-four exclusion for smooth rational quartics in characteristic zero. The [quintic preprint](https://hexagonmath.org/pdf/2612.05475v1) reports the stronger lower bound six. The numerical comparison below already works for $a,b\ge5$.
- [Drézet on reducible deformations](https://arxiv.org/abs/1409.4175) treats primitive multiple curves with a maximal number of smooth components. Here both moving components can have multiplicity and the limiting curve can fail to be primitive at finitely many points.

The deductions below compare the marked schemes using this theory. No novelty claim is intended.

## 1. The finite splitting supplied by the other mark

Let $Z=A\cup B$ be a proper complete intersection of type $(a,b)$. Separate its pure primary components into two groups with disjoint generic supports, with $A$ the whole component on $C$. Put
$$
\Gamma=A\cap B,\quad H=C\cap B,\quad I=\mathcal I_C.
$$
$H$ is an effective divisor on $C$. Both $\Gamma$ and $H$ are supported at the endpoints for distinct interior translates. Their lengths generally differ.

Suppose the transverse algebra on $A$ is generically curvilinear of length $r\ge2$. For $P=Z,A$ form
$$
M_P=\mathcal I_P/I\mathcal I_P,\qquad E_P=M_P/\mathrm{torsion}.
$$
The line $L$ of first saturated normal functions on $A$ is the same for the two germs at the generic point of $C$. Set $R=\ker(N_C^\vee\to L)$. The first symbols give extensions
$$
0\longrightarrow K_P\longrightarrow E_P\longrightarrow
Q_P=R(-B_P)\longrightarrow0,\qquad
\xi_P\in H^1(K_P Q_P^{-1}).
$$
$B_P$ is the common zero divisor of the first symbols after passing to the saturated line $R$. Our endpoint pairing is the Serre-dual functional on $H^0(\omega_C Q_P K_P^{-1})$ evaluated on products of binary forms. For $Z$ the equation bundle is $\mathcal O(-4a)\oplus\mathcal O(-4b)$.

Let $\tau$ be the length divisor of the torsion of $M_A$. The map $E_Z\to E_A$ is generically an isomorphism, hence injective. Its determinant divisor is $H-\tau$. Write
$$
U=B_Z-B_A,\qquad K_Z=K_A(-V).
$$
Both $U,V$ are effective, and
$$
\boxed{U+V+\tau=H,\qquad s_V\xi_Z=s_U\xi_A
\quad\text{in }H^1(K_AQ_Z^{-1}).} \tag{1}
$$
Here $s_D$ denotes the canonical section of $\mathcal O(D)$. The two sides of the class identity are the pushout and pullback of the extensions.

**Proof of the determinant divisor.** Linkage gives $\mathcal I_A/\mathcal I_Z=\omega_B(-\sigma)$. Restrict to $C$ to obtain
$$
0\to E_Z\to M_A\to \omega_B(-\sigma)\otimes\mathcal O_C\to0.
$$
The left injection follows from generic injectivity and local freeness. At a contact choose generators $q,h$ of $I$ with $q$ regular on the Cohen–Macaulay curve $B$. Modulo $q$ its canonical module becomes the dual of the Artin ring $\mathcal O_B/q$. The length of its quotient by $h$ is the length of the kernel of multiplication by $h$ on that ring, equal to the length of the cokernel. This is precisely the local length of $H$. Removing torsion gives (1).

**What the other support actually specifies.** Pull $E_A$ back along $Q_Z\hookrightarrow Q_A$ to obtain $\widetilde E_A$. Then $E_Z\subset\widetilde E_A$ maps onto $Q_Z$, with kernel $K_A(-V)$. Modulo this kernel its image defines a splitting
$$
j_V: Q_Z|_V\longrightarrow \widetilde E_A|_V .
$$
Indeed, locally in a split frame the submodule is generated by $(s_V,0)$ and $(c,1)$. The graph depends on $c\bmod s_V$. Recover $E_Z$ by requiring its sections to reduce into that graph. Thus the additional information consists of a prescribed lift over the **scheme** $V$, including jets.

When $\widetilde E_A$ splits globally, compare $j_V$ with any global splitting. The difference $c$ lies in $H^0((K_A Q_Z^{-1})|_V)$. The boundary for restriction to $V$ takes $c$ to $\xi_Z$ up to sign. In a compatible local frame the functional on $p\in H^0(\omega_C Q_Z K_Z^{-1})$ is
$$
p\longmapsto \sum_{x\in V}\operatorname{Res}_x
  \left(\frac{\widetilde c\,p}{s_V}\right)
$$
up to the same sign. Changing the global splitting does not change the functional. In general (1) specifies which part is inherited. If $\rho_P$ is the least degree of a nonzero binary form killing $\xi_P$, with zero for the split class, then
$$
-\deg U\le \rho_Z-\rho_A\le\deg V.
$$
Multiply a killer for either class by the appropriate section in (1). In particular the endpoint length is not a rank increment.

## 2. What further layers on the same mark have to do

Let $X$ be a generically curvilinear singleton on $C$ of length $m=r+n$, with $n>0$. Let $X_j$ denote its saturated truncation of length $j$. First fix $X_r=A$ as an embedded scheme. At the generic point the inclusion of ideals is
$$
(x,y^{r+n})\subset(x,y^r).
$$
On passing to the two equation bundles, the second generator maps to zero. The comparison now has **rank one**. Its kernel is $K_X$ by saturation, so $Q_X$ itself lifts into $E_A$. Consequently
$$
\boxed{s_{B_X-B_A}\xi_A=0.} \tag{2}
$$
This holds simultaneously for every $A=X_j$, $2\le j<m$. In fact $s_{B_{j+1}-B_j}\xi_j=0$ already. The final class $\xi_X$ need not vanish. It is attached to the new highest layer.

A second comparison uses the socle $T_P=\operatorname{Ann}_{\mathcal O_P}I$. On the separated curve, projection to $A$ identifies
$$
T_Z=T_A(-H).
$$
To see this locally, $J=\mathcal I_{B/Z}$ injects into $\mathcal O_A$ and is a canonical module of $A$ up to twist. Over a parameter DVR $S$ it is $\operatorname{Hom}_S(\mathcal O_A,S)$. A generator of $T_A$ is primitive in the free $S$-module $\mathcal O_A$, so evaluation on it is surjective. Multiplying $J$ by $T_A$ therefore gives exactly the annihilator of $I$ in $J$. All of $T_Z$ lies in $J$ by purity of $B$. Inside $\mathcal O_A$ the product is $T_A$ times the reduction of $J$ on $C$, which is $\mathcal O_C(-H)$.

On a Gorenstein singleton write $L_i=L^i(D_i)$ for the saturated layers, with $L=\mathcal O(-w)$ and $D_0=D_1=0$. The top pairing gives $T_X=L_{m-1}=L_{r-1}\otimes L_n=T_A\otimes L_n$. If $\omega_X=\mathcal O_X(\sigma)$, both socles $T_X,T_Z$ are $\omega_C(-\sigma)$. Thus
$$
\boxed{L_n(X)\simeq\mathcal O_C(-H),\qquad
\deg H=nw-\deg D_n.} \tag{3}
$$
This identifies a line bundle. It does not identify the positions of the zeros of $D_n$ with the endpoints. When $n<r$, the required layer is already present in $A$.

## 3. Comparing the marked Hilbert polynomials even when the pieces move

Let $A,B$ be the two pure primary components of $Z$, of weights $r\ge n\ge1$ on distinct translates. Put $\delta=\ell(\Gamma)$. In this section neither primary component of $Z$ needs to be generically curvilinear. By linkage there is an exact sequence
$$
0\to\omega_A(-\sigma)\to\mathcal O_A\to\mathcal O_\Gamma\to0.
$$
Since $\deg A=4r$, this gives
$$
\delta=2\chi(\mathcal O_A)+4r\sigma
       =2\chi(\mathcal O_B)+4n\sigma. \tag{4}
$$

Now take any subcanonical Gorenstein generically curvilinear singleton $X$ with the same $m,\sigma$. Write $\lambda_i=-\deg L_i=iw-\deg D_i$ and let
$$
\delta_X(r,n)=2\chi(\mathcal O_{X_r})+4r\sigma.
$$
This is an Euler characteristic comparison, not the length of an intersection on $X$. The saturated layers give $\chi(\mathcal O_{X_j})=j-\sum_{i<j}\lambda_i$. Complementarity gives $\lambda_i+\lambda_{m-1-i}=t_*$. It follows that
$$
\begin{aligned}
\delta_X(r,n)
 &=2\chi(\mathcal O_{X_n})+4n\sigma\\
 &=\sum_{i=0}^{n-1}(\lambda_{r+i}-\lambda_i)\\
 &=n\lambda_r-\sum_{i=0}^{n-1}\deg(D_{r+i}-D_r-D_i).
\end{aligned} \tag{5}
$$
Thus the comparison with the entire intersection scheme $\Gamma$ uses all the indicated products, not just the socle. Interchanging $r,n$ gives an equally valid formula.

For completeness, complementary duality can be seen over a parameter DVR. The Gorenstein algebra has a perfect product pairing. The saturated ideals of orders $i$ and $m-i$ are mutual orthogonal complements, since this holds generically in $k(C)[y]/(y^m)$ and both are saturated. Passing to adjacent quotients gives perfect products into the top line. The top line is $\omega_C(-\sigma)$ by duality. This proof allows nonprimitive special fibers.

**Uniform separation.** Each term subtracted in (5) is nonnegative by multiplication. Since $r\ge n$, the monotonicity $D_r\ge D_{n-1}$ gives
$$
2\lambda_r=t_*+\lambda_r-\lambda_{n-1}
   \le t_*+(r-n+1)w.
$$
The quotient $N_C^\vee=\mathcal O(-7)^2\twoheadrightarrow L$ gives $w\le7$. Consequently
$$
\boxed{\delta_X(r,n)
\le\frac n2\big[t_*+7(r-n+1)\big]<6rn
\quad(a,b\ge5).} \tag{6}
$$
The strict inequality is $5ab/4-4(a+b)+7+2n>0$, increasing separately in $a,b\ge5$ for fixed $n$ and positive already at $a=b=5,n=1$. The formulas preceding the strict inequality are independent of this range.

In contrast, suppose at each endpoint at least one of the two defining surfaces of $Z$ is smooth there. The choice of surface may depend on the endpoint. In the local smooth surface the two pieces are the Cartier multiples $rC,nC'$. Normalize the first mark to $(1,1)$ and the other to $(u,v)$. On the first chart the differences of the two transverse coordinates are $(u-1)t^3,(v-1)t^4$. On the opposite chart the parameters are $v^2/u^3,v^3/u^4$. Hence
$$
c_0=3+\mathbf1_{u=1},\qquad
c_\infty=3+\mathbf1_{v^2=u^3},\qquad
\delta=rn(c_0+c_\infty)\ge6rn. \tag{7}
$$
The parameters are the two [endpoint evaluation systems of the marked quotient](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/marked_chow_endpoint_incidence.md). At each endpoint the length for the Cartier multiples follows from bilinearity of intersection on a smooth surface.

Equations (4)–(7) have two consequences for $a,b\ge5$ whenever $\delta\ge6rn$.

1. Neither component can be retained as a pure truncation of a generically curvilinear subcanonical singleton of the same type, even if one asks only for the same marked Hilbert polynomial.
2. A collision in which the individual marked Hilbert limits stay pure cannot give such a singleton. The next section computes the requisite embedded parts.

The contact hypothesis matters. In $k[[t,x,y]]$ the local CI $(x(x-t^3),y^r)$ is the union of $(x,y^r)$ and $(x-t^3,y^r)$. The reduced contact is three, while the full intersection has length $3r$, not $3r^2$. The local example does not assert global realization by translated quartics.

## 4. The embedded lengths in a collision agree point by point

Consider a flat family of complete intersections over a DVR, with generic fiber as in §3 and special fiber the generically curvilinear singleton $X$. Label the generic components after a base change if necessary. Let $A_0,B_0$ be their individual flat Hilbert limits. Both are subschemes of $X$. The algebra $k(C)[y]/(y^m)$ has a unique quotient of each length, so the pure parts are $X_r,X_n$. The total embedded lengths $e_A,e_B$ are the lengths of the kernels of the respective maps to these pure parts. By constancy of the Hilbert polynomial and (4)–(5),
$$
\boxed{e_A=e_B=\frac{\delta-\delta_X(r,n)}{2}.} \tag{8}
$$
In the smooth-endpoint case they are at least $n(12r-t_*-7(r-n+1))/4$, positive throughout the range (6).

**Local equality.** At a closed point let $R$ be the local ring of the total family, $\pi$ a uniformizer and $R_0=R/\pi$. The ring $R$ is Gorenstein of dimension two because $\pi$ is regular and the special fiber is Gorenstein. Write $M=R/I_A$ for the first flat closure. The second has ideal $I_B=\operatorname{Ann}_R I_A$ by generic linkage and flatness. Put $D=\operatorname{Ext}^1_R(M,R)$, a finite-length module since $M$ is Cohen–Macaulay off the closed point. Also $\operatorname{Ext}^2_R(M,R)=0$ by positive depth and [local duality](https://stacks.math.columbia.edu/tag/0A81).

Apply $\operatorname{Hom}_R(M,-)$ to multiplication by $\pi$ on $R$. Reduction of a free resolution of $M$ stays exact in positive degrees by flatness over the DVR. With $M_0=M/\pi M$ this gives
$$
0\to I_{B_0}\to\operatorname{Ann}_{R_0} I_{A_0}
  \to D[\pi]\to0,\qquad
\operatorname{Ext}^1_{R_0}(M_0,R_0)=D/\pi D.
$$
Here ideals on the special fiber are taken in $X$. The annihilator in the first sequence is the saturated ideal of $X_n$, by generic calculation and purity of $X$. The first quotient therefore measures the embedded part of $B_0$. The second term measures the embedded length of $A_0$ by one-dimensional local duality. Kernel and cokernel of $\pi$ on $D$ have equal lengths. Thus $e_A(p)=e_B(p)$ for every point $p$.

**Location.** If one limiting equation is smooth at $p$, it lifts locally to a smooth relative surface. There the flat closure of either generic component is a divisor in a regular local ring, hence Cartier. Its special fiber is Cartier on the smooth surface by flatness, so has no embedded part. Equivalently both embedded cycles are supported on the first-symbol common zero divisor $B_X$. They need not be supported at the two original endpoints. The equality of lengths does not identify either scheme structure.

## 5. The quartic–quintic control

Use the [actual pair and the two contact calculations](https://github.com/markluxton1/STCI/blob/main/research/arguments/torus/paired_contact_reconstruction.md#the-actual-quarticquintic-control). Its cycle is $3[C_+]+2[C_-]$ for the marks $(1,1),(1,-1)$. Mark $C_+$. The divided first symbols, including their homogeneous degrees, are
$$
f=s^5-t^5,\qquad g=s^2t^2(s^5+t^5).
$$
They have no common zero. Thus $B_Z=B_A=0$ and the isolated triple $A$ is primitive everywhere. We have $L=\mathcal O(-3)$, $R=\mathcal O(-11)$, $K_A=L^3=\mathcal O(-9)$. Its extension splits because $H^1(K_A R^{-1})=H^1(\mathcal O(2))=0$.

The quartic is smooth at both endpoints. The two branches have contact four at each, giving $H=V=8p_0+8p_\infty$ and $\delta=48$. Restoring the double gives $K_Z=\mathcal O(-25)$. Hence $\xi_Z\in H^1(\mathcal O(-14))$ is dual to binary forms of degree twelve. The two lifts imply $f\xi_Z=g\xi_Z=0$. For $c_i=\xi_Z(s^{12-i}t^i)$ these say
$$
c_i=c_{i+5}\quad(0\le i\le7),\qquad
c_{i+2}+c_{i+7}=0\quad(0\le i\le3).
$$
Only $c_1=c_6=c_{11}$ can be nonzero. They are nonzero since $E_Z=\mathcal O(-16)\oplus\mathcal O(-20)$ differs from the split extension. In the chart $s=1$ the functional is therefore proportional to
$$
\sum_{i=0}^{12} h_i t^i\ \longmapsto\ h_1+h_6+h_{11}.
$$
On degree-six forms the pairing has matrix $(\mathbf1_{i+j\in\{1,6,11\}})_{0\le i,j\le6}$, of rank five and kernel spanned by $sf,tf$. The whole class comes from the endpoint splitting in this example. The three numbers $48,16,5$ measure different things, respectively the full intersection, the trace on $C_+$ and the pairing rank. Formula (3) already excludes keeping the triple while putting the other two layers on it, since $16>2\cdot3$.

## What remains open

The formulas do not force a general singleton's final class to have the wrong rank. A singleton could fail to lie in the closure of the two-mark locus, or belong to a boundary where the marked components acquire embedded points. Common singularities in the original pair can reduce $\delta$. A singleton of generic embedding dimension two also requires a different replacement for the unique saturated flag used in (5).

The geometric object to retain in a collision is the pair of flat marked limits inside the limiting intersection, including their finite embedded parts. The next unresolved comparison is whether the common singularities allowed by the first symbols can carry the required embedded lengths while the same two homogeneous equations realize the final pairing. The degree of $B_X$ alone has not been shown to bound these lengths.
