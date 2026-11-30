# Second-layer compatibility and the monomial exceptional locus

**Independent review (2026-11-30):** correctness and geometry independently
reconstructed the trace variation, both exceptional-locus classifications,
translation orthogonality, uniform all-center construction and exact ordered
presentation. Follow-up correctness reconstructed the parameterized sextic,
the required sole-support scalar, and reuse of the existing affine-coset
Bertini proof. Separate generalizations, editorial, primary-literature and
research-picture reviews checked scope, interpretation and affected owners.
The exact support calculations were replayed; they support the named controls
and do not substitute for the general proofs.
Work over an algebraically closed field of characteristic zero.
The response and stabilizer statements assume \(a,b\ge2\); the uniform
global containing-pair theorem assumes \(a,b\ge5\).
For every fixed regular binary center in that range, suitable actual
homogeneous equations containing the marked quartic can have arbitrary
\(\Theta\) while satisfying all five displayed linear/quadratic trace
values and the equivalent leading spectral–Jacobian condition.
The result concerns the linear and quadratic trace tests and the leading
spectral–Jacobian class. It does not impose the full spectral or Jacobian
memberships, or establish universal first-moment vanishing.

## 1. Actual source layers and their quadratic response

Write \((z,x,y,w)=(x_0,x_1,x_2,x_3)\), put \(I_L=(z,w)\), and fix
an ordered binary regular sequence \((f,g)\) of degrees \((a,b)\).
The marked curve is \(C=C_{1,1}=[s^4:s^3t:st^3:t^4]\), with homogeneous
ideal \(I_C\) in these fixed ambient coordinates.
Consider actual homogeneous equations
\[
 \begin{aligned}
 F&=f+zp+wq+F_2+O(I_L^3),\\
 G&=g+zr+ws+G_2+O(I_L^3).
 \end{aligned}                                                \tag{SL1}
\]
Here \(p,q\in k[x,y]_{a-1}\), \(r,s\in k[x,y]_{b-1}\), and \(F_2,G_2\)
have base degree two. The regular center ensures properness, avoidance
of \(L=V(z,w)\), and finite freeness of
\(E=k[z,w,x,y]/(F,G)\) over \(B=k[z,w]\).

