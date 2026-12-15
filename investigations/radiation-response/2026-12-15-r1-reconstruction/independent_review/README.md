# Independent numerical review of reconstructed R1

**Date:** 15 December 2026.  
**Claim type:** conditional mathematical verification.  
**Execution status:** completed; all 36 checks passed in the final execution.  
**Empirical status:** no observational validation was performed.

This is newly written verification code and newly generated output for the R1 reconstruction. The missing December 14 program, tables, and review files were not recovered. This record does not certify their reported numerical counts or precision.

## Question and regime

Does an independent numerical solution of the specified spherical exterior equation reproduce the stated field, source-flux, and acceleration relations under the declared boundary conditions?

The calculation assumes a positive compact source and an attractive branch with `x=-theta>0`. All numerical quantities are dimensionless, with `alpha=4*pi`, `c=1`, and reference `G=1`. Consequently, the radial source constraint is

```text
r^2 kappa theta' = M,
g_r = theta theta'.
```

The positive field magnitude at infinity is `b=-theta_infinity`; examples use `b=0` and `b=0.5`. The free-streaming radiation cases instead specify `x(R_outer)=b` at a finite outer radius. The script never treats a nonexistent finite zero-field limit at infinity as a valid boundary for those cases.

## Numerical independence

The numerical route does not obtain acceleration by substituting into the closed-form force formula:

1. Integrate the specified stiffness numerically with Gauss-Legendre quadrature.
2. Solve `integral_b^x kappa(y) dy = M/r` with safeguarded Newton iteration for constitutive laws depending on `x` alone.
3. For radiation, numerically integrate `1/(r^2 f(r))` and solve `integral_b^x y dy = M * integral 1/(r^2 f(r)) dr` with the stated outer boundary.
4. Recover `theta=-x`, evaluate it at neighboring radii, and compute `theta'` with a symmetric five-point finite-difference stencil.
5. Form both `r^2 kappa theta'` and `theta theta'` from that numerical derivative.
6. Compare the field and force against separately implemented closed forms, and the flux against the supplied source mass.

The implementation uses mpmath 1.3.0 at 70 decimal digits. Its finite-difference step is `h/r=1e-6`; 70-digit internal arithmetic is not a claim that the finite-difference acceleration is accurate to 70 digits. The observed error is consistent with truncation of the finite-difference stencil.

The main reconstruction and this review share the same stipulated equations and model assumptions. Different implementations can detect coding errors; their agreement is not independent empirical replication or evidence for the physical existence of a medium.

## Predeclared grid and tolerances

The specification was written before executing the verifier and remains unchanged: [test_spec.json](test_spec.json).

- Masses: `0.125, 1, 8`.
- Radii: `0.5, 1, 3, 10, 30, 100`.
- Twelve cases, giving **216 grid evaluations**.
- Additional asymptotic checks at radii `1e7` and `1e9`.
- Root scaled-residual tolerance: `1e-52`, with a maximum of 128 iterations.
- Field agreement tolerance: relative `1e-36`.
- Flux and acceleration agreement tolerance: relative `5e-20`.
- Exact power and background-invariance tolerance: `5e-20`.
- Finite-radius asymptotic exponent and coefficient tolerance: `1e-6`.

| Family | Stiffness | Backgrounds / parameters |
|---|---|---|
| Constant | `kappa=1` | `b=0, 0.5` |
| Proportional | `kappa=x` | `b=0, 0.5` |
| Additive floor | `kappa=1+x` | `b=0, 0.5` |
| Other power laws | `kappa=x^p` | `p=-0.5, 2`, with `b=0`; the constant and proportional cases cover `p=0,1` |
| Streaming radiation | `kappa=x sqrt(a/r^2)` | `a=4`, `R_outer=100000`, `b=0,0.5` |
| Radiation plus uniform bath | `kappa=x sqrt(a/r^2+u_background)` | `a=4`, `u_background=0.25`, `b=0,0.5` |

## Actual result

The final execution completed on 15 December 2026 at 12:47:10 UTC, with process exit code 0. Internal measured runtime was 2.390 seconds; the wrapper measured 2.508 seconds. The runtime was Python 3.12.16 and mpmath 1.3.0.

| Quantity checked over the 216-point grid | Largest relative discrepancy |
|---|---:|
| Numerically recovered field versus closed form | `5.8313e-52` |
| Numerically evaluated source flux versus `M` | `1.200000000008e-23` |
| Numerically differentiated acceleration versus closed form | `1.200000000008e-23` |

