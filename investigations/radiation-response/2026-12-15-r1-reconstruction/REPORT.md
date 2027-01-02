# R1 reconstruction report

**Prepared:** 15 December 2026  
**Mode:** conditional derivation, synthetic numerical verification and separate review  
**Status:** newly reconstructed; original December 14 executable artifacts remain unavailable  
**Rights:** [scoped notice](LICENSE.md)

## 1. Why this package exists

The December 14 scheduled R1 session reported a completed mathematical audit but also reported failed Library uploads. Its final download links did not provide the owner with the files. The surviving session summary preserves the question and broad results, but no recoverable original R1 ZIP, code or detailed results were found in the available workspace or saved-file records.

This package therefore derives the equations again, implements new calculations, executes them, and records a distinct review. It is dated December 15. It neither claims byte identity with the original deliverable nor adopts the earlier session's numerical counts or precision claims. The saved historical summary is provenance for what needed reconstruction, not proof that an unavailable calculation ran as described.

This work follows the [epistemic charter v1.1](https://github.com/Pfpercy0214/ark-curies-library/blob/2db757753005e6ac66c55797890b2960bffe9307/raw/epistemics/ARK_Epistemic_Charter_v1.1.md), especially its distinctions between known-target reconstruction, conditional prediction, numerical execution and empirical testing.

## 2. Exact problem being tested

Use the static equations

$$
\nabla\cdot(\kappa\nabla\theta)=\alpha\rho,
\qquad \mathbf g=\frac{c^2}{2}\nabla(\theta^2).
$$

The field is dimensionless. The source is a declared three-dimensional, nonnegative compact mass proxy with integral $M$, and $\alpha,c>0$. Work in its spherical exterior. Define $Q=\alpha M/(4\pi)$, and select the attractive branch $\theta=-x<0$. The fixed coefficients and environmental inputs are held independent of $M$ when testing mass scaling.

This selects [Paper XXV Appendix C.3–C.6](https://github.com/Pfpercy0214/ark-curies-library/blob/2db757753005e6ac66c55797890b2960bffe9307/raw/papers/paper-025-disciplined-containment-conv-01.md) and the December 12 radiation trial's bare squared-field mapping. Section 10 of that paper adds a $\kappa_{\rm ref}/\kappa$ force factor. It is a different prescription: the matching formulas below must not be silently applied to it. The paper's anchoring proxy is tied to surface density; the compact three-dimensional proxy is an explicit modeling assumption, not a proven equivalence to that disk source.

The exterior flux and force are

$$
r^2\kappa\theta'=Q,
\qquad g_r=-\frac{c^2Qx}{\kappa r^2}.
$$

The independent [analytical review](ANALYTIC_REVIEW.md) supplies the derivations, dimensions, source hashes and branch conditions. These relations audit a mathematical model; the source-to-field and field-to-observable assignments have not been independently established as physical measurements here.

## 3. Findings and the smallest supported verdicts

### Positive floor with a zero field at infinity

If $\theta_\infty=0$ and $\kappa(r)\ge\kappa_{\min}>0$ eventually, the boundary integral gives

$$
x(r)\le\frac{Q}{\kappa_{\min}r},\qquad
|g_r(r)|\le\frac{c^2Q^2}{\kappa_{\min}^2r^3}.
$$

This excludes an exact nonzero $GM/r^2$ tail extending to infinity under that assumption set. It is an $O(r^{-3})$ envelope. An arbitrary nonmonotonic stiffness need not have a local logarithmic force slope of at most $-3$ at every radius. When stiffness tends to a finite positive mass-independent constant, the leading behavior is specifically $M^2/r^3$.

Positivity at each finite radius is weaker than a uniform positive floor. The result also does not prohibit a finite interval that looks approximately Newtonian. Those distinctions prevent an overly broad rejection of every positive-stiffness model.

### A nonzero field background changes the boundary problem

Writing $\theta_\infty=-b$ with $b>0$, constant stiffness gives

$$
g_r=-\frac{c^2bQ}{\kappa_0r^2}
    -\frac{c^2Q^2}{\kappa_0^2r^3}.
$$

The leading inverse-square term is restored, with a finite-radius correction. After matching the leading coefficient to a supplied $G$, the fractional correction is $GM/(c^2b^2r)$. No observational bound on $b$ or this correction is computed in R1.

Demanding exact Newtonian acceleration instead requires, along the solution,

$$
\kappa=B|\theta|,\qquad B=\frac{c^2\alpha}{4\pi G}.
$$

With this law specified globally,

$$
\theta=-\sqrt{b^2+\frac{2GM}{c^2r}},
\qquad g_r=-\frac{GM}{r^2}.
$$

For $b=0$, stiffness vanishes at infinity. For $b>0$, its limiting value is $Bb>0$. This is a conditional matching construction using $G$, not a prediction of its numerical value.

The transformation $F=\theta|\theta|/2$ maps this candidate to the static Newtonian Poisson equation on the admissible negative-field branch. Its static force cannot distinguish the allowed values of $b$: a constant shift of $F$ changes the field amplitude and stiffness together without changing the force. A direct shift of $\theta$ in a fixed-stiffness model is generally not a gauge transformation. A physically measurable background needs another observable or governing equation.

### Adding a floor and varying the field power

For $\kappa=\kappa_0+B|\theta|$ with zero background, a proportional-stiffness inner regime can look Newtonian, but the fixed floor returns the outer solution to $r^{-3}$. Adding a floor is therefore a physical model change, not a numerical regularization that preserves all predictions.

For $\kappa=a|\theta|^p$, $p>-1$, and zero field at infinity,

$$
|g_r|\propto M^{2/(p+1)}r^{-(p+3)/(p+1)}.
$$

Only $p=1$ gives both Newtonian exponents within this family, with fixed coefficients. These statements are derived and numerically checked; they do not select a microscopic mechanism.

### Field background and radiation background have different roles

For $\kappa=A|\theta|f(u)$, spherical flux gives

$$
g_r=-\frac{c^2Q}{A f(u(r))r^2}.
$$

The field background $b$ cancels. Changing it alone cannot repair a failed radial response imposed by $f$.

With the unsaturated choice $f=\sqrt{u/u_0}$ and freely diluted source radiation $u\propto r^{-2}$, the acceleration scales as $r^{-1}$. The field integral diverges logarithmically when the outer boundary goes to infinity. A finite boundary permits a finite calculation; its boundary value is $b_R$, not a finite asymptotic field at infinity.

Adding a positive uniform radiation bath makes the infinite-domain integral converge and produces an inverse-square far field. It leaves the source-dominated $r^{-1}$ regime intact. With zero field background, the total stiffness still approaches zero; with a negative nonzero field background, it can approach a positive constant. The unsaturated response also becomes singular when radiation tends uniformly to zero at fixed nonzero source flux.

These are limits on this specified radiation law. A saturated response is a new candidate requiring its own independent justification, parameter ledger and tests. The spherical formula is not a local correction that can automatically be multiplied onto a disk force; a disk requires the full spatial equation.

## 4. What actually ran

All inputs below are synthetic and dimensionless: $c=G_{\rm reference}=1$, $\alpha=4\pi$, and thus $Q=M$. Supplying this normalization is disclosed calibration, not a measured or derived physical constant. Grid radii represent exterior points only; no source-interior PDE or galaxy dataset is solved here.

| Execution | Stored grid | Checks | Numerical method | Largest relative discrepancy |
|---|---:|---:|---|---:|
| Primary reconstruction | 324 points, 12 formulations | 55/55 aggregate or auxiliary checks | SciPy quadrature and Brent inversion; five-point derivative | Field $3.26\times10^{-15}$; force $1.97\times10^{-9}$ |
| Separate implementation | 216 points, 12 formulations | 36/36 checks | mpmath at 70 decimal digits; quadrature, safeguarded roots, five-point derivative | Field $5.84\times10^{-52}$; force $1.21\times10^{-23}$ |
| Cross-implementation evaluation | 216 comparisons | 5/5 checks | Primary code evaluated at the separate review's parameters | Force $8.86\times10^{-11}$ |

Exact values, thresholds, timestamps, dependency versions and code hashes are in the [primary receipt](results/primary/execution.json), [independent summary](independent_review/results/summary.json) and [cross-comparison receipt](results/cross_comparison/summary.json). The primary numerical work took about 0.21 seconds inside the script; the independent final calculation took about 2.39 seconds. These are execution times, not total preparation or review time.

The specifications were fixed before the respective runs. They deliberately use different mass/radius grids, streaming outer boundaries and bath strengths. Primary masses are 0.1, 1 and 10, with nine logarithmically spaced radii from 0.1 to 1000. Review masses are 0.125, 1 and 8, at radii 0.5, 1, 3, 10, 30 and 100. Both compare zero and nonzero field boundaries across constant, proportional, additive, power-law and radiation cases.

These are not 91 independent scientific validations. Counts summarize related numerical and aggregate checks; flux and force discrepancies are strongly coupled. Five primary far-radius checks evaluate closed forms, while the separate implementation also numerically solves its far-radius cases. The general asymptotic conclusions rest on the proofs, not on extrapolating finite samples. High arithmetic precision is not physical accuracy.

The primary run includes controls that reject the deliberately wrong hypotheses that constant stiffness with a zero field boundary gives inverse-square gravity or linear source-mass scaling. Its nonconstant floor check evaluates an exterior radial integral for $\kappa(r)=1+3/(1+r)$ and satisfies the proven envelope.

## 5. Corrections, review and retained failures

The separate implementation initially failed twice at its numerical root safeguard. First it rejected a correct root on the upper bracket and exhausted its iteration budget. After permitting that endpoint, a negative-power case exposed a singular zero lower endpoint. The final safeguard permits equality only at the upper endpoint. The model, test grid, precision and tolerances were unchanged. Both failed logs, execution receipts and code snapshots are retained under [development history](independent_review/development_history/).

An analytical reviewer separately checked the assumptions, dimensions and formula variants. A code reviewer checked the primary implementation, stored counts, result hashes, signs and interpretation; see [CODE_REVIEW.md](CODE_REVIEW.md). These are separate AI work passes and implementations, not external human peer review or independent experimental evidence.

The reconstruction sharpens the earlier summary in three places: the floor result is an envelope; Newtonian matching imports its normalization; and the proportional model's static background is unidentifiable. It also makes the source paper's two force prescriptions explicit. None of those qualifications is silently edited into the historical raw paper.

## 6. Continuity and next admissible question

R1 is complete as a reconstructed mathematical audit with reproducible execution records. It has not empirically validated ARK, explained a galaxy, or tested relativistic or dynamical stability constraints. Existing exploratory galaxy results are not promoted by these checks.

The next bounded R2 session should first select the exact force prescription and freeze any proposed response $f(u)$, its radiation-free limit, reference normalization and independent parameter sources. It should then derive the allowed variation $f_{\rm ref}/f(u)$ in a controlled spherical regime and seek primary empirical sources that can challenge that response without inferring radiation or source mass from the gravitational target itself. A field background alone is not an available repair for the unsaturated law. If a required physical coupling or input cannot be specified independently, record the underdetermination instead of tuning it to galaxy velocities.

The [checkpoint](CHECKPOINT.json) preserves this gate. The original R1 files remain unavailable, so this reconstruction must remain distinguishable from them in future summaries and scheduled runs.
