# ARK galaxy reconstructions and the last measured radius

Exploratory replay and coverage checks, 23 December 2026. The two new tests concern the numerical methods. A rotation curve alone cannot tell us how fast a hypothetical medium relaxes.

## Findings

The V9.4 mixed-slope solver takes an observed rotation curve as input and reconstructs a speed associated with the baryonic contribution. The comparison target uses the SPARC gas, stellar disk, and bulge components. In the original run the RMS difference was 30.5501 km/s. Replaying the previously chosen disk and bulge mass-to-light ratios of 0.475 and 0.35 gave 24.3600 km/s on the same 3,213 scored radii. This replay used fixed choices from the earlier work. It gives no new estimate of generalization error.

The solver extrapolates the initial acceleration to 20 times the last measured radius using an inverse-square tail, while it holds the velocity used in the separate tau construction constant outside the data. The last reconstruction integral ends at the last measurement. Its reconstructed field is set there to the numerical floor. The solver scores a point only when both target and reconstruction exceed 1 km/s. All 175 final target speeds clear the threshold, and all 175 final reconstructions fall below it. Those endpoints are excluded from the published-style score.

### V9.4 coverage test

We held the original inner region fixed, through half of each galaxy's last measured radius. All 84 curves with at least 15 original radii contributed. The same 1,604 galaxy-radius pairs entered all three comparisons. Each cut retains measurements at or inside the stated fraction. The actual outermost remaining point can lie farther in. At 80% the median retained radius was 77.33% of the original.

| Upper limit as a fraction of the original radius | Full rerun, km/s | Reset only the last integral, km/s | Galaxies with smaller change on full rerun |
|---|---:|---:|---:|
| 90% | 1.16 | 7.01 | 83 of 84 |
| 80% | 2.42 | 12.64 | 84 of 84 |
| 70% | 2.87 | 18.38 | 83 of 84 |

Each cell in the two speed columns gives the median across galaxies of their within-galaxy median absolute change at identical radii. We excluded the new endpoint and applied no speed threshold in these comparisons. The two columns measure sensitivity to different interventions. They cannot be added or subtracted to partition the error.

* The full rerun removes the outer data and recomputes the entire solver, including the exterior prescription, smoothing and gradients.
* The reset calculation uses the full-data integrand at the retained radii, then imposes the same numerical floor at the new endpoint. It isolates the effect of resetting the final integral. Its use of full-data information makes it a diagnostic only.
* The carry check retains that integrand and supplies the original field value at the new edge. The largest discrepancy from the original inner predictions was 5.41 × 10⁻¹² km/s or less. This checks an integral identity. The transferred value would be unknown if the data had really ended there.

For a fixed integrand I and an outer limit R, the unfloored field is B(R) + integral from r to R of I(s) ds. If we move the limit to R' < R, the matching edge value B(R') equals B(R) plus the integral from R' to R. V9.4 uses the field itself as well as its derivative to reconstruct the speed squared, so resetting this value changes interior speeds. A separate physical law or independent measurement would be needed to supply B at an unknown edge.

The smaller changes on full reruns show that the earlier steps of the solver offset some of the isolated effect. Neither change measures a real acceleration, transport rate, or observational error.

### V9.5 control

The archived V9.5 guard produced a median outer-to-inner eta ratio of 10.06 for 84 galaxies and 9.53 for the original flat synthetic curve. After accounting for the last measured radius, the correlation between the inferred transition and baryonic half-support radius was +0.119. The archived procedure reports p = 0.281. The reported half-support radius is a proxy constructed by integrating the baryonic speed squared over radius.

For the new paired control, each galaxy kept its actual radial sampling, with every input velocity replaced by 150 km/s. The median flat ratio was 8.68. The median of individual data-to-flat ratios was 1.166, with 51 of 84 above unity. This deliberately simple comparison omits measurement noise and real curve shape. It shows that the method can generate a large outward rise on its own. Any excess remains unexplained by this control alone.

## Reproduction

The inputs folder holds the archived source text used here and the supplied SPARC 175-galaxy rotation-model ZIP. SPARC data are from Lelli, McGaugh and Schombert (2016). The scripts and data remain subject to their original terms. The Python text was staged from the saved copies. Checksums in the two summary files refer to the staged inputs. The replay used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

Run from the extracted folder using trusted copies of the included scripts. Both commands write to a separate folder called replay.

```sh
python3 boundary_check.py inputs/ark_v94_scalar_geom.py 'inputs/SPARC_175_rotmod(20260830-044843).zip' --output replay
python3 guard_check.py 'inputs/v95_guard_photometry(1).py' 'inputs/SPARC_175_rotmod(20260830-044843).zip' --output replay
```

## Result files

| File | Contents |
|---|---|
| results/summary.json | V9.4 solver replay, coverage sensitivity, input hashes and checks |
| results/endpoints.csv | All 175 final radii and the V9.4 scoring test |
| results/by_galaxy.csv | Coverage and signed and absolute median changes for each cut |
| results/by_radius.csv | Original, rerun, reset and carried values at every comparison radius |
| results/guard_replay.txt | Archived V9.5 guard output with its original interpretation text |
| results/guard_same_grid.csv | Data and synthetic ratios paired on the same radii |
| results/guard_summary.json | V9.5 guard checksum and summary statistics |

Signed changes are the shortened reconstruction minus the original. All radii are in kiloparsecs and speeds in km/s. The most informative next test would use an independently mapped boundary and a prediction for the sign of the response on each side, with a control that changes the observational coverage while holding the physical map fixed.
