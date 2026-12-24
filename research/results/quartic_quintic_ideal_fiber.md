---
id: STCI-R-0147
type: result
title: "The embedded quartic–quintic ideals over the opposite weighted pair"
scope: "#scope"
statement: "#statement"
proofs:
  - name: "link the reduced pair and recover the two generators"
    at: "#the-extra-layer-of-the-link"
    using: [STCI-R-0089]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "scheme fiber by the full Chow differential"
    at: "#the-tangent-space-to-the-chow-fiber"
    using: [STCI-R-0089]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "transport over the reduced translated Chow orbit"
    at: "#geometry-of-the-fiber"
    using: [STCI-R-0089, STCI-R-0118]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "relative-linkage geometric tangent proof in characteristic zero"
    at: "research/arguments/torus/quartic_quintic_relative_chow_tangent.md#setup-and-statement"
    using: [STCI-R-0089]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
  - name: "cubic-socle contact and second-order return, characteristic zero"
    at: "research/arguments/torus/cubic_socle_contact_recovery.md#recover-the-direction-from-binary-quadratics"
    using: [STCI-R-0089]
    review:
      state: accepted
      basis: reconstructed
      at: "#review"
---
# The embedded quartic–quintic ideals over the opposite weighted pair

## Scope

Let \(k\) be algebraically closed of characteristic different from two. In \(S=k[z,x,y,w]\) fix
\(C_\pm=[s^4:s^3t:st^3:\pm t^4]\). We take the fiber over the **full** Chow form
\(\operatorname{Ch}_{C_+}^{\,3}\operatorname{Ch}_{C_-}^{\,2}\) on the space of proper homogeneous \((4,5)\) CI ideals in the marked \(\mathbf P^3\).

## Statement

Put \(H=z^2y-x^3,\ J=y^3-xw^2,\ D=x^2y^2-z^2w^2\). The geometric points of the fiber are precisely the distinct ideals \((F_\lambda,G_\lambda)\) with \(\lambda\in k^\times\),
\[
 F_\lambda=\lambda zH-\lambda^{-1}wJ+D,\qquad
 G_\lambda=(\lambda x^2+yw)H+(\lambda^{-1}y^2+zx)J .
\]
The intrinsic torus \([z:x:y:w]\mapsto[z:rx:r^3y:r^4w]\) fixes the weighted cycle and acts transitively on these ideals. Once the quartic is fixed, the quintic representatives are \(cG_\lambda+L F_\lambda\) for \(c\ne0\) and \(L\) linear. In characteristic zero the scheme fiber of the line-resultant Chow morphism on this CI space is smooth and isomorphic to \(\mathbf G_m\).

