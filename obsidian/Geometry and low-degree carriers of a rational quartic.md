# Geometry and low-degree carriers of a rational quartic

Let $k$ be algebraically closed of arbitrary characteristic and let $C\subset\mathbf P^3_k$ be a smooth nondegenerate rational quartic. A **carrier** is one of the hypersurfaces in a proposed two-equation presentation. Write $H$ for the hyperplane class. The quadric description and generators are classical. The proofs and carrier obstructions below are recorded in the archive as P-002–005 and P-011.

## The unique smooth quadric and the graph

**P-002.** The restriction of quadrics to $C\simeq\mathbf P^1$ maps a ten-dimensional space to $H^0(\mathbf P^1,\mathcal O(8))$, of dimension nine. Two independent quadrics containing $C$ could share a plane only if $C$ were contained in a plane or in the intersection of the remaining planes. Otherwise their complete intersection $Y$ has degree four and Hilbert polynomial $4n$. A surjection $\mathcal O_Y\to\mathcal O_C$ would have finite-length kernel, since the degree-four component $C$ accounts for all of the degree of $Y$. Its Hilbert polynomial would give $4n=4n+1+\operatorname{length}\ker$, a contradiction. Thus there is a unique quadric $Q=(q=0)$, and it is integral by nondegeneracy.

An integral singular quadric is a cone over a smooth plane conic in every characteristic. Put a singular point at $[0:0:0:1]$. The value and differential there kill the $x_3^2$ and $x_ix_3$ terms, leaving an integral plane conic in three variables. On the cone resolution $\mathbf F_2\to Q$, write $E$ for the exceptional section, $f$ for a fiber and $H=E+2f$ for the pulled-back hyperplane. If $\widetilde C\sim aE+bf$, then $b=H\cdot\widetilde C=4$ and $E\cdot\widetilde C=4-2a$. The resolution is the blowup at the vertex. If $C$ passes through that point, the vertex ideal pulls back to the maximal ideal of the corresponding smooth point of $C$, so $\widetilde C\simeq C$ and $E\cdot\widetilde C=1$, contradicting parity. If $C$ avoids the vertex, then $E\cdot\widetilde C=0$ and $\widetilde C\sim 2E+4f=2H$. On $\mathbf F_2$, $K=-2H$, so adjunction gives $p_a(\widetilde C)=1$, contradicting $C\simeq\mathbf P^1$.

Consequently $Q\simeq\mathbf P^1\times\mathbf P^1$. A class $(a,b)$ for $C$ has $a,b>0$, $a+b=4$ and $(a-1)(b-1)=g(C)=0$. Exchange the rulings to get $(a,b)=(1,3)$. In coordinates $([u:v],[s:t])$ the equation is $uB_3(s,t)-vA_3(s,t)=0$, where the binary cubics share no root because a shared root would supply a fiber component. Thus $C$ is the graph of the degree-three map $[A_3:B_3]$ from the second factor to the first. The first projection is the degree-three ruling used in [Cuspidal projection in positive characteristic](Cuspidal%20projection%20in%20positive%20characteristic.md).

## Three equations and the quadric obstruction

**P-003.** A cubic containing $C$ restricts on $Q$ to the defining section of $C$ times a section of $\mathcal O_Q(2,0)$. Take two binary quadratics in $u,v$ with no common root, such as $u^2$ and $v^2$. Their products with the defining section lift to cubics by $H^1(\mathbf P^3,\mathcal O(1))=0$. The lifted cubics, together with $q$, have common projective zero set $C$. Using all three basis quadratics instead gives minimal homogeneous ideal generators together with $q$. In degree $d\ge3$, the restrictions of $I_C(d)$ are the defining section times $H^0(Q,\mathcal O_Q(d-1,d-3))$. This space of residual sections is spanned by products of $H^0(Q,\mathcal O_Q(2,0))$ with $H^0(Q,\mathcal O_Q(d-3,d-3))$. The latter sections lift to forms of degree $d-3$, and the kernel of restriction consists of multiples of $q$.

