# Higher-order attachment in the quadric pencil

The common component can persist through several orders of quadric
motion. Its full attachment to the nearby endpoint intersections then
lives in a thick parameter neighborhood, not necessarily in the ordinary
limiting fiber. This account identifies that attachment for arbitrary
persistence and computes both endpoint schemes in the existing family
\((F,G^r)\), for every \(r\ge1\).

**Prior-work comparison.** The general tools are already established.
The [full thick attachment account](../residuals/residual_capacity_and_constructions.md#full-thick-attachment-and-the-marked-normal-nilpotent-contribution)
owns the canonical-ideal/genus relation, and
[clean cancellation](../torus_hilbert_boundary.md#clean-cancellation-and-residual-descent)
owns the special-ideal argument once a proper cancellation is available.
The [quadric graph](transverse_chow_quadric_graph_gluing.md#complete-corner-sections-and-the-explicit-logarithmic-lift)
already supplies the total intersection cycle and adjunction.
The [first-order specialization](quadric_common_component_specialization.md)
identifies the determinant and its properness condition. We apply these
tools to the full persistent vertical part of this prescribed pencil.
The additions are its all-order attachment interpretation and the exact
horizontal and attachment ideals in the power family below; the general
duality and saturation machinery are not new results.

**Independent proof review (November 30, 2026).** Reconstructed the
primary decomposition, formal-base adjunction, canonical-ideal sequence,
degree and thickness bounds, and the full power-family calculation.
The primary-source check verified the non-Gorenstein scope. No new
first-moment vanishing is asserted.

## Retain the entire persistent component

Work over an algebraically closed field of characteristic zero. Let
\(Y=V(F_a,G_b)\subset\mathbf P^3\) be an actual proper homogeneous
CI with entire translated-quartic cycle \(\sum_i n_i[C_i]\).
Fix a used smooth member of the homogeneous pencil
\(V(vxy-uzw)\). On its local chart let
\[
 \kappa=xy-q_0zw,\quad B=zw,\quad
 Q_\tau=V(\kappa-\tau B),\qquad R=k[[\tau]].
\]
Trivialize this smooth family as \(X=Q\times\operatorname{Spec}R\),
and let \(L\) denote its hyperplane class \((1,1)\). The restrictions
of the same surfaces define a pure Gorenstein CI curve
\[
                  \mathscr Z=V_X(F_\tau,G_\tau).
\]
With a fixed base dualizing frame \(d\tau\), adjunction gives
\[
 \omega_{\mathscr Z}\simeq\mathcal O_{\mathscr Z}(cL),
                         \qquad c=a+b-2.               \tag{H1}
\]
The shift is that of the quadric-family threefold, not the
\(a+b-4\) shift for a CI directly in \(\mathbf P^3\).

Group the isolated primary components of \(\mathscr Z\) into:

- \(V\), the full vertical part over \(\tau=0\), including every
  order of thickness in the pencil direction;
- \(\mathscr H\), the horizontal flat closure, whose ideal is
  \(\mathcal I_{\mathscr Z}:\tau^\infty\).

Unmixedness makes this partition canonical. Both parts are pure CM
curves, and
\[
 \mathcal I_{\mathscr Z}=\mathcal I_V\cap\mathcal I_{\mathscr H},
 \qquad T:=V\cap\mathscr H.                            \tag{H2}
\]
The horizontal part is finite flat over \(R\), supported at the two
constant endpoint sections, with rank \(ab\) at each. Its ordinary
special fiber \(\mathscr H_0\) therefore has length \(ab\) at each
endpoint. The attachment \(T\) is finite and supported there too,
but it need not be killed by \(\tau\). Write
\(T=T_0\amalg T_\infty\) for its two endpoint parts; the subscript
on \(T_0\) denotes \(p_0\), while that on \(\mathscr H_0\) denotes
the ordinary parameter-zero fiber.

Put \(m_q=\sum_{C_i\subset Q}n_i\). At a generic point of such a
quartic, \(B\) is invertible and the quadric graph identifies with
the ambient neighborhood. Hence the multiplicities of \(V\) are the
actual \(n_i\), and
\[
                         \deg_L[V]=4m_q.               \tag{H3}
\]
In general \(V\) is not a divisor on the reduced quadric. It is a
proper curve over a nilpotent thickening of the used pencil mark.

## The all-order attachment relation

The two primary groups are residual to each other in the Gorenstein
curve \(\mathscr Z\). Standard residual duality gives
\[
 \mathcal I_{\mathscr H}/\mathcal I_{\mathscr Z}
                    \simeq\omega_V(-cL).
\]
Restriction embeds this sheaf in \(\mathcal O_V\), because the
intersection of the two primary-group ideals is exactly
\(\mathcal I_{\mathscr Z}\). Its image is the actual ideal of \(T\):
\[
 \boxed{\quad
 0\longrightarrow\omega_V(-cL)
 \longrightarrow\mathcal O_V
 \longrightarrow\mathcal O_T\longrightarrow0.
 \quad}                                                \tag{H4}
\]
The injection is supplied by the actual CI, not chosen independently.
This is the existing canonical-ideal attachment construction in the
moving-quadric setting. The local duality identity is explicit in
[Franco–Kleiman–Lascu, Proposition 2.1 and the proof of Proposition 2.3](https://arxiv.org/pdf/math/0003075).
It applies after localization and completion; it requires \(V\) to
be CM, not Gorenstein. Accordingly, \(\omega_V\) need not be
invertible and \(T\) need not be a Cartier divisor on \(V\).

The vertical scheme is killed by a power of \(\tau\), so it is a
proper \(k\)-curve. Serre duality and its curve Hilbert polynomial give
\[
 \chi(\omega_V(-cL))=-\chi(\mathcal O_V(cL))
                  =-\chi(\mathcal O_V)-c\deg_L[V].
\]
Thus the inherited attachment/genus budget specializes to
\[
 \boxed{\ell(T_0)+\ell(T_\infty)
       =2\chi(\mathcal O_V)+4m_q(a+b-2).}              \tag{H5}
\]
This computes the total full attachment from the persistent scheme;
it does not assert equal endpoint lengths.

Let \(e\) be the least integer with \(\tau^e\mathcal O_V=0\).
It equals the largest generic normal persistence order: generically
\(\tau=\kappa/B\), and purity promotes generic annihilation to
annihilation on all of \(V\). There is a closed immersion
\[
                   T\subset\mathscr H\cap V(\tau^e).
\]
Finite flatness at the two endpoint sections therefore gives
\[
                         \boxed{\ell(T_j)\le eab
                           \quad(j=0,\infty).}         \tag{H6}
\]
The ordinary fiber bound \(ab\) need not hold for \(T_j\).
Only \(T\cap V(\tau)\) is necessarily a subscheme of
\(\mathscr H_0\). Its omitted normal layers are measured by
\(0\to\tau\mathcal O_T\to\mathcal O_T
\to\mathcal O_{T\cap V(\tau)}\to0\).

The successive cancellations can be read without choosing a pair of
representative rows. In \(\mathcal O_{\mathscr Z}\), set
\(K_j=\ker(\tau^j)=(\mathcal I_{\mathscr Z}:\tau^j)/\mathcal I_{\mathscr Z}\).
Multiplication by \(\tau^{j-1}\) identifies
\[
 K_j/K_{j-1}\simeq\ker(\tau)\cap\operatorname{im}(\tau^{j-1}).
\]
Here the equality denotes the image under the indicated map: an
element mapping to zero belongs to \(K_{j-1}\), and if
\(\tau^{j-1}x\) is killed by \(\tau\) then \(x\in K_j\).
At a generic vertical block the lengths of these layers count the
spectral Jordan blocks of size at least \(j\). Their sum gives the
generic length, while the first layer counts only the number of blocks.
This makes precise the difference between taking a first cancellation
and looking at the first nonzero result after higher orders. Saturating
the whole ideal gives the horizontal closure; the ranks of the generic
layers alone leave the actual finite attachment \(T\) to be determined.

When there is no persistence beyond first order, \(V=D\subset Q\).
Quadric adjunction turns (H4) into
\(\mathcal O_D(D-(a+b)L)\hookrightarrow\mathcal O_D\),
the ideal cut by the previous first-cancellation section \(\sigma\).
Thus (H4) retains the earlier attachment and extends it to the full
thick vertical scheme; it does not replace the old determinant by its
first nonzero Taylor coefficient without further justification.

## Exact cancellation through every order in the power family

Reuse the actual quartet
\[
 F=x^4-z^3w,\qquad G=y^4-zw^3,
\]
and take the actual pair \((F,G^r)\), of degrees \((4,4r)\),
for any \(r\ge1\). Its entire cycle is \(r\) times each of the
four quartics with carrier marks \(q^4=1\).

Near \(q=1\), use the parameter \(\delta=q^4-1\), which is
unramified there, and the same quadric coordinates as before:
\[
 [z:x:y:w]=[\alpha u:\beta u:q\alpha v:\beta v].
\]
Write
\[
 d=\beta^3u-\alpha^3v,\quad f=\beta u^3,
 \quad g=-\alpha v^3,\quad c_0=\alpha^4v^4.
\]
The exact restrictions are
\[
                  F_\delta=fd,\qquad
                  G_\delta=gd+\delta c_0.             \tag{H7}
\]
Multiplying the second actual equation by \(f\) gives
\[
              f(G_\delta)^r\equiv\delta^r f c_0^r
                           \pmod{fd}.                 \tag{H8}
\]
This retains the actual higher cancellation, rather than differentiating
the first-order formula. Parameter saturation therefore contains
\(\phi_r=fc_0^r\). In fact the full horizontal ideal is
\[
 \boxed{\mathcal I_{\mathscr H_r}
          =(fd,(gd+\delta c_0)^r,fc_0^r).}             \tag{H9}
\]

To prove equality, its proposed special ideal is
\(I_r=(fd,d^rg^r,fc_0^r)\). The existing clean-cancellation argument
applies since \(\phi_r\in(f,d^{r-1}g^r)\) and it cuts \(D=V(d)\)
properly. Thus
\[
 I_r:d=(f,d^{r-1}g^r),\qquad
 0\to\mathcal O_{W_r}(-D)\to\mathcal O_{V(I_r)}
       \to\mathcal O_{D\cap V(\phi_r)}\to0,
 \quad W_r=V(f,d^{r-1}g^r).                            \tag{H10}
\]
On \(D\), parametrized by
\(([\alpha:\beta],[u:v])=([\alpha:\beta],[\alpha^3:\beta^3])\),
\[
                  \phi_r=\alpha^{4r+9}\beta^{12r+1}.
\]
At \(p_0\), reducing by \(f\) gives residual order \(4r-1\).
At \(p_\infty\), intersection with \(d^{r-1}\) contributes
\(9(r-1)\), and with \(g^r\) contributes \(3r\).
Consequently the ordinary limiting endpoint budgets are

| Contribution | \(p_0\) | \(p_\infty\) |
| --- | ---: | ---: |
| \(D\cap V(\phi_r)\) | \(12r+1\) | \(4r+9\) |
| \(W_r\) | \(4r-1\) | \(12r-9\) |
| \(\mathscr H_{r,0}\) | \(16r\) | \(16r\) |

Their total length is \(32r\), the generic intersection length.
The proposed family contains the flat closure and has a finite special
fiber of this same length, so it has no parameter torsion. This proves
(H9), including the endpoint attachment, by the existing length argument.

## The full attachment is larger than the ordinary fiber

The persistent vertical scheme in this same family is
\[
 V_r=V(d,\delta^r)
       \simeq D\times\operatorname{Spec}k[\delta]/(\delta^r).
\]
Indeed it is pure, its ideal contains the actual intersection ideal,
and it agrees with the vertical primary part generically. Unmixedness
gives equality.
Using the full horizontal ideal (H9) gives
\[
 \boxed{T_r=V_r\cap\mathscr H_r=V(d,\delta^r,\phi_r),}
\]
and therefore
\[
 \boxed{\ell(T_{r,0})=r(12r+1),\qquad
        \ell(T_{r,\infty})=r(4r+9).}                  \tag{H11}
\]
For \(r=1\), these are the earlier lengths \(13,13\). For the
squared surface, \(r=2\), they are \(50,34\), even though the
ordinary limiting fiber has lengths \(32,32\). The attachment lies
in the second-order endpoint neighborhood. Its unequal lengths are
compatible with the equal fiber lengths.

Here \(\chi(\mathcal O_{V_r})=r\), \(\deg_L[V_r]=4r\), and the
adjunction coefficient is \(4r+2\). The general budget (H5) gives
\[
                  2r+4r(4r+2)=16r^2+10r,
\]
exactly the sum in (H11). The difference is \(8r(r-1)\).
This family therefore gives an actual all-order endpoint relation
without imposing endpoint symmetry or first-order properness.
Its first moment is zero, since its cycle is \(r\) times the quartet
\(q^4=1\). Thus balance of the carrier quadrics does not mean equality
of these two full attachment lengths.

## What this settles geometrically

The two surfaces force a full attachment ideal between the persistent
vertical curve and the endpoint families. It is supported at the same
two endpoints to every order, obeys the inherited adjunction budget,
and fits inside the endpoint neighborhood determined by its persistence
order. The power family computes the actual horizontal limit and both
attachment lengths, showing why an ordinary-fiber count misses part
of the geometry.

The general genus identity is bookkeeping for that attachment, not a
new vanishing mechanism. The full scheme and its actual canonical-ideal
embedding carry the geometric content. No equality of endpoint
attachments, split normal filtration for an arbitrary \(V\), or
universal first-moment cancellation is inferred. The appropriate
all-order object is now identified; evaluating its detailed geometry
for more general pairs remains distinct from repeating saturation or
the already-known residue calculation.

The [position comparison](quadric_attachment_positions.md) now tests
these local full attachments directly: a relative pair on the smooth
pencil allows an arbitrary quartic spectrum while keeping endpoint
ideals \((t^{13},(q-q_i)^{n_i})\). Requiring its second section to
come from one ambient quartic forces the missing cubic coefficient.
That forcing is the existing fixed-carrier descent theorem; the new
comparison distinguishes it from the local attachment conditions.
The source-dependent global horizontal family still varies with the
spectrum, so the comparison makes no contrary assertion about what
the full diagram of an arbitrary actual CI might force.

The general attachment argument uses the Gorenstein union and its CM
primary parts, not an eigen-equation or a split thickening. The explicit
power family has a split vertical scheme by its proved equations;
that property is not imposed on general pairs. Its chosen parameter
\(\delta=q^4-1\) uses the invertibility of four.
