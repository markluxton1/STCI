# Primitive Triples and Quadratic Normal Transitions

**P-010.** Over an algebraically closed field of characteristic zero, every smooth rational quartic in $\mathbb P^3$ has balanced conormal $N_C^*=\mathcal O(-7)^2$, yet none admits an embedded primitive triple of type $\mathcal O(-7)$. This excludes a $(3,4)$ set-theoretic presentation. The obstruction uses the quadratic transition of the embedded neighborhood. Degrees in $\mathcal O(n)$ below refer to the parameter $\mathbb P^1$.

## The Ferrand double and the splitting condition

A primitive multiple curve with reduced curve $C$ is locally contained in a smooth surface, where it is a Cartier multiple of $C$. For a Ferrand double $C_2$, start with an epimorphism $N_C^*\twoheadrightarrow L$ with kernel $M$. If $J=I_C$, the preimage $I_{C_2}$ of $M$ under $J\to J/J^2$ has local generators $(m,\ell^2)$, where $m$ lifts $M$ and $\ell$ maps to a generator of $L$. Bănică–Forster, Proposition 2.4, identifies primitive triples extending this double with retractions of the natural inclusion in

$$
 0\longrightarrow L^2\longrightarrow I_{C_2}/JI_{C_2}
   \longrightarrow M\longrightarrow0.
$$

The kernel of the quotient to $L^2$ gives the triple ideal modulo $JI_{C_2}$. The splitting obstruction lies in $\operatorname{Ext}^1(M,L^2)$. Local lifts change its Čech representative by a coboundary. This is a test of the embedded double and its conormal sequence.

