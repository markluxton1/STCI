# Quasiprimitive Multiplicity Five on the Rational Quartic

Work over an algebraically closed field of characteristic zero and write $\mathcal O(n)$ for intrinsic degrees on the parameter $\mathbb P^1$. **P-016** classifies the two possible numerical types for a $(4,5)$ pair on any smooth rational quartic. **P-025** excludes both types by the embedded extension calculation on $C_0=[s^4:s^3t:st^3:t^4]$, giving the degree-pair exclusion **P-040**. **P-038** separately identifies the first-normal defect scheme of type B. The [stronger quartic-carrier theorem](Quartic%20carriers%20for%20the%20monomial%20quartic%20in%20characteristic%20zero.md) also closes the degree pair for $C_0$. The multiple-structure proof supplies precise information about the required local extensions.

## Two necessary types for every smooth rational quartic

For a hypothetical pair, $X=V(F_4,F_5)$ is a codimension-two complete intersection with generic multiplicity $20/4=5$ on $C$. Each carrier has generic normal order one by the [low-degree thick-carrier lemma](Geometry%20and%20low-degree%20carriers%20of%20a%20rational%20quartic.md). By [First Normal Factors on the Blowup](First%20Normal%20Factors%20on%20the%20Blowup.md), their first symbols are proportional. The generic transverse algebra is curvilinear of length five, so $X$ is quasiprimitive and its first graded layer is a line quotient $N_C^*\twoheadrightarrow L$.

The Bănică–Forster filtration of a quasiprimitive multiple curve has graded layers $E_i=L^i(D_i)$ with effective defect divisors. Boratyński's local complete-intersection criterion gives perfect multiplication pairings $E_i\otimes E_{4-i}\to E_4$. The identifications with the inclusions of $L^i$ give $D_4=2D_2=D_3$. Write $D=D_2$. The five layers are

$$
\mathcal O_C,\quad L,\quad L^2(D),\quad L^3(2D),\quad L^4(2D).
$$

Writing $l=\deg L,\ d=\deg D$, their Euler characteristics sum to $5+10l+5d$. A $(4,5)$ complete intersection has arithmetic genus $1+20(4+5-4)/2=51$, hence $2l+d=-11$. The quotient of $\mathcal O(-7)^2$ requires $l\ge-7$, and effectivity requires $d\ge0$.

| Type | $\deg L$ | $\deg D$ |
| --- | ---: | ---: |
| A | $-7$ | $3$ |
| B | $-6$ | $1$ |

The positive defect changes the double-to-triple problem. In [Primitive Triples and Quadratic Normal Transitions](Primitive%20Triples%20and%20Quadratic%20Normal%20Transitions.md), a primitive extension asks for a retraction to $L^2$. Here the next map is an epimorphism to $L^2(D)$ compatible with $L^2\hookrightarrow L^2(D)$, so a nonzero primitive obstruction may be killed after multiplication by the section of $\mathcal O(D)$. The corrected map must still be surjective at the zeros of that section.

## Type A on the monomial quartic

