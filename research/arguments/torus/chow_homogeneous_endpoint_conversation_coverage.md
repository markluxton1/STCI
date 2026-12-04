# November 30 conversation coverage: homogeneous Chow geometry and endpoint reconstruction

**Purpose and status.** This is the coverage map for the complete homogeneous-coordinate and endpoint-reconstruction conversation, preserved in PR #182. The mathematical accounts linked below contain the derivations, hypotheses, examples and non-results. This is a research handoff, not a new theorem or a verbatim transcript. The November 30 decision parked further endpoint and corner-conductor calculations that recover the known separate-residue criterion and returned to the birational geometry of the actual Chow-coordinate realization locus and its forgetful maps, with UM1 as the objective. The linked owners now record the independent proof review completed during the November 30 integration, with the exact hypotheses and remaining open applications.

## User decisions governing the work

- Use the Chow polynomial itself as coordinates, rather than a parallel transverse torus coordinate system. Keep homogeneous representatives \([w_i:u_i:v_i]\), spectral marks \([u_i:v_i]\), all six dual Plücker coordinates, and the actual simultaneous ambient symmetry actions. Affine trivializations remain legitimate for genuinely local calculations and explicitly scoped affine comparison theorems.
- Understand the spaces and their maps before choosing a proof strategy. Do not classify special partitions, calculate more filtrations, or seek new obstructions merely because they are accessible. Apply existing mathematics first.
- Preserve the intermediate constructions, examples, limitations and negative outcomes, not merely the final stopping point. Stop a route when it no longer provides a distinct mechanism for advancing the question.

## Coverage of the conversation, in order

The [complete chronological coverage table](https://github.com/markluxton1/STCI/blob/08946dd5b3a4eb64299fc69805ac1ea706d89164/research/arguments/torus/chow_homogeneous_endpoint_conversation_coverage.md#coverage-of-the-conversation-in-order)
is retained at an immutable Git snapshot. Its mathematical derivations and
scope are in the following owners:

- [Homogeneous factors and invariants](chow_section_spectral_geometry.md#homogeneous-intrinsic-invariants-and-the-classical-chow-factor),
  [marked boundary](marked_chow_configuration_boundary.md) and
  [projected collisions](chow_projection_collision_transfer.md).
- [Homogeneous endpoint coordinate geometry](chow_endpoint_coordinate_geometry.md):
  restriction maps, moving-plane liaison and endpoint multiplication pencils.
- [Crossed plane filtrations and simultaneous blowup](chow_endpoint_plane_filtrations.md):
  residual bundles, generator recovery and the binomial control.
- [Actual spectral module and cores](chow_endpoint_spectral_module_and_cores.md):
  Sylvester presentation, corner modifications, actual lattices, dualizing
  frames and the stopping decision.

These are mathematical retrieval routes, not a new research agenda. The
review boundary and retained geometric connections below are unchanged.

## What is still useful to the active Chow/forgetful-map program?

The work identifies information retained and lost at each map: actual equations and embedded scheme \(\to\) Sylvester presentation \(\to\) cycle determinant; exceptional-support removal \(\to\) spectral sheaf with multiplication; full Chow factors \(\to\) spectral divisor. The arrows are not invertible in general. A Chow form alone does not canonically produce the actual Sylvester presentation or the endpoint conductor. Similarly the actual thickening is not determined by the full paired polynomial, and the weighted spectral Cartier divisor is not generally the actual embedded curve. The cores and joint reconstruction identities are useful when a future concrete realization question requires comparing source fibers. They are not new active tasks.

The main retained geometric program remains the actual marked/unmarked Chow images, their birational models and forgetful fibers, and the relation of those fibers to the distinguished homogeneous coefficient. Distinguish reduced CI closures from arbitrary repeated-cycle actual realizations. The integrated [fixed-endpoint forgetful and tropical comparison](fixed_endpoint_tropical_forgetful_fibers.md) and [toric-limit/source-jet controls](spectral_toric_boundary_jet_control.md) retain the related November 30 developments in their own proof accounts.

## Review boundary

The coverage pass confirms that the substantive mathematics, intermediate controls, caveats and stopping rationale are in the linked files. It does not replace independent proof review, establish priority for candidate moduli comparisons, or claim additional UM1 coverage. The previous exact-integer checks of the homogeneous Chow factor and residual-plane restriction remain finite checks, not a substitute for the determinant proof. The independent reviews checked the classical core and linkage applications and the stated finite-duality comparisons; their exact scope is recorded in the owners. External publication priority and the broader compactification applications retain their stated limits. Source availability and a bibliographic check are not themselves independent theorem verification.
