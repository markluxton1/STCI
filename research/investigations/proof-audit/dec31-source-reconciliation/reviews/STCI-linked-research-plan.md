# STCI research plan

**31 December 2026 · From the six evaluations to a sequence of linked problems**

The central question is when a result about one object applies to an object constructed in another part of the program. For example, a choice of branch orders may give a divisor on a normalization. A predecessor may give a candidate quotient line. To combine them we need the same embedded ideal at the generic point, the same extension across the closed points, and the same degree. Agreement of their numerical invariants does not supply those identifications.

| Priority | First mathematical question | Decision it enables |
|---|---|---|
| **1A · Static realization** | As an embedded predecessor varies on a carrier, which local choices extend to global quotients, and which homogeneous equations survive? | Determine whether the missing information lies in multiplication, in the common frame of the two surfaces, or in global sections. |
| **1A · Specialization within the first example** | What replaces the comparison of socle lines when the generic socle gains a generator in the special fiber? | Decide when information from a moving residual applies to the static curve. |
| **1B · Translated schemes** | When compatible deletions collapse to one, which part of the top scheme is lost? | Determine which extension and embedding information a moduli space must retain. |
| **2 · Coverage and transfer** | Which exceptional carrier families do the comparisons reach in arbitrary degree? | Separate conclusions about one presentation, a geometric stratum, and unrestricted existence. |
| **Next restart** | In the marked root tower, what traces are attained as the previous lifts move? | Find out whether the apparent deficiency is intrinsic or an artifact of fixing one lift. |

The [worked sextic comparison] starts both parts of 1A. Its two carriers are singular along $C$. With fixed quadratic normal terms, one relative cubic coefficient changes the multiplicity on $C$ from five to six. The reduced attachment length falls from 32 to 30 and the full attachment length rises from 130 to 156. At constant multiplicity, distinct nonzero parameters already give different marked divisor classes. The example leaves two lines and does not approach a singleton in the sense required by a last-collision proof.

### What the plan assumes

Work over an algebraically closed field of characteristic zero with $C=[s^4:s^3t:st^3:t^4]\subset M=\mathbf P^3$, $Q=V(q)$ its smooth quadric, and $W=V(F_a,G_b)$ a proper intersection through $C$. Write $Z$ for its isolated $C$-primary part, $R$ for the linked residual with no component $C$, and $r$ for the generic length of $Z$. Then

$$
[W]=r[C]+[R], \qquad \deg R=ab-4r.
$$

A homogeneous **complete intersection** (CI) is cut out scheme-theoretically by a proper pair. A **singleton** means $W_{\rm red}=C$. Keep $Y$ for a proposed pure predecessor one copy short of a specified top. The once-link $W:C$ can still contain $C$ and outside components. Neither this once-link nor a flat limit of the old primary part is automatically the new primary part.