All **36/36 checks** passed. The verifier solved the field 1,143 times, including stencil points and additional limit checks. It used 8,997 root iterations in total, with 120 as the largest per-solution count. These counts describe this new program only.

Detailed records:

- [Per-point numerical values and errors](results/grid.csv)
- [All acceptance checks, environment, runtime, and hashes](results/summary.json)
- [Measured source-mass and radius exponents](results/scaling.csv)
- [Large-radius comparisons](results/asymptotics.csv)
- [Finite-cutoff radiation diagnostic](results/streaming_cutoff.csv)
- [Successful execution log](execution_003.log)
- [Successful execution receipt](execution_003_receipt.json)

## What the checks support

The grid resolves both radial and source-mass scaling, which must not be conflated:

| Case | Source-mass dependence of force magnitude | Radial dependence |
|---|---|---|
| Constant stiffness, zero background | `M^2` | `r^-3` |
| Proportional stiffness, either tested background | `M` | `r^-2` |
| Power `p=-0.5`, zero background | `M^4` | `r^-5` |
| Power `p=2`, zero background | `M^(2/3)` | `r^(-5/3)` |
| Unsaturated streaming radiation | `M` | `r^-1` |

The constant- and additive-stiffness examples with a nonzero field background approach an inverse-square leading term at large radius. They are not thereby exact Newtonian laws at every radius. In the selected normalization, their limiting coefficients are respectively `0.5` and `1/3`; those values come from the assumed background and constitutive parameters.

For the two tested zero-background examples with `kappa>=1`, the numerical force satisfies the positive-floor envelope `|g|<=M^2/r^3`. The general envelope requires an analytical argument; finite sampling cannot prove a theorem or guarantee a monotonic local logarithmic slope for every admissible stiffness function.

The additive-floor case with zero background returns to a cubic decay at large radius. Its near-Newtonian behavior in another regime therefore does not cure the zero-background asymptotic conflict.

In the proportional and radiation-product cases, changing the field background leaves the acceleration unchanged to the stated numerical tolerance. In particular, adding a nonzero `theta_infinity` does not change the `r^-1` force of the unsaturated free-streaming radiation prescription.

Adding a uniform radiation bath changes the far-field force toward `2M/r^2` for the chosen `u_background=0.25`. With zero field background, the original stiffness nevertheless tends toward zero. With `b=0.5`, it instead tends toward `0.25`. These results distinguish a radiation background from a field boundary value; the two are not interchangeable modifications.

For free-streaming radiation with fixed `r=1`, `M=1`, and zero field on the finite outer boundary, the numerically recovered `theta^2` increases from `6.907755...` to `13.815510...` to `27.631021...` as the outer radius is increased from `1e3` to `1e6` to `1e12`. This supports the finite-cutoff implementation. The conclusion of logarithmic divergence follows from the analytical integral, not from those three points alone.

## Development failures retained

Two early executions stopped before producing a completed verification result. Both were solver-safeguard implementation errors:

1. Attempt 001 rejected a Newton root that lay exactly on the upper bracket, fell back to bisection, and exhausted its iteration budget.
2. Attempt 002 allowed a proposal onto the zero lower bracket, where the `p=-0.5` stiffness is singular.

The corrected safeguard requires a proposal to be strictly above the lower bracket and no greater than the upper bracket. Neither the model, grid, nor acceptance tolerances changed. The failed logs, receipts, prior code snapshots, and correction notes are retained in this directory and [development_history](development_history/).

## Run again

In a fresh copy of this directory, with mpmath 1.3.0 installed:

```bash
python verify_mpmath.py
```

The script regenerates its `results/` files and prints a summary. Its JSON receipt records hashes of the specification and the executed verifier. The existing successful wrapper receipt and logs describe the December 15 execution; a later run should retain its own log and receipt rather than relabel the old ones.

## Remaining limits

This review contains no measured radiation fields, planetary residuals, galaxy rotation data, or uncertainty model for observations. It establishes consistency among the stipulated spherical equations, boundary assumptions, and the implemented synthetic examples. It does not show that the constitutive law is uniquely physical, determine a background value from data, demonstrate a relaxation process, or validate an Aetherwave ontology.

The next empirical task must constrain a specific radiation-response function with independently characterized inputs and a defined observable. Reusing a field background to repair a response that is mathematically independent of that background would not be a valid repair.
