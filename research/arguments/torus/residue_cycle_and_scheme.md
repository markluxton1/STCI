# What the residue remembers about the cycle and the scheme

**Independent review (2026-11-23):** correctness reconstructed the cycle
identity, computation rule, generic local algebras, flat family, weighted
radicals and colon corollary, and the constant-pairing local model. Separate
algebraic-geometry and generalizations reviews checked the conceptual
distinctions and characteristic scopes. Editorial, primary-literature and
research-picture reviews covered explanation, inherited machinery and
integration; the bare-pairing ambiguity identified in review was corrected.
The characteristic-different-from-two formula below combines the reviewed
integral matrix/residue identity with the reviewed simultaneous-triangularization
argument. The square/curvilinear comparison uses an existing source construction;
the comparison distinguishes its generic local algebras. No universal
first-moment vanishing or unrestricted STCI exclusion is asserted.

## 1. The exact answer depends on whether the cycle is reduced

Write \((z,x,y,w)=(x_0,x_1,x_2,x_3)\), and let
\(Y=V(F_a,G_b)\subset\mathbf P^3\) be an actual proper homogeneous CI
whose **whole** fundamental cycle is
\[
 [Y]=\sum_i n_i[C_{u_i,v_i}],\qquad
 C_{u,v}=[s^4:s^3t:u st^3:v t^4],\quad u,v\ne0.
\]
Distinct parameter pairs are combined, and \(n_i\) are positive integers.
The line \(L=V(z,w)\) misses this entire support. Set
\[
 F=f_0(x,y)+zp(x,y)+wq(x,y)\pmod{(z,w)^2},\qquad
 G=g_0(x,y)+zr(x,y)+ws(x,y)\pmod{(z,w)^2},
\]
and use the ordered residue orientation \(dx\wedge dy\). The scalar is
\[
 \Theta(F,G)=\operatorname{Res}_{f_0,g_0}(ps-qr),\qquad
 M_1=\sum_i n_i u_i/v_i.
\]
Over an algebraically closed field of characteristic different from two,
\[
                         \boxed{\Theta(F,G)=2M_1.}             \tag{CS1}
\]
The characteristic-zero statement is the
[first-jet bridge](spectral_jacobian_first_jet_bridge.md#4-the-first-moment-is-a-perfect-residue-pairing-of-first-jets).
Section 2 proves the wider characteristic scope without invoking the
characteristic-zero Jacobian/socle argument.

If every \(n_i=1\), then \(\Theta=M_1=0\). A CI is Cohen–Macaulay
and has no embedded associated primes; its generic local rings now have
length one, so it is reduced. Its ideal is therefore the intersection of
the reduced translated-curve ideals, and is preserved by
\(\tau(z,w,x,y)=(z,w,-x,-y)\). The
[sign-invariant finite-flat theorem](chow_acm_parity_vanishing.md#1-the-finite-flat-sign-symmetry-theorem)
gives \(M_1=0\), and (CS1) gives \(\Theta=0\).

For arbitrary \(n_i\), the cycle alone does not supply that scheme symmetry.
In characteristic zero, whether every such actual CI has \(\Theta=0\)
is precisely the unresolved universal first-moment question. There is no
counterexample with nonzero \(\Theta\) and the stated whole-cycle condition
in the established results. Proper pairs merely containing one translated
curve do have nonzero-residue controls, but their residual cycles do not
satisfy this condition. Sign-invariant ideals and one actual sign-eigen
generator give additional repeated-cycle coverage; see the
[actual-source norm argument](sign_symmetry_and_actual_sources.md#1-one-sign-eigen-equation-is-sufficient).

For sole support, \([Y]=m[C_{u,v}]\), (CS1) instead requires
\(\Theta=2m u/v\). This is nonzero in characteristic zero, or whenever
the characteristic does not divide \(m\). In odd characteristic the
integer multiplicities in (CS1) are interpreted in the field.

## 2. Why the formula survives repeated structure and odd characteristic

Put \(B=k[z,w]\). The CI quotient \(E=k[z,w,x,y]/(F,G)\) is finite
graded free over \(B\). Finiteness follows from the disjoint center;
Cohen–Macaulayness makes \(z,w\) a regular sequence, and homogeneous
basis lifting proves freeness. Let \(X,Y\) be multiplication by \(x,y\)
in a \(B\)-basis. The reviewed
[integral first-jet identity](../arithmetic/integral_first_jet_lifting.md#the-integral-source-identity)
is valid after arbitrary base change, hence in the present field:
\[
 \operatorname{Tr}(dX\wedge dY)=\Theta(F,G)\,dz\wedge dw.        \tag{CS2}
\]
Differentiation holds the equation coefficients fixed.

Here is the cycle calculation, including its nilpotent justification.
The one-form \(\lambda=\operatorname{Tr}(X\,dY)\) is unchanged by a
parameter-dependent basis change. For \(X'=P^{-1}XP\),
\(Y'=P^{-1}YP\), and \(A=dP\,P^{-1}\),
\[
 \operatorname{Tr}(X'\,dY')
 =\operatorname{Tr}(X(dY+[Y,A]))
 =\lambda+\operatorname{Tr}([X,Y]A)=\lambda.                   \tag{CS3}
\]
Thus \(d\lambda=\operatorname{Tr}(dX\wedge dY)\) is also unchanged.

Over \(K=k(z,w)\), take a finite separable extension splitting the
quartics \(x^4=z^3w/v_i\); this uses only \(\operatorname{char}k\ne2\).
Each component supplies four characters \((x_j,y_j)\), each repeated
\(n_i\) times in a composition series of the corresponding local algebra.
An adapted basis simultaneously upper triangularizes \(X,Y\).
Equation (CS3) allows that basis even when its entries vary with \(z,w\).
Differentiating upper triangular matrices preserves their zero entries,
so their off-diagonal nilpotent structure contributes no trace:
\[
 \lambda=\sum_j x_j\,dy_j,\qquad
 \operatorname{Tr}(dX\wedge dY)=\sum_j dx_j\wedge dy_j.          \tag{CS4}
\]
This is a computation over a splitting **field**, not an assertion that a
nilpotent matrix over a nonreduced coefficient ring has zero trace.

For one of the four branches on \(C_{u_i,v_i}\),
\[
 xy=(u_i/v_i)zw,\quad
 4\,dx/x=3\,dz/z+dw/w,\quad
 4\,dy/y=dz/z+3\,dw/w.
\]
Consequently \(dx\wedge dy=(u_i/(2v_i))\,dz\wedge dw\).
Four branches, with their local lengths, give
\[
 \operatorname{Tr}(dX\wedge dY)=2\sum_i n_i u_i/v_i\,dz\wedge dw.
\]
Differential forms inject under the finite separable field extension, so
the identity descends to \(K\), and then to \(B\). Combining with (CS2)
proves (CS1). No restriction on divisibility of \(ab\) or \(n_i\) was used.
The matrix argument is the one in
[the sign-symmetry owner, AP2–AP4](chow_acm_parity_vanishing.md#2-a-basis-independent-matrix-differential);
sign symmetry is needed for its vanishing theorem, not for this identity.

In characteristic zero, this same two-form is the pullback of the
[Hilbert-scheme symplectic form](chow_hilbert_symplectic_form.md#1-an-exact-pullback-formula).
For fixed weighted translated cycle its value is therefore fixed, even
when different embedded repeated structures realize that cycle. Whether
an appropriate actual lift exists is the remaining incidence question.

## 3. Computing a binary top-degree residue is finite linear algebra

Assume \(ab\ne0\) in the field for this computational rule; in particular
it applies in characteristic zero. Since \(f_0,g_0\)
have no common projective zero, \(\mathscr A=k[x,y]/(f_0,g_0)\) is
Artin Gorenstein with socle degree \(d=a+b-2\). Write
\[
 J_0=(f_0)_x(g_0)_y-(f_0)_y(g_0)_x.
\]
The ordered residue satisfies \(\operatorname{Res}(J_0)=ab\), and
\([J_0]\) spans \(\mathscr A_d\). For any homogeneous \(h\) of degree
\(d\), solve the coefficient system
\[
 h=f_0U+g_0V+cJ_0,\quad
 \deg U=b-2,\quad\deg V=a-2.
\]
Then
\[
                         \boxed{\operatorname{Res}(h)=ab\,c.} \tag{CS5}
\]
Negative-degree spaces mean zero. The scalar \(c\) is unique because the
socle quotient is one-dimensional and \([J_0]\ne0\). This computes
\(\Theta\) by taking \(h=ps-qr\), with exact rational arithmetic when
the coefficients are rational. It proves no vanishing before the actual
numerator and equations have been supplied.

The residue functional itself is never identically zero: it identifies
\(\mathscr A_d\) with \(k\), and its multiplication pairing on the
whole Artin algebra is perfect. These facts persist in positive
characteristic. The Jacobian rule (CS5) need not persist when the
characteristic divides \(ab\); a zero Jacobian residue there does not make
the residue functional zero. For \((f_0,g_0)=(x^a,y^b)\), the normalized
top monomial always has residue one.

## 4. Same cycle and central pairing, different generic local algebras

Work in characteristic zero and set
\[
 F_4=x^4-z^3w,\qquad G_4=y^4-zw^3,\qquad H_4=z^3x.
\]
Compare the actual degree-\((8,8)\) CIs
\[
 I_{\rm sq}=(F_4^2,G_4^2),\qquad
 I_{\rm curv}=(F_4^2+H_4G_4,G_4^2).                           \tag{CS6}
\]
Their radicals both equal \(\sqrt{(F_4,G_4)}\), so both pairs are proper.
Both central ideals are \((x^8,y^8)\), and both first normal layers vanish.
The original quartic pair has four reduced translated components
\(C_{\zeta,1}\), \(\zeta^4=1\), with transverse generic intersection.

At a generic component, write \(f=F_4,g=G_4\); these are regular normal
parameters and \(h=H_4\) is a unit. After completion and choosing the
coefficient field \(k(C_{\zeta,1})\), the square source has local algebra
\(k(C_{\zeta,1})[f,g]/(f^2,g^2)\), with maximal-ideal Hilbert function
\((1,2,1)\). For the second source, \(f^2+hg\) has nonzero derivative
in the \(g\) direction at the origin. Formal elimination writes
\(g=\text{unit}\cdot f^2\); imposing \(g^2=0\) leaves
\(k(C_{\zeta,1})[f]/(f^4)\), with Hilbert function \((1,1,1,1)\).
Both lengths are four. Thus both whole cycles are
\[
                       4\sum_{\zeta^4=1}[C_{\zeta,1}].
\]
They lie in the actual family
\((F_4^2+tH_4G_4,G_4^2)\). Its central binary pair is always
\((x^8,y^8)\), so the homogeneous basis-lifting argument makes its quotient
free over \(k[t,z,w]\). This is a flat path inside a fixed cycle fiber:
the generic local Hilbert function changes at \(t=0\) while the entire
cycle stays fixed.
They have the same \(\Theta=0\), central binary residue pairing, and
every multiplication trace of a fixed ambient polynomial. By the
trace/residue identity, their corresponding **Jacobian-weighted** residues
also agree. Those data forget the displayed difference in generic
nilpotent structure. The second construction is the existing
[sign-breaking source control](sign_source_controls.md#1-breaking-ideal-symmetry-while-retaining-an-eigen-generator);
the comparison does not furnish a new nonzero-moment example.

A residue pairing **together with multiplication** is a Frobenius algebra;
that multiplication retains nilpotents. A bare perfect bilinear form does
not determine it. Even the central Frobenius algebra in this example does
not determine its deformation away from the center. The
[moment and joint-spectrum account](residue_moments_and_joint_spectrum.md)
develops the distinction between the residue functional and its
Jacobian-weighted spectral probes.

The loss has an exact algebraic description. In characteristic zero over
\(K=k(z,w)\), the trace pairing on \(E_K\) has radical
\(\operatorname{Nil}(E_K)\). A composition series expresses it on each
reduced residue field as that field's trace pairing multiplied by the
positive local length; separability and characteristic zero make this
nondegenerate. Nilpotents contribute zero. Therefore both weighted forms
\[
 (a,b)\longmapsto\mathcal R(abM_{12}),\qquad
 (a,b)\longmapsto\mathcal R(abM_{03})
\]
have precisely this radical: the first equals \(\operatorname{Tr}(ab)\),
and the second equals \(\tfrac12\operatorname{Tr}(Xab)\), where
\(X=xy/(zw)\) is a unit on the full translated generic support.
By comparison the unweighted form \(\mathcal R(ab)\) is perfect on
the entire CI algebra. Jacobian weighting discards the nilpotent directions,
even if every weighted test is retained. The characteristic qualification
matters: positive-characteristic local lengths can become zero in the field.

Perfect duality identifies the radical of a weighted form with the
annihilator of its weighting element. Hence over \(E_K\),
\(\operatorname{Ann}(M_{12})=\operatorname{Ann}(M_{03})=\operatorname{Nil}(E_K)\).
Since \(E\) is \(T\)-free, it injects into \(E_K\), and both the
annihilators and the nilradical contract exactly. Thus, in characteristic
zero on the whole translated-cycle incidence,
\[
 (F,G):M_{12}=(F,G):M_{03}=\sqrt{(F,G)}.
\]
This extends the [relative Jacobian radical criterion](../../results/jacobian_radical_support.md)
to the other minor in this arrangement setting. It recovers reduced
support, not the thickening or an independent restriction forcing \(M_1=0\).

### Endpoint slope cyclicity can change in the same fixed-cycle family

The family \((F_4^2+\tau H_4G_4,G_4^2)\) above also distinguishes the
[generic cyclicity condition in the endpoint comparison](chow_endpoint_spectral_module_and_cores.md#5-transfer-to-the-actual-endpoint-lattices-and-isolate-the-missing-information).
Work locally at the first endpoint, with \(z=1\), \(r=x\), and
\(K=k((r))\). Write \(f=r^4-w\), \(g=y^4-w^3\), so \(H_4=r\).
The generic endpoint algebra has rank \(m=16\) over \(K\). Its four
local factors have reduced points \(w=r^4,y=\zeta r^3\),
\(\zeta^4=1\). The endpoint slope is \(\lambda=w/(ry)\), whose
expansion at such a point is
\[
 \lambda=\zeta^{-1}
 \left(1-\frac{f}{4r^4}-\frac{g}{4r^{12}}+O((f,g)^2)\right).
\]
Indeed \(w=r^4-f\) and
\(y=\zeta r^3((1-f/r^4)^3+g/r^{12})^{1/4}\).
At \(\tau=0\), the local algebra is \(K[f,g]/(f^2,g^2)\).
Both displayed linear coefficients are nonzero, so
\((\lambda-\zeta^{-1})^2\ne0\) and
\((\lambda-\zeta^{-1})^3=0\). For \(\tau\ne0\), eliminate
\(g=-f^2/(\tau r)\); the local algebra is \(K[f]/(f^4)\), and
the same nonzero linear \(f\)-coefficient gives exact nilpotence index four.
Consequently the minimal polynomial of the slope is
\[
 \begin{cases}
 (T^4-1)^3,&\tau=0,\\
 (T^4-1)^4,&\tau\ne0,
 \end{cases}
\]
while its characteristic polynomial is always \((T^4-1)^4\).
Thus the endpoint generic algebra is generated by the slope precisely on
the nonzero-\(\tau\) part of this family. The same full paired Chow cycle,
central binary CI, first residue and all weighted spectral probes coexist
with both cyclic and noncyclic endpoint algebras. Recovering the paired
cycle therefore does not remove the cyclicity hypothesis of the endpoint
conductor comparison. This deduction was independently reconstructed in
the November 30 generalizations and geometry reviews.

### Even a constant perfect pairing can accompany changing multiplication

There is a small local model making the last distinction explicit. Over
any field \(K\), the family
\[
 \mathcal A_\lambda=K[\lambda,f,g]/(f^2+\lambda g,g^2)
\]
is free over \(K[\lambda]\) on \((1,f,g,fg)\): the two monic equations
have relatively prime leading monomials \(f^2,g^2\). Its ordered
Grothendieck residue is the coefficient of \(fg\) in this basis. Indeed
\(f^4=(f^2-\lambda g)(f^2+\lambda g)+\lambda^2g^2\), so the residue
transformation law gives
\[
 \operatorname{Res}_{f^2+\lambda g,g^2}(h)
 =\operatorname{Res}_{f^4,g^2}\bigl(h(f^2-\lambda g)\bigr).
\]
Monomial coefficient extraction proves the stated normalization without
dividing by an integer. Its pairing
has the **same anti-diagonal Gram matrix** in that fixed basis for every
\(\lambda\). Nevertheless \(f^2=-\lambda g\): the fiber at zero has
embedding dimension two, and every nonzero fiber is \(K[f]/(f^4)\).
The three-factor residue \(\operatorname{Res}(f^3)=-\lambda\) already
detects the changed multiplication that the fixed bilinear matrix misses.
This is a local explanatory model, not an additional global CI realization.

Conversely, an ordinary residue functional marked on the **entire ambient
polynomial algebra** does recover the ideal. Perfect residue duality says
\[
 I=\{h:\ \operatorname{Res}(hk)=0\text{ for every ambient polynomial }k\}.
\]
Thus the distinction is between a scalar, a bilinear space, a Frobenius
algebra, and an ambient-marked residue functional. The classical inputs are
[Cattani–Dickenstein–Sturmfels, §0 (0.7), §2 (2.3) and §4](https://arxiv.org/html/alg-geom/9404011v1).

The standard-library [exact computation](residue_cycle_and_scheme.support/compute.py)
implements (CS5) over \(\mathbf Q\), checks monomial and nonmonomial
centers and a nonregular-input rejection, and independently extracts the
two mixed residues of the companion quartic controls by a finite Laurent
expansion. It does not certify the general geometric statements by sampling.