**Status of the problem.** I found no unrestricted characteristic-zero solution. [Craighero–Gattazzo](https://www.numdam.org/item/RSMUP_1989__81__171_0/) exclude cubic carriers. [Djaljapayan, December 16, Thm. 1.1](https://arxiv.org/abs/2612.26121) gives both degrees at least five for smooth rational quartics, consistent with the project's independent bound for this curve. [The December 21 computer-assisted preprint, Thms. 1.1–1.2](https://hexagonmath.org/pdf/2612.05475v1) claims at least six. Keep five in unconditional coverage pending the [project’s verification standard](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/literature/quintic_preprint_comparison.md). The plan uses no quintic exclusion.

Results numbered R below refer to the project, including its hypotheses and review status. The worked example and the proposed tasks are separate from those results. The literature check was targeted to the decisions below. Absence of an assignment means absence from the reviewed plan, without a claim of novelty.

## 1. Use the strongest available result at each starting point

### Starting with a pair, a whole scheme, or a predecessor

| What is actually given | What is settled | What the next topic must supply |
|---|---|---|
| **Two global equations** | With $4\mid ab$ set $m=ab/4$. The [finite normal-jet test](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/finite_normal_jets.md) recognizes a singleton by length $m$ after truncating at $\mathfrak m_{\eta_C}^{m+1}$. This uses the actual degrees. | A1 and F2 must describe which partial jets come from the two allowed degree spaces. No unknown additional support test remains for a given pair. |
| **Pure $Z$ of cycle $r[C]$, $r\ge2$** | Let $\alpha$ be its true least equation degree and $s$ the largest degree on $\mathbf P^1$ in its socle. [R-0209](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/least_surface_socle_bound.md) gives $\delta=s-14+4\alpha+16r/\alpha\ge0$, with equality exactly for a homogeneous CI. | A2 and A1 must explain the variation of the terms in equation (8) of that result. A lower bound in place of $\alpha$ is unsafe. |
| **Pure $Y$ of cycle $(m-1)[C]$ and a quotient to $T=\omega_C(4-a-b)$** | For $5\le a\le b$, if the resulting enlargement is generically Gorenstein, the [two-degree test](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/equations/predecessor_residue_comparison.md) is $H^0(I_Y(a-1))=0$ and $H^0(I_Y(b))\ne0$. [R-0151](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/penultimate_coordinate_sections.md) also tests a fixed predecessor without choosing this quotient. | Find the quotient and prove its generic property on the **same** embedded curve. A splitting type alone omits the map. |
| **Pure $Y$ on an integral $X_a$** | The product-ideal, generic-principality and partial-normalization results below apply without assuming smoothness along $C$. | Vary $(X,Y)$ together and locate where the possible maps, their images, or their extension across points change. |
| **A pair with residual on integral $X_a$** | For the full primary part, [R-0211](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/residual_attachment_and_socle.md) identifies $A-4\deg R/a$ with $s-14+4a+16r/a$, where $A$ is the length on reduced $C$. Equality means $Z$ itself has a homogeneous mate on $X$. | F3b and A3 must retain the full attachment $Z\cap R$ and its maps. This is literally the preceding $\delta$ only if $a=\alpha$. |

**A correction to the order of work.** On an integral carrier, let $K=I_{C/X}$, $J=I_{Y/X}$, $d=a+b-4$, $m=ab/4\ge2$. [R-0205](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/carrier_predecessor.md) identifies the dual of $H^1(\mathcal O_{V_X(KJ)}(d))$ with

$$
\ker\left(\operatorname{Hom}_C(J/KJ,T)
 \xrightarrow{\Lambda}H^1(X,J(d))^\vee\right),
\qquad \Lambda(\phi)=\operatorname{tr}_C\circ H^1(\phi(d)).
$$

This kernel has dimension at most one. Dimension one is equivalent to a degree-$b$ mate with that predecessor. More strongly, [R-0207](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/socle_and_branch_variation.md) proves that a nonzero global map with generically principal kernel on the carrier already suffices. Thus finding a nonzero kernel here would solve the original existence problem. A useful intermediate result is to characterize the **realized source of possible maps** and which local choices survive in it, even on a family where the kernel always vanishes.

When $X$ is generically singular along $C$, put $\mathcal A=\operatorname{End}_X K$, $X'=\operatorname{Spec}_X\mathcal A$ and $E=X'\times_X C$. If $J$ is invertible over $\mathcal A$ by multiplication, [R-0206](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/partial_normalization_predecessor.md) identifies the normalized intersection loss with a difference of Euler characteristics. Zero gives existence after a power. At zero, triviality of $J(b)$ on the double curve $E$ decides this very predecessor and degree. This connects K1b to A2 and F2 even for a singular generic mark. Record failures of invertibility separately. The seven-point pencil is another description of the actual carrier, with no extra descent condition once its supported section is supplied.

### Two cases for unrestricted existence

For existence alone one can take an irreducible factor of each equation. Every resulting pair still cuts a nonempty pure curve supported on the irreducible $C$. This can change the degrees and scheme. Do not use the reduction to preserve a fixed fiber.

1. **At least one equation has generic normal order one.** The transverse algebra is curvilinear. [R-0201](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/shared_singularity.md) forces a common singular point somewhere on this quartic. For $a\le b$, [normal replacement, §4.7](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/carriers/normal_carrier_divisor_geometry.md) gives a normal integral general member $\lambda G_b+L_{b-a}F_a$ with the same ideal for a hypothetical singleton. On a normal integral degree-$e$ surface the exact test is $\mathbf Q$-Cartierness and $C^2=16/e$, with least mate degree $4\operatorname{lcm}(r_p)/e$ from the local indices [R-0113](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/normal_carrier_hodge_and_exact_index.md). There is no further lifting problem once these hold. The gap is which exceptional profiles are globally realizable. [R-0169](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/fixed_quadric_residual_jacobian.md) already excludes every normal lift over a dense open of the specified transverse residuals on $Q$ for $e\ge5$ over $\mathbf C$. Keep special residuals, multiple copies on $Q$, nonreduced singularity schemes and non-ADE behavior visible.
2. **Both equations have generic order at least two.** The generic embedding dimension is two. The preceding normal replacement is unavailable. The full local rings and unit classes in K1b, the common embedding in F2 and actual multiplication in A2 matter here. A CI top still has one-dimensional generic socle. Its predecessor may have two generators in the socle. Conflating these two facts would remove a central case.

This division refines [Ellia's discussion of primitive structures](https://arxiv.org/abs/1409.3801). [Hartshorne–Polini, Prop. 7.1](https://arxiv.org/pdf/1301.3222) gives the positive almost-Cartier relation when the curve meets the singular locus in finitely many points. The December 21 preprint, §§2.1–2.2, also compares multiplication divisors with resolution corrections under its companion and generic smoothness hypotheses. Use that comparison in the first case. Its line-bundle filtration does not cover the second.

**An independent route across degrees already exists.** [R-0204](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/unrestricted_pencil_test.md) and [R-0212](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/optimizing_the_socle.md) allow a [change of surface and scheme](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/carriers/general_surfaces_and_deep_jets.md). Take an integral $X_a$ smooth off $C$ with resolved normalization of irregularity zero. For inverse curves of degrees $f_i$ over $C$, let $e_i$ be the orders of $I_C$, $p=\sum f_i e_i$ and $M_i$ their numerical pullbacks. Require $a\ge4p$. The question is whether **one** such surface has

$$
\{x_i\ge e_i,\ \sum f_i x_i=a/4\}\cap\ker L\ne\varnothing,
\qquad L_{ij}=16 f_i f_j/a-M_i\cdot M_j .
$$

The optimized attachment and auxiliary-pencil tests measure this same condition. A sequence of positive optima tending to zero would not suffice. Neither a uniform positive constant nor a bound on the defining degrees is required to prove nonexistence. A structural reason for nonvanishing on every admissible carrier would suffice. Preserve this route without imposing its replacement assumptions on a fixed pair.

## 2. What each topic contributes and where it falls short

The labels match the consolidated assessment as amended by the formal review. Each row identifies a specific exchange. Sharing an example does not make either topic a prerequisite for the other.

### Equations, extensions, motion and translated schemes

| Topic | What it retains | What it misses | Who can supply it and what to test |
|---|---|---|---|
| **A1 · Filtered ideals** | Actual homogeneous columns, colon jumps, broken-quadric gluing, both endpoint frames. | The [local gluing calculation] does not determine which sheaf sections lift globally. The free attachment correction cannot simply be subtracted on every piece. | A2 supplies realized extension classes. F2 supplies the relative normal term. Compare the image of one connecting map at the actual twist, then predict a second image. |
| **A2 · Embedded multiple curves** | Pure predecessor, saturated layers, socle, multiplication, actual equation module. | Graded products and shorter intervals can miss the top extension. Abstract gluings may have no realization by equations. | F1 checks the embedding. A1 tests the resulting sections. B2 supplies extension choices and A3 supplies degenerations. Use [successive extensions] and the [fixed-triple variation, §5]. |
| **A3 · Absorption** | A [moving predecessor](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/moving_predecessor_and_attachment.md), residual and [weighted multiplication](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/limiting_attachment_and_top_multiplication.md) of one pair under specific last-step hypotheses. | Local order lowering and first-order motions need not integrate. An allowed jump may skip the desired stratum. | F3b computes both attachments, A2 follows the limit algebra, A1 checks actual coefficients. Use K3 only with a degree-preserving lift. |
| **B1 · Realization over a cycle** | Pure schemes, admissible pairs, relative equation spaces, constrained translated motions. | A [Chow point](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/full_chow_scheme_fibers.md) loses the embedded algebra. Even the full CI differential may exit translated incidence. | B2 supplies the missing choice. A1 tests its degree image. A2 handles longitudinally varying thickenings. Compare actual lifts and limits in the same incidence space. |
| **B2 · Deletion and reconstruction** | Labelled embedded subcurves, collisions, full Hilbert limits, pure quotients. | A smaller cycle need not determine a deletion. Pointwise reconstruction leaves existence in families and infinitesimal directions open. | Use A2 for the missing ideal and multiplication, B1 for which differences change equations. Keep non-CI families in scope. |

Use [Bănică–Forster](https://www.math.lmu.de/~forster/eprints/multip_struct.pdf) and [Vatne](https://arxiv.org/abs/math/0210042) for multiplicity structures on smooth support. Purifying successive neighborhoods removes point torsion. Their layers alone do not supply the multiplication of the whole algebra.

For A1 take $J_i=(I:q^i)$ and $\mathcal C_i=\operatorname{im}(J_i\to\mathcal O_Q)$. The attainable symbols at step $i$ in original degree $d$ are the kernel of the connecting map from $H^0(\mathcal C_i(d-2i))$ to $H^1(J_{i+1}(d-2i-2))$. That is standard exactness. The question is **how the image varies with the same lower observations**. Distinguish this filtration from the saturated powers of $I_C$ and from the parameter of a degeneration. Keep every occupied quadric.

### Formal neighborhoods and carriers over the function field

| Topic | What it retains | What it misses | Handoff and limit |
|---|---|---|---|
| **F1 · Ambient $C,Z$** | Distinguished ideals, successive embeddings and endpoint transitions in one completion. | Cofinality identifies the two ambient completions. The graded normal bundle omits transitions. | Audit one transition against A2. The ambient tangent sequence cannot split by Euler, while the ruling on $Q$ retracts. Merge into A2 unless another transition changes a lift. |
| **F2 · Two carriers along $C,Z$** | Their relative position in one ambient frame. | Two complete embedded ideals already specify their sum. Separate finite equivalences can forget relative terms. | Specify precisely which jet, frame and equivalence are retained. Compare the next simultaneous map with A1 and the local ring of K1b. The worked example gives such a term. |
| **F3a · Entire surfaces** | Global polarized towers of both surfaces and $W$, including information away from $C$. | Vector bundle algebraization gives no automatic theorem for a specified coherent residual ideal. | Maintain the reconstruction facts below. Reopen only for a named sheaf and unresolved depth, extension or compatibility issue. |
| **F3b · Primary and residual schemes** | Actual complementary ideals, full and reduced attachments, components away from $C$. | Fixed-predecessor powers are determined. A varying primary part need not commute with specialization. | Compare with A3 at fixed degrees and A2 at the limit. Test [R-0218](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/factoring_on_the_full_attachment.md) on the full attachment before attributing failure to degree. |
| **K1a · Recognition over $k(C)$** | The affine pointed curve, its boundary, polarization, linear series and constant defining line. | At a singular mark the successful embedded completion may not be unique. Changing the auxiliary pencil can change the object. | Hold the pencil fixed on an admissible open, then vary it separately. F2 supplies framed jets. Use the [degree-46 pair, §4] as a control for lost information only. |
| **K1b · Supported divisors** | On the actual seven-point cut, a degree-$b$ mate corresponds to a section with sole zero at the rational mark. | Branch orders forget unit classes. Existence after a power can change the predecessor and degree. | Compare with R-0205–07 on the same $X,Y$. Use the sextic for varying residual classes, not as evidence of a supported divisor. A usable carrier suffices even while K1a uniqueness is open. |
| **K2 · Opposite cuts** | Two distinct extensions of the longitudinal coordinate and a common joining-line algebra. | Separate principal cuts, norms and orders cannot select a common representative. | Require an actual neither-axis family. Check rational agreement, the full thick-line remainder, then conductor and vertical lifting with A1 and F2. Skip if only the existing criterion repeats. |
| **K3 · Ruled normal pairs** | [Punctual lower-term completions](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/rescaling_and_descent_of_normal_forms.md) over $k(C)$ for specified coprime top forms. | A geometric motion need not be rational or come from the original degree spaces. Constant colength does not imply absorption. | Track poles and the exceptional base scheme of one special rational motion. Give A3 only an actual homogeneous family with the required support change. |

**Established limits on the formal questions.** Ambient G3 for the connected positive-dimensional curve in projective space and the fact that it meets every divisor give recovery of global sections of the fixed polarization at all orders. See [Hironaka–Matsumura, Thm. 3.3](https://doi.org/10.2969/jmsj/02010052) and [Speiser, Thm. 3.1, the G3 and global-section conditions](https://doi.org/10.1017/S0027763000018717). This use needs no converse from a cohomological-dimension bound. On whole surfaces the hypersurface and Koszul sequences already recover degree $d$ sections from $V(F^i)$ when $ia>d$ and $V(F^i,G^j)$ when $\min(ia,jb)>d$. For a regular sequence and fixed $J\supset(F,G)$, the [determinant–colon identity](https://arxiv.org/abs/math/0703880) gives

$$
(F^i,G^j):J=(F^i,G^j)+F^{i-1}G^{j-1}((F,G):J).
$$

It does not calculate the link of a different primary ideal in each fiber. The whole residual must meet $C$ if it is nonempty, by connectedness of a projective CI curve. Some components can miss $C$ and meet the rest elsewhere.

For K1 use the [same-degree theorem in the project notes] with an integral carrier, general septic and quadratic lifts, integral reduced members and a surviving base point off $C$. Retain the actual local ring at the mark and [its normalization-unit subgroup]. Arbitrary moving residual probes need their own common-open check. [Granger](https://www.numdam.org/item/MSMF_1983_2_8__1_0/) on complex punctual plane ideals and [Graber–Harris–Starr](https://arxiv.org/abs/math/0109220) on rationally connected general fibers over a curve do not supply K3's missing bounded lift.

### Restarts, alternatives and controls

| Topic | Remaining gap | Route and disposition |
|---|---|---|
| **R1 · Marked lift towers** | [R-0152](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/marked_tower_interpolation.md) computes differences assuming an earlier lift and existence of the next unmarked lift under its ruling and range hypotheses. | **First restart.** Vary the earlier lifts with the marks fixed. Describe the domain where a lift exists and the union of attainable affine trace spaces. Feed actual coefficients into A1 and F2. |
| **R2 · Octic multipliers** | [Individual kernels](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/frameworks/residual-construction/octic_multiplier_kernels.md) do not establish joint generation or describe fixed divisors. | Use A1 for the joint image and F3b for the embedded residual only on a realized family with a new question. Independent of R1. |
| **E1 · Elliptic inverse support** | [R-0076’s rank test](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/elliptic_inverse_support.md) leaves the full length-12 supported inverse locus unknown. | **Bounded constructive alternative.** Determine that locus including nilpotents. Only on suitable birational survivors test powers in the original four-section algebra and the full conductor. No prerequisite for K1. |
| **L1 · Local cohomology** | The [open quartic problem](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/frameworks/local-cohomology/open_quartic_ancestors.md) conflicts in status with the [provisional proof](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/investigations/mathematical-simplification/checks/ancestor/proof.md). A finite separator need not persist. | Audit the two-target claim first. Continue only for genuinely new products in the shifted direct system. [Hartshorne–Polini, Thm. 3.1 and Cor. 4.6](https://arxiv.org/pdf/1907.05472) distinguish the regular pair's coregularity plus higher vanishing from the weaker quasi-cyclicity consequence. |
| **T8b · Complement and Rees geometry** | Stable tests and weighted degree lose the actual generators. | Reopen the nonstable extension only with its prescribed middle bundle. Reopen the Rees route only for branching or conductor information that survives the relevant presentation changes. |
| **T9 · Sextic pencils** | Local length and contact profiles need simultaneous sources. | Use the worked family, [R-0049](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/sextic_residual_absorption.md) and the [mixed sextic](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/residual_contact_cycles.md) as contrasting controls. Their residuals and generic orders differ. |
| **T10 · Flags and moving axes** | Repeated views of the Chow divisor do not change the source. | Use incidence multiplication or framed jets only if they distinguish an actual A1, F2 or B2 fiber. |
| **T11 · Arithmetic** | A chosen positive-characteristic presentation can fail to lift while others remain possible. | Check robustness under changes of generators, ramification and powers. Reserve an independent route for a result covering all presentations in a stated range. |

The complete archived evidence for R2, E1 and T8b–T11 is in [the consolidated program, §7]. These are deferred for distinct mathematical reasons. The positive construction in E1 and the all-degree question in L1 remain independent alternatives.

## 3. Gaps without a complete assignment

The earlier reviews mention several of these risks. No single task in their queue delivers the needed comparison. Assign the first three now, incorporate the next two into existing projects, and make the sixth conditional on the proof strategy.

### Gap 1. Which local extensions come from one pair on one carrier?

**Assign jointly to A2, A1, F2 and K1b.** Fix degree labels and a family of actual flags $C\subset Y\subset X\subset M$. On each stratum retain the embedded generic ideal, its pure closure, both endpoint transitions, $J/KJ$, multiplication, and the actual degree images. Match the pointed construction using $\mathcal O_{Y_K,P}=\mathcal O_{X,\eta_C}$, where $Y_K$ denotes the affine pencil cut, distinct from the predecessor. Preserve the original $k$-space of sections. Its $k(C)$-linear span can be larger.

Compare successively a local principal choice, its class modulo the actual units, the line it induces in the global quotient problem, and the image of that line in the degree tests. Where the hypotheses of R-0207 hold, the comparison ends there. Where the proposed degree and length do not meet the endpoint hypotheses, use the ordinary restriction map instead. The first output should be the exact image on one positive-dimensional stratum, or a pair of actual examples identifying the first point where information is lost.

### Gap 2. What survives a change in generic socle rank?

**A2 owns the limit algebra. A3 and F3b supply the family.** [R-0223](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/canonical_degree_and_attachment.md) gives the canonical degree $rA-H$ for a generically Gorenstein primary part, with $H$ the length on the full thickening. Its specialization formula holds at fixed length with both fibers generically Gorenstein. [Canonical degree via a canonical ideal](https://arxiv.org/abs/1701.05592), [layerwise attachment duality](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/layerwise_attachment_and_triples.md) and the [weighted last-attachment note] address parts of this problem. The last note treats second socle generators for a particular incoming family. Its residual hypotheses do not fit a partial absorption with other components left over.

Use the sextic's flat length-five limit at the generic point. In the transverse coordinates of §2 of the example, its old socle specializes to the line generated by $y^3$, inside the larger socle spanned by $y^3,x+y^2$. In the length-six top, multiplying $y^3$ by $y$ gives $y^4$ and multiplying $x+y^2$ by $x$ gives $-y^4$. Thus both directions matter. The next job is to extend this comparison over $C$, separating the extra generic direction from point torsion at the crossings and at the moving attachment. Calculate the image of the relative socle in the special one, its saturation on $C$, and the map into the last layer. Use [Fitting ideals](https://stacks.math.columbia.edu/tag/07Z6) to record rank strata. Decide which difference affects actual sections before seeking a replacement numerical invariant.

### Gap 3. Which special equations actually lift in families?

**A1 and B1 share this computation. B2 and F3b provide test families.** In a DVR family of flat embedded curves $\mathcal X$ with uniformizer $\pi$ and residue field $\kappa$, use three spaces in a fixed ambient degree $d$.

$$
\underbrace{H^0(\mathcal I_{\mathcal X}(d))\otimes\kappa}_{\text{limiting equations}}
\ \subseteq\
\underbrace{H^0(\mathcal I_{X_0}(d))}_{\text{whole special fiber}}
\ \subseteq\
\underbrace{H^0(\mathcal I_{X_0^{\rm pure}}(d))}_{\text{pure quotient}} .
$$

By the sequence for multiplication by $\pi$, the first quotient is $H^1(\mathcal I_{\mathcal X}(d))[\pi]$. The second is the image of the rightmost space in the sections of the point torsion of $\mathcal O_{X_0}(d)$. It need not be the whole torsion. For a family remaining a proper CI of fixed type, both differences vanish for the full intersection by Koszul and purity. Apply the comparison to predecessors, deletions, filtered pieces or a boundary losing the CI presentation. A specified pair or translated motion also has to lie in the prescribed incidence space.

Use [Kollár, *Hulls and Husks*, Prop. 23](https://arxiv.org/pdf/0805.0576) for flattening pure quotients on a projective family, [cohomology and base change](https://stacks.math.columbia.edu/tag/07VJ) for flat coherent sheaves over a Noetherian affine base in the proper setting, and [Harris–Roth–Starr, Lemma 2.6](https://www.math.stonybrook.edu/~jstarr/papers/smallcurves.pdf) for a flat Gorenstein total scheme, a codimension-zero CM predecessor and regular base change. The [project’s once-link result, §2.1](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/residual_liaison.md) is stronger in its own setting. None makes extraction of the full primary part flat through a length jump. For varying carriers, check simultaneous normalization separately before treating branch divisors as a family.

### Gap 4. What is the domain of a deletion map?

**Build into B2 before choosing a compactification.** The [working agreement] asks for symmetric recovery through all single deletions, including infinitesimal information. Two elementary consequences narrow the problem.

- **Boundedness.** The [square-zero triple] $V(I_C^2)$ has polynomial $12n-11$ and contains every [ribbon] given by $\mathcal O(-7)^2\twoheadrightarrow\mathcal O(d-7)$, $d\ge0$. For instance take $(s^d,t^d)$. Their polynomials $8n+d-5$ are unbounded. A finite-type flat flag family cannot parametrize all those deletions even over this one top. Fix the polynomials of retained subcurves or specify a bounded family of attainable flags. Until the choices are canonical, deletion is an incidence correspondence.
- **Reconstruction.** Two distinct pure one-copy deletions $D,E$ of the same pure top $X$ in one frame recover $X$ by scheme union. Their kernels in $\mathcal O_X$ intersect trivially at generic points. With a common support component, equal generic kernels would give equal pure deletions by contraction. Purity kills any remaining finite intersection of the kernels. In flat nested families with this property on every fiber, fiberwise injectivity and [the local flatness criterion](https://stacks.math.columbia.edu/tag/00ME) give flat cokernel. This is uniqueness when such a top exists. Existence, compatibility and descent through any frame quotient still need to be checked.

For a flat DVR flag with generic union equal to $X_\eta$, the [union sequence](https://stacks.math.columbia.edu/tag/01QX) is exact on the total space by flatness of $X$. Reducing it gives

$$
\mathcal I_{D_0\cup E_0\,/X_0}
\simeq \operatorname{Tor}_1^{V}(\mathcal O_{D\cap E},\kappa)
=\mathcal O_{D\cap E}[\pi],
$$

where $V$ is the DVR. If the two special deletions coincide and the top is pure with a one-copy gap, this omitted ideal is a line bundle on that smooth quartic by purity and generic length one. Its embedding and multiplication are A2 inputs. For several deletions, impose simultaneous compatibility, including the ones outside the colliding cluster. The [signed examples, §§5–6] do not establish ambiguity for every proper deletion. [Haiman–Sturmfels, Thm. 3.6](https://arxiv.org/pdf/math/0201271) uses a very supportive degree set for a fixed multigraded Hilbert function. It does not settle this flag problem.

### Gap 5. How do the examples cover exceptional carriers and unbounded degree?

**Give the integration review explicit responsibility.** For each result record whether it works at fixed $(a,b)$, on a family at those degrees, for a variable-degree family, or on every candidate in one of the two cases of §1. Record the first hypothesis that excludes the remaining cases. A fixed-bound jet criterion or a general-member exclusion cannot be promoted by increasing the sample size.

In the order-one case, [R-0168](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/results/fixed_quadric_symbolic_growth.md) already gives different symbolic slopes with the same first $n$ residual schemes and derivative for degree at least $n+4$ under its smooth transverse residual assumptions. No fixed number of these layers suffices uniformly. Compare actual variations of the common singular scheme, symbolic multiplication divisors and local indices with the same homogeneous images. In the other case, compare the branch-order and unit choices allowed by R-0205–07 with the possible embedded first and higher normal forms. Across both cases use the four terms of R-0209 (8) to distinguish loss of length, failure of a reciprocal to be regular, normalized intersection loss and zeros of leading restrictions. Higher generic socle rank already forces positive loss for a whole candidate. It remains indispensable for predecessors. The output is a precise statement of which term the geometry controls as degrees vary, or why a stated family cannot control it.

### Gap 6. Is a particular incoming collision necessary?

**Conditional on using that collision universally.** In the [proper-pair space](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/residuals/marked_deformation_and_absorption.md) let $X_j$ mean generic length at least $j$ along $C$. These loci are closed there by the project's coefficient-minor argument. At $m=ab/4$, a proof requiring the last unit would need at least

$$
X_m\subseteq\overline{X_{m-1}\setminus X_m}
$$

inside that space, or a sufficient reduction to such points. Equivalently for full inclusion, no irreducible component of $X_{m-1}$ can be contained in $X_m$. Further conditions on the arc require the corresponding marked incidence. An unrestricted line through a candidate from the dense length-one locus gives no such adjacency. Start with one known partial jump and determine which incidence conditions it preserves. If they fail, keep the direct static approach.

Even outside the singleton problem, reduced translated arrangements need not be dense among actual embedded realizations. Their flat embedded limits in a fixed frame preserve the sign involution. The nonzero [$(8,8)$ shears](https://github.com/markluxton1/STCI/blob/9aae3453b66baee2fcf25b3a172071c17afa7037/research/arguments/torus/actual_ci_chow_deformation_geometry.md) violate it even though their Chow point is a reduced limit. B1 can still classify realizations over such a cycle. Passing to the singleton through this route needs a theorem about that precise target.
