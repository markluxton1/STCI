# All-stage obstruction through degree three

Over an algebraically closed field of characteristic zero, P-024 and P-037 exclude a common homogeneous cyclic ancestor of $u=xz/(qB)$ and $v=yw/(qB)$ with multiplier degree at most three. The argument works for an arbitrary ancestor in $H^2_I(S)$, hence at every Čech stage. Use the variables, generators and module from [Local cohomology and quasi-cyclicity](Local%20cohomology%20and%20quasi-cyclicity.md).

## The first restriction is to the curve ideal

Suppose $F\alpha=u$ and $G\alpha=v$ with $F,G\in S_d$. Then $Gu=Fv$. On $C_0\simeq\mathbb P^1$, the first socle symbols of $u,v$ are $(s^2,t^2)$ in a common normalization. Thus

$$
s^2G|_{C_0}=t^2F|_{C_0}.
$$

Either both restrictions vanish, or $F|_{C_0}=s^2h$ and $G|_{C_0}=t^2h$ with $h$ a binary form of degree $4d-2$. For $d=0$ the second case is impossible by the degree. For $d\ge1$ any such nonzero $h$ has a projective zero $P$.

At $P$, complete in curve and normal coordinates. Write $A_P=k[\![c]\!]$ and $R=A_P[\![\xi,\eta]\!]$, with $c$ a parameter along the curve and $(\xi,\eta)$ its ideal. Let $E=H^2_{(\xi,\eta)}(R)$, $K=k((c))$, and $e=[1/(\xi\eta)]$. Every element of $E$ has finite support in the negative powers of $\xi,\eta$, and $E\cap Ke=A_Pe$ inside $E\otimes_{A_P}K$.

At least one of $s^2,t^2$ is a unit at $P$. Use the corresponding ancestor equation. After inverting $c$, the multiplier has invertible normal constant term, so the equation uniquely forces $\alpha$ into the socle line $Ke$, with coefficient a unit times $h^{-1}$. The pole at $P$ contradicts integrality in $A_Pe$. This also handles the endpoints by choosing the nonvanishing symbol there, and forces **$F,G\in I_d$**. The valuation concerns the curve coordinate $c$. A socle class can be divided by a normal parameter, as $\xi[1/(\xi^2\eta)]=e$ shows.

## The conormal rank and low degrees

If the first conormal symbols of $F,G$ are generically independent, the ancestor has a nonzero second principal part. Write $\mathcal T_j=(0:_{\mathcal H^2_{C_0}(\mathcal O_{\mathbb P^3})}\mathcal I_{C_0}^j)$. The part in question lies in

$$
\begin{aligned}
(\mathcal T_2/\mathcal T_1)\otimes\mathcal O_{C_0}(-d-3)
&\simeq N_{C_0}\otimes\det N_{C_0}\otimes\mathcal O_{C_0}(-d-3)\\
&\simeq\mathcal O_{\mathbb P^1}(9-4d)^{\oplus 2}.
\end{aligned}
$$

Here $\mathcal O_{C_0}(1)=\mathcal O_{\mathbb P^1}(4)$ and $N_{C_0}=\mathcal O_{\mathbb P^1}(7)^{\oplus 2}$, as in [The monomial quartic and its normal bundle](The%20monomial%20quartic%20and%20its%20normal%20bundle.md). For $d\ge3$ the displayed bundle has no global sections, so any candidate has conormal rank at most one.

| Multiplier degree | Exclusion |
| --- | --- |
| $0$ or $1$ | $I_0=I_1=0$. The earlier P-024 directly excluded constants and found $(y,z)$, up to scalar, as the only compatible linear pair. At a completed residual-line endpoint, the images of $u,v$ are $c^2e,e$ up to common sign, and the second equation would give $c\alpha=e$. |
| $2$ | $I_2=kq$. Both target classes would be constant multiples of $q\alpha$, contradicting their independence. |
| $3$ | The cubic conormal rank test gives either scalar multiples or a pair $(qL,qM)$ with $L,M$ linear. The scalar case contradicts independence. The second case gives a linear ancestor $q\alpha$, which P-024 excludes. |

For the cubic step, write $F=qL+aA+bB+cC$. On the chart $[1:t:t^3:t^4]$ with conormal basis $(q,A)$, the row for $F$ is

$$
P_F=L|_{C_0}-bt^2+2ct^5,\qquad Q_F=a+bt^3-ct^6.
$$

Put $T=t^3$. The part of $P_F$ with exponents congruent to two modulo three is $-t^2Q_F'(T)$, where $Q_F=a+bT-cT^2$. Separating the wedge equation by exponent modulo three yields $Q_FQ_G'-Q_F'Q_G=0$. When both $Q$'s are nonzero, characteristic zero forces a constant ratio. The other two residue classes extend that ratio to the full rows and hence the forms. If exactly one $Q$ vanishes, the wedge forces the corresponding multiplier to be zero, which cannot give its nonzero target. When both $Q$'s vanish, both forms are divisible by $q$. The earlier P-024 also excluded the natural cubic pair $(A,C)$ by its endpoint analysis.

## Superseded finite-stage shortcuts

The primary approximation in the recorded endpoint calculation is

$$
(q^2,\ a(ac+2q),\ a^2q,\ a^3).
$$

The mixed generator $a(ac+2q)$ is essential to the finite-stage equations. The substitution $(q^2,a^2)$ discards that term.

- The compatible quadratics $F=x^2+z^2$, $G=y^2+w^2$ satisfy $xzG-ywF=q(zw-xy)$. Their common restriction factor is $h=s^6+t^6$. The exact pole argument handles every stage. The earlier inconsistency at stage three over $\mathbf F_{32003}$ is corroborative.
- The pairs $(B^{2m},q^{3m})$ for $m=1,2,3$ gave modular inconsistencies in the recorded residual-primary correction systems over $\mathbf F_{32003}$. This is finite-field evidence for multiplier degrees $6m$, beyond the degree range settled by P-037.

The surviving conditions are $d\ge4$, $F,G\in I_d$ and $\sigma(F)\wedge\sigma(G)=0$. [Degree-four conormal rank one](Degree-four%20conormal%20rank%20one.md) shows exactly where the cubic classification breaks.

## Sources

- `Extraction continuation/Math Automation - Research record - P-024 a bounded local-cohomology obstruction.md`, claim ledger and “Argument and evidence in the record.”
- `Extraction continuation/Math Automation - Research record - P-037 all-stage local-cohomology obstruction through degree three.md`, claim ledger and “Argument and evidence in the record.”
- `Extraction continuation/Math Automation - Research record - Failed approaches and open questions.md`, “Failed or exhausted approaches” and “Open decisions and questions.”
- `_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, lines 2123–2193 and 3278–3390.
- `_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md`, “Eisenbud–Van de Ven.” [*On the Normal Bundles of Smooth Rational Space Curves*, Proposition 6](https://eisenbud.github.io/papers/pdfs/1981-001.pdf)
- Public repository at `e35c79833eae0bc40fcfb452c5f44910fec4ccc8`, `research/arguments/local-cohomology/local_cohomology_ancestor_obstructions.md`, §1 and “Endpoint multiplier controls and the finite primary model.” [Pinned proof](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/local-cohomology/local_cohomology_ancestor_obstructions.md)
