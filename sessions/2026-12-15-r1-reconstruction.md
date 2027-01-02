# Research session — 2026-12-15 / R1 reconstruction and GitHub handoff

**Rights:** New original expression in this session follows the [scoped reconstruction notice](../investigations/radiation-response/2026-12-15-r1-reconstruction/LICENSE.md).

## Task, authorization and provenance

The owner requested upload of the R1 research to GitHub. The original December 14 R1 ZIP and related executable files could not be recovered from the accessible workspace or saved-file records, and the owner reported a missing-file download error. This is newly derived, implemented, executed and reviewed work dated December 15. It is not recovery of the original archive; its historical numerical counts remain unverified.

Package: [R1 reconstruction](../investigations/radiation-response/2026-12-15-r1-reconstruction/). Read its [report](../investigations/radiation-response/2026-12-15-r1-reconstruction/REPORT.md), [provenance](../investigations/radiation-response/2026-12-15-r1-reconstruction/PROVENANCE.json), and [checkpoint](../investigations/radiation-response/2026-12-15-r1-reconstruction/CHECKPOINT.json).

## Actual sources, execution and review

Read Paper XXV Appendix C.3–C.6 and Section 10.3–10.5 at main commit `2db757753005e6ac66c55797890b2960bffe9307`, relevant Charter v1.1 sections, and the December 12 radiation archive README. The package records source hashes. The selected force prescription is the Appendix C / December 12 bare squared-field map; Section 10 contains a different additional stiffness factor. A compact three-dimensional source proxy is declared rather than silently substituting a disk surface density.

The primary SciPy reconstruction executed 324 stored grid points across 12 formulations and passed 55 aggregate/auxiliary checks. A separate mpmath implementation used 70-digit arithmetic over 216 stored grid points and passed 36 checks. The cross-comparison at the review's distinct grid passed five checks, with maximum force discrepancy about 8.86e-11. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and mpmath 1.3.0 were used. Commands, code hashes, thresholds and outputs are preserved in the package. Two early numerical safeguard failures in the review implementation were corrected with unchanged grid/model/tolerances; their logs and code snapshots remain available.

An analytical review checked units, signs, boundary cases and source variants. A separate read-only code/artifact review verified count completeness, finite values, branches, hashes and stored check relations. These are implementation and mathematical checks, not independent empirical confirmation or external human peer review.

## Narrow results and unresolved bridges

A positive uniform exterior stiffness floor with zero field at infinity gives an O(r^-3) force envelope for the selected mapping. This rejects an exact nonzero Newtonian tail under that assumption set, not every local inverse-square interval. Proportional stiffness matches Newtonian gravity with a supplied normalization; a nonzero negative background can keep limiting stiffness positive, but static forces cannot identify that background. Changing that field background alone does not repair the multiplicative unsaturated square-root radiation response. The source-dominated radiation regime and radiation-free limit still require a separately justified response law.

No galaxy fit, new observational constraint, measured medium parameter, dynamical stability result or relativistic extension was produced.

## Repository integration and continuation

Added the reconstruction package, prospective scoped rights notice, this dated handoff and navigation links. Existing raw files, manifest and historical licenses remain unchanged. The upload targets a separate unmerged review branch; this session does not assert a merge or authorize later publication.

The integrity and navigation check results are recorded in the package's `VALIDATION.json`; its `SHA256SUMS` covers the fixed package files. The next R2 session should freeze the response law and independent inputs, then seek a discriminating empirical constraint before another galaxy fit. If an essential coupling remains unspecified, retain that underdetermination rather than tuning to a target. The missing original R1 files must remain distinguished from this reconstruction.
