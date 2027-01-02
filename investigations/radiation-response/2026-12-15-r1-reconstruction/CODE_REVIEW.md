# R1 reconstruction — code and reproducibility review

Review date: 2026-12-15. Scope: read-only review of `reproduce.py`, `specification.json`, and the three files under `results/primary/`. This review did not rerun the primary solver or change its implementation. A separate short read-only audit recomputed artifact hashes, grid completeness, finite-value/branch checks, aggregate extrema, and saved pass/fail relations.

**Verdict:** No result-changing defect found for the fixed, supplied specification and recorded primary output. The result is suitable for reporting as a synthetic conditional mathematics check, with the scope notes below. This is code review and artifact consistency checking, not empirical validation or recovery of the missing original run.

## Checked implementation and artifacts

- The negative-field branch is consistent: with `x=-theta>0`, positive source flux gives positive `theta_prime` and inward `g=-x*theta_prime`.
- The power-law constitutive primitive, stable additive-floor solution, finite streaming integral, and positive-bath reciprocal-radius integral agree with the stated spherical exterior relations.
- The tested power exponents all satisfy the integrability condition `p>-1` for a zero outer field. The script is a fixed experiment, not a general solver for arbitrary power exponents or invalid boundaries.
- All 324 stored grid points are unique and exactly cover 12 cases × 3 masses × 9 radii. Every numeric grid value is finite. Every row has negative theta, positive stiffness, positive theta derivative, and inward acceleration.
- All 55 saved checks have pass/fail booleans consistent with their recorded relation and threshold. Reported maxima exactly match the CSV.
- Current specification and implementation hashes match the executed hashes in `execution.json`.

| Quantity | Maximum recorded relative discrepancy |
| --- | ---: |
| Field | 3.252606517456514e-15 |
| Flux | 1.966307394685174e-9 |
| Force | 1.966306977670699e-9 |

Reviewed specification SHA-256: `2e054612ab2a7c517671686e9876ba0671802985f05ee9db8b7b0a1ac40218ed`

Reviewed implementation SHA-256: `02648fd76e99e276605f3638df2eeaa27d189a888c4df57bbb380b0ea43cbf56`

## Reporting and reproducibility limits

1. **Count accurately.** The 324 figure counts the stored main grid, not every quadrature/root/finite-difference evaluation. The 55 figure counts aggregate and auxiliary checks, not 55 independent experiments. Flux and force errors are strongly coupled through the same assumed observable mapping and derivative.
2. **Distinguish the auxiliary methods.** Five far-radius checks substitute into the closed forms at radius `1e8`; they are not independent numerical far-field solves. The variable-floor example checks one positive-floor profile numerically, while a general bound needs the accompanying analytical argument. The wrong-control checks reject specified incorrect scaling hypotheses; they are not mutation tests of arbitrary faulty implementations.
3. **Keep boundary meanings explicit.** For radiation cases with zero bath, `b` is the magnitude of the field at the finite boundary `outer_radius=1e6`. It is not a finite asymptotic field at infinity. The sampled radii stay well inside that boundary. Positive-bath cases instead use the infinite-domain integral.
4. **Keep the normalization explicit.** The grid is synthetic and normalized. The implementation hardcodes the declared unit constants and source normalization; `normalization` in the JSON is descriptive rather than a configurable physical-unit conversion. Changing that JSON block alone would not change the solver. No measurement of G, c, alpha, or a radiation density is performed.
5. **Finite values were separately verified here.** The script's use of Python `max` is not an explicit rejection of every possible NaN in a future rerun. This does not affect the present record: the independent artifact audit confirmed that all stored numeric values are finite.
6. **Rerun into a new directory.** The script writes three result files into its chosen output directory. Use a fresh destination to retain the primary record. Timestamps and elapsed time in execution metadata are expected to differ between reruns.

Dependencies used in the recorded execution: Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0. No observational input, network call, subprocess, or hidden external data dependency appears in the reviewed implementation.

No additional parameter scan or broader test campaign is needed to resolve a defect in this fixed record. Any later change to the implementation or specification needs a new execution record and updated hashes.

