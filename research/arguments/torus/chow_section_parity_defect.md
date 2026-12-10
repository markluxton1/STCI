# The section-parity defect behind a nonzero first moment

**Review.** Derived in the November 23 generalizations review and independently
reconstructed by the repeated-structure and algebraic-geometry reviewers.
This is a necessary-condition refinement of [sign-symmetric ACM
vanishing](chow_acm_parity_vanishing.md), not an obstruction to every CI limit.

## 1. The finite free section hull

Let \(k\) be algebraically closed of characteristic different from two.
Let \(E=k[z,w,x,y]/I\) be the saturated homogeneous coordinate algebra of
a pure projective curve with no embedded points and entire cycle
\(\sum n_i[C_{u_i,v_i}]\), and put \(Y=\operatorname{Proj}E\),
the actual possibly nonreduced curve. Assume the **ideal** is invariant under
\(\tau(z,w,x,y)=(z,w,-x,-y)\). Set \(B=k[z,w]\),
\(\mathfrak m=(z,w)\), and
\[
                  N=E^{**}_B,\qquad D=N/E.
\]
Then \(N\) is a finite graded free \(B\)-algebra and \(D\) has finite
length supported at \(\mathfrak m\). Multiplication by \(x,y\) and
\(\tau\) extend to \(N\), but \(N\) need not be generated as an algebra
by the original \(x,y\).

Indeed the projection center misses the support, so \(E\) is finite over
\(B\). Every associated component dominates the base; unmixedness implies
\(B\)-torsion-freeness. Away from the cone vertex its local rings are
locally Laurent-polynomial extensions of the locally Cohen–Macaulay
projective curve, hence Cohen–Macaulay. Finite Cohen–Macaulay modules over
the regular base are flat there. The reflexive hull agrees with \(E\)
off \(\mathfrak m\), and is graded free over the regular ring of dimension
two. Moreover, inside \(E\otimes_B k(z,w)\),
\[
                 N=\bigcap_{\operatorname{ht}\mathfrak p=1}E_{\mathfrak p}.
\]
Each term is an algebra. This justifies the algebra structure and extended
operators, rather than inferring them merely from freeness.

## 2. Opposite signs in the same degree

