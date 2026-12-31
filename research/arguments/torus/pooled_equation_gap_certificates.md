# Pooling homogeneous equation coefficients in the intrinsic interpolation filtration

Use the [endpoint interpolation theorem](orbit_endpoint_interpolation.md)
and [mark-forcing and gap bounds](orbit_mark_forcing.md), for an
algebraically closed field of characteristic zero and a proper
homogeneous CI \(I_Z=(F_a,G_b)\), \(a\le b\), whose entire cycle
consists of translated quartics. At a mark \(p\) let \(B_p\) be the
finite flat transverse quotient on the parameter line, of rank \(n_p\).
The generic plane Artin-CI algebra has maximal-ideal nilpotence
index \(\rho_p\) and ideal order \(v_p\) (the smaller generic row
order). In the decomposition \(B_p=\bigoplus\mathcal O(\beta_\nu)\),
\(\beta_\nu\ge0\), let
\[
 T_p(h)=\#\{\nu:\beta_\nu\ge h\},\qquad
 b_p^*=\max_\nu\beta_\nu .
\]
Write \(F^hB_p\) for the canonical subbundle given by the image of
\(H^0(B_p(-h))\otimes \mathcal O(h)\to B_p\). It has rank \(T_p(h)\)
and satisfies \(F^hB_p F^\ell B_p\subset F^{h+\ell}B_p\), since
a map from \(\mathcal O(i+j)\) to \(\mathcal O(k)\) vanishes if
\(k<i+j\). All of these and the bound
\[
 \rho_p\le\min_{t\ge0}\{dt+T_p(gt)\}
       \le d(1+\lfloor b_p^*/g\rfloor)
\]
for a certified inclusion \(\mathfrak m_p^dB_p\subset F^gB_p\)
are already proved by the cited owners. This account makes the
source certificate independent of the choice of generators and
tests a precise limitation on that method at an actual whole CI.

## All homogeneous equation choices at once

