# Endpoint attachments and positions in the quadric pencil

The full endpoint attachment types do not, by themselves, center the
used quadrics. In the fixed-quartic-carrier case, centering is forced
because the same ambient mate must give a section on the whole carrier:
the coefficient measuring the mean position multiplies a section that
does not descend to that carrier. This explains the necessary implication
in an already proved class. The comparison below separates that global
condition from the local attachments, including their nilpotent structure.

**Prior work and contribution.** The
[fixed-carrier coefficient theorem](fixed_carrier_chow_arrangements.md#exact-realization-by-a-mate-on-x)
already proves the vanishing used here, in every mate degree and with
repetitions. The [boundary-modulus account](spectral_boundary_modulus.md)
already identifies the first moment with a first boundary jet, and
explains why an ordinary divisor or norm relation does not kill it.
The new comparison is an explicit family on the smooth quadric pencil
with arbitrary spectral positions and computable full attachments.
The [higher-order account](quadric_higher_order_attachment.md) supplies
the saturation and attachment method. No larger CI class is proved balanced.

**Independent review (November 30, 2026).** Proof reconstruction checked
the section degrees, endpoint intersection lengths, vertical and horizontal
ideals, full nilpotent attachment, and ambient monomial restriction.
The scope review checked the distinction between local attachment types
and the global family, which still depends on the spectral positions.

## Why one actual carrier equation forces the first coefficient

Work over an algebraically closed field of characteristic zero, in
coordinates \([z:x:y:w]\). Retain the homogeneous pencil
\(Q_{[u:v]}=V(vxy-uzw)\) and spectral form
\[
 \mathcal H(A,B)=\prod_i(v_iA-u_iB)^{n_i},\qquad
 A=xy,\quad B=zw.
\]
On the smooth interior use \(q_i=u_i/v_i\) and normalize the leading
coefficient to write \(p(q)=\prod_i(q-q_i)^{n_i}\).
Thus \(M_1=-[q^{N-1}]p=\sum_i n_iq_i\), where \(N=\sum n_i\);
globally the condition is \(h_1=0\) in \(\mathcal H\).

Suppose one **actual generator** is \(F=x^4-z^3w\), and the other
has degree \(N\), with entire cycle on
\[
 C_q=[s^4:s^3t:qst^3:t^4]\subset Q_{[q:1]}.
\]
The existing fixed-carrier proof, after reversing coordinates, uses
the finite normalization
\[
 \mathbf P(1,1,4)\longrightarrow V(F),\qquad
 [s:t:Y]\longmapsto[s^4:s^3t:Y:t^4].
\]
Its image coordinate ring is \(R[Y]\), where
\(R=k[s^4,s^3t,t^4]\); put \(h=st^3\).
Here \(Y\) has weight four. Entire-cycle support forces the pullback
of the mate, up to a nonzero scalar, to be
\[
 \prod_i(Y-q_i h)^{n_i}
   =Y^N-M_1Y^{N-1}h+\cdots.                         \tag{P1}
\]
This is the necessity argument of the cited theorem: the normalization
is finite and an isomorphism on the dense torus, so there are exactly
these divisors with exactly these multiplicities and no extra factor.

But \(h\notin R\). The degree-four part of \(R\) is spanned by
\(s^4,s^3t,t^4\), and misses \(st^3\). Membership in \(R[Y]\)
is coefficientwise in \(Y\); higher powers of \(h\) cannot correct
the coefficient of \(Y^{N-1}\). Therefore \(M_1=0\).
Geometrically, the positions specify sections \(Y=q_i h\) on the
normalization. Their weighted union can be the restriction of the same
ambient mate only if this first longitudinal coefficient descends.
This proves the necessary scalar condition without needing the converse
or a reconstruction of the mate.

The actual-generator hypothesis is where this explanation currently
gets its force. Having the reduced support on \(F=0\) does not imply
\(F\) belongs to an arbitrary nonreduced CI ideal.

## A position test retaining the full interior attachment schemes

To see what the attachments themselves impose, take any monic quartic
\(p(q)\) with \(p(0)\ne0\), including repeated roots. Work on the
smooth family
\[
 X=\mathbf P^1_{[\alpha:\beta]}\times
   \mathbf P^1_{[u:v]}\times\mathbf G_{m,q},\qquad
 [z:x:y:w]=[\alpha u:\beta u:q\alpha v:\beta v].
\]
This identifies each fiber with its actual smooth quadric. Set
\[
 d=\beta^3u-\alpha^3v,\quad f=\beta u^3,\quad
 c=\alpha^4v^4,\quad e=\alpha\beta^3uv^3,\quad h_p=p-q^4.
\]
The divisor \(D=V(d)\) has type \((3,1)\), or \((1,3)\) after
interchanging the rulings. Define two relative \((4,4)\) sections
\[
 \mathcal F=fd,\qquad
 \mathcal G_p=h_p\alpha v^3d+p c=q^4c+h_p e.          \tag{P2}
\]
The first is the pullback of the fixed \(F=x^4-z^3w\).
The second is generally a relative section, **not** the pullback of
an ambient homogeneous quartic. This is a comparison family in \(X\),
not an unbalanced ambient CI example.

For \(p(q)\ne0\), the intersection is supported at the two endpoints
with length sixteen at each. Indeed the components of
\(\mathcal F=\beta u^3d\) contribute as follows:

| Component | Restriction of \(\mathcal G_p\) | \(p_0\) | \(p_\infty\) |
| --- | --- | ---: | ---: |
| \(\beta=0\) | \(q^4c\) | 4 | 0 |
| \(u=0\), multiplicity three | \(q^4c\) | 0 | 12 |
| \(D\) | \(p(q)c\) | 12 | 4 |

Here \(D\) is parametrized by
\(([\alpha:\beta],[u:v])=([s:t],[s^3:t^3])\), with endpoints
\(t=0\) and \(s=0\). These restrictions also exclude any other
intersection support.

Let \(q_i\) be a root of multiplicity \(n_i\), and work over its
completed base neighborhood. Since \(q_i\ne0\), the value
\(h_p(q_i)=-q_i^4\) is a unit. The full vertical primary part and
horizontal flat closure are
\[
 I_{V_i}=(d,(q-q_i)^{n_i}),\qquad
 I_{\mathscr H}=(fd,\mathcal G_p,fc).                 \tag{P3}
\]
For the first assertion, the displayed vertical scheme is pure, its ideal
contains the intersection ideal, and it agrees with the vertical part generically;
primary contraction gives equality. For the second, the identity
\(f\mathcal G_p\equiv pfc\pmod{fd}\) puts \(fc\) in the parameter
saturation. At the special fiber put \(g_i=-q_i^4\alpha v^3\).
The ideal \((df,dg_i,fc)\) has colon by \(d\) equal to \((f,g_i)\).
Its residual contribution is length three at each endpoint, while
\(fc|_D=s^{13}t^{13}\) contributes thirteen at each.
Its total length is therefore thirty-two, the generic length. The
proposed finite family has no parameter torsion by this equality of
special length and generic rank, proving the saturation formula.

Consequently the **full** attachment is
\[
 \boxed{I_{T_i}=(d,(q-q_i)^{n_i},fc),\qquad
        \ell(T_{i,0})=\ell(T_{i,\infty})=13n_i.}      \tag{P4}
\]
Its completed endpoint rings are
\(k[[t,\tau]]/(t^{13},\tau^{n_i})\) and
\(k[[s,\tau]]/(s^{13},\tau^{n_i})\), with \(\tau=q-q_i\).
Thus this comparison retains the nilpotent persistence and attachment,
not just their lengths. Every nonzero quartic root configuration is
allowed, with these same local types at the marked fibers. The global
horizontal family \(\mathscr H\) still varies with \(p\).

## The ambient source imposes the positional relation

Write \(p=q^4+p_3q^3+p_2q^2+p_1q+p_0\). On \(D_q=C_q\),
\(\mathcal G_p=p(q)s^4t^{12}\). An ambient degree-four monomial
restricts by
\[
 z^i x^j y^k w^\ell
 \longmapsto q^k s^{4i+3j+k}t^{j+3k+4\ell},
 \qquad i+j+k+\ell=4.
\]
There are only three monomials with longitudinal exponents \((4,12)\):
\[
 y^4\mapsto q^4s^4t^{12},\quad
 xyw^2\mapsto qs^4t^{12},\quad zw^3\mapsto s^4t^{12}. \tag{P5}
\]
Therefore restriction from an actual ambient quartic, even modulo
\(F\), forces \(p_3=p_2=0\), in particular
\[
                    \sum_i n_iq_i=-p_3=0.           \tag{P6}
\]
For \(p=q^4+aq+b\), the ambient mate
\(G=y^4+a xyw^2+b zw^3\) pulls back to (P2) exactly.
This is the degree-four case of the known descent argument (P1).

There is also a concrete boundary-jet reading. With \(\zeta=1/q\),
\[
 q^{-4}\mathcal G_p
   =c+(p_3\zeta+p_2\zeta^2+p_1\zeta^3+p_0\zeta^4)e. \tag{P7}
\]
All comparison sections have the same normalized value \(c\) at the
product-model boundary, while the first derivative is \(-M_1e\).
Actual ambient restriction kills that term. The smooth-family product
compactification used for this expression is not identified with the
actual quadric graph at its singular members.

The comparison explains the roles of the two conditions. The interior
attachment schemes (P4) allow arbitrary positions; extension from the
fixed ambient pair gives (P5) and hence the first-moment cancellation
in this covered family. Local attachment, its genus budget and ordinary
gluing are therefore insufficient on their own. This does not show that
the full source-dependent attachment diagram of an arbitrary actual CI
cannot prove UM1. What remains unproved is that an arbitrary such pair
forces the analogous first-coefficient cancellation without the fixed
quartic as an actual generator. The comparison adds a concrete geometric
explanation, not a new residue criterion or a requirement to classify
or reconstruct all realizations.

The [residual-quadric Cartier comparison](quadric_residual_cartier_geometry.md)
now isolates the first coefficient on a finite partial normalization of
the fixed quartic. For any arrangement its weighted spectral
representatives form an effective Cartier subscheme there exactly when
\(M_1=0\). An explicit actual CI shows why full descent to the original
quartic would impose too much. The comparison retains both actual
equations through a finite graph correspondence, but the implication
from that source to first-order effective Cartier descent remains open.
