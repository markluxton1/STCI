# Explicit positive-characteristic pairs for the monomial quartic

Let $k$ be algebraically closed, with fixed curve $C_0$ and forms $q,A$ as in [The monomial quartic and its normal bundle](The%20monomial%20quartic%20and%20its%20normal%20bundle.md). Existence in positive characteristic is published in the work of Hartshorne and Moh. Barile–Morales–Thoma give the quartic-carrier binomial construction as the $d=4$ case of an explicit example. P-008 and P-028 record direct forms and checks. The current project also determines the exact degrees for arbitrary mates on one specified quartic cone.

## Cubic carrier through the endpoint

**P-008.** In characteristic three let $A=x_1^3-x_0^2x_2$ and $F=x_0x_3^3-x_2^4$. On $x_0=1$, $A=0$ gives $x_2=x_1^3$ and $F=0$ gives $(x_3-x_1^4)^3=0$. On $x_0=0$ they force $x_1=x_2=0$. Thus $(A,F)$ has radical $I_{C_0}$ and degrees $(3,4)$. The characteristic-two pair

$$
(x_1^4-x_0^3x_3,\ x_2^4-x_0x_3^3)
$$

similarly gives degrees $(4,4)$. On $x_0=1$, $x_3=x_1^4$ and $x_2^4=x_1^{12}$, and the boundary leaves only $[0:0:0:1]$.

For arbitrary $p>0$, take $e=3$ for $p=3$ and $e=3p$ otherwise, and set $N=4e/3$. For $0\le j\le e$, put

$$
b_j=(4(e-j)\bmod 3)\in\{0,1,2\},\qquad
c_j=\frac{4(e-j)-b_j}{3},\qquad
a_j=\frac{j-2b_j}{3}.
$$

The only negative $a_j$ is $a_1=-1$, whose coefficient $e$ vanishes in $k$. Thus the form

$$
G_e=\sum_{\substack{0\le j\le e\\j\ne1}}
(-1)^{e-j}\binom ej x_0^{a_j}x_1^{b_j}x_2^{c_j}x_3^j
$$

has degree $N$ and satisfies $q^e=x_0^{2e/3}G_e$ modulo $A$. The identity follows on localizing at $x_0$ by substituting $x_2=x_1^3/x_0^2$ into the binomial expansion of $q^e$. It then holds in the domain $k[x_0,x_1,x_2,x_3]/(A)$. On $x_0=1$, $G_e=(x_3-x_1^4)^e$ modulo $A$. On $x_0=x_1=0$, only the $j=0$ term survives and gives a nonzero scalar multiple of $x_2^N$. This proves the radical equality for $(A,G_e)$, with degrees $(3,4p)$ when $p\ne3$. Exact symbolic checks in characteristics $2,3,5,7$ accompanied the general proof.

## A quartic carrier and its exact mate degrees

**P-028.** Fix $F=x_0x_3^3-x_2^4$ and choose $b,c\ge0$ with $N=3b+4c$ a power of $p$. Put $a=2b+3c$ and take

$$
G=x_0^a x_2^b x_3^c-x_1^N.
$$

The exponent identities $a+b+c=N$ and $4a+b=3N$ give homogeneity and vanishing on $C_0$. On $x_0=1$, the normalization of the plane cusp is $(x_2,x_3)=(v^3,v^4)$. The second equation becomes $(v-x_1)^N=0$ up to a scalar. At $x_0=0$, $F=0$ gives $x_2=0$, then $G=0$ gives $x_1=0$. This proves the radical equality. For prime $p\ge7$, take $N=p$. Choose $(b,c)=(1,(p-3)/4)$ for $p\equiv3\bmod4$ or $(3,(p-9)/4)$ for $p\equiv1\bmod4$. The other small primes admit $N=4$ for $p=2$, $N=3$ for $p=3$, and $N=25$ with $(a,b,c)=(18,3,4)$ for $p=5$. In characteristic five the cubic construction above has mate degree $20$.

The **current project's exact degree statement on $X=(F=0)$** applies to every homogeneous mate of degree $N$. The normalization

$$
\nu:\mathbf P(1,1,4)\longrightarrow X,\qquad [s:t:z]\longmapsto[s^4:z:st^3:t^4]
$$

is finite by the fourth powers of $s,t$, and birational since $t/s=x_3/x_2$ on a dense open. It has singleton geometric fibers. On the base cusp the parameter is recovered from $v^4/v^3$ when $v\ne0$, from the unique origin otherwise, and from $s/t=x_2/x_3$ on the infinity chart. The cone vertex also has one preimage. The inverse image of $C_0$ has support $z-s^3t=0$. Unique factorization and weighted homogeneity force any mate's pullback to be a scalar times $(z-s^3t)^N$. Conversely this power gives a mate exactly when it belongs to $R[z]$, where $R=k[s^4,st^3,t^4]$.

One has $s^{3r}t^r\in R$ exactly when $r\in\langle3,4\rangle$. In characteristic zero the $z^{N-1}$ coefficient fails this test at $r=1$. If $N=p^j M$ with $p\nmid M$, the Frobenius expansion of $(z^{p^j}-s^{3p^j}t^{p^j})^M$ has first nonleading coefficient $-M s^{3p^j}t^{p^j}$. All later coefficients then belong to $R$ whenever this first one does. The gaps $1,2,5$ of $\langle3,4\rangle$ therefore give the exact conditions.

| Characteristic | Mate degrees on this $X$ |
| --- | --- |
| $0$ | No positive degree |
| $2$ | Positive multiples of $4$ |
| $3$ | Positive multiples of $3$ |
| $5$ | Positive multiples of $25$ |
| Prime $p\ge7$ | Positive multiples of $p$ |

These are minima for the specified quartic cone. [Cuspidal projection in positive characteristic](Cuspidal%20projection%20in%20positive%20characteristic.md) treats cubic cones for the entire rational-quartic family. [Quartic carriers for the monomial quartic in characteristic zero](Quartic%20carriers%20for%20the%20monomial%20quartic%20in%20characteristic%20zero.md) addresses all quartic carriers for the fixed curve.

## Sources

- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/RESEARCH_RECORD.md`, P-008 at lines 480–564 and P-028 at lines 2473–2515. These give the proofs and record independent symbolic checks.
- `Mathematical Research Notes/_sources/Extraction continuation/Math Automation/LITERATURE_LEDGER.md`, lines 373–384 and 447–483. Craighero (1981) records the characteristic-three construction. Hartshorne (1979) and Moh (1985) supply published positive-characteristic existence. [Craighero](https://www.numdam.org/item/RSMUP_1981__65__177_0/) · [Hartshorne](https://doi.org/10.2307/2373984) · [Moh](https://doi.org/10.1090/S0002-9939-1985-0784166-1)
- Barile, Morales and Thoma, *Set-theoretic complete intersections on binomials*, *Proc. AMS* 130 (2002), 1893–1903, Theorem 5 and §3, Example 1. [Published article](https://doi.org/10.1090/S0002-9939-01-06289-X)
- STCI repository at commit e35c79833eae0bc40fcfb452c5f44910fec4ccc8, fixed-carrier normalization and exact degree calculation. [Positive-characteristic constructions](https://github.com/markluxton1/STCI/blob/e35c79833eae0bc40fcfb452c5f44910fec4ccc8/research/arguments/arithmetic/positive_characteristic_constructions.md#all-mate-degrees-on-a-fixed-cuspidal-quartic)
