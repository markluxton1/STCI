# Mathematical conventions

[Research model index](../MODEL.md)

## UM1 scope and mathematical conventions

UM1 proposed that every proper homogeneous CI whose entire cycle consists of translates has \(M_1=0\) in characteristic zero. The [explicit \((4,5)\) intersection](../results/quartic_quintic_nonzero_first_moment.md) gives \(M_1=1\). In the [proof-boundary notation](../arguments/torus/universal_first_moment_proof_boundary.md#target-and-proved-coverage), \(R_{4,5}\) meets the complement of \(V(M_1)\). A CI supported solely on the fixed quartic would give \(M_1=m\) on a cycle \(m[C]\). Its existence is still open.

For a scoped necessary condition, identify the actual source locus on which it holds. Distinguish that implication from classifying all realizable cycles, reconstructing a presentation or smoothing a repeated CI. Spell out what passes between the embedded source, the full Chow cycle and its spectral projection when using one to reason about another.

### Invariant limits

For an invariant-limit argument, start with an actual CI in the stated scope, pass to a full-ideal equivariant flat limit and justify preservation of the distinguished moment. The limit may cease to be a CI. Any resulting vanishing theorem needs a hypothesis sufficient to exclude the nonzero source in R-0089. Retain the source and degeneration data on which the argument depends.

Preservation is part of that argument, not a consequence of flatness alone. The intrinsic torus fixes the translated cycle; other actions may require a resolved spectral divisor or retained framing. Track the homogeneous coefficient's vanishing, or the ratio \(M_1=-h_1/h_0\) where defined, rather than equating arbitrary projective representatives. Distinguish the full flat limit from the pair of initial generators, and actual-source limits from arbitrary invariant schemes with matching Hilbert data. See the [degeneration controls](../arguments/torus/chow_spectral_directional_filtration.md#degeneration-controls-trace-zero-is-a-larger-cycle-locus) and [moment-preserving block action](../arguments/torus/relative_tropical_spectral_limits.md#4-the-toric-limit-that-preserves-the-moment).

### Chow coordinates

**Use Chow polynomials as coordinates.** Represent a cycle by its homogeneous Chow form (the product of component Chow forms, with multiplicities), with the full paired Chow coefficient polynomial as a convenient cycle-coordinate presentation and the binary spectral polynomial as a projection. Do not maintain transverse torus coordinates as a second coordinate language: the relevant arrangement information is already encoded by the Chow polynomial. Retain the torus action as genuine geometric structure, studying its induced action on Chow forms (including weights, characters and equivariant degenerations). Translate existing results into Chow-coordinate statements where natural, preserving their proofs and hypotheses. Introduce another coordinate description only when a specific mathematical need not met by the Chow formulation has been demonstrated. Do not assume a spectral projection retains all cycle or scheme data.

**Retain homogeneous coordinates in all primary formulations.** Use \([w_i:u_i:v_i]\) for residual Chow factors, \([u_i:v_i]\) for spectral marks, and all six homogeneous dual Plücker coordinates for lines in \(\operatorname{Gr}(2,4)\). Express the binary spectral polynomial as \(\prod_i(v_iA-u_iB)^{n_i}\); its first coefficient \(h_1\) is the homogeneous version of the vanishing condition \(M_1=0\). Track projective scaling, multidegrees and torus weights rather than fixing a representative globally. Keep simultaneous ambient symmetries in configuration and incidence constructions; distinguish quotienting them from independently changing components. Affine coordinates are appropriate for explicitly local jets, residues, local rings, or established affine-model comparisons, not as a replacement global coordinate language. See [the homogeneous Chow formulation](../arguments/torus/chow_section_spectral_geometry.md#homogeneous-intrinsic-invariants-and-the-classical-chow-factor).