Use the split normal frames of [Primitive Triples and Quadratic Normal Transitions](Primitive%20Triples%20and%20Quadratic%20Normal%20Transitions.md#the-obstruction-on-the-monomial-quartic). On the finite quotient chart take $m=u+\theta v$, $\ell=v$, with quadratic class $h_\theta$ as in that calculation. A defect section $\delta=d_0+d_1z+d_2z^2+d_3z^3$ must kill the class in $H^1(\mathcal O(-4))$. The equations for its Laurent coefficients, after clearing a common scalar, have matrix

$$
\begin{pmatrix}
0&-1&2\theta&-4\theta^2\\
-1&2\theta&-4\theta^2&8\theta^3\\
2\theta&-4\theta^2&8\theta^3&0
\end{pmatrix}.
$$

For $\theta\ne0$ the minor in columns $0,1,3$ is $-16\theta^4$. The unique projective kernel gives $\delta_U=z(z+2\theta)$ as a section of $\mathcal O(3)$, with a third zero at infinity. Since $\delta_Uh_\theta=6\theta^4z^{-4}-3/8$, the unique gluing corrections are $\gamma_U=3/8,\ \gamma_V=6\theta^4$, with $\delta_Uh_\theta+\gamma_U=z^{-4}\gamma_V$. The triple ideal has generators

$$
A_3=\delta m-\gamma\ell^2,\qquad B_3=m\ell,\qquad C_3=m^2,\qquad T_3=\ell^3 .
$$

At $\theta=0$, the killing sections are $\delta_U=z^2(d_2+d_3z)$, with $\gamma_U=3(d_2+d_3z)/8,\ \gamma_V=0$. At the missing quotient point $m=v,\ \ell=u$, the class $3z^{-5}$ requires $d_2=d_3=0$, giving $\delta_V=w^2(d_0w+d_1)$, $\gamma_U=0,\ \gamma_V=3(d_0w+d_1)$. In either case the homogeneous linear factor supplies a common zero of $\delta,\gamma$, including the endpoint if the factor vanishes there. The fiber ideal becomes $(m\ell,m^2,\ell^3)$ and has length four, violating the required triple epimorphism.

The torus automorphism scaling $(z,u,v)$ by $(c,c^4,c^3)$ sends $\theta$ to $\theta/c$, so it suffices to treat $\theta=1$ on the remaining chart. In the next extension to $L^3(2D)=\mathcal O(-15)$ the prescribed images of $(A_3,B_3,C_3,T_3)$ are $(\rho,\gamma\delta,0,\delta^2)$. Over the overlap all second-chart coefficients are evaluated at the moving coordinate $W=(z^3+a)/(z^4+b)$. The exact cocycle and unique gluing corrections are

$$
\begin{aligned}
h_3&=z/16+1/4+8z^{-5}-64z^{-6}-144z^{-7},\\
\rho_U&=-(z+4)/16,\qquad \rho_V=8-64w-144w^2,\qquad
\rho_U+h_3=z^{-5}\rho_V(1/z).
\end{aligned}
$$

The three zeros of $\delta$ have nonzero $\rho$ values, so the quotient is epimorphic. Its quadruple kernel ideal is generated by

$$
 E=\delta A_3-(\rho/\gamma)B_3,\qquad
 F=m^2,\qquad H=\delta m\ell-\gamma\ell^3,\qquad T=\ell^4 .
$$

The final layer is $L^4(2D)=\mathcal O(-22)$. Local reference quotient maps send $(E,F,H,T)$ to $(0,\gamma^2,\rho,\delta^2)$. These regular assignments can be computed at the generic point by solving $E=0$ for $m$ to order four in $\ell$. They respect the generator relations on the full chart because the target is torsion-free and the relations map to zero generically. In particular the calculation covers the defect points, and $\gamma^2$ is a unit. The maps agree on the $F,H,T$ transitions and their discrepancy on $E$ is a class in $H^1(\mathcal O(-9))$, from $\operatorname{Hom}(\mathcal O(-13),\mathcal O(-22))$. In the P-025 normalization its eight Laurent coefficients are

$$
 \left(-\frac{15}{512},-\frac5{256},\frac5{128},-\frac5{64},
       \frac5{32},-\frac5{16},\frac58,\frac{15}{4}\right).
$$

The pinned exact moving-coordinate calculation gives $8/3$ times this vector in its chosen frame. The nonzero class closes the unique epimorphic quadruple route.

## Type B on the monomial quartic

Represent the epimorphism $\mathcal O(-7)^2\to\mathcal O(-6)$ by $(a_0+a_1z,b_0+b_1z)$ with $a_0b_1-a_1b_0\ne0$. This condition ensures the linear forms have no common zero on $\mathbb P^1$. All transition coefficients must be evaluated at the same moving $W$ used for type A. Replacing $W$ by $1/z$ before expanding changes the extension classes.

**Dense chart $b_0b_1\ne0$.** Normalize $b_0=b_1=1$, $(r,s)=(a_0,a_1)$. The three Laurent coefficients $c_1,c_2,c_3$ of the second-neighborhood class give the killing-section determinant $c_1c_3-c_2^2$. The next extension elimination yields

$$
(2s-1)^3(2s+1)(12s^2+20s+11)^3 .
$$

The chart and epimorphism checks leave a unique quadruple at $(r,s)=(0,-1/2)$. The corrections are

$$
\begin{aligned}
(\delta_U,\delta_V)&=(-4z,-4),\\
(\gamma_U,\gamma_V)&=(\tfrac32z^2+3z+2,0),\\
(\rho_U,\rho_V)&=(-(36z^4+108z^3+136z^2+72z+16),0).
\end{aligned}
$$

The final generator on the other chart is $F_V=-64m_V$. The moving-$W$ reduction gives $h_4=-8P/(Qz)$ with $Q=3z^2+6z+4$ and

$$
P=81z^8+486z^7+1341z^6+2160z^5+2204z^4
   +1464z^3+656z^2+224z+64.
$$

Since $P-16Q$ is divisible by $z$, the difference $h_4+128/z$ is regular on $D(Q)\subset\mathbb A^1_z$. On the other chart $\mathbb P^1\setminus\{0\}$ the $\mathcal O(-12)$ coboundaries begin at exponent $-12$ in the $z$-frame. Thus the terminal obstruction is $[-128z^{-1}]\ne0$ in $H^1(\mathcal O(-12))$.

**Boundary $b_0=0$.** Normalize $a_0=b_1=1,\ a_1=t$. The rank equation is $q(t)=1-8t^2+12t^4-72t^6=0$. The next obstruction in $H^1(\mathcal O(-7))$ has first coordinate $-24t(36t^4+3t^2+1)$. With $x=t^2$ the exact identity

$$
3(20x+3)(1-8x+12x^2-72x^3)
 +4(30x^2-3x+2)(36x^2+3x+1)=17
$$

makes that coordinate a unit on the rank-one scheme, since $t$ is also a unit there.

**Reversal and the residual corner.** Coordinate reversal acts in these frames by

$$
(a_0,a_1,b_0,b_1)\longmapsto(b_1/2,b_0/2,2a_1,2a_0)
$$

up to common scale. It takes $b_1=0,\ a_0\ne0$ into the dense chart. In the invariant corner $a_0=b_1=0,\ a_1b_0\ne0$, set $b_0=1,\ a_1=t$. The second-neighborhood coefficients satisfy

$$
c_1=c_3=0,\qquad c_2=(2t+1)(12t^2+4t+3)/8 .
$$

Rank one is impossible here. Rank zero occurs at $t=-1/2$ and the two roots of $12t^2+4t+3$. At all three points the raw representative $h_2$ vanishes identically and a proposed killing section $\delta\in H^0(\mathcal O(1))$ must satisfy $\delta_Uh_2+\gamma_U=z^{-3}\gamma_V$. Therefore $\gamma=0$ by $H^0(\mathcal O(-3))=0$. Every nonzero $\delta$ vanishes somewhere. Its zero has fiber ideal $(m\ell,m^2,\ell^3)$ and basis $1,m,\ell,\ell^2$, while away from the zero the basis is $1,\ell,\ell^2$. This length jump defeats flatness and epimorphism for every proposed triple in the corner. These charts exhaust the epimorphic quotient locus, completing P-025 and P-040 for $C_0$.

## The first-normal Fitting divisor of type B

For a hypothetical type-B intersection put $J=I_C$, $I=I_X$. The map $\phi:I/JI\to J/J^2$ has local columns $h\ell,k\ell$ in the primitive horizontal direction $\ell$. With that direction as the first basis vector, $\operatorname{Fitt}_1(\operatorname{coker}\phi)=(h,k)=\mathcal O_C(-A)$, where $A=(h)_0\wedge(k)_0$. The cokernel has generic rank one, which gives the Fitting index $1$.

To compute the same ideal from the filtration, use $J=I_0\supset I_1\supset I_2\supset I_3\supset I_4=I$ and a local equation $a=t^d$ for $D$. The corrected Bănică–Forster formula for the quadruple is

$$
J=(x,y),\qquad I_1=(x,y^2),\qquad B=ax-y^2,\qquad
I_3=(P,Q,R)=(aB-xy,\ yB,\ x^2).
$$

The second generator is $y(ax-y^2)$. The author reprint's §3.9(ii) drops the $x$, giving a generic length-one ideal if read literally. The corrected formula gives length four both where $a$ is a unit and at a zero of $a$. Modulo $J^2$ its image is $a^2 M$, where $M=I_1/J^2$.

The final epimorphism $\beta:I_3/JI_3\to L^4(2D)$ has kernel $I_4/JI_3$ and extends the inclusion $L^4\hookrightarrow L^4(2D)$. The identity

$$
y^4=a^2R-yR-xP-yQ
$$

gives $y^4\equiv a^2\bar R\pmod{JI_3}$. Compatibility and cancellation in the line target force $\beta(\bar R)$ to be a unit. Subtract a suitable multiple of $\bar R$ from $\bar P$ to put it in $\ker\beta$. Since $R\in J^2$, this gives a generator $a^2x$ in the image of $I_4$ modulo $J^2$. The inclusion $I_4\subset I_3$ gives the opposite containment, so $\operatorname{Im}\phi=M(-2D)$. Locally the cokernel is $\mathcal O_C\oplus\mathcal O_C/(a^2)$ and the same Fitting ideal is $\mathcal O_C(-2D)$. Therefore

$$
A=2D\qquad\text{scheme-theoretically}.
$$

With $\deg D=1$, the [pole stratum](Quartic%20and%20Quintic%20Jets%20and%20Pole%20Divisors.md) collapses to $(\deg A,\deg P_{\rm pole},\deg Z)=(2,6,10)$. This is a first-normal identity, while P-025 uses higher extensions to give the exclusion. The unrestricted characteristic-zero STCI question remains open. The positive-characteristic controls include an [actual $(4,5)$ pair in characteristic five](Explicit%20positive-characteristic%20pairs%20for%20the%20monomial%20quartic.md), where the type-A terminal vector vanishes. The type-B chart formulas also have explicit coefficient restrictions, including the boundary identity with constant $17$.

## Sources

- Classification, exact exclusion and degree-pair proof, `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md` (P-016, lines 1362–1418, P-025, lines 2194–2388, and P-040, lines 3590–3634).
- Fitting divisor and corrected local ideal, `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md` (P-038, lines 3391–3513).
- Multiple structures, extension epimorphisms and the local formula, Bănică–Forster, §§2.4, 3.7 and 3.9(ii). The graded multiplication criterion uses Boratyński, *Locally complete intersection multiple structures on smooth algebraic curves*, Proc. AMS 115 (1992), 877–879. [Bănică–Forster reprint](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf) · [Boratyński](https://doi.org/10.1090/S0002-9939-1992-1120504-1)
- Gorenstein graded duality for free-type Cohen–Macaulay multiple structures on smooth support, Manolache, *Duality for Gorenstein Multiple Structures on Smooth Algebraic Varieties* (2023), §2 theorem and Remark 2 for the quasiprimitive filtration. [Published paper](https://imar.ro/journals/Revue_Mathematique/pdfs/2023/1-2/10.pdf)
- Full type-A audit, exact moving-coordinate calculations and type-B chart computations, `research/arguments/residuals/quasiprimitive_multiplicity_five.md`. [Pinned repository argument](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/residuals/quasiprimitive_multiplicity_five.md) · [Type-A verifier](https://github.com/markluxton1/STCI/blob/267affa79d3ad247f53f98381d9963fdc243df16/research/computations/verify_typea45.py) · [Type-B boundary verifier](https://github.com/markluxton1/STCI/blob/5484e6f7760cee5f5512c01529856910007151e7/research/computations/verify_typeb45_boundary.py) · [Type-B corner verifier](https://github.com/markluxton1/STCI/blob/719e47f452b5286a794731637df5c086b068bad5/research/computations/verify_typeb45_corner.py)