The complete-intersection parameter space for \(a<b\) has fiber
\(\mathbf P(S_b/FS_{b-a})\) over \([F]\), with the proper-CI open
condition rather than smoothness; see [Benoist, §§0.1, 0.3](https://arxiv.org/abs/1212.4862)
and his [author PDF](https://www.math.ens.psl.eu/~benoist/articles/BirHilb.pdf).
For a fixed proper CI, Koszul exactness gives
\[
 I_a=kF,\qquad I_b=FS_{b-a}\oplus kG.
\]
Thus after fixing scale all higher generators form the affine space
\(G+FS_{b-a}\), not just those obtained from a few selected shears.
When \(a=b\), use the intrinsic two-dimensional space \(I_a\).

Write \(S=k[z,x,y,w]\) with weights \((0,1,3,4)\), and
\(S_b=\bigoplus_w S_{b,w}\), with weight projections \(\pi_w\).
For an integer \(g\ge1\), form the linear maps
\[
 W_{w,g}:I_b\to\bigoplus_{0<|u-w|<g} S_{b,u},\qquad
 V_{w,g}=\pi_w(\ker W_{w,g}).
\]
A nonzero element of \(V_{w,g}\) is exactly a weight-\(w\) coefficient
of an equation in \(I_b\) isolated from all its other occurring weights
by a gap at least \(g\). Strip the orbit power under
\([z:x:y:w]=[1:r:r^3U:r^4V]\) and generate
\(\mathfrak a_g(I_Z,p)\subset\mathcal O_{T,p}\)
from these coefficients at all weights. The earlier gap lemma
applies to any equation, not only one chosen generator:
on a summand of degree \(\beta<g\) the monomial powers of the
central coefficient occupy an interval disjoint from all other
intervals, hence must vanish, since the equation vanishes on the
actual family. As \(F^gB_p\) is an ideal, this proves
\[
 \boxed{\mathfrak a_g(I_Z,p)B_p\subset F^gB_p}.
\]
In particular certificates from distinct shears can be **pooled**
in this same target; one presentation need not contain all useful
weight coefficients. Every equation of ordinary degree
\(\delta\le b\) already contributes to this construction by
multiplication by \(z^{b-\delta}\), which preserves the weight gaps
and the stripped coefficients on \(z=1\).

A finite jet criterion suffices to check
\(\mathfrak m_p^d\subset\mathfrak a_g\): verify
\(\mathfrak m_p^d\subset\mathfrak a_g+\mathfrak m_p^{d+1}\).
Indeed the finite module
\((\mathfrak m_p^d+\mathfrak a_g)/\mathfrak a_g\) is then equal
to its product with the maximal ideal, so vanishes by
[Nakayama, Stacks 00DV](https://stacks.math.columbia.edu/tag/00DV).
For \(d=1\) the first jets must span the cotangent space. The
existing filtration estimate now uses this intrinsic pooled ideal.

## The powered quartic-quintic control for every nonzero shear parameter

In the actual [fixed-cycle family](orbit_endpoint_examples.md#a-change-of-thickening-with-fixed-cycle),
use the quartic \(F=(xy-zw)(xy+zw)+zH-wJ\) and quintic
\(G=(x^2+yw)H+(y^2+zx)J\), with \(H=z^2y-x^3,J=y^3-xw^2,Q=xy-zw\).
Take
\[
 A_c=F^2+z(Q+cz^2)G,\qquad G^2,\qquad c\ne0.
\]
These generate the whole proper \((8,10)\) CI, since its radical
is that of \((F,G)\), and its cycle is four times the original
\((4,5)\) cycle by Cartier additivity. In particular the ten
quadratic monomial multiples of \(A_c\) together with \(G^2\)
are a basis of \(I_{10}\), whereas \(I_8=kA_c\).
This is the entire equation space; changing the normalized
higher row by any quadratic multiple is already accounted for.
At \(p_+=(1,1)\) the corrected exact rank-window calculation gives
\[
 \boxed{\mathfrak a_3(I_Z,p_+)\subset\mathfrak m_+^2,\qquad
        \mathfrak a_6(I_Z,p_+)=0.}
\]
The first statement is that every isolated coefficient with gap
at least three has zero first jet; the second that no nonzero
isolated coefficient has gap at least six. This holds for
**every \(c\ne0\)**, not just general \(c\), and for all
presentations of the fixed ideal. The direct conormal observation
explains why the allowed shear parameters are not independent:
\(d(G^2)|_{C_+}=0,\ dA_c|_{C_+}=cz^3dG|_{C_+}\).
The weight-window test below checks a stronger, full coefficient
condition.

### Exact rank-window certificate

The original [script](../../computations/verify_stci_equation_spaces.py)
and [rank certificates](../../computations/STCI-equation-space-rank-certificates.json)
construct the bases of \(I_8,I_{10}\) written above, separate
their homogeneous weight coefficients, and use the full neighbor
matrix \(W_{w,g}\) for \(g=3,6\) at every weight with nonzero
central space. Each stripped weight coefficient vanishes at
\(p_+\) since the equation vanishes there for all \(r\).
For \(g=3\) the script checks the two partial derivatives at
\((1,1)\) of the central coefficient on a basis for
\(\ker W_{w,3}\) over \(\mathbf Q(c)\). For \(g=6\) it similarly
checks the entire central coefficient map on \(\ker W_{w,6}\).
The weight decomposition is exact: in fixed ordinary degree
\(b\) and weight \(w\) the \(U,V\) monomial exponents determine
the \(z,x\) exponents, so the stripped coefficient matrices
faithfully describe the ambient weight spaces.

For every window it gives a maximal nonzero minor of the neighbor
matrix equal to \(q c^e\), \(q\in\mathbf Q^\times\). The generic rank
is thus attained at every nonzero \(c\); all minors above that
generic rank are polynomially zero. The generic kernel tests mean
that the augmented matrix, formed by adding the relevant target
rows, has that same rank over \(\mathbf Q(c)\). Its larger minors
are identically zero as polynomials in \(c\) as well. Therefore
the kernel inclusions survive every specialization \(c\ne0\),
in any characteristic-zero field. Empty central spaces contribute
the zero map. The recorded values are:

| Space | Dimension | Windows | Maximum minor power of \(c\) |
| --- | ---: | ---: | ---: |
| \(I_8\) | 1 | 22 | 1 |
| \(I_{10}\) | 11 | 60 | 9 |

This is a finite symbolic certificate in bidegree \((8,10)\),
not an arbitrary-degree vanishing theorem. In particular it does
not restore previously withdrawn exact splitting tables for
quadratic shears. The [correction](../../investigations/proof-audit/dec31-source-reconciliation/prose/local-prose.md)
records omitted \(u^7,cu^4\) terms. The nonzero-shear Smith tables,
their exact splitting degrees and maximum 67 are invalid.
A December 23 chat predicted a revised exact top
degree 71 and total positive splitting degree 421. Its actual
endpoint matrices and checks were not recovered in the December 24
follow-up review. These numbers are therefore an unverified source
lead, not a new splitting table; the withdrawal remains in force.

### Consequences for the fiber-only estimate

At \(p_+\), the [endpoint-fiber calculation](orbit_endpoint_examples.md#a-change-of-thickening-with-fixed-cycle)
already gives \(b_+^*\ge51\) and \(v_+=1\) when \(c\ne0\). The
[local length bound (14)](orbit_resultant_bounds.md#forcing-a-contribution-outside-a-proposed-list)
gives \(n_p\le v_p(\rho_p-v_p+1)\); strict descent of powers
gives \(\rho_p\le n_p\), hence \(n_p=\rho_p\) for \(v_p=1\).
To force another mark by the terminal fiber estimate at order one
requires \(K_{\rm gap}:=d(1+\lfloor b^*/g\rfloor)<ab/4\).
In this family \(ab/4=20\), and \(b^*\ge51\) implies the
necessary gaps \(g\ge3\) for \(d=1\), \(g\ge6\) for \(d=2\).
Neither is sufficient using a lower bound on \(b^*\): at those
minimal gaps one would need respectively \(b^*\le56\) and
\(b^*\le53\). More generally for integers \(1\le d\le m-1\)
the strict test \(K_{\rm gap}<m\) is equivalent to
\(g>b^*/\lfloor(m-1)/d\rfloor\); if \(d\ge m\) it is impossible.
Contradicting only the conormal bound \(\rho\ge
\lceil(4(a+b)-7)/7\rceil=10\) under singleton support in this
bidegree would instead require gaps at least 6 and 13 for
\(d=1,2\).

The proven rank-window inclusions instead force
\[
 d=1\Longrightarrow g\le2\Longrightarrow K_{\rm gap}\ge26,\qquad
 d\ge2\Longrightarrow g\le5\Longrightarrow K_{\rm gap}\ge22.
\]
Thus even the full equation space with pooled isolated coefficients
cannot force \(K_{\rm gap}<20\) by this bound. As noted by the
example owner, the actual multiplicities of this CI are \(12,8\);
there is no contradiction with those lengths, and the negative
result does not exclude stronger endpoint calculations.

There is a limited extension to products of isolated-coefficient
certificates. Since the \(\mathfrak a_g\) are decreasing with \(g\),
and even \(\mathfrak a_1\subset\mathfrak m_+\), we have
\[
 \mathfrak a_g\subset\mathfrak m_+^{\lceil2g/5\rceil}
      \quad(1\le g\le5),\qquad
 \mathfrak a_g=0\quad(g\ge6).
\]
Every product of such ideals of total level at least \(h\), and
every sum of such products, lies in
\(\mathfrak m_+^{\lceil2h/5\rceil}\). To obtain a bound using
only terminal vanishing \(F^hB_+=0\) requires \(h>b_+^*\ge51\),
hence \(h\ge52\). Any such sum containing \(\mathfrak m_+^e\)
then requires \(e\ge21\). Thus merely multiplying these
isolated-coefficient certificates cannot rescue a terminal-only
bound below 20 either. Block coefficients and independently
verified intermediate intrinsic levels are outside this negative
result.

## Intermediate drops and the exact intrinsic level ideals

The middle part of the original filtration estimate may be
strictly better than its terminal bound. For the powered example
\(c\ne0\) the common coefficient point is reduced and the known
multiplicity is 12. The [constant quotient calculation](orbit_mark_forcing.md#getting-positive-levels-from-the-actual-equations)
gives \(T_+(1)=11\). Consequently
\(\rho_+=n_+\le1+T_+(1)=12\), consistent with eight copies
elsewhere. **This is not an independent multiplicity proof**:
the number 11 was obtained using the known length 12 from Cartier
additivity. To certify an upper bound independently from the
endpoints, evaluate \(\ell_{p_+}E_{D-1}-\ell_{p_+}E_D\) using
the two contracted primary schemes. For any \(v_p=1\), and any
valid pair \((d,g)\),
\[
 \min_{t\ge0}\{dt+T_p(gt)\}=n_p:
\]
the earlier inequality and \(\rho_p=n_p\) give the lower bound,
while \(t=0\) gives equality. If the coefficient point is reduced,
\(T_p(1)=n_p-1\); for a hypothetical singleton of length 20,
the value 19 is numerically compatible with this identity.

For an arbitrary actual mark define the intrinsic ideals
\[
 \mathfrak j_h=\{u\in\mathcal O_{T,p}:uB_p\subset F^hB_p\}.
\]
These recover the exact level condition from the full interpolation
pencil, using the canonical subbundle and quotient. The pooled
\(\mathfrak a_h\subset\mathfrak j_h\) can be only a part of it.
Multiplicativity gives
\(\mathfrak j_h\mathfrak j_\ell\subset\mathfrak j_{h+\ell}\).
When \(h>b_p^*\), \(\mathfrak j_h\) is precisely the local
minimal constant envelope ideal by generic contraction and
flatness. Its least maximal-ideal containment exponent is already
\(\rho_p\). Thus optimization over all exact intrinsic ideals alone
is tautological; the useful step is forcing an independently
certified shallow containment or a small positive drop.

For any inclusion certified from the homogeneous source or the
pencil, \(\mathfrak m_p^eB_p\subset F^hB_p\), put
\(U=e+T_p(h)\). Strict descent of the nonzero maximal ideal powers
after \(e\) in the generic algebra gives \(\rho_p\le U\), and the
existing Artin-CI order/length bound gives
\(n_p\le v_p(U-v_p+1)\). Combining these with the conormal bound
for singleton support, \(7\rho_p\ge4(a+b)-7\), gives
\[
 U\ \ge\
 R_{v_p}:=\max\left\{\left\lceil\frac{4(a+b)-7}{7}\right\rceil,
                    v_p-1+\left\lceil\frac{ab}{4v_p}\right\rceil
             \right\}.
\]
A valid certificate with \(U<R_{v_p}\) excludes singleton support.
Different certificates may be multiplied to give
\[
 \mathfrak m^{e_j}B_p\subset F^{h_j}B_p
 \quad\Longrightarrow\quad
 \rho_p\le\sum_j e_jt_j+T_p\!\left(\sum_jh_jt_j\right)
 \qquad(t_j\in\mathbf Z_{\ge0}).
\]
These are combinations of the existing bounds (10) and (14), not
new conormal or length theorems. They do not require smooth
carriers, curvilinearity, or ACM auxiliary schemes.

There is also a direct test on homogeneous section spaces. For
ordinary degree \(\delta\le b\) and weight \(w\), strip the
common orbit power and use the linear map
\[
 S_{\delta,w}\longrightarrow H^0(B_p/F^hB_p).
\]
If this map has a nonzero kernel and
\(7T_p(h)<4(a+b-\delta)-7\), then \(p\) cannot be the only mark.
Indeed the kernel form has the indicated level at \(p\), and
under singleton support \(M_1\ne0\), so the
[small-eigenform theorem](orbit_mark_forcing.md#why-small-eigenforms-survive)
guarantees survival of the nonzero form. The multiplier bound
(6) of that owner then forces another mark. This restatement
provides an exact finite section-space test; it does not
guarantee the needed kernel or rank deficit.

**Remaining interface.** Find a restriction on simultaneous
realization by the **same two equations** that forces a useful
containment and drop, or a surviving section with too small a
rank. The pooled gap method resolves the ambiguity about
fixed-degree choices of generators but, as the actual example
demonstrates, cannot supply the desired terminal bound in general.
The corrected source \(c\ne0\) result does not address \(c=0\)
or arbitrary higher bidegrees.

**Source comparison.** This is the consolidation of the corrected
STCI-equation-spaces-and-interpolation-2026-12-20.md, with the
exact rank-window script and JSON. The original gap lemma,
length inequality, endpoint interpolation, minimum-width tests,
and fixed-cycle endpoint-fiber estimates remain in their linked
owners. The novel addition of the source is the presentation-
independent pooled construction and its uniform finite negative
test, together with their precise relation to the already
intrinsic positive levels.