For a hypothetical $(3,4)$ pair, Bézout gives multiplicity $3$. The [finite-free transverse calculation](First%20Normal%20Factors%20on%20the%20Blowup.md#strict-transforms-and-the-transverse-length) gives a length-three Gorenstein algebra in every transverse plane. Embedding dimension two would give Hilbert function $(1,2)$ with two-dimensional socle, so each fiber has embedding dimension one. A local equation with nonzero normal differential cuts out a smooth surface. In its regular local ring the remaining equation has radical the principal ideal of $C$, so it generates a unit times the cube. Hence the intersection is primitive everywhere with local ideal $(u,v^3)$. Its graded pieces are $\mathcal O_C,L,L^2$. Complete-intersection adjunction and Bănică–Forster's primitive dualizing formula give

$$
 \omega_X|_C=\mathcal O(12)=\omega_C\otimes L^{-2}
   =\mathcal O(-2)\otimes L^{-2}.
$$

Thus $L=\mathcal O(-7)$. Eisenbud–Van de Ven, Theorem 4, gives $N_C^*=\mathcal O(-7)^2$ for every smooth rational quartic over an algebraically closed field of characteristic zero. The quotient lines therefore form a full $\mathbb P^1$.

## The obstruction on the monomial quartic

For $C_0=[s^4:s^3t:st^3:t^4]$, use the two endpoint charts. Write $z=x_1/x_0$, $a=x_2/x_0-z^3$, $b=x_3/x_0-z^4$ on $x_0\ne0$. On $x_3\ne0$ use $w=x_2/x_3$, $a'=x_1/x_3-w^3$, $b'=x_0/x_3-w^4$. The exact changes are

$$
w=\frac{z^3+a}{z^4+b},\qquad
a'=\frac z{z^4+b}-w^3,\qquad b'=\frac1{z^4+b}-w^4.
$$

The normal frames $u=b-\tfrac32za,\ v=a,\ u'=\tfrac12a',\ v'=-3wa'+2b'$ give these transitions modulo $J^3$.

$$
\begin{aligned}
u'&=z^{-7}u-\tfrac52z^{-11}u^2-3z^{-10}uv-\tfrac38z^{-9}v^2,\\
v'&=z^{-7}v+3z^{-12}u^2-z^{-11}uv-\tfrac94z^{-10}v^2 .
\end{aligned}
$$

Here $w$ in the frame formula is the ambient coordinate. With $m=u+\theta v,\ \ell=v$, substitute $u=m-\theta\ell$ in $m'=u'+\theta v'$. Modulo $JI_{C_2}$, only the linear term in $m$ and the $\ell^2$ correction survive. Dividing the latter by the linear transition $z^{-7}$ gives

$$
 h_\theta=3\bigl(\theta^3z^{-5}-\tfrac12\theta^2z^{-4}
                 +\tfrac14\theta z^{-3}-\tfrac18z^{-2}\bigr)
 \in H^1(\mathcal O(-7)).
$$

The standard Laurent basis is $z^{-1},\ldots,z^{-6}$. The coefficient of $z^{-2}$ is $-3/8$ for every finite $\theta$. The remaining kernel line has $m=v,\ \ell=u$, giving $3z^{-5}$. All classes are nonzero in characteristic zero. The factor of $3$ disappears in characteristic three, where the [explicit $(3,4)$ pair](Explicit%20positive-characteristic%20pairs%20for%20the%20monomial%20quartic.md) produces a primitive triple.

## The other rational quartic embeddings

Every smooth rational quartic is the graph of a degree-three map on its [smooth quadric](Geometry%20and%20low-degree%20carriers%20of%20a%20rational%20quartic.md). Left and right projective changes of coordinates extend to projective automorphisms of the Segre quadric. Riemann–Hurwitz gives total ramification four. Two totally ramified points give the orbit of $z^3$, already checked. In every other case there are at least two simple ramification points with distinct branch values. Mark two and place them, and their images, at $0,\infty$. Scaling the remaining simple zero to $1$ gives a surjective marked family

$$
 f_\lambda(z)=\frac{z^2(z-1)}{z-\lambda},\qquad \lambda\ne0,1 .
$$

In split conormal frames, the exact quadratic transition on $\mathbb P^1\setminus\{\infty,\lambda\}$ and $\mathbb P^1\setminus\{0,1\}$ gives six Laurent obstruction coordinates after removal of the principal parts at $\lambda,1$. For the quotient parameter $[A:B]$, use the common factor $4\lambda^4(\lambda-1)^2$ to clear denominators in those coordinates. Four of the resulting cubics are

$$
\begin{aligned}
G_1&=(A\lambda+B)\bigl((5\lambda^3-3\lambda^2)A^2
 +(6\lambda^2-2\lambda)AB+(3\lambda-1)B^2\bigr),\\
G_2&=\lambda(A\lambda+B)\bigl((3\lambda^3-\lambda^2)A^2
 +4\lambda^2AB+(3\lambda-1)B^2\bigr),\\
G_5&=\lambda^4(A+B)\bigl((3\lambda-1)A^2
 +4\lambda AB+(3\lambda-1)B^2\bigr),\\
G_6&=\lambda^4(A+B)\bigl((3\lambda-1)A^2
 +2(3\lambda-1)AB+(5\lambda-3)B^2\bigr).
\end{aligned}
$$

On $A=1,\ T=B$, the differences are

$$
G_1-G_2/\lambda=2\lambda(\lambda-1)(\lambda+T)^2,\qquad
(G_5-G_6)/\lambda^4=-2T(\lambda-1)(T+1)^2.
$$

The first forces $T=-\lambda$ for a common zero. The second then equals $2\lambda(\lambda-1)^3\ne0$. At $A=0$ the first and sixth coordinates are $3\lambda-1$ and $\lambda^4(5\lambda-3)$ up to a common nonzero scale, so this point also fails. The audited computation exhausts the marked family. The classical cubic-carrier exclusion already rules out the degree pair. P-010 applies to the embedded primitive triple even without given global equations.

## What the next exceptional surface depends on

Let $C$ be a smooth curve in a smooth threefold $Y$. A normal subline $\Lambda\subset N_{C/Y}$ with locally free quotient $B_0=N_{C/Y}/\Lambda$ gives a section $B$ of the exceptional surface in $Y_1=\mathrm{Bl}_C Y$. The normal bundle of the section sits in

$$
0\longrightarrow B_0\otimes\Lambda^{-1}\longrightarrow N_{B/Y_1}
  \longrightarrow\Lambda\longrightarrow0 .
$$

The first term is the fiber tangent line along the section and the last is the tautological exceptional normal line. In adapted normal parameters, take the $u_i$-direction to be $\Lambda$. The matrices act on the values of normal vectors, so $g_{ij},h_{ij}$ are component transition functions for $\Lambda,B_0$. The relevant terms are

$$
u_j=g_{ij}u_i+a_{ij}v_i+O(J^2),\qquad
v_j=h_{ij}v_i+c_{ij}u_i^2+\text{other quadratic and higher terms}.
$$

After the blowup set $\eta_i=v_i/u_i$. Modulo $(u_i,\eta_i)^2$, the two normal transitions along $B$ are

$$
u_j=g_{ij}u_i,\qquad
\eta_j=(h_{ij}/g_{ij})\eta_i+(c_{ij}/g_{ij})u_i .
$$

Thus a quadratic embedding coefficient becomes an off-diagonal linear coefficient after blowup, and the output-frame Čech class is represented by $c_{ij}/g_{ij}^2$ in $H^1(B_0\otimes\Lambda^{-2})$. The pinned construction realizes every class in smooth affine-plane fibrations by gluing with just $u_j=g_{ij}u_i$ and $v_j=h_{ij}v_i+c_{ij}u_i^2$. The composition law $c_{ik}=h_{jk}c_{ij}+c_{jk}g_{ij}^2$ is the cocycle equation. On $\mathbb P^1$ with $\Lambda=B_0=\mathcal O(2)$, the split and nonsplit classes give $\mathcal O\oplus\mathcal O(2)$ and $\mathcal O(1)^2$, hence next exceptional surfaces $\mathbb F_2$ and $\mathbb F_0$. This realization concerns smooth sections in varying ambient embeddings. On the fixed quartic the embedding determines the coefficients, and actual equations must still pick a direction and satisfy higher contact.

## The embedded comparison

The formal diagram for an actual pair is $C=X_{\mathrm{red}}\subset X=V(F,G)\subset V(F),V(G)\subset\mathbb P^3$. Completing it along $C$ retains the maps and the entire intersection thickening. A projection from the smooth quadric to the degree-one ruling retracts the graph to $C$. On the monomial chart the quadric has equation $q_1=b-za=0$, and modulo $J^2$ the overlap is $w=z^{-1}-z^{-5}q_1$. The ambient transition thus has a mixed term already at first order.

An ambient first-neighborhood retraction would give a left inverse $T_{\mathbb P^3}|_C\to T_C$. Composing with the restricted Euler surjection $\mathcal O(4)^4\to T_{\mathbb P^3}|_C$ shows this map must vanish, since $T_C=\mathcal O(2)$. Meanwhile $K_{\mathbb P^3}|_C\otimes\det N_C=\mathcal O(-16+14)=K_C$, and the two normal line summands extend to the first thickening by $H^2(C,N_C^*)=0$. The ambient retraction problem concerns $\operatorname{Ext}^1(\Omega_C^1,N_C^*)$, while the primitive-triple obstruction concerns $\operatorname{Ext}^1(M,L^2)$.

## Sources

- Primitive-triple obstruction, monomial transitions, marked family and subtraction identities, `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md` (P-010, lines 633–849). The record identifies its exact verifier as `computations/verify_all_quartic_primitive_obstruction.py`.
- Ferrand's doubling and the primitive adjunction and extension formulas, Bănică–Forster, *Multiplicity Structures on Space Curves*, §§1 and 2.3–2.4. The local ideal and retraction argument applies to the algebraic embedding here. [Author reprint](https://www.mathematik.uni-muenchen.de/~forster/eprints/multip_struct.pdf)
- Balanced quartic conormal, Eisenbud–Van de Ven, *On the Normal Bundles of Smooth Rational Space Curves*, Theorem 4 and Proposition 6. [Author PDF](https://eisenbud.github.io/papers/pdfs/1981-001.pdf)
- Normal transition after blowup and realization in smooth affine-plane fibrations, `research/arguments/normal-geometry/exceptional_quadratic_transition.md`. [Pinned repository argument](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/normal-geometry/exceptional_quadratic_transition.md)
- Determinant and embedding transitions, `Mathematical Research Notes/Roadmap - Formal neighborhoods, external directions and adjunction.md` (§10) and `Mathematical Research Notes/Roadmap - Formal and embedded comparison examples.md` (§12, “The first neighborhood and the canonical determinant”). Simultaneous completion of the actual pair, `Mathematical Research Notes/Recovery - Simultaneous formal neighborhoods.md` (DR01).
- Published cubic-carrier exclusion and its scope, `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md` (Craighero–Gattazzo and Bănică–Forster).
