# ARK R1 — field, stiffness and boundary audit

**Reconstructed and executed on 15 December 2026.** This package replaces an unavailable December 14 deliverable with newly derived and checked work. It is not a recovered copy of the missing ZIP. The historical run's numerical counts are not certified by this reconstruction.

**Rights:** See [LICENSE.md](LICENSE.md). This new package has a scoped rights notice; the repository's earlier releases and third-party licenses are unaffected.

## Result

For the declared static scalar equation and the Appendix C squared-field acceleration mapping, a compact spherical source cannot have both a positive uniform exterior stiffness floor, a zero field at infinity, and an exact Newtonian tail. The proof is an asymptotic bound, not a claim about every local slope. A proportional-stiffness model with a negative nonzero field background can match static Newtonian gravity, after supplying its normalization. That matching does not establish the proposed medium or measure its background. Changing this field background alone does not fix the unsaturated square-root radiation response.

## Read and inspect

- [REPORT.md](REPORT.md): scope, findings, actual numerical outcomes, corrections and next research gate.
- [ANALYTIC_REVIEW.md](ANALYTIC_REVIEW.md): independent derivations, dimensions, signs, limits and source distinctions.
- [PROVENANCE.json](PROVENANCE.json): source hashes, reconstruction status and evidence boundaries.
- [CHECKPOINT.json](CHECKPOINT.json): durable R1 handoff and the next admissible R2 question.
- [specification.json](specification.json) and [reproduce.py](reproduce.py): primary frozen synthetic cases and implementation.
- [Primary execution](results/primary/execution.json), [checks](results/primary/checks.json), and [324-point grid](results/primary/grid.csv).
- [Independent review](independent_review/README.md): separate mpmath implementation, 216-point grid, execution records and retained failed attempts.
- [Cross-implementation comparison](results/cross_comparison/summary.json) and [code review](CODE_REVIEW.md).
- [SHA256SUMS](SHA256SUMS) and [verify_integrity.py](verify_integrity.py): integrity of the packaged files.
- [ARK_R1_Reconstruction_2026-12-15.zip](ARK_R1_Reconstruction_2026-12-15.zip): the same self-contained package for download. This link applies to the repository copy; the ZIP does not recursively contain itself.

## Reproduce

The recorded environment was Python 3.12.16 with NumPy 2.3.5, SciPy 1.17.0 and mpmath 1.3.0. The calculations run offline. In an environment with the dependencies from [requirements.txt](requirements.txt), run from this directory:

```bash
python3 verify_integrity.py
python3 reproduce.py --output rerun-results
python3 compare_implementations.py --output rerun-cross-comparison
cp -R independent_review independent-review-rerun
python3 independent-review-rerun/verify_mpmath.py
```

The independent script writes results beside itself, so the example runs it in a fresh copy named `independent-review-rerun/`. Choose another fresh name if that directory already exists. The cross-comparison uses the preserved independent grid in `independent_review/results/`, evaluating the primary implementation at those separately declared parameters. To compare a newly produced review grid, first use a separate working copy and replace that copy's review results. Do not overwrite the preserved evidence when reproducing.

The primary run stores **324 grid evaluations across 12 formulations** and passes **55 aggregate or auxiliary checks**. The separate 70-digit arithmetic run stores **216 grid evaluations** and passes **36 checks**. These counts overlap mathematically and are not counts of independent experiments. Numerical precision is not physical measurement accuracy. The cross-comparison passes its five checks, with a largest force discrepancy of about **8.86 × 10⁻¹¹** in ordinary double precision.

## Source and limits

The source variant is [Paper XXV, Appendix C.3–C.6](https://github.com/Pfpercy0214/ark-curies-library/blob/2db757753005e6ac66c55797890b2960bffe9307/raw/papers/paper-025-disciplined-containment-conv-01.md). Its Section 10 uses a different force factor and requires separate treatment. A three-dimensional compact mass proxy is explicitly assumed here; a disk surface density is not automatically that source. The December 12 radiation archive's equations were also inspected, with exact hashes recorded in the provenance file.

No new astronomical observations, galaxy fits, Solar System bounds, medium parameters, dynamical stability tests, or relativistic predictions are produced by this package. It supports a conditional equation audit and a reproducible next step.