**P-004.** For $V_+(q,G)$ to have support $C$, the restriction of a degree-$b$ mate $G$ to $Q$ would be nonzero and have divisor $mC$, with $m>0$. Its class $(b,b)$ cannot equal $(m,3m)$. Any form divisible by $q$ is also excluded from a defining pair because $V_+(q,G)$ is contained in its intersection with $G$.

## A carrier smooth along the whole curve is impossible

**P-005, archive-proved.** Suppose a degree-$a$ carrier $S=(F=0)$ is smooth at every point of $C$ and the mate has degree $b$. Each irreducible hypersurface factor of $F$ must contain $C$, since its intersection with the mate contains a curve and the only permitted curve is $C$. Two distinct factors or a repeated factor would make $F$ singular along $C$. Thus $S$ is integral. The curve is Cartier on $S$ because $S$ is smooth near $C$ and the Cartier ideal is the unit ideal off $C$. The mate cuts the Cartier divisor $mC$. Intersecting with $H$ and $C$ gives

$$
ab=4m,\qquad 4b=mC^2,\qquad C^2=\frac{16}{a}.
$$

Adjunction along $C$ uses $K_S=(a-4)H|_S$. It gives

$$
-2=\frac{16}{a}+4(a-4),\qquad 4a^2-14a+16=0.
$$

The discriminant is $-60$. This is an equality of integer intersection numbers, so it rules out such an $a$ in every characteristic. Each carrier therefore has a singular point on $C$. The argument uses smoothness only near $C$ and gives no condition at the generic point.

## Surfaces singular along the whole curve

**P-011, archive-proved.** The local complete intersection $C\subset\mathbf P^3$ has a conormal injection. For a form vanishing on $C$, singularity at every point of $C$ is equivalent to its first conormal class vanishing, hence to membership in $H^0(\mathbf P^3,\mathcal I_C^2(a))$. For homogeneous forms this is the saturated square $(I_C^2)^{\rm sat}=I_C^{(2)}$. In local coordinates $\mathcal I_C=(q,h)$, its image on $Q$ vanishes to order at least two on $h=0$.

If $q\nmid F$ and $a=\deg F$, the residual divisor to $2C$ in $F|_Q$ has class $(a-2,a-6)$. Effectivity requires $a\ge6$. For $a<6$ write $F=qH_{a-2}$. On $C$ one has $dF=H_{a-2}\,dq$, and $dq$ is nowhere zero as a local conormal of $Q$. Therefore $F$ is singular along all of $C$ exactly when $H_{a-2}$ contains $C$.

| Degree | Forms singular along all of $C$ |
| --- | --- |
| At most $3$ | No nonzero form |
| $4$ | Scalar multiples of $q^2$ |
| $5$ | Products $qH_3$ with $H_3\in I_C(3)$ |

Every form on this list is excluded by P-004. A quartic or quintic in a defining pair has normal order one at the generic point of $C$ and is singular somewhere on $C$ by P-005. Degree six is the first possible degree for a carrier singular along the entire curve. See [The thick sextic space and its first normal image](The%20thick%20sextic%20space%20and%20its%20first%20normal%20image.md) for the degree-six calculation and [Space-curve STCI problem and literature](Space-curve%20STCI%20problem%20and%20literature.md) for the characteristic-zero cubic-carrier theorem.

## Sources

- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, P-002–005 at lines 168–290 and P-011 at lines 850–907. Math Automation proof record.
- `Mathematical Research Notes/Extraction continuation/Math Automation - Research report on quartic geometry and multiplicity five.md`, opening quartic geometry summary.
- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md`, lines 11–26. Eisenbud and Harris, *The Practice of Algebraic Curves* (AMS, 2024), Example 3.13 and Proposition 3.14 give the quadric description and minimal homogeneous generators. [AMS book preview](https://www.ams.org/bookstore/pspdf/gsm-250-prev.pdf)