Choose a homogeneous \(\tau\)-eigenbasis of \(N\), of degrees \(d_i\)
and signs \(\epsilon_i\). The
[basis-independent matrix differential](chow_acm_parity_vanishing.md#2-a-basis-independent-matrix-differential)
still gives
\[
             \operatorname{Tr}(dX\wedge dY)=2M_1\,dz\wedge dw.
                                                               \tag{SD1}
\]
Only the same generic cycle is needed for that computation.
The paired entries \(X_{ij},Y_{ji}\) have degrees
\(e=d_j+1-d_i\) and \(2-e\). Unless both degrees equal one,
one entry is constant or zero and its differentiated pair vanishes.
Thus any surviving contribution requires
\[
                       d_i=d_j,\qquad\epsilon_i=-\epsilon_j.
                                                               \tag{SD2}
\]
The sign condition follows because \(x,y\) are odd and the base is fixed.
If \(M_1\ne0\), some generator degree therefore contains both signs.
In particular it contains a sign different from \((-1)^d\).

That nonstandard sign survives in the head of the finite defect. In the
right-exact sequence
\[
 E/\mathfrak mE\longrightarrow N/\mathfrak mN
       \longrightarrow D/\mathfrak mD\longrightarrow0,         \tag{SD3}
\]
the degree-\(d\) source has only sign \((-1)^d\), since it is generated
by degree-\(d\) polynomials in \(x,y\). The opposite-sign subspace
of the middle term injects into the last. Nonzero moment therefore forces
a nonstandard-parity class in \(D/\mathfrak mD\).

For saturated \(E\), this is the finite section/Rao defect:
\(N_d=H^0(\mathbf P^3,\mathcal O_Y(d))\) and the exact section sequence
identifies \(D_d\) with \(H^1(\mathcal I_Y(d))\). Indeed these section
modules agree with \(E\) off the cone vertex and are the depth-two hull.
This does not identify \(D\) with the unrestricted local-cohomology
or simultaneous-coregularity obstruction for the STCI ideal.

## 3. The single-quartic control and the remaining question

For the reduced \(C_{1,1}\),
\[
 E=k[s^4,s^3t,st^3,t^4],\qquad
 N=k[s^4,s^3t,s^2t^2,st^3,t^4].
\]
Over \(B=k[s^4,t^4]\), a basis is \((1,x,h,y)\), where
\(h=s^2t^2\) has degree one and positive sign. The defect is precisely
\(D=kh\): \(zh=x^2\), \(wh=y^2\), and there are no higher holes.
The extended multiplication relations include
\[
 x^2=zh,\quad xh=zy,\quad xy=zw,\quad
 y^2=wh,\quad yh=wx,\quad h^2=zw.
\]
The two paired linear matrix entries through \(h\), between \(x,h\)
and \(h,y\), each contribute \(dz\wedge dw\). Thus (SD1) is
\(2\,dz\wedge dw\), exactly as \(M_1=1\) requires.

Consequently a hypothetical characteristic-zero sole-supported CI must
have this kind of parity defect in **both** invariant pure hulls.
The [selected-block actual CI family](intrinsic_limits_linked_rao_defects.md#linked-rao-modules-and-fixed-chow-variation)
acquires a nonstandard-sign Rao-head class in both opposite intrinsic pure
hulls at zero moment. The scalar also depends on the actual coordinate
multiplication on \(N\), as (SD9) computes below.

## 4. A multiplication filtration is sufficient

The pure hull need not be ACM for the trace to vanish. More generally,
suppose its free section hull has a filtration
\[
 0=N_0\subset N_1\subset\cdots\subset N_r=N
                                                               \tag{SD4}
\]
by graded free \(B\)-direct summands, preserved by multiplication
by \(x,y\) and by \(\tau\). Suppose, for every quotient
\(Q_j=N_j/N_{j-1}\) and every ordinary degree \(d\), that
\((Q_j/\mathfrak mQ_j)_d\) has only one sign. The sign can depend
on \(j,d\); it need not be \((-1)^d\). Then \(M_1=0\).

**Proof.** Graded splitting and averaging under \(\tau\) give an
adapted homogeneous eigenbasis. Both coordinate multiplication matrices
and their differentials are block triangular in that basis, so
\[
 \operatorname{Tr}(dX\wedge dY)
       =\sum_j\operatorname{Tr}(dX_j\wedge dY_j).
\]
Within one block, paired entry degrees sum to two. A nonzero
differentiated pair requires both degrees one, hence equal generator
degrees. Their signs would have to be opposite, contrary to the
hypothesis on that quotient. Every block contributes zero, and (SD1)
gives the conclusion. \(\square\)

This criterion retains multiplication. A flag in \(N/\mathfrak mN\),
a rational triangularization, or a filtration with nonfree quotients
does not suffice. Opposite signs in the same degree may occur in
different layers. For an actual degeneration, the
[specialization head comparison](../normal-geometry/source_specialization_and_linkage.md#the-section-defect-head-survives-endpoint-removal)
gives a sufficient test on the character-twisted torsion head when
the full graded special fiber is saturated and the generic projection
algebra is free.

The filtration criterion was independently reconstructed on November 30,
including its integral freeness and operator-stability requirements.

### A non-ACM control with mixed signs and zero contribution

In characteristic zero put
\[
 f=x^4-z^3w,\quad g=y^8-z^2w^6,\quad C=S/(f,g),
 \qquad E=S/\bigl((f,g)^2+(w^5f-zg)\bigr).             \tag{SD5}
\]
The reduced CI \(C\) consists of the eight quartics with residual
marks \([1:u:1]\), \(u^8=1\). It is free over \(B\) on
\(x^iy^j\), \(0\le i<4,0\le j<8\). Its generic algebra is
reduced by separability; freeness excludes nilpotents supported only
over the base boundary.

Introduce a module generator \(\varepsilon\) of ordinary degree three
and intrinsic weight four, hence positive sign. The conormal quotient
\([f]\mapsto z\varepsilon,\ [g]\mapsto w^5\varepsilon\)
gives an exact sequence
\[
 0\longrightarrow (z,w^5)C\varepsilon
 \longrightarrow E\longrightarrow C\longrightarrow0.       \tag{SD6}
\]
Its kernel computation uses the regular sequence \(z,w^5\) on the
free \(B\)-module \(C\). The sequence splits as graded
\(B\)-modules. Both terms are torsion-free over \(B\), and their
associated primes are minimal primes of \(C\). Thus \(E\) is
saturated and pure. It has depth one because \((z,w^5)B\) does,
so it is not ACM.

Taking the double dual produces the operator-stable filtration
\[
 0\longrightarrow C\varepsilon\longrightarrow N
 \longrightarrow C\longrightarrow0,
 \qquad D=N/E=C/(z,w^5)C\varepsilon.                    \tag{SD7}
\]
The two free quotients' \(B\)-generator spaces have signs
\((-1)^{d-3}\) and \((-1)^d\) in generator degree \(d\),
respectively. Hence (SD4) applies, although
\(N\) has both signs in generator degrees three through ten.
Moreover \(\dim_kD=160\), and
\(D/\mathfrak mD=k[x,y]/(x^4,y^8)\varepsilon\) has the
nonstandard sign in every nonzero degree. This proves that the
filtered criterion is strictly less restrictive than ACMness or the
standard-parity defect-head test. Directly its cycle is twice the
eight-component cycle of \(C\), consistently with zero moment.

This control is **not an actual CI boundary**. Its Hilbert polynomial
is \(64n-352\), from those of \(C\) and \(C(-3)\), whereas
every degree-64 CI has polynomial \(64n-\kappa\) with
\(\kappa=32(a+b-4)\ge384\). A finite embedded correction to
this pure curve would require length \(352-\kappa<0\).
It therefore establishes the scope of the weaker multiplication
criterion. For the actual [quartic–quintic CI](../../results/quartic_quintic_nonzero_first_moment.md#statement),
both full intrinsic limits retain the normalized moment \(M_1=1\).
Consequently neither pure hull's section algebra admits (SD4).
The conormal presentation, purity, double dual,
signs, defect length and CI-boundary exclusion were independently
reconstructed on November 30.

## 5. Only the first-order pairing needs to vanish

Keep the actual full intrinsic degeneration, its pure quotient and
section hull as in the [source comparison](../normal-geometry/source_specialization_and_linkage.md).
Put \(V=N/\mathfrak mN\). In a homogeneous eigenbasis write
\[
 X=X_0+zX_z+wX_w,\qquad
 Y=Y_0+zY_z+wY_w\pmod{\mathfrak m^2}.
\]
The two pairs \(\eta_s=(X_s,Y_s)\), \(s=z,w\), are cocycles
in the commuting-operator complex
\[
 \operatorname{End}(V)\xrightarrow{h\mapsto([X_0,h],[Y_0,h])}
 \operatorname{End}(V)^2
 \xrightarrow{(a,b)\mapsto[X_0,b]-[Y_0,a]}
 \operatorname{End}(V).
                                                               \tag{SD8}
\]
The relevant map degrees are \(-1,0,1\); the cocycle classes
belong to \(\operatorname{Ext}^1_{k[x,y]}(V,V)_{-1}\).
This complex follows from the free Koszul resolution using the
commuting operators \(x-X_0,y-Y_0\). A change of basis
\(1+zh_z+wh_w\) changes the cocycles by its coboundaries.

For homogeneous \(v\), define the adjusted involution
\(\pi(v)=(-1)^{\deg v}\tau(v)\), and write
\(V=V_+\oplus V_-\) for its eigenspaces. The central operators
preserve these two \(k[x,y]\)-modules, whereas their linear
coefficients exchange them. Thus each \(\eta_s\) has two classes
\[
 \alpha_s\in\operatorname{Ext}^1(V_+,V_-)_{-1},\qquad
 \beta_s\in\operatorname{Ext}^1(V_-,V_+)_{-1}.
\]
Define the Yoneda trace pairing, with the chosen orientation, by
\[
 \langle\alpha,\beta\rangle
 =\operatorname{Tr}_{V_-}(\alpha_x\beta_y-\alpha_y\beta_x).
\]
It descends to the classes: pairing a coboundary with a cocycle
gives the trace of its cocycle equation, hence zero. Expanding
the two diagonal blocks of the trace in (SD1) gives
\[
 2M_1=\langle\alpha_z,\beta_w\rangle
            -\langle\alpha_w,\beta_z\rangle.           \tag{SD9}
\]
All operators here come from the actual limiting section hull;
no change of the original equations or replacement of their
specialization maps is made.

A graded operator-stable free lift of the canonical summand \(V_+\)
over \(B/\mathfrak m^2\) exists exactly when
\(\alpha_z=\alpha_w=0\): the two graph corrections are the
degree-minus-one maps in (SD8). These corrections can be chosen
\(\tau\)-equivariant: a map of degree minus one between opposite
adjusted parities preserves the original \(\tau\)-sign.
Lifting \(V_-\) instead requires
\(\beta_z=\beta_w=0\). Either condition is sufficient for
vanishing. More generally the graded, \(\tau\)-stable free parity flag of §4 is needed
only over \(B/\mathfrak m^2\), not to all orders: block
triangularity kills the first-order trace, and homogeneity makes
the full two-form constant.

The necessary scalar conclusion is weaker: the two cross-pairings
in (SD9) need only agree. Neither individual extension classes nor
the individual pairings have to vanish. The source's Rao filtration
[cannot supply the free flag by taking preimages](../normal-geometry/source_specialization_and_linkage.md#why-lifting-the-rao-filtration-cannot-give-a-free-flag).
Even modulo \(\mathfrak m^2\),
\(\operatorname{Tor}^B_1(D,B/\mathfrak m^2)\) occurs before
\(E\otimes_B B/\mathfrak m^2\to N\otimes_B B/\mathfrak m^2\);
the source image is not automatically a free summand.

Flat commutative deformation supplies the cocycle equations and
their higher compatibility, not an identity equating (SD9)'s two
pairings. The intrinsic weights also permit the scalar: both
\(dx\wedge dy\) and \(dz\wedge dw\) have ordinary degree two
and intrinsic weight four. The single-quartic control has nonzero
cross-pairing difference; (SD5) has a free flag and zero difference.
Neither is an actual CI-boundary counterexample.

In characteristic zero the intrinsic torus preserves the actual normalized
\((4,5)\) cycle \(3[C_+]+2[C_-]\). On each opposite pure
hull (SD9) therefore gives
\(\langle\alpha_z,\beta_w\rangle-\langle\alpha_w,\beta_z\rangle=2\).
The two-equation origin permits unequal cross-pairings even on the
actual limiting section algebras. The balanced \((20,8)\) example
above has equal cross-pairings at each end despite its nonstandard
Rao-head classes. These evaluations determine the difference of the
pairings. They leave their individual values undetermined.
[The two intrinsic limits](../../results/quartic_quintic_ideal_fiber.md#geometry-of-the-fiber)

Independent review on November 30 reconstructed the complex, its grading,
the trace pairing and signs, and the equivariant first-order graph criterion.
