# Common cusp quotient, conductor specialization and endpoint extension

Companion to [realization and periods](realization-and-periods.md).
Retrospective of the December 1 conversation; new calculations have not
received independent review. The purpose is to preserve understanding and
the reasons for stopping, not to create a new established UM1 argument.

## 1. A common partial normalization of the opposite carrier curves

For the carrier \(v=1+\beta u\), put \(t=v/u=1/q\) and \(b=1/u=t-\beta\).
The opposite endpoint image is
\[
(\alpha,\beta_-)= (t^2(t-\beta),t^3(t-\beta)).
\]
Its affine ring is contained in the spectral cusp ring:
\[
 R_\beta=k[t^2(t-\beta),t^3(t-\beta)]\subset
 k[t^2,t^3]\subset k[t].
\]
The projective closure is a rational plane quartic, smooth at the point
over \(t=\infty\) (the ratio of the two nonconstant coordinates is
\(1/t\) there). The normalization maps finitely and birationally,
and factors through the projective ordinary cusp \(E\).
At \(\beta\ne0\) the points \(0,\beta\) are identified: a cusp branch
at 0 and a smooth branch at \(\beta\) with distinct tangents, meeting
with multiplicity two. The total delta invariant is three (one
from the cusp, two from the intersection), exhausting the plane
quartic genus. The generalized Jacobian is an extension of
\(\mathbb G_m\) by a two-dimensional unipotent group, split as an
algebraic group in characteristic zero over the algebraically closed
field. At \(\beta=0\), the ring is \(k[t^3,t^4]\), with gaps \(1,2,5\)
and additive Picard group of dimension three. Pullback along the finite
birational morphism \(E\to\Gamma_\beta\) induces a surjection
\[
 \operatorname{Pic}^0(\Gamma_\beta)\twoheadrightarrow
 \operatorname{Pic}^0(E)\simeq\mathbb G_a.
\]
This is a common quotient of actual carrier-dependent singular curves,
not just a numerical analogy. The [second-pass audit](relative-conductor-realization-audit.md)
identifies its full relative conductor algebra and the actual invariant mate
realization chart, including scheme-theoretic ramification. It does not apply to arbitrary non-invariant
carrier curves without a new map.

For a divisor supported away from the singularities and normalized at
the reference point \(q=0\), \(\log h_D(t)=-\sum_{j\ge1}M_jt^j/j\).
At the monomial cusp the gap coefficients of this logarithm give
\((-M_1,-M_2/2,-M_5/5)\); the first survives the common quotient.
The local log argument uses characteristic zero and the finite
conductor quotient. For general beta, require the divisor avoid
all preimages of the singular point (including \(t=\beta\)).
These are carrier-dependent class coordinates, not universally
vanishing moments. Realization ramification measures variation
of a carrier-dependent linear system; no equality with conductor
length or gap count was proved.

## 2. Multiple sheets and the common surface with modulus