Use the ordered equations and orientation \(dx\wedge dy\) to define
the **unweighted** first-jet residue
\[
 \Theta=\operatorname{Res}_{f,g}(ps-qr),\qquad
 A=k[x,y]/(f,g),\qquad d=a+b-2.
\]
For \(H\in R_2=k[x,y]_2\), define the second-layer response
\[
 \mathcal L(U,V)(H)
 =[t]\operatorname{Tr}_{\,k[t,x,y]/(f+tU,g+tV)\,/\,k[t]}(H),
 \quad U\in R_{a-2},\ V\in R_{b-2},\quad\deg t=2.              \tag{SL2}
\]
The inherited
[six-layer trace theorem](fixed_surface_and_endpoint_algebras.md#7-the-first-trace-depends-only-on-two-lower-fiber-degree-layers)
applies to every quadratic \(H\). Writing
\(F_2=\sum_{i+j=2}z^iw^jU_{ij}\) and
\(G_2=\sum_{i+j=2}z^iw^jV_{ij}\), it gives
\[
 \boxed{\operatorname{Tr}_E(H)
 =Q_H(p,q,r,s)+
   \sum_{i+j=2}z^iw^j\mathcal L(U_{ij},V_{ij})(H).}             \tag{SL3}
\]
The first term is quadratic in the first-layer coefficients. All layers
of order at least three are invisible to these traces. Thus
\(\mathcal L:R_{a-2}\oplus R_{b-2}\to R_2^\vee\) is the simultaneous
linear response of the three quadratic traces.

Put \(D_H=H_y\partial_x-H_x\partial_y\). The linear part of the residue
expansion gives
\[
 \boxed{\mathcal L(U,V)(H)
       =\operatorname{Res}_{f,g}(U\,D_Hg-V\,D_Hf).}             \tag{SL4}
\]
For example, the residue of
\(\partial_x(HU g_y/(fg))-\partial_y(HU g_x/(fg))\) is zero.
Expanding this identity converts the \(U\)-part of the six-layer formula
to \(-\operatorname{Res}(U\{H,g\})=\operatorname{Res}(U D_Hg)\).
The corresponding identity with \(f,V\) gives the other term.
This calculation needs no reducedness of the central Artin algebra.
The classical inputs are
[Cattani–Dickenstein–Sturmfels, §1 (1.12), (1.17), (1.20), and §4 (4.7)](https://arxiv.org/html/alg-geom/9404011v1),
with the algebraic relative trace and base-change formulations in
[Stacks, Lemma 49.12.4](https://stacks.math.columbia.edu/tag/0BWH) and
[Proposition 49.13.2](https://stacks.math.columbia.edu/tag/0FKD).

## 2. Exact rank and the two exceptional-locus distinctions

Let
\[
 \mathfrak s(I)=\{D\in\mathfrak{sl}_2(k):D(I)\subset I\},
 \qquad I=(f,g),
\]
where traceless linear vector fields act on \(k[x,y]\). Perfect graded
duality pairs \(A_{a-2}\) with \(A_b\) and \(A_{b-2}\) with \(A_a\).
Consequently (SL4) shows that \(H\) annihilates the image of
\(\mathcal L\) exactly when \(D_Hf,D_Hg\in I\).
Since \(H\mapsto D_H\) identifies \(R_2\) with \(\mathfrak{sl}_2\),
\[
 \boxed{\operatorname{rank}\mathcal L=3-\dim\mathfrak s(I).}     \tag{SL5}
\]

**Stabilizer classification.** For \(\min(a,b)\ge2\),
\[
 \boxed{\operatorname{rank}\mathcal L=
 \begin{cases}
 2,&I=(u^a,v^b)\text{ for independent linear coordinates }u,v,\\
 3,&\text{otherwise}.
 \end{cases}}                                                \tag{SL6}
\]
Equation labels can be exchanged to match their degrees.

Here is a direct proof. A nonzero traceless \(2\times2\) matrix over \(k\)
is either semisimple or nilpotent. A semisimple stabilizer is diagonal
in some coordinates \(u,v\). On every ordinary degree-\(n\) binary space
its eigenvalues are distinct, so an invariant homogeneous ideal is
monomial in those coordinates. A height-two monomial CI has two coprime
monomial minimal generators, necessarily pure powers.

A nonzero nilpotent stabilizer can be written \(u\partial_v\). On each
degree-\(n\) binary space it has a single Jordan block, whose invariant
subspaces are exactly its monomial flag. It would again make \(I\)
monomial, hence \(I=(u^a,v^b)\). But
\(u\partial_v(v^b)=buv^{b-1}\notin(u^a,v^b)\) when \(a,b\ge2\),
a contradiction. Finally the traceless stabilizer of \((u^a,v^b)\)
is exactly the diagonal line: applying an off-diagonal term to either
generator gives a monomial outside the ideal. This proves (SL6).
For classical context on stabilizers of monomial ideals, see
[Bellamy–Ginzburg, §4, Proposition 4.2](https://arxiv.org/html/1509.01674v1).
The response formula and the reduction from arbitrary binary CI ideals
to this exceptional locus are proved above, rather than attributed to
that proposition.

The scalar response of the distinguished product \(xy\) has a narrower
exceptional locus. Write
\[
 \Lambda(U,V)=\mathcal L(U,V)(xy),\qquad
 D_{xy}=x\partial_x-y\partial_y.
\]
The same duality argument, now for this fixed diagonal derivation, gives
\[
 \boxed{\Lambda=0
 \iff D_{xy}(I)\subset I
 \iff I=(x^r,y^s),\quad\{r,s\}=\{a,b\}.}                       \tag{SL7}
\]
Thus rank two allows powers of arbitrary independent linear forms;
vanishing of the particular \(xy\)-response requires the ambient axes.
These are statements about the central **ideal**, not its displayed
generators.

For a normalization check, take
\(f=x^a+cx^{a-1}y,\ g=y^b,\ c\ne0\), and \(U=0,V=y^{b-2}\).
Set \(A_y=k[t,y]/(y^b+ty^{b-2})\).
The algebra \(A_y[x]/(x^a+cx^{a-1}y)\) has relative trace
\(\operatorname{Tr}(x)=-cy\).
Multiplication by \(y^2\) on \(A_y\) has two diagonal entries \(-t\),
including when \(b=2\). Trace transitivity gives
\[
             \operatorname{Tr}(xy)=2ct,\qquad
             \Lambda(0,y^{b-2})=2c.                          \tag{SL8}
\]
In particular the scalar nonzero locus is nonempty dense open on the
resultant-open parameter space. Classification (SL7), rather than density,
identifies its exact complement.

## 3. The leading spectral–Jacobian test and its normalization

Put \(M_{ij}=F_iG_j-F_jG_i\) and
\[
                         \Delta=xyM_{xy}-2zwM_{zw}.
\]
The full translated-cycle hypothesis forces \(\Delta\in(F,G)\) by
[the spectral–Jacobian theorem](spectral_jacobian_first_jet_bridge.md#2-jacobian-identity-for-any-proper-translated-cycle-ci).
For any center, its first possible normal class satisfies
\[
 \boxed{\Delta\in(F,G)+I_L^3
 \iff\operatorname{Tr}(xy)=2zw\Theta.}                        \tag{SL9}
\]
Indeed a graded \(B\)-basis of \(E\) lifts one of \(A\), whose maximum
degree is \(d\). Every degree-\((a+b)\) element therefore lies in \(I_L^2E\),
and its order-two class is in \(A_d\otimes B_2\).
The central residue identifies \(A_d\) with \(k\), with normalized
generator \([J(f,g)]/(ab)\). The relative residue gives exactly
\[
 \mathcal R_{F,G}(xyM_{xy})=\operatorname{Tr}(xy),\qquad
 \mathcal R_{F,G}(M_{zw})=\operatorname{Res}_{f,g}(ps-qr)=\Theta.
\]
Thus no extra factor of \(ab\) enters (SL9).

If only (SL9) is imposed, every first layer can be repaired by second
layers whenever \(\Lambda\ne0\): choose \((U_*,V_*)\) with
\(\Lambda(U_*,V_*)=1\), and put
\[
 F_2=(2zw\Theta-Q_{xy})U_*,\qquad
 G_2=(2zw\Theta-Q_{xy})V_*.
\]
For an ambient pure-power center the second layers cannot change this
condition. The
[monomial-center odd-weight theorem](first_jet_source_compatibility.md)
then gives its first-jet restriction. This does not yet prevent choosing
other first layers that satisfy it, as the uniform theorem below shows.

## 4. Linear trace constraints and the translation-orthogonal space

The graded residue pairing makes
\[
 \mathcal V=A_{a-1}\oplus A_{b-1},\qquad
 \Omega((p,r),(q,s))=\operatorname{Res}_{f,g}(ps-qr)
\]
symplectic of dimension \(2\min(a,b)\). Put
\(t_x=(-f_x,-g_x)\), \(t_y=(-f_y,-g_y)\).
For \(v=(h,j)\), let \(\ell_x(v),\ell_y(v)\) be the first variations of
the traces of \(x,y\) under \((f,g)+\epsilon(h,j)\). Then
\[
 \ell_x(v)=\Omega(v,t_y),\qquad
 \ell_y(v)=-\Omega(v,t_x),\qquad
 \Omega(t_x,t_y)=ab.                                         \tag{SL10}
\]
For an actual-source proof, use
\(F=f(x,y-w)+zh(x,y-w)\), \(G=g(x,y-w)+zj(x,y-w)\).
Its first normal vectors are \(v,t_y\). In a transported basis its
multiplication matrices are \(X=X_0(z),Y=Y_0(z)+wI\), so
\(\operatorname{Tr}(dX\wedge dY)=\ell_x(v)\,dz\wedge dw\).
The [integral first-jet identity](../arithmetic/integral_first_jet_lifting.md#the-integral-source-identity)
identifies this with \(\Omega(v,t_y)\,dz\wedge dw\).
Translation by \(x-w\) instead gives \(X=X_0(z)+wI,Y=Y_0(z)\);
the wedge sign proves the second identity. The last is the residue
normalization \(\operatorname{Res}J=ab\).

The translation plane is therefore symplectic. Its orthogonal is the
common kernel of \(\ell_x,\ell_y\), is symplectic, and has dimension
\(2\min(a,b)-2\). For \(\min(a,b)\ge2\), choose
\(v_z=(p,r),v_w=(q,s)\) in this orthogonal with
\(\Omega(v_z,v_w)=\theta\) for any prescribed \(\theta\).
The resulting first jets have
\[
                    \operatorname{Tr}(x)=\operatorname{Tr}(y)=0,
                    \qquad \Theta=\theta.                   \tag{SL11}
\]
These trace vanishings are exact, since the linear traces have base
degree one. Second and higher layers cannot change them.

## 5. Uniform compatibility on every binary CI center

**Theorem.** Fix any ordered regular binary center \((f,g)\), with
\(a,b\ge5\), and any \(\theta\in k\).
There exist actual proper homogeneous \(F,G\in I_C\), with exactly this
central presentation, such that
\[
 \boxed{\begin{gathered}
 \Theta=\theta,\qquad
 \operatorname{Tr}(x)=\operatorname{Tr}(y)=
 \operatorname{Tr}(x^2)=\operatorname{Tr}(y^2)=0,\\
 \operatorname{Tr}(xy)=2zw\theta,\qquad
 \Delta\in(F,G)+I_L^3.
 \end{gathered}}                                             \tag{SL12}
\]

First suppose \(I\) is not generated by powers of independent linear
forms. Choose the first jets by (SL11).
Rank three in (SL6) makes the simultaneous second-layer response
surjective onto \(R_2^\vee\).
Tensoring with \(B_2\) lets us set the three quadratic traces to
\(0,2zw\theta,0\), independently, by changing only \(F_2,G_2\).
This preserves (SL11), and (SL9) gives the last condition.

For the remaining case, choose coordinates
\[
 u=\alpha x+\beta y,\quad v=\gamma x+\delta y,\quad
 \alpha\delta-\beta\gamma=1,\qquad I=(u^a,v^b),
\]
and normalize the central generators to \(u^a,v^b\).
Write \(\kappa=\alpha\delta+\beta\gamma\).
The desired quadratic trace values transform to
\[
 \operatorname{Tr}(u^2)=4\alpha\beta zw\theta,\quad
 \operatorname{Tr}(uv)=2\kappa zw\theta,\quad
 \operatorname{Tr}(v^2)=4\gamma\delta zw\theta.                  \tag{SL13}
\]
Thus the trace targets, as well as the center, are being transformed.

Choose the following first layers in the \(u,v\) coordinates:
\[
 \begin{gathered}
 q=r=0,\qquad p=u^{a-2}v+u^{a-3}v^2,\\
 s=A_0uv^{b-2}+B_0u^2v^{b-3},\\
 A_0=(5-2\kappa)\theta/2,\qquad
 B_0=(2\kappa-3)\theta/2.
 \end{gathered}                                              \tag{SL14}
\]
They have zero linear traces and
\(\Theta=A_0+B_0=\theta\).
The monomial-center odd-weight theorem gives
\[
 \operatorname{Tr}(uv)=(3A_0+5B_0)zw=2\kappa zw\theta.
\]
This is the single quadratic trace that the second layers cannot change.
Rank two controls the other two independently. Explicitly, responses
\(U=u^{a-2},V=0\) and \(U=0,V=v^{b-2}\) change only the respective
\(u^2,v^2\) traces, by \(-2b\) and \(-2a\).
They therefore repair the remaining targets in (SL13).
Transforming back gives the requested values in the original \(x,y\).

An \(SL_2\) change preserves \(\Theta\): equivalently,
\(\operatorname{Tr}(dU\wedge dV)=\operatorname{Tr}(dX\wedge dY)\).
A homogeneous invertible generator change also preserves it, since the
integral first-jet identity expresses it using the same quotient algebra.
Undo the central generator normalization to recover the specified
ordered presentation \((f,g)\). This constructs suitable first and second
jets; it does not claim arbitrary first jets are compatible at power centers.

Finally use the **existing**
[fixed-depth center-jet surjectivity theorem](chow_matched_equation_layers.md#a-fixed-depth-center-jet-limitation):
after relabeling coordinates, \(I_C(n)\to(S/I_L^N)_n\) is onto for
\(n\ge N+2\).
Take \(N=3\). Every prescribed two-jet above therefore lifts to actual
\(F,G\in I_C\) for \(a,b\ge5\).
Their regular center ensures properness and avoidance of \(L\).
Higher corrections cannot change any trace or residue in (SL12).
This completes the proof.

The local construction before the final lift already works for
\(a,b\ge3\); the bound five supplies the existing global jet surjectivity.
When \(4\mid ab\), taking \(\theta=ab/2\) fixes the required hypothetical
sole-support first residue. It also gives
\(\operatorname{Tr}(zw-xy)=abzw-2zw\theta=0\).
This does not impose the higher spectral-power residue or the full
sole-support Poisson membership.

For \(a,b\ge6\), the actual pairs can additionally be chosen with
normal integral carriers, each smooth along all of \(C\), and reduced
intersection, generically transverse along \(C\). To see this, vary a
constructed lift independently in
\[
 \bigl(F+(I_C\cap I_L^3)_a\bigr)
 \times\bigl(G+(I_C\cap I_L^3)_b\bigr).
\]
The [existing affine-coset Bertini argument](../equations/fixed_depth_determinant_incidence.md#5-the-controls-also-admit-normal-integral-carriers)
explicitly applies to every nonempty containing coset with nonzero binary
restriction in degree at least \(N+3\). Take \(N=3\).
It preserves the two-jets, hence every value in (SL12), while giving the
stated geometry. The marked component has multiplicity one and residual
degree \(ab-4\). Thus reducedness or normal integral carriers do not
repair the insufficiency of these tests. This claim does not impose the
large generic multiplicity required for sole support.

## 6. Full-support benchmark, an explicit residual control, and scope

The existing characteristic-zero
[exceptional quartic pencil](quartic_chow_pencils.md#properness-and-generic-cycle)
has full cycle \(2[C_{1,1}]+2[C_{1,-1}]\), with central forms
\[
 f=xy(\lambda x^2+y^2),\qquad
 g=\lambda x^4+x^2y^2+\lambda^{-1}y^4,\quad\lambda\ne0.
\]
Neither \(x^4\) nor \(y^4\) lies in their span: their zero odd part
would force the \(f\)-coefficient to vanish, while \(g\) retains a mixed
term. Thus full translated support need not have the ambient pure-power
center of (SL7). Its first normal layers vanish, so \(\Theta=0\).
This statement does not classify its stabilizer after all linear changes.

There is also a concrete sextic containing pair exhibiting the limitation
of all tests in (SL12). Put
\[
 Q=zw-xy,\qquad U=z^2y-x^3,\qquad V=y^3-xw^2,
\]
and take
\[
 \begin{aligned}
 F_c={}&x^2(x^4-z^3w)-zQ(x^3+x^2y)-c zwxU,\\
 G_c={}&y^2(y^4-zw^3)+c wQ(-3y^3+xy^2)-(c zw/3)yV.
 \end{aligned}                                              \tag{SL15}
\]
Both equations contain \(C\), their center is \((x^6,y^6)\), and direct
trace expansion gives
\[
 \Theta=2c,\quad
 \operatorname{Tr}(x)=\operatorname{Tr}(y)=
 \operatorname{Tr}(x^2)=\operatorname{Tr}(y^2)=0,\quad
 \operatorname{Tr}(xy)=4c zw.
\]
For the square traces, the first-layer contributions are \(12c zw,-4c zw\);
the added second layers \(c zwx^4,-c zwy^4/3\) contribute \(-12c zw,4c zw\).
At \(c=9\), this is the required sole-support value
\(\Theta=18=ab/2\), with \(\operatorname{Tr}(Q)=0\).
At \([1:1:1:1]\) the gradients for this value, in order \((z,x,y,w)\),
are \((-23,33,-7,-3)\), \((-19,21,13,-15)\).
They are independent, so \(C\) has multiplicity one and the residual
degree is \(36-4=32\).
Moreover
\[
 F_c|_{C_{u,v}}=(1-v)s^{18}t^6-(v-u)s^{17}t^7
              +c v(1-u)s^{16}t^8-u(v-u)s^{15}t^9.
\]
The distinct monomials force \(u=v=1\) if this is identically zero.
Thus the residual lies outside the translated family.

The [support verification](second_layer_source_compatibility.support/verify.py)
checks the explicit scalar-response witness and its balanced global
containing-pair controls with zero linear traces and repaired \(xy\)-trace.
It also independently checks every displayed linear/quadratic trace,
residue, gradient and translated restriction of the sextic at \(c=1,9\).
Those checks are not a computational proof of the general rank
classification or the uniform theorem.

The uniform theorem concerns a finite, precisely specified source regime.
It does not impose full \(\Delta\in(F,G)\), full
\(H(xy,zw)\in(F,G)\), or the rest of the translated-cycle conditions.
It therefore neither constructs a nonzero-moment translated CI nor
proves universal moment vanishing. Further progress must use source
compatibility beyond these complete linear/quadratic trace tests and
the leading spectral–Jacobian class.
