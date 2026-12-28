# Two local smooth cuts for arbitrary mixed degrees

Work on the fixed quartic over an algebraically closed field of characteristic zero. Let \(F_a,G_b\) give a proper CI \(Z\) supported only on \(C\), of generic orders \(1,q\) with \(q\ge2\), and length \(n=ab/4>q\). Write \(E_1=\mathcal O(-\ell)\), \(E_i=E_1^i(D_i)\) for the saturated layers, \(A=D_2, U=D_{n-1}\). The first normal symbol of \(F\) lies in the kernel line of \(N_C^*\to E_1\), twisted by \(a\). Write its divisor as \(S\). By [the saturated flag and socle formulas](../../../arguments/normal-geometry/curvilinear_genus_and_defects.md)
\[
 \deg S=4a-14+\ell,\quad \deg U=(n-1)\ell+14-4(a+b),\quad \ell\le7.
\]

The effective divisors
\[
 D=U-(q-1)S,\qquad
 W=2U-(n-2)A-(q-1)(S-A)
\]
have a useful local meaning. In local coordinates \((t,x,v)\) with \(C=(x,v)\), take \(v\) to generate \(E_1\) and \(x\) in the kernel direction. Then \(x=\beta v^2+O(v^3)\) generically with actual pole order \(A_p\) for \(\beta\). At a point \(p\), on the smooth surface \(v=0\), write \(F=xf,G=x^qg\). Then \(I_p(f,g)=D_p\). On \(x=\lambda(t)v^2\) with \(\operatorname{ord}_p(\lambda-\beta)=-A_p\) write \(F=v^2 f_*,G=v^{q+1}g_*\). Then \(I_p(f_*,g_*)=W_p\). The extra power in \(G\) follows because the degree-\(q\) normal form vanishes on the first direction, as \(n>q\). The two cut equations on \(Z\) have generic orders one and two and unit leading sections in the corresponding saturated layers. [CF1](../../../arguments/normal-geometry/curvilinear_genus_and_defects.md#determinant-of-a-cartier-cut) gives punctual lengths \(U_p,2U_p-(n-2)A_p\). Subtract the intersections against the extra common-curve factors in the second defining equation, of lengths \((q-1)S_p\) and \((q-1)(S_p-A_p)\), respectively. This proves both identities. One may sharpen the second formula by extracting more powers of \(v\) from \(G\) when available.

On any smooth auxiliary surface containing \(C\) whose equation has generic order one on \(Z\), write \(\Theta\) for its saturated first-symbol divisor. Divide \(F,G\) on the surface by one and \(q\) copies of \(C\) respectively and denote the resulting equations by \(R_F,R_G\). CF2 gives the intersection-length divisor
\[
 [R_F\cdot R_G]=D+(n-q)\Theta.
\]
Indeed the full punctual divisor is \(U+(n-1)\Theta\), while \(R_F|_C\) has divisor \(S+\Theta\) by the conormal sequence. This explains why a single agreement of normal directions requires a large intersection on the fixed quadric. If \(b=3q\) and the auxiliary surface is the containing quadric, \(R_G\) is a union of \(2q\) rulings counted with multiplicities, and each one meets \(R_F\) in degree \(a-3\). For \(p\in\Theta\), the multiplicity \(j\) of its ruling therefore satisfies \(j(a-3)\ge(n-q)\Theta_p+D_p\).

In type \((6,6;1,2)\), effectivity gives \(7\ell-44\ge0\), hence \(\ell=7\), and \(27-6\deg A\ge0\). [The constant direction calculation](../../../arguments/carriers/sextic_pair_reduction.md#the-constant-direction-triple-and-its-actual-defects) gives \(\deg A\ge2\), hence only degrees two through four occur before the arguments in [the low-degree test](../checks/constant/low.md) and [the ruling argument](../checks/constant/mixed.md). This removes dependence on both prior mixed-order blowup counts. For the mixed direction normalized by \(x=u+v\), \(\Theta=[2]\), forcing the ruling through this parameter to have multiplicity at least three.

The inequalities extend pointwise to an arbitrary generically curvilinear pair after replacing one equation locally by a combination killing its first normal row. Take \(S\) to be the common first-row zero divisor, and take \(q=2\) as a lower bound on the new order, assuming \(n>2\). The local change is invertible over the completed curve parameter ring, so the two local length formulas hold. For this variant \(\deg S\) need not equal \(4a-14+\ell\), and the new second equation need not be a single global homogeneous form. The equality with ruling multiplicities uses a genuine global equation of degree \(3q\).

## Comparing with the degree-ten gcd

The accepted degree-ten residual gcd theorem STCI-R-0130 applies to this same pair. Write \(S\) for the common first-symbol zero divisor of the two defining equations in the saturated kernel line. The residual quadric gcd is \(S+\Theta\), because on dividing by one copy of \(C\) on \(Q\), the two rows restrict to their respective first scalar times the common agreement factor, with zero divisor \(\Theta\) of degree \(8-\ell\). Quadric order one is supplied by the all-pair sextic reduction. Thus for \(\ell=5\) we have \(\deg S\ge7\). But \(S\le D_8\) by the first smooth cut above, whereas \(\deg D_8=8\ell-34=6\). Explicitly, over the local curve DVR invertibly combine the two equations to make the first row \(hm,0\), with \(h\) of order \(S_p\). On \(v=0\) remove the common \(m\). The remaining second equation is a multiple of \(m\), giving residual length at least \(S_p\). CF1 gives total length \((D_8)_p\). This does not assume a global order-two pencil member. This step uses the full strength of R-0130.

## A further local test

Assume a singleton sextic CI in the fixed problem. Write \(S\) for
the common first-symbol divisor, \(A=D_2,\ B=D_3,\ T=D_4\).
Then coefficientwise
\[
 S\ge B,\qquad 6T-5B-2A-S\ge0 .
\]
The proof uses [CF1](../../../arguments/normal-geometry/curvilinear_genus_and_defects.md#determinant-of-a-cartier-cut).
Everything is in a completed local threefold at one point. We use
the same letters for multiplicities there. Write \(D\) for the DVR
on the support, \(v\) for a lift of the first-layer generator and
\(m\) for an adapted kernel parameter. Thus on the generic curve
\(m=\beta v^2+\gamma v^3+\cdots\).
Choose the first equation \(F\) with minimal first-symbol order \(S\),
and change the second \(G\) by subtracting a local multiple so its
first symbol vanishes. The first coefficient of \(F\) is \(w m\)
with \(\operatorname{ord}w=S\).

When \(A=0\), cut by \(m-\beta v^2+\lambda v^3=0\) for general \(\lambda\).
Its order-three coefficient \(\gamma+\lambda\) has order \(-B\),
because the order-three layer is generated by this equation and \(v^3\).
On this smooth surface \(F=v^3 f,\ G=v^4g\) and
\(f|_{v=0}=-w(\gamma+\lambda)\) has order \(S-B\).
After dividing out \(v^3\), the residual quotient by \((f,vg)\)
surjects onto the length \(S-B\) quotient by \((f,v)\).

When \(A>0\), write \(\beta=N/\delta\) with \(N\) a unit and
\(\operatorname{ord}\delta=A\). Cut instead by
\[
 R=\delta m-Nv^2+\lambda vm .
\]
The functions \(\delta m-Nv^2,vm,v^3,m^2\) generate the generic
order-three ideal contracted to the regular local ring. Indeed
modulo these functions every element reduces to a linear combination
of \(1,v,m\) over \(D\) and these are generically independent. Thus
\(\delta\gamma+\lambda\beta\) has order \(-B\) for general \(\lambda\),
using \(A>0\) and \(m^2\) of order at least four.

On \(R=0\) one has \(v^2=(\delta+\lambda v)m/N\), and \(m\)
is regular, cutting the pure double with algebra \(D[v]/v^2\).
There \(F=m f\), and its quotient satisfies
\[
 f\bmod m=-v w(\delta\gamma+\lambda\beta)/N .
\]
To check this, write the terms \(w m+\psi v^2+\mu mv+\xi v^3\)
of \(F\). Their generic cancellations give
\(\psi=-w\beta,\ \mu\beta+\xi=-w\gamma\).
All omitted terms are multiples of \(m^2\) on the cut.
The same formula for \(G\), with \(w=0\), gives \(G=m^2g\).
The displayed coefficient forces \(S\ge B\).
Dividing out \(m\) gives a surjection
\[
 \mathcal O_R/(f,mg)\ \longrightarrow\ \mathcal O_R/(f,m)
    \simeq D\oplus(D/(\pi^{S-B}))v .
\]
Its kernel has finite length, since both sides have generic length one
along the support. Consequently the source torsion surjects onto the
length \(S-B\) torsion in the target.

In both cuts the divided quotient has exactly the punctual torsion of
the undivided quotient, by the multiplication sequence with pure
remaining quotient. By CF1 this torsion has length
\(6T-6B-2A\). This proves both inequalities. No global pencil
member of order two is needed.
