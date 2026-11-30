# A first-jet compatibility constraint on the actual equations

**Independent review (2026-11-30):** correctness reconstructed the exact
trace formula, leading-class equivalence, vanishing sectors and actual
global controls, including the proof that residual support leaves the
translated family. Separate geometry and generalizations reviews checked
the hypotheses and stronger single-mode statement; editorial, primary-source
and research-picture reviews covered explanation, overlap and implications.
Independent quotient-normal-form calculations were replayed. The second-layer
owner below records the uniform flexibility that limits this prescribed-jet
constraint.
Work over an algebraically closed field of characteristic zero, with
\(a,b>0\); the global containing-curve control in Section 4 requires
\(a,b\ge4\). The results below concern actual homogeneous equations with
the specified monomial central restrictions. They give an explicit necessary
quadratic condition, a vanishing sector unaffected by higher corrections,
and an actual global flexibility control. They do not prove universal
first-moment vanishing or reduce arbitrary binary central CIs to this case.

## 1. Hypotheses and the source constraint

Write \((z,x,y,w)=(x_0,x_1,x_2,x_3)\), and suppose
\[
 \begin{aligned}
 F_a&=x^a+zp+wq+O((z,w)^2),\\
 G_b&=y^b+zr+ws+O((z,w)^2),
 \end{aligned}                                                \tag{SC1}
\]
where \(p,q\in k[x,y]_{a-1}\) and \(r,s\in k[x,y]_{b-1}\).
These central restrictions already ensure properness and avoidance of
\(L=V(z,w)\). Put
\[
 E=k[z,w,x,y]/(F,G),\quad P=zp+wq,\quad R=zr+ws,
 \quad \rho(h)=[x^{a-1}y^{b-1}]h.
\]
The monomials \(x^iy^j\), \(0\le i<a,0\le j<b\), form a graded
\(k[z,w]\)-basis of \(E\). For instance, the equations are monic with
relatively prime leading monomials \(x^a,y^b\) for a fiber-degree monomial
order. Define the bilinear form
\[
 \boxed{\beta(h,j)=\rho\bigl(h(j+2xj_x)\bigr),\qquad
 \Theta=\rho(ps-qr).}                                        \tag{SC2}
\]
On matched monomials its weights are the odd integers:
\[
 \beta(x^{a-1-j}y^j,x^jy^{b-1-j})=2j+1,
 \quad 0\le j\le\min(a-1,b-1).                               \tag{SC3}
\]
Other monomial pairs have zero pairing unless their product is the
central socle monomial.

**Exact trace theorem.** For every actual pair (SC1),
\[
                 \boxed{\operatorname{Tr}_{E/k[z,w]}(xy)
                         =\beta(P,R).}                      \tag{SC4}
\]
No second or higher normal layer of either equation occurs in this formula.