In characteristic zero, [R-0118](quartic_quintic_cycle_image.md) gives the entire translated **cycle** image in this bidegree. Transporting the fixed fiber along that image shows that the entire translated **ideal** locus on geometric points is the ambient diagonal orbit of the explicit [R-0089 pair](quartic_quintic_nonzero_first_moment.md). For fixed spectral marks there is also the common scale of the two paired Chow factors. [Paired and spectral coordinates](../arguments/torus/chow_quintic_mate_partitions.md#4-recovering-the-paired-arrangement-from-the-spectrum)

## The extra layer of the link

Write \(Z=V(F,G)\) for an arbitrary pair in the fiber, \(Y=C_+\cup C_-\) for its reduced support, and \(R\) for the residual to \(Y\) in \(Z\). Linking once subtracts one copy of each branch. The difference between \(R\) and \(Y\) is therefore a single normal layer along the heavier branch. Its degree will determine the space of possible quartics.

The two syzygies of \((H,J,D)\) are the columns
\[
 (y^2,-z^2,x)^t,\qquad(w^2,-x^2,y)^t .
\]
Their signed minors give \((H,J,D)\) up to sign. This ideal has height two since \(H,J\) are coprime and both curves lie in its zero set. The Hilbert–Burch resolution has generator degrees \(3,3,4\) and relation degrees \(5,5\), hence gives a saturated Cohen–Macaulay curve of degree eight. It contains \(Y\), already of degree eight. Purity gives equality. The branches meet with length four at each endpoint and nowhere else. Indeed in \(z=1\) their ideals have sum \((y-x^3,w,x^4)\), and coordinate reversal gives the other length. Thus \(p_a(Y)=7\). [Hilbert–Burch, Theorem 20.15](https://www.math.ens.psl.eu/~benoist/refs/Eisenbud.pdf#page=501)

Algebraic linkage gives a pure Cohen–Macaulay residual of degree twelve, with \(I_Z:I_R=I_Y\). At either generic point the Artin CI is Gorenstein, and linking the reduced point removes its length-one socle. Hence \([R]=2[C_+]+[C_-]\) and \(Y=R_{\rm red}\). The linkage genus formula gives
\[
 p_a(R)=7+\tfrac12(4+5-4)(12-8)=17 .
\]
These facts use mutual algebraic residuals inside a Gorenstein scheme, allowing common components. [Franco–Kleiman–Lascu, Propositions 2.1 and 2.3](https://arxiv.org/pdf/math/0003075#page=3)

The kernel \(\mathcal N=\mathcal I_Y/\mathcal I_R\) of \(\mathcal O_R\to\mathcal O_Y\) is a line bundle on \(C_+\). Indeed \(\mathcal I_{C_+}\mathcal N\) vanishes generically on both curves, since a local ring of length two has square-zero maximal ideal. As a subsheaf of the pure \(\mathcal O_R\) it vanishes everywhere. Purity also makes \(\mathcal N\) torsion-free on the smooth \(C_+\), where it has rank one. Its Euler characteristic is \(-16-(-6)=-10\), so \(\mathcal N\simeq\mathcal O_{\mathbf P^1}(-11)\).

More generally, suppose a proper \((a,b)\) CI in \(\mathbf P^3\) has reduced support a pure locally Cohen–Macaulay curve \(Y\) and cycle \(2[Y]+[C]\) for a smooth integral component \(C\) of \(Y\). Linking \(Y\) gives the same line-bundle quotient on \(C\). Here \(\deg R-\deg Y=\deg C\), so the genus difference and Riemann–Roch give \(\deg\mathcal N=g(C)-1-(a+b-4)\deg C/2\). For the opposite pair the degree is strong enough to determine the quotient maps explicitly.

This identifies \(R\) by a quotient of the conormal of \(Y\) restricted to \(C_+\). It is the same kernel construction as Ferrand doubling, with the extra layer carried by just one component of the reduced union. The argument above supplies purity and the degree for this reducible support. [Bănică–Forster, §1](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf#page=3)

## The quotient determines a net of quartics

Since \(\mathcal O_{C_+}(1)=\mathcal O_{\mathbf P^1}(4)\), the images of \(H,J,D\) under the quotient are binary forms \(h,j,d\) of degrees \(1,1,5\). Restricting the two syzygies gives \(s^2\) and \(t^2\) times one relation,
\[
 t^6h-s^6j+st\,d=0 .
\]
Evaluation at \(s=0\) and \(t=0\) gives
\[
 h=\alpha s,\qquad j=\beta t,\qquad d=\beta s^5-\alpha t^5 .
\]
The pair \([\alpha:\beta]\) records the quotient up to scalar. Both entries are nonzero for an actual CI. For example, if \(\alpha=0\), writing \(F=L H+M J+\gamma D\) gives \(tM|_{C_+}+\gamma s^5=0\). Thus \(\gamma=0,\ M=0\), and \(F=L H\). The other axis similarly gives a reducible quartic. Any surface factor of \(F\) of degree \(e>0\) cuts \(G\) properly in a cycle made of quartics. Thus \(4\mid5e\), forcing \(F\) to be irreducible.

Under intrinsic torus pullback the quotient transforms as
\([\alpha:\beta]\mapsto[r^5\alpha:\beta]\) because \(H,J\) have weights \(3,9\) and \(t\mapsto rt\) on \(C_+\). We may take \((\alpha,\beta)=(1,-1)\). The normalized quotient kills the three quartics
\[
 U=(F_1,B,E)^t,\qquad B=xH+zJ,\qquad E=wH+yJ .
\]
They generate \(I_R\). To see this, introduce the quadratic columns
\[
 A=(xz+y^2,\ xw-z^2,\ wy-x^2)^t,\qquad
 A'=(wy+x^2,\ y^2-xz,\ w^2-yz)^t .
\]
Expansion gives \(A\times A'=U\). The minors generate a height-two ideal since they vanish on \(R\) and their ideal contains the proper pair \(F_1,G_1=xB+yE\) of R-0089. Hilbert–Burch gives the ideal resolution \(0\to S(-6)^2\to S(-4)^3\to (U)\to0\). The resulting saturated pure curve has degree twelve. Since it contains \(R\) of that same degree, equality follows. In particular every possible quintic for this residual is a combination of \(F_1,B,E\) with linear-form coefficients.

## Recovering the two generators

Write \(F=f\cdot U,\ G=g\cdot U\), with \(f\) a constant triple and \(g\) a triple of linear forms. Put \(n=f\times g\). Properness gives \(n\ne0\). The syzygy \(A\cdot U=0\) gives
\[
 (A\cdot n)\,U=(g\times A)F+(A\times f)G .
\]
Thus the cubic \(A\cdot n\) belongs to \(I_Z:I_R=I_Y\). On \(C_+\) in \(z=1,\ x=t\), its vanishing reads
\[
 (1-t^5)\bigl(n_1(t)+t^2 n_2(t)\bigr)=t(1+t^5)n_0(t),
 \qquad n_i(t)=n_i(1,t,t^3,t^4).
\]
The two factors \(1-t^5\) and \(t(1+t^5)\) are coprime when the characteristic differs from two, even in characteristic five. Since \(\deg n_0(t)\le4\), \(n_0=0\). The monomials of a linear form on \(C_+\) have exponents \(0,1,3,4\). Shifting these by two leaves only exponent three in common, hence \(n=c(0,y,-x)\) with \(c\ne0\).

Now \(f\cdot n=0\) forces \(F\) proportional to \(F_1\). With \(f=(1,0,0)\), the same cross product forces \(G\) proportional to \(xB+yE=G_1\) modulo \(F_1S_1\). Taking all pullbacks of this pair gives precisely the displayed family with parameter \(\lambda=r^{-5}\), and every such ideal occurs by R-0089. Distinct parameters give distinct quartic-generator lines since the coefficient of \(D\) is one and that of \(zH\) is \(\lambda\).

The [independent cubic-socle contact proof](../arguments/torus/cubic_socle_contact_recovery.md)
recovers the five intrinsic contact roots from actual last-layer
products, then the quartic and quintic from second-order return
in characteristic zero. This alternative is separate from the
linkage proof above, which retains its wider characteristic scope.
The [primitive normal determinant](../arguments/torus/quartic_quintic_normal_determinant.md)
computes the two quotient degrees and the socle attachment
orders of the explicit pair.

## The tangent space to the Chow fiber

In characteristic zero, could this family exhaust the geometric points and still miss infinitesimal directions? The proper-CI parameter space is the open part of the projective bundle of quintic lines in \(S_5/F S_1\) over \(\mathbf P(S_4)\). It is smooth of dimension \(34+51=85\). The \(35+56=91\) raw coefficients give all its tangent directions, with a six-dimensional kernel from rescaling the equations and adding a linear multiple of \(F\) to \(G\). The projective Chow morphism is the resultant of the two binary forms restricted to a variable line. [Source parameter space](../arguments/torus/chow_source_parameter_geometry.md#source-parameter-space-and-equal-degree-chow-fibers) · [Line resultant](../arguments/equations/global_equations_and_constructions.md#p-033-the-global-chow-resultant-certificate)

At \((F_1,G_1)\) it suffices to exhibit 84 independent differentials of ratios of evaluations of the **full** Chow form. Use the 85 lines with integer coefficients parametrized by
\[
 [z:x:y:w]=[a:b:ia+i^4 b:i^2a+i^8 b],\qquad 2\le i\le86 .
\]
Write \(S_i\) for the \(9\times9\) Sylvester matrix of the restricted forms. All \(\det S_i\) are units modulo 1013. The logarithmic derivatives
\[
 \operatorname{tr}(S_i^{-1}\delta S_i)-\operatorname{tr}(S_2^{-1}\delta S_2),
 \qquad 3\le i\le86 ,
\]
are the differentials of the evaluation ratios divided by their values. They factor through the projective Chow differential. Order the 91 monomial columns first by degree, then by nondecreasing variable-index tuples in the order \(z,x,y,w\), lexicographically. Removing zero-based columns \(31,66,74,81,85,86,87\) gives an \(84\times84\) determinant equal to \(326\bmod 1013\). Because all denominators are units at that prime, the rational determinant is nonzero in characteristic zero. Replay with standard Python using the [exact minor calculation](../computations/verify_quartic_quintic_chow_fiber.py).

An independent [short-graph jet calculation](../computations/verify_quartic_quintic_normal_jets.py),
recovered in the December 18–23 source audit, checks a \(196\times91\)
matrix over \(\mathbb F_{1013}\) of rank 84, annihilating the six
presentation directions and the \(\lambda\)-derivative. It also checks
the rational first-jet blocks and the heavy second-jet identity. This is
a finite diagnostic of a different normal-jet system, **not** a substitute
for the full Chow differential above. The
[independent relative-linkage tangent proof](../arguments/torus/quartic_quintic_relative_chow_tangent.md)
now reconstructs the scheme-fiber tangent from a necessary consequence
of fixing the full Chow form, actual dual-number linkage, and the
return syzygy, without identifying arbitrary short-graph jet tests
with the full Chow differential. It applies in characteristic zero.

The tangent dimension of the fiber is thus at most one. The family parametrized by \(\lambda\) gives local dimension one and a nonzero tangent in the quartic line. Equivariance transports this computation to every closed point of the fiber. Each such local ring has dimension and embedding dimension one, hence is regular. The fiber is smooth over the algebraically closed field. The parameter is recovered regularly as \(\lambda=[z^3y]F/[x^2y^2]F\) on the quartic-generator line. The two morphisms are inverse on closed points and both schemes are reduced, proving the isomorphism. The same minor also proves smoothness in characteristic 1013.

Characteristic three exhibits the distinction between the two proofs. The coefficient ratio still identifies the **reduction** with \(\mathbf G_m\). Over \(\epsilon^2=0\), the shears
\[
 (x,w)\longmapsto(x+\epsilon z,w-\epsilon y),\qquad
 (z,y)\longmapsto(z+\epsilon x,y-\epsilon w)
\]
fix \(C_-\) by the reparametrizations \(t\mapsto t+\epsilon s\) and \(s\mapsto s+\epsilon t\), respectively. Any first-order change of \(\operatorname{Ch}_{C_+}\) disappears on cubing, so both shears fix the full projective Chow form. At \(\lambda=1\) their variations of the quartic are \((z\partial_x-y\partial_w)F_1\) and \((x\partial_z-w\partial_y)F_1\). In the \(y^4,x^4\) coefficients these give \((1,0)\) and \((0,-1)\), while \(F_1\) and its nonproportional \(\lambda\)-derivative have zero in both positions. This gives at least three independent tangent directions. The scheme fiber is therefore nonreduced in characteristic three.

## Geometry of the fiber

The stabilizer of a marked ideal in the intrinsic torus is \(\mu_5\) in characteristic zero. The contact positions that move along the orbit encode the remaining choice of ideal. The fixed-cycle classification uses only the residual layer on the heavier branch and the return link. It applies regardless of singularities of the proposed quartic or coincidences among its residual contacts. In characteristic zero the five singular torus contacts on the heavier branch are consequently forced on every realizing quartic.

Over the reduced characteristic-zero Chow orbit, write the two homogeneous factors as \([w:u:v]\) and \([w:u:-v]\), the heavier one first. Its interior is the torus with \(U=u/w,\ V=v/w\). The section \(d_{U,V}=\operatorname{diag}(1,1,U,V)\) moves the normalized cycle to this pair. Acting by \(d_{U,V}\) and its inverse identifies the pullback of the CI space to this orbit with \(\mathbf G_m^2\times\mathbf G_m\). Forgetting the ideal drops \(\lambda\). Projecting further to the binary spectrum keeps \(U/V\), since the distinguished weight three recovers the heavier mark. Thus over a fixed spectrum the CI fiber **within this translated family** is \(\mathbf G_m^2\). [Chow orbit and spectral projection](../arguments/torus/chow_quintic_mate_partitions.md#projective-closures-and-the-spectral-diagonal)

In characteristic zero the reduced Hilbert-scheme closure of this fixed-cycle orbit is \(\mathbf P^1\). By properness the family extends to a morphism from \(\mathbf P^1\), finite and birational onto its image. At \(\lambda=\infty\) the torus ideal has equations \(u-1,(v-1)^3(v+1)^2\) in the chart \(z=1,\ x\ne0,\ u=y/x^3,\ v=w/x^4\). There \(H\) vanishes and \(J=x^9(1-v^2)\) survives. Coordinate reversal puts the restriction of \(J\) in the torus ideal at the other limit. Both projective limits lose their proper \((4,5)\) presentations, and they are distinct. [Projective limits and torus ideals](../arguments/torus/two_support_overlap_quadric_residual.md#moving-the-contacts-to-an-endpoint)

The normalization map also has nonzero tangent at each end. With \(h=1/\lambda\) the flat family contains \(zH+hD-h^2wJ\). On the central torus chart \(D=x^8(1-v^2)\ne0\), so the induced Hilbert family over \(h^2=0\) cannot be constant. Reversal gives the same conclusion at \(\lambda=0\). At either boundary point let \(A\subset B\) be the local ring of the reduced image in its finite normalization. There is one preimage, \(B\) is a DVR, and the residue fields agree. The nonzero tangent gives \(\mathfrak m_A B=\mathfrak m_B\). Hence \(B=A+\mathfrak m_A B\), and Nakayama on \(B/A\) gives equality. These are the only boundary points of this orbit closure in the Hilbert scheme.

## Limitations

The [mixed quintic family](../arguments/torus/quintic_mate_family.md#quartic-mates-in-the-mixed-family) has a precise locus for a degree-four mate. Whether a first mate of higher degree occurs on any other special member is open. The two Hilbert limits above exhaust the boundary of this CI orbit. Other components of the full Hilbert–Chow fiber would require their own analysis. Existence of a homogeneous complete intersection supported solely on \(C_+\) in characteristic zero remains open.

## Review

The residual quotient and its syzygies, the return link, both generator spaces, and the torus normalization were independently reconstructed. Direct mutual colons and Hilbert–Burch identities were also checked in Macaulay2 over the rationals and in characteristics 3, 5, 7 and 11. An independent calculation by deformation and interpolation of univariate resultants reproduced the displayed minor \(326\bmod1013\). Separate checks covered the presentation quotient, tangent-dimension argument, characteristic-three shears, mixed-quintic coefficient comparison, product over the reduced orbit, and the nonzero tangent at each Hilbert boundary point.

The [two-contact normal graph control](../arguments/torus/paired_contact_reconstruction.md#the-actual-quarticquintic-control) computes the same pair’s balanced graph on the heavier branch from quadric and paired-secant cuts, not the full ideal fiber.

The December 18–23 alternative relative-linkage and cubic-socle
proofs were also subjected to independent creative, constructive,
correctness, literature, editorial and final integrated critic
review. Fresh independent verification reconstructed the
full-Chow-fixed plane section and disjoint trace splitting,
relative linkage flatness over dual numbers, the conormal
modification and return syzygy, and the seven raw tangent
vectors. In the cubic-socle argument the source omitted the
proportional-st possibility for binary quadratics: the repaired
proof excludes it using irreducibility of the quartic and
its homogeneous coefficient relation. Independent symbolic
checks verified the cross products, Segre factorization,
coefficient matrix, determinants and second-order return
identities. The original short-graph script was separately
replayed (196 by 91, rank 84, seven independent kernel
directions); that diagnostic remains distinct from a full
Chow differential comparison. The alternative proofs concern
characteristic zero, preserving the prior wider-characteristic
classification and full Chow minor.
