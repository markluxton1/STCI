---
id: STCI-R-0091
type: result
title: A single spectral quadric detects a single quartic in sextic intersections
scope: "#scope"
statement: "#statement"
proofs:
  - name: ruling ramification and the parity of the local residual norm
    at: "#the-ruling-pencil-of-the-actual-equations"
    using: [STCI-R-0104]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# A single spectral quadric in a sextic intersection

## Scope

Work over an algebraically closed field of characteristic zero. Let
\(Y=V(F_6,G_6)\subset\mathbf P^3\) be a proper homogeneous complete
intersection whose entire cycle consists of diagonal translates of
\(C=[s^4:s^3t:st^3:t^4]\). Suppose all the translates lie on the
same spectral quadric \(Q\).

## Statement

The reduced support is a single translate. Thus if \(C\subset Y\),
the projected Chow divisor \(9[1]\) detects the full cycle \(9[C]\)
in this degree type. Existence of such a singleton is [open](../arguments/carriers/sextic_pair_reduction.md).

The two equations explain the extra information in the projection.
With two curves over the same mark, their restrictions would define a
degree-four map of a ruling. Its ramification would force the simple
curve to meet a residual sevenfold curve with order fourteen at each
endpoint. The local norm of the residual equation forces odd order.

## The ruling pencil of the actual equations

Normalize the common mark to \(1\). Use Segre coordinates
\((z,x,y,w)=(ac,ad,bc,bd)\), \(q=zw-xy\). The translates on \(Q\)
have equations \(d_i=bc^3-k_iad^3\) with \(k_i\ne0\), of class
\((1,3)\). Neither sextic contains \(Q\), since its mate would cut
on \(Q\) a divisor of class \((6,6)\) supported on curves all of
class \((1,3)\). Hence at most two distinct translates occur.

Assume there are two and set \(D=C_1+C_2\), \(d=d_1d_2\). Then
\(F|_Q=dA,\ G|_Q=dB\), with \(A,B\) binary quartics in \(a,b\).
A common root would give a whole ruling line in \(Y\), so \([A:B]\)
defines a degree-four map on the first ruling. In particular \(Y\cap Q=D\)
scheme-theoretically. On an open where \(A\) is a unit, lift \(B/A\)
and write \(I_Y=(F,qh)\) with \(qh=G-(B/A)F\). At each generic
point of \(D\), the restriction \(F|_Q\) has a simple zero, so
\(q\) is a uniformizer on this local carrier. Thus \(h\) has order
\(n_i-1\) there if \(C_i\) has weight \(n_i\). Interchange the two
generators on the other opens.

The normal determinant
\[
  \delta=\left.(\widetilde A G-\widetilde B F)/q\right|_D
        \in H^0(D,\mathcal O_D(8,4))
\]
uses local lifts of \(A,B\). Changes in the lifts add multiples of
\(F|_D,G|_D\), which vanish. Locally \(\delta\) equals \(h|_D\)
times a unit. Its restriction vanishes identically on each curve of
weight at least two.

The connecting map for restriction to \(D\) sends \(\delta\) to the
Wronskian of \(A,B\) under the identification
\[
 H^1(Q,\mathcal O_Q(6,-2))
   =H^0(\mathbf P^1,\mathcal O(6))\otimes H^1(\mathbf P^1,\mathcal O(-2)).
\]
Indeed, over \(a\ne0\) put \(U=b/a,\ T=d/c\). The two ambient lifts of
\(U\) are \(y/z,w/x\), differing by \((q/z^2)/T\).
Compute the determinant on the \(z\)- and \(x\)-charts using \(F/z^6\)
and \(F/x^6\), and likewise for \(G\). Transport the latter expression
to the first frame by \(T^4\). Subtracting and dividing by the local
equation of \(D\) gives, up to sign,
\[
             (BA'-AB')(U)/T .
\]
Here \(1/T\) represents the generator for the second ruling. Restriction
to \(a\ne0\) determines the binary sextic globally. This Wronskian is
nonzero in characteristic zero. Since \(D\) is reduced, at least one
component is simple. Their weights sum to nine, leaving only \((8,1)\)
up to order.

## Ramification fixes both contact orders

Let \(C_2\) be simple. Away from the shared endpoints \(Y\) agrees
locally along \(C_2\) with the smooth reduced curve. Indeed a CI has
no embedded points and the generic length on this sole local component
is one. Hence \(\delta|_{C_2}\) is a unit in a local frame there.
Its endpoint orders \(e_0,e_\infty\) sum to
\(\deg\mathcal O_{C_2}(8,4)=28\).

Because \(\delta|_{C_1}=0\), it is the image of a section
\(\epsilon\) of \(\mathcal O_{C_2}(7,1)\) under multiplication by
\(d_1\). On \(C_2\), \(d_1\) has order three at each endpoint.
Thus \(\epsilon\) is, up to scalar, the monomial \(T^{e_0-3}\)
in the degree-22 affine frame. Its connecting class for restriction
to \(C_2\) equals that of \(\delta\) for \(D\), since multiplication
by \(d_1\) gives the map of restriction sequences, with identity on
their common kernel \(\mathcal O_Q(6,-2)\).