Set \(M_{ij}=F_iG_j-F_jG_i\), with the coordinate subscripts written
as letters when convenient, and put
\[
                         \Delta=xyM_{xy}-2zwM_{zw}.
\]
The full translated-cycle hypothesis implies \(\Delta\in(F,G)\) by
[the spectral–Jacobian theorem](spectral_jacobian_first_jet_bridge.md#2-jacobian-identity-for-any-proper-translated-cycle-ci).
Consequently it forces the three first-jet equations
\[
 \boxed{
 \begin{aligned}
 \beta(p,r)&=0,\\
 \beta(q,s)&=0,\\
 \beta(p,s)+\beta(q,r)&=2\rho(ps-qr).
 \end{aligned}}                                               \tag{SC5}
\]
These conditions cannot be repaired by changing any higher normal layer.
For an actual whole cycle \(\sum_i n_i[C_{u_i,v_i}]\), the accepted
first-jet identity identifies \(\Theta=2\sum_i n_i u_i/v_i\).
Thus (SC5) is a restriction on the actual coefficient data that produce
the first moment, not a statement about what a spectrum reconstructs.

## 2. Proof and the exact normal order being tested

The existing
[six-layer trace formula](fixed_surface_and_endpoint_algebras.md#7-the-first-trace-depends-only-on-two-lower-fiber-degree-layers)
shows that \(\operatorname{Tr}(xy)\) depends only on the first two normal
layers. It is homogeneous of base degree two: its dependence is linear in
the second layers and quadratic in the first layers.

Every term involving only changes to \(F\) vanishes. With \(G=y^b\)
unchanged, \(xy\) is nilpotent, and its multiplication matrix has trace
zero over the generic coefficient field and hence over the coefficient
domain. The same holds with \(F=x^a\) unchanged. This eliminates all
second-layer terms and all quadratic terms from only one first layer.
It leaves a bilinear expression in \(P,R\).
The classical residue expansion and trace mechanism are
[Cattani–Dickenstein–Sturmfels, §1 (1.12), (1.17), (1.20), and §4 (4.7)](https://arxiv.org/html/alg-geom/9404011v1);
the odd-weight specialization is calculated here.

To compute it, take \(P=x^iy^{a-1-i}\),
\(R=x^jy^{b-1-j}\) in the mixed part of the six-layer formula.
Coefficient extraction makes it zero unless \(i+j=a-1\).
When this equality holds, the four contributions, from the numerator
Jacobian and the two expanded denominators, are
\[
 \begin{aligned}
 &[i(b-1)-(a-1)j]-a(b-1-j)-bi+ab\\
 &\hspace{35mm}=a-i+j=2j+1.
 \end{aligned}
\]
This proves (SC4) by bilinearity. Equivalently, on a matched monomial
pair the first-layer-only equations factor as
\[
 F=x^{a-1-j}(x^{j+1}+zy^j),\qquad
 G=y^{b-1-j}(y^{j+1}+wx^j).
\]
Their noncoordinate sheets have \(xy=zw\) and
\(x^{2j+1}=-z(zw)^j\), giving \(2j+1\) sheets. All coordinate
pieces have \(xy=0\). This explains the odd weight geometrically.

For the normal-order statement, set \(I_L=(z,w)\) and
\(d=a+b-2\). The graded free basis of \(E\) has maximum fiber degree
\(d\), so every degree-\((a+b)\) element lies in \(I_L^2E\).
Its first possible normal class lies in
\[
 (I_L^2E/I_L^3E)_{a+b}
 \simeq\bigl(k[x,y]/(x^a,y^b)\bigr)_d\otimes_k k[z,w]_2.
\]
The relative residue \(\mathcal R_{F,G}\) detects this class: only its
top fiber basis vector has nonzero residue, normalized here to one.
The residue/Jacobian trace identity and base change give
\[
 \mathcal R_{F,G}(xyM_{xy})=\operatorname{Tr}(xy),\qquad
 \mathcal R_{F,G}(M_{zw})=\rho(ps-qr)=\Theta.
\]
It follows that the complete first possible class is
\[
 \boxed{[\Delta]_2=
   \bigl(\beta(P,R)-2zw\Theta\bigr)
   \otimes[x^{a-1}y^{b-1}].}                                 \tag{SC6}
\]
In particular, (SC5) is **equivalent** to
\(\Delta\in(F,G)+I_L^3\), rather than to full membership
\(\Delta\in(F,G)\). The leading-class/residue identification is the
same graded-duality mechanism used in
[the first spectral-power obstruction](sole_support_first_jet_gate.md#the-leading-obstruction-equals-a-single-relative-grothendieck-residue).

The monomial central restriction is essential to the higher-layer
cancellation. For example, \(F=x^2-y^2\), \(G=xy+zw\) have zero first
normal layers and a regular binary center, but the relation \(xy=-zw\)
gives \(\operatorname{Tr}(xy)=-4zw\). The degree-two source layer is
visible there. An arbitrary binary CI center cannot be normalized to
\((x^a,y^b)\) while preserving the distinguished ambient product \(xy\).

## 3. A vanishing sector valid against all higher corrections

Suppose \(q=r=0\), and only one matched slot of \(p,s\) is nonzero.
Precisely, write
\[
 p=\sum_i p_i x^iy^{a-1-i},\qquad
 s=\sum_j s_j x^jy^{b-1-j},
\]
and suppose \(p_{a-1-j}s_j=0\) for every \(j\ne j_0\).
Then
\[
 \Theta=p_{a-1-j_0}s_{j_0},\qquad
 \beta(p,s)=(2j_0+1)\Theta.
\]
Condition (SC5) now requires \((2j_0-1)\Theta=0\).
Since \(j_0\) is an integer and the characteristic is zero,
\[
                              \boxed{\Theta=0.}              \tag{SC7}
\]
Thus no choice of second or higher layers can make nonzero residue in
this sector compatible with a whole translated cycle. In particular this
applies when \(p,s\) are individual matched monomials. It does not apply
to arbitrary \(q=r=0\), as the following control proves.

There is also a four-jet version. Suppose
\(p=\alpha h,q=\beta h,r=\gamma k,s=\delta k\), with
\(h=x^{a-1-j}y^j\), \(k=x^jy^{b-1-j}\). Set \(t=2j+1\).
The three equations become
\[
 t\alpha\gamma=t\beta\delta=0,\qquad
 (t-2)\alpha\delta+(t+2)\beta\gamma=0.
\]
Since \(t,t-2,t+2\ne0\) in characteristic zero, a nonzero
\((\alpha,\beta)\) forces \(\gamma=\delta=0\).
Thus one equation has zero first normal layer, and \(\Theta=0\).

## 4. Two matched slots allow arbitrary residue on actual global sources

For any \(c\in k\), take
\[
 \begin{aligned}
 q=r&=0,\\
 p&=x^{a-2}y+x^{a-3}y^2,\\
 s&=c(3xy^{b-2}-x^2y^{b-3}).
 \end{aligned}                                                \tag{SC8}
\]
The two matched contributions to \(\rho(ps)\) are \(3c\) and \(-c\).
Their odd weights are three and five. Hence
\[
                  \boxed{\Theta=2c,\qquad\beta(p,s)=4c=2\Theta.}
                                                                    \tag{SC9}
\]
All three equations (SC5) hold, with arbitrary \(\Theta\).
More generally, when \(q=r=0\) and \(A_j\) denotes the product of
matched coefficients, the constraint is
\(\sum_j(2j-1)A_j=0\), whereas \(\Theta=\sum_j A_j\).
One overlap therefore forces zero, but any two distinct allowed overlaps
already permit a nonzero value. The choice above uses weights three and
five and also satisfies the linear trace conditions below. It is not
claimed to satisfy every quadratic trace condition of a translated cycle.

These are the first jets of actual global homogeneous equations through
\(C=C_{1,1}\). Put \(Q=zw-xy\) and define
\[
 \begin{aligned}
 F={}&x^{a-4}(x^4-z^3w)
       -zQ(x^{a-3}+x^{a-4}y),\\
 G={}&y^{b-4}(y^4-zw^3)
       +cwQ(-3y^{b-3}+xy^{b-4}).
 \end{aligned}                                                \tag{SC10}
\]
Every summand vanishes on \(C\). The restrictions to \(L\) are
\(x^a,y^b\), so the pair is proper, avoids \(L\), and is finite free
over the projection base. Its first normal layers are exactly (SC8).
Both linear multiplication traces vanish as well:
\(\operatorname{Tr}(x)=\operatorname{Tr}(y)=0\). Indeed, these traces
have base degree one; their only possible terms are respectively
\(-b[x^{a-1}]P\) and \(-a[y^{b-1}]R\), absent from (SC8).

At \(c=1\), in the coordinate order \((z,x,y,w)\), the gradients at
\([1:1:1:1]\in C\) are
\[
                  \nabla F=(-5,6,2,-3),\qquad
                  \nabla G=(-3,2,6,-5).
\]
They are independent, so \(C\) has generic multiplicity one. Bézout
then gives a residual cycle of degree \(ab-4>0\), although
\(\Theta=2\), both linear traces vanish, and the entire leading
spectral–Jacobian constraint (SC5) holds. This residual necessarily lies
outside the translated family: after factoring out \(x^{a-4}\), the
restriction of \(F\) to \(C_{u,v}\) is
\[
 (1-v)s^{12}t^4-(v-u)s^{11}t^5-u(v-u)s^9t^7.
\]
Its distinct monomials force \(u=v=1\). Thus \(F\) contains no other
torus translate, and \(C_{1,1}\) already has multiplicity one.
This is an honest global containing-pair control, not a full
translated-support example.

The independent [normal-form verification](first_jet_source_compatibility.support/verify.py)
computes actual multiplication diagonals with exact rational arithmetic.
It checks matched and unmatched monomials, dense first layers with changing
higher layers, and the displayed global controls. It supports the explicit
identities; finite examples do not prove the general theorem.

The actual-equation restriction is therefore substantial but limited:
a single matched slot forces vanishing, while two slots already permit
nonzero residue at this normal order. For unrestricted translated-cycle
sources, the full memberships \(H(A,B)\in(F,G)\) and
\(AM_{12}-2BM_{03}\in(F,G)\) still have to hold for the **same**
equations. Their later normal orders, or another source restriction,
must provide any further obstruction. No inference here replaces those
full conditions by their leading class, or assumes an arbitrary binary
CI can be transformed to the monomial center used throughout.

The [second-layer response and uniform compatibility theorem](second_layer_source_compatibility.md)
explains the full boundary. Ambient pure-power centers are exactly where
second layers cannot change \(\operatorname{Tr}(xy)\). Away from them
that scalar response is available; for the simultaneous quadratic traces,
the cokernel is the central ideal's \(\mathfrak{sl}_2\) stabilizer.
For every regular center in degrees at least five, compatible choices of
first and second layers can nevertheless realize arbitrary source residue
with all the stated low trace values, including at power centers.
Thus this note restricts prescribed first jets; it does not exclude a
residue value across all actual equation presentations.
