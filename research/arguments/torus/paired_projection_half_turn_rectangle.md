# Paired projections and the reflected transverse rectangle

**Scope.** The rectangle bounds concern an actual proper characteristic-zero
\((a,b)\) CI \(Z\), \(a\le b\), whose reduced support is the fixed quartic
\(C=[s^4:s^3t:st^3:t^4]\) in coordinates \([z:x:y:w]\). These are necessary
conditions, not a singleton exclusion. The two-cut residual control below
does not assume singleton support, and works in any characteristic.

## What the projection geometry sees

The [paired projections](endpoint_projection_product_recovery.md) recover
the pure embedded scheme, not just the endpoint plane cuts. Over the common
base coordinate \(\rho=y/x\), their other coordinates are \(A=z/x\) and
\(B=w/x\). On the fixed quartic \(\rho=r^2\). The two points over generic
\(\rho\) are interchanged by \(\tau:(A,B)\mapsto(-A,-B)\), the ambient
half-turn. The two **individual** projected schemes have this symmetry:
at each point each projection is a fat point in a smooth line, determined
by its length, and the two lengths agree by conjugation over \(k(\rho)\).
No assertion about independent nongeneric projected fibers is needed.

The geometric area proof is a variant of the
[existing symplectic formula](chow_hilbert_symplectic_form.md#1-an-exact-pullback-formula).
The cone slices over \((z,w)\) form a finite flat family of plane schemes,
since the binary central equations are coprime. Pull back the Hilbert-scheme
symplectic form. Homogeneity makes this pullback a constant multiple of
\(dz\wedge dw\). If \(\tau\) preserves the scheme, the family is even in
\((z,w)\), so its differential at the vertex vanishes; the form is then zero
everywhere. Over the generic base a singleton gives four sheet motions
related by \((x,y)\mapsto(\zeta x,\zeta^3y)\) with \(\zeta^4=1\). Each is
étale in the slice plane, and their area contributions coincide rather than
cancel. The weighted-sum interpretation for repeated sheets follows from
the symplectic form on Hilbert–Chow strata (translation accounts for the
motion of the support, and the centered punctual fiber is isotropic;
see [Nakajima](https://doi.org/10.1090/ulect/018)). Thus any singleton must
break the symmetry in the **paired** structure. On an arrangement the
contributions of different translates can cancel; nonzero area is allowed
on the full repeated-arrangement locus.

## The containing CI and its missing strips

Put \(m=ab/4\),
\[
 H=z^2y-x^3,\qquad K=y^3-xw^2.
\]
At the generic point of \(C\) these are two regular normal parameters
after trivializing the ambient degree. Indeed \(H/x^3=\rho A^2-1\)
and \(K/x^3=\rho^3-B^2\) are transverse at either matched point.
Let \(\alpha,\beta\) be their respective nilpotence indices in the
local algebra of \(Z\); they are exactly the two individual projection
lengths. By purity \(Z\subset V(H^\alpha,K^\beta)\), and the box also
contains \(\tau Z\) because both cubics are odd. Its reduced support is
\(C\), the opposite translate with \(w\) replaced by \(-w\), and
\(V(x,y)\). Indeed in the torus the cubics give \(y=x^3,\ w=\pm x^4\)
in \(z=1\); the coordinate boundary gives \(x=y=0\). The two normal
equations are independent generically along each component, including
the line, so each has length \(\alpha\beta\).

Let \(c\) be the generic length of \(Z\cap\tau Z\) along \(C\) and put
\(L=\lceil(4b-7)/7\rceil\). The [half-turn overlap
bound](../../results/torus_quotient_movement_bounds.md) gives \(c\le m-L\).
This length is that of the common quotient of the two local ideals;
using a different separating longitudinal coordinate does not change it.
The union exact sequence gives generic length \(2m-c\), proving
\(\alpha\beta\ge m+L\). In particular neither individual projected length
is one, since if it were, the other axis alone would generate the local
algebra and have length \(m\).

There is a sharper bound from the **actual cubic sections**. Set
\(u=\operatorname{length}_C(Z\cap V(K))\),
\(v=\operatorname{length}_C(Z\cap V(H))\), \(p=\alpha-u\), \(q=\beta-v\),
and \(s=p+q-\mathbf 1_{\{p>0,\ q>0\}}\). Then
\[
 \alpha\beta-m\ \ge\ \max\{L+s,\,\beta p,\,\alpha q\},\qquad s\ge1.
\]
Here is a proof in the completed two-dimensional regular local ring with
parameters \(h,k\) corresponding to \(H,K\) and maximal ideal \(\mathfrak m\).
Write \(J=(F,G)\) there. If \(p=q=0\), a dependence of \(h^\alpha,k^\beta\)
in \(J/\mathfrak m J\) restricts to both axes. The axis orders of
\(\mathfrak m J\) are \(u+1,v+1\); both scalar coefficients must vanish.
Nakayama would make these powers generate \(J\), contrary to the overlap
bound. Thus at least one deficit is positive.

A relation restricting to a unit times \(h^u\) on \(k=0\), multiplied
by \(k^{\beta-1}\), gives \(h^u k^{\beta-1}\in J\).
The analogous relation is \(h^{\alpha-1}k^v\in J\).
These are global homogeneous relations on \(Z\) by purity and hold on
\(\tau Z\) as well. Inside the box's monomial basis they remove a strip
of \(p\) monomials and a strip of \(q\) monomials, with one common corner
when both strips are nonempty. The union length is therefore at most
\(\alpha\beta-s\). Independently the \(k\)-power filtration has \(\beta\)
layers, each a quotient of the \(k=0\) section of length \(u\), so
\(m\le\beta u\); likewise \(m\le\alpha v\). These prove the bound without
requiring either carrier to be normal or the local algebra curvilinear.

## What the global cubic sections require

The [cubic-carrier exclusion](../../results/quartic_carrier_exclusion.md)
gives \(u,v\le\lfloor(3a-1)/4\rfloor\) by Bézout: neither generator
can have a cubic factor containing \(C\), since the other generator
would then be a sole-support mate to that cubic, and equality in the
cubic intersection degree would itself give such a mate.

One can also read both sections at the opposite endpoint. For a degree
\(d\) form \(P\) with order \(n>0\) on \(C\) in \(H=0\), normalize the cubic
using \(z=s^3,\ x=s^2t,\ y=t^3\), with \(w\) of weight three.
The preimage of the marked curve has prime equation \(sw-t^4=0\), and
the map is an isomorphism in the relevant projective torus coordinates.
The pullback of \(P\) is divisible by \((sw-t^4)^n\). Write the residual
as \(S_0+sS_1+\cdots\). The pullback has no linear term in \(s\), giving
\(t^4 S_1=nw S_0\). In characteristic zero, either the restriction to
the singular line \(V(z,x)\) is zero, or its pullback to \(s=0\) is
divisible by \(t^{4(n+1)}\). In the line coordinate \(y/w=t^3/w\) this
is order at least \(\lceil4(n+1)/3\rceil\) at \(p_\infty\).
Reverse coordinates for \(K\). Since at least one generator does not
contain each line, \(u,v\le\lfloor(3b-4)/4\rfloor\) as well. This uses
the same missing-normal-coefficient mechanism as the
[positive-characteristic descent calculation](../arithmetic/positive_characteristic_constructions.md).

## A geometric limit of tests using only the cuts

Let \(Q=xy-zw\) and \(L_0=V(z,w)\). For any proper pair through \(C\)
of degrees at least four disjoint from \(L_0\), choose a point \(P\) off
\(V(zwQ)\). Adding a multiple of \(zwQ\) to each equation, with the
remaining degree filled by a form nonzero at \(P\), makes both vanish
at \(P\). It fixes both endpoint plane cuts and the entire first
normal jet along \(L_0\). The unchanged coprime restrictions on
\(L_0\) keep the new pair proper; purity puts \(P\) on a residual curve.
This is a complement to the broader [fixed-depth limitations](../../results/fixed_depth_determinant_incidence.md),
not a control preserving the full paired projection or the resolved
endpoint neighborhoods. Those richer data detect the change.

The box gives a precise linkage question: the residual in the box has
length at least \(L+s\) along \(C\) itself, as well as the other translate
and the line. The bounds do not determine which selected local pieces
have a common two-equation realization with the prescribed homogeneous
degrees. Purely local examples such as \((h-k-k^2,k^m)\), \(m\ge3\),
have two thick projections and a reflected overlap of length two under
simultaneous negation; the remaining problem is genuinely global.


## Separate mixed-product controls

The [recovered explorations, §§7–9](../../investigations/proof-audit/dec31-source-reconciliation/pages/explorations.md)
compare, in \(K_0[h,k]/(h^n,k^n)\), \(n\ge3\), the elements
\(h^{n-1}+k^{n-1}\) and \(\sum_{i=0}^{n-1}h^ik^{n-1-i}\).
They have the same axial restrictions, indices \(n\) and last lengths one,
but annihilator quotients of lengths \(2n-2,n\). For
\(H=z^2y-x^3,\ K'=y^3-xw^2\), the reported supported classes modulo
\((H^p,K'^q)\) are the kernel of multiplication by
\((xy-zw)^{p+q-1}\). The reported rank 1330/1330 in degree 18 modulo
1009 and 1000003 covers only \((a,b;p,q)=(12,12;7,7)\).
For \(n=ab/4\ge3,\ p=q=n,\ a+b\le3n+3-5\lceil n/2\rceil\),
the supported length-\(n\) control still has a cubic \(H-K'\) in its
colon, impossible for CI generators of degrees at least five.
These are bounded comparisons from the recovered note, not a general
mixed-product theorem or a CI construction.