For a finite map \(p:\widetilde\Gamma\to\mathbf P^1_q\) of normalized
proper carrier curves, generalized Jacobian norm gives a pushforward
\(J(\widetilde\Gamma,2p^*\infty)\to J(\mathbf P^1,2\infty)\).
The pullback \(2p^*\infty\) suffices for the modulus norm. In
characteristic zero, the additive target already factors through
the smaller modulus \(\sum_{P\mid\infty}(e_P+1)[P]\), where
\(e_P=\operatorname{ord}_P(1/q)\). Indeed, if \(f\) is one modulo
\(\mathfrak m_P^{e_P+1}\), the differential \(q\,d\log f\) has
zero residue at \(P\). Global residue reciprocity then makes the
additive coordinate of \(p_*\operatorname{div}f\) zero. An ordinary
principal divisor can have nonzero additive pushforward. See the
[carrier reciprocity calculation](endpoint-framing-and-crossed-carrier.md#5-carrier-reciprocity-and-mixed-boundary-residue)
and [boundary modulus](../../arguments/torus/spectral_boundary_modulus.md).
The geometric identity on the parameter chart is
\[
 (t,b)\mapsto(t^2b,t^3b).
\]
For regular \(b\) this contracts the doubled boundary \(t^2=0\)
to the origin of the opposite plane. It need not do so on
the \(b=\infty\) chart; do not assert a global regular map
from the whole product compactification.

On \(S=\mathbf P^1_q\times\mathbf P^1_b\) with
\(\mathfrak D=2(\{\infty\}\times\mathbf P^1_b)\),
\(\mathrm{CH}_0(S\mid\mathfrak D)^0\simeq
J(\mathbf P^1,2\infty)(k)\simeq k^+\).
Proof: a constant section of the projection splits pushforward;
every point off the modulus can be moved to that section along its
rational fiber by a principal-divisor relation disjoint from the
modulus. This is the same fiber-reduction mechanism already applied
to the resolved conic pencil in [cuspidal periods and relative classes](../../literature/cuspidal_periods_relative_classes.md).
Classical modulus references: Binda–Krishna,
[Zero Cycles with Modulus and Zero Cycles on Singular Varieties](https://arxiv.org/abs/1512.04847).

For invariant pairs, write the two endpoint systems as \(f(u,v)\)
and \(g(\alpha,\beta_-)\), with nonzero constant terms; these are
actual eigenforms of weights \(a,3b_{\rm deg}\) in the notation
of the established [moment theorem](../../arguments/torus/chow_arrangement_moments.md).
Clearing denominators in \(f(1/b,t/b)\) makes \(b\) integral over
\(k[t]\) because the highest \(b\)-coefficient is \(f(0,0)\ne0\).
On each normalized carrier component the mate
\(g(t^2b,t^3b)/g(0,0)\) is 1 modulo \(t^2\). At finite \(t\), a
point with \(b=0\) is not a mate zero; at \(t=0\) the mate is a unit.
All zeros in the spectral torus are actual intersection marks,
with lengths counted by Cartier intersection, including factor
multiplicities of the carrier. Possible other divisor contributions
lie over \(t=\infty\), i.e. the distinguished reference \(q=0\).
The modulus norm proves \(M_1=0\) on this invariant scope, recovering
an established result geometrically. The previous conversation did
not establish the corresponding source trivialization for arbitrary
homogeneous equations. Longitudinal dependence is the material issue.

## 3. Degenerating the longitudinal transition and the embedded point

Use the longitudinal parameters \(r=x/z,\ r^-=y/w\) on a
translated branch. They satisfy \(rr^-=q=1/t\).
The homogeneous graph is \(tR_1R_1^-=R_0R_0^-\). Near the node
at \(t=0\), put \(a'=1/r,c'=1/r^-\), so \(a'c'=t\).
For fixed \(b\ne0\) the two projective expressions
\[
[b:br:r^3:tr^4],\qquad
[t^3b(r^-)^4:t^2b(r^-)^3:r^-:1]
\]
agree, with common chart \([b(a')^3:b(a')^2:1:c']\).
At \(t=0\) the reduced image is a cuspidal plane cubic in \(w=0\)
and the line \(z=x=0\), meeting at \(e_2=[0:0:1:0]\).
Their reduced arithmetic genus is one, whereas the generic smooth
quartic has genus zero. The flat family has an embedded length-one
point compensating at \(e_2\).

For fixed nonzero \(b\), the local image ring and its normalization are
\[
 R=k[(a')^2,(a')^3,c',a'c']\subset N=k[a',c'],\quad t=a'c'.
\]
Here \(N/R=k\cdot[a']\) is the one-dimensional vector space spanned by the
class of \(a'\); the conductor is
\(((a')^2,c')N\). Thus \(N/\mathfrak c=k[a']/(a')^2\),
\(R/\mathfrak c=k\), and specialization of \(0\to R\to N\to
N/R\to0\) gives
\[
0\to N/R\xrightarrow{\partial}R/tR\to N/tN\to N/R\to0,
\qquad \partial([a'])=[ta']=[(a')^2c'].
\]
This last class survives in \(R/tR\), is square-zero and killed by
\((a')^2,(a')^3,c'\). The image of \(R/tR\) in \(N/tN\)
is the reduced union ring, not the entire normalized nodal ring.
Both total rings are flat over \(k[t]\); the exact sequence is the
elementary Tor calculation. See Greuel–Pfister,
[The Delta Invariant and Simultaneous Normalization for Families
of Isolated Non-Normal Singularities](https://arxiv.org/abs/2107.07012)
for the general nonreduced-fiber context, not an invocation of
simultaneous normalization of the actual CI.

For any ambient homogeneous \(F\), the opposite expression
\(F(t^3b(r^-)^4,t^2b(r^-)^3,r^-,1)\) is stationary modulo \(t^2\)
at fixed \(r^-\), whereas the cubic expression
\(F(b,br,r^3,tr^4)\) may have a linear term.
Thus contraction at the line does not imply global descent.

Under the common ambient scaling \(w\mapsto\lambda w\),
the branch parameter becomes \(t=\lambda/q_i\). The connecting
map using \(\lambda\) is \(q_i[(a')^2c']\).
The two fixed rational frames on the ambient chart are
\[
 h=\frac{x^2}{zy}=ba',\qquad
 e=\frac{xw}{y^2}=b(a')^2c',\qquad
 \lambda h=q_i e .
\]
The final identity follows from \(\lambda xy=q_i zw\).
Taking one missing and one embedded direction per branch with
cycle multiplicities gives the framed spectral operator with trace
\(M_1\). This is a comparison of two framed spaces, not a
frame-free trace of a connecting homomorphism between unrelated
vector spaces. Nor is the weighted direct sum the defect module
of the entire arrangement. A zero-dimensional embedded point alone
does not give a new Picard class: its nilpotent ideal has no higher
cohomology.

## 4. Actual nonreduced finite modification and its complementary module

The following refinement retains the generic Artinian structure.
On \(y=1\) in the actual scaling degeneration put
\[
 Q=\lambda x/(zw),\quad b=x^3/z^2,\quad h=x^2/z.
\]
The coordinate denominators are units on the punctured scaling
family in this chart (the two shared endpoints have \(y=0\)).
The identities in the actual algebra are
\[
 h^2=bx,\quad h^3=b^2z,\quad hw=b\lambda/Q.
\]
Both \(b,Q\) and their inverses have constant nonzero reduced branch
values, hence satisfy monic constant-coefficient annihilators after
allowing nilpotent powers. Adjoining them and \(h\) is finite.
Use the original unscaled generic algebra over \(k(h)\), of rank \(m\)
since \(h\) has degree one on each reduced branch. Set
\(K=k[b^{\pm1},Q^{\pm1}]\) inside it and
\(\mathcal B=K[h]\). This is finite torsion-free, free of rank \(m\)
over \(k[h]\), with the generic algebra recovered after inverting
\(h\) (the coordinate identities recover the ambient coordinates).
For the scaling family \(w\) is an independent variable in this
model, with \(\lambda=Qhw/b\). Define the intermediate finite rings
\[
 R'=K[h^2,h^3,w,hw],\qquad N'=\mathcal B[w].
\]
They are chosen modifications, not an assertion that either is
the actual ambient flat-limit algebra or its normalization.
Their quotient is
\[
 \mathcal D=N'/R'=\mathcal B/(K+h^2\mathcal B),
\]
as a module; all positive \(w\)-degree classes vanish.
For \(E=\mathcal B/h\mathcal B\) the map
\(E\to\mathcal D,\ [e]\mapsto[he]\) is surjective because
\(\mathcal B=K+hK+h^2\mathcal B\).
Its kernel \(L=\{[e]:he\in K+h^2\mathcal B\}\) yields a
\(Q\)-linear exact sequence and
\[
 \operatorname{Tr}_E(Q)=M_1=
 \operatorname{Tr}_{\mathcal D}(Q)+\operatorname{Tr}_L(Q).
\]
The first equality follows from constant generic characteristic
polynomial and finite freeness. Since \(\lambda\mathcal D=0\),
specialization injects \(\mathcal D\) into \(R'/\lambda R'\) by
multiplication by \(\lambda\), with \(\partial([h])=[Qxw]\).
It also has \(\mathcal D\) as cokernel of the map to
\(N'/\lambda N'\). These are exact marked-module comparisons,
not a vanishing statement.

### Actual control: the complement can be nonzero

For binomial quartics \(F=x^4-z^3w,\ G=y^4-zw^3\), consider
\((F^3+z^7xG,G^2)\), proper of degrees (12,8), with each of
the four roots of \(Q^4=1\) of cycle length six.
In the unscaled \(y=1\) chart let
\(f=b-Q^{-1},g=1-b/Q^3\). The actual equations are equivalent
after inverting \(h\) to \(g=-hf^3,f^6=0\).
Indeed \(F=h^8f/b^5,\ z^7x=h^{23}/b^{15}\), and \(G=g\).
Since the four roots of \(Q^4=1\) are simple, solving
\(b=f+Q^{-1}\), \(g=1-b/Q^3\) gives in each block
\(\mathcal B\simeq k[h,f]/(f^6)\); the root is a finite nilpotent
expansion in \(f,g\). In that block \(K\) is generated by \(f\)
and \(g=-hf^3\), so \(L\) is spanned by \(f^3,f^4,f^5\) and
\(\mathcal D\) by the classes of \(h,hf,hf^2\).
The dimensions are \(24=12+12\) across the four blocks.
Thus actual CI does not imply \(L=0\). Both traces cancel in
this control because the cycle is balanced; this is not a
general proof of cancellation.

## 5. Why duality and the alternating pairing do not supply cancellation

Ordinary Artinian CI residue duality makes multiplication
self-adjoint, so dual modules have equal, not opposite, traces.
The sign of cohomological degree in a complex is not spectral
negation. No negation symmetry is forced by Gorensteinness;
a centered cubic spectrum need not be negation-symmetric.

For the above intermediate modification, \(N'\) is finite free
over \(S_0=k[h^2,w]\) and \(\mathcal D\) has finite length at the origin.
The exact sequence gives
\(\operatorname{Hom}_{S_0}(R',S_0)\simeq\operatorname{Hom}_{S_0}(N',S_0)\),
\(\operatorname{Ext}^1_{S_0}(R',S_0)\simeq
\operatorname{Ext}^2_{S_0}(\mathcal D,S_0)\).
Local duality identifies the latter with the vector-space dual
after a canonical-module framing. The induced \(Q\)-action
again has the same trace. This identifies the non-CM defect
and explains its embedded specialization, but no constraint on
\(M_1\) follows. The original Koszul resolution cannot simply
be transferred to \(R'\).

The alternating form is already understood in
[Hilbert symplectic geometry](../../arguments/torus/chow_hilbert_symplectic_form.md).
On each reduced translated branch, or its affine cone away from
coordinate divisors,
\[
 \vartheta=x\,dy-y\,dx=\tfrac{q_i}{2}(z\,dw-w\,dz)
\]
by the degree-four monomial relations. The weighted trace over
the degree-four projection gives
\(\operatorname{Tr}\vartheta=2M_1(z\,dw-w\,dz)\).
Differentiating and dividing by two yields the known symplectic
pullback \(2M_1\,dz\wedge dw\). The calculation uses weighted
reduced branches; the actual nonreduced Hilbert identity is the
separately established theorem. Projectively the trace is a section
of \(\Omega^1_{\mathbf P^1}(2)\simeq O\), so regularity allows a
nonzero constant. Dividing by \(zw\) gives
\(2M_1d\log(w/z)\), with opposite endpoint residues.
Global reciprocity only cancels them. See the already-reviewed
[quadric pencil residue comparison](../../arguments/torus/quadric_pencil_endpoint_residues.md).
No new implication from the alternating pairing was found.