On \(C_2\) we have \(U=k_2T^3\). The monomials from global sections
of \(\mathcal O_Q(7,1)\) have exponents \(3j,3j+1\), \(0\le j\le7\).
For each missing exponent \(3i+2\), \(0\le i\le6\), two local lifts
are \(k_2^{-i}U^iT^2\) and \(k_2^{-i-1}U^{i+1}/T\), expressed in the
same frame. Their difference divided by \(U-k_2T^3\) is, up to sign,
\(k_2^{-i-1}U^i/T\). The Wronskian is therefore a nonzero binary
monomial with endpoint orders \(i,6-i\), and \(e_0=3+(3i+2)\).
The Wronskian of a basepoint-free degree-four pencil records its
ramification. At a point of local degree \(j\) it has order \(j-1\le3\)
in characteristic zero, as follows by differentiating a local parameter
on the target. Thus \(i=3\), giving \(e_0=e_\infty=14\).
[Ramification of a map of curves](https://stacks.math.columbia.edu/tag/0C1B)

## The local residual norm forces odd contact

Work at the first endpoint, with \(T=x/z\) and local quadric parameter
\(q/z^2\), denoted again by \(q\). Choose a generator with \(A\) a
unit. Modulo \(q\), its equation is a unit times
\((U-k_1T^3)(U-k_2T^3)\). By Weierstrass preparation in \(U\), the
completed carrier is free of rank two over \(K=k[[T,q]]\), with basis
\(1,U\). The residual equation \(h\) in \(I_Y=(F,qh)\) cuts only the
heavy branch, with generic multiplicity seven. Its norm down to \(K\)
is consequently \(q^7\) times a unit. Indeed some power of \(q\)
belongs to \((F,qh)\) by entire support, so \(h\) is a unit on the
completed carrier after inverting \(q\). Over the generic point of
\(q=0\) the two roots are distinct, each of residue degree one, and
the orders of \(h\) are seven and zero.

Apply [R-0104](quadratic_residual_norm_parity.md#proof) to this completed carrier, with \(a(T)=k_1T^3\), \(b(T)=k_2T^3\) and norm exponent seven. The residual equation vanishes on the heavy branch and is nonzero on the simple branch. The lemma gives
\[
 e_0=3+\operatorname{ord}_T S(T,0),\qquad
 \operatorname{ord}_T S(T,0)\ \text{even},
\]
where \(h=P+US\). Thus \(e_0\) is odd, contradicting fourteen.

## Limitations

For a singleton, dividing the sextic restrictions by its equation
leaves two sections of class \((5,3)\). Their common zero scheme
would have length \(30\) on the quartic. Indeed the
[generic algebra](../arguments/carriers/sextic_pair_reduction.md#why-every-pair-is-generically-curvilinear)
is \(k(C)[v]/(v^9)\). If the restrictions shared another copy of
\(C\), the ruling bound gives generic length exactly two modulo \(q\).
Then \(q\) has \(v\)-order two, making its largest Jordan block of length
five, excluded by the [top-layer inequality](../arguments/torus/resolved_spectral_endomorphism.md).
Any other common curve would lie in \(Y\). The residual sections
therefore meet properly with intersection number \(2\cdot5\cdot3=30\).
This condition is feasible on \(Q\) itself. The pair \(a^5d^3,b^5c^3\)
puts length fifteen at each shared coordinate endpoint. Multiplying
each by the curve equation gives two \((6,6)\)-sections that lift to
sextics by the quadric restriction sequence. The
[explicit equation family](../arguments/torus/marked_first_moment_feasibility.md#what-the-equations-can-test-before-factoring-the-cycle)
realizes these restrictions with independently prescribed first-jet
residue and normalized spectral trace.
With other spectral marks present,
the local residual can have branches off \(Q\), changing its norm.

For actual sole support the
[cuts by powers of \(q\)](../arguments/carriers/sextic_pair_reduction.md#the-normal-profile-from-cuts-by-powers-of-the-occupied-quadric)
give a stronger pointwise test: the residual length at every point of
\(Q\) is even. In particular the restrictions with two length-fifteen
pieces cannot lift to a sole-support sextic pair.

## Review

Independent reconstructions checked the two chart transitions, the
connecting-map exponent, the ramification bound, and the local
finite-free norm with its generic multiplicities. The proof allows
singular sextic carriers and uses the entire translated support at
the steps excluding a ruling line and confining the residual to the
heavy quartic.

A complementary [paired-secant test R-0184](paired_secant_resultant_comparison.md) retains the same exceptional cycle and gives an eighth-power and parity comparison of the finite residual resultants. It leaves the identically zero secant resultant alternative open.
