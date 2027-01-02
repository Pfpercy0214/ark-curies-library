# ARK R2A — preserved research record and runnable export

**Original research session:** 16 December 2026.  
**Export and verification:** 17 December 2026.  
**Status:** complete export of the saved text record, with newly executed code transcriptions.  
**Rights:** [LICENSE.md](LICENSE.md).

The R2A session's Library uploads failed, but its derivation, inputs, outputs, code transcriptions, original file hashes and distinct review were preserved in a private Page. The owner subsequently requested another upload. This package exports that preserved research for GitHub and adds fresh execution receipts. References to private storage or absent publication authorization inside the saved record describe the December 16 session; they are retained as historical provenance.

The original byte-identical ZIP and original frozen source files were not recovered. The runnable scripts here are extracted from the Page's compact code transcriptions. Their new hashes and run dates are recorded separately from the original hashes reported in the saved record. No original numerical archive is silently recreated or backdated.

## Files

- [SAVED_RECORD.md](SAVED_RECORD.md): the complete preserved Page text, including the derivation, primary-source links, reported results, review objections, original file hashes and next question.
- [primary_transcription.py](primary_transcription.py) and [review_transcription.py](review_transcription.py): the two saved executable code blocks, exported into standalone files.
- [Execution receipts](results/execution_receipts.json) and [named results](results/reexecuted_values.json): actual December 17 reruns, with stdout and stderr retained alongside them.
- [PROVENANCE.json](PROVENANCE.json): source-record metadata, hashes and the limits of the export.
- [EXPORT_REVIEW.md](EXPORT_REVIEW.md): independent delivery review of the saved record and extracted code.
- [CHECKPOINT.json](CHECKPOINT.json): R2A completion and the ready R2B research gate.
- [SHA256SUMS](SHA256SUMS) and [verify_integrity.py](verify_integrity.py): package integrity.
- [ARK_R2A_Record_Export_2026-12-17.zip](ARK_R2A_Record_Export_2026-12-17.zip): downloadable package. This repository link does not imply that the ZIP recursively contains itself.

## Scientific result preserved

R2A selected the explicit candidate

$$
f(u)=\sqrt{1+u/u_*},\qquad u_*>0,
$$

which is regular at zero radiation but does not saturate at high density. With the Appendix C bare squared-field acceleration mapping, a uniform radiation bath and prescribed solar radiation, the normalized spherical force is

$$
g_r=-\frac{GM}{r^2\sqrt{1+D/(Ur^2)}},
\qquad U=u_*+u_b.
$$

For the weak perturbation, the additional apsidal angle is $-\pi D/(Up^2)$ per orbit, where $p=a(1-e^2)$. Applying the deliberately loose screening allowance of 10 milliarcseconds per Julian century yields $U\gtrsim8.89\times10^5\;\mathrm{J/m^3}$ and perihelion suppression of about $2.70\times10^{-11}$ at the screening boundary. The derivation, numerical inputs and primary references are all in [the saved record](SAVED_RECORD.md).

This is a conditional screening calculation on the specified weak branch. The 10 mas/century allowance is not a statistical confidence interval, and the work contains no global ephemeris refit, full covariance analysis or relativistic completion. Only the combination $U$ is constrained. Applying it across environments assumes a universal coupling scale and an appropriate background. The saved review explicitly retains those qualifications.

## Verification performed for this export

Both saved code transcriptions completed successfully under Python 3.12.16 on December 17. The primary transcription's five assertions and the decimal review's two assertions passed. The new primary output gives $U=888572.6044836094\;\mathrm{J/m^3}$; the decimal review gives $888572.6044836093128\ldots$. The numerical orbital screening value is $-9.999999999424801$ mas/century. Differences from the saved displayed values are ordinary final-digit floating-point rounding.

These reruns verify the exported transcriptions, not the unavailable original file bytes. They add no new observational data or independent empirical confirmation. The primary integral evaluates the exact fractional force correction along an unperturbed Kepler orbit; it is not an exact numerical integration of the perturbed orbit. The original separate review was a distinct pass by the same assistant, as the saved record states.

## Reproduce

Python's standard library is sufficient. From this directory:

```bash
python3 verify_integrity.py
python3 primary_transcription.py
python3 review_transcription.py
```

The two calculation scripts print results and run assertions without overwriting saved outputs. Run Python normally, without disabling assertions. No network connection or external dependency is needed for these calculations.

## Continuation

R1 is preserved at its [pinned reconstruction checkpoint](https://github.com/Pfpercy0214/ark-curies-library/blob/8c3d864d269d73cc82c6999e46643254223089bf/investigations/radiation-response/2026-12-15-r1-reconstruction/CHECKPOINT.json). R2A is complete as the bounded conditional calculation described here. The next R2B question concerns a monotone response that saturates at high density: a plateau can suppress local radial variation while still changing absolute normalization between environments. A new response and its independent scale must be specified before fitting. This delivery task does not perform that next research session or extend the scheduled trial.
