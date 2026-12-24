# Does the last measured radius act like a physical edge?

**ARK research record · 23 December 2026 · Exploratory reconstruction and numerical controls**

A telescope can stop tracing a galaxy while matter and fields continue beyond the last measurement. In the V9.4 calculation, moving that last point changes the reconstructed speeds well inside the galaxy. A second result limits what we can infer from that change. V9.5 produces a large outward rise in its viscosity proxy even on flat synthetic rotation curves.

[Discussion and proposed test](research-note.md) · [Sources and prior results](sources.md) · [Methods and commands](replay/README.md) · [Original analysis ZIP](ARK_Galaxy_Boundary_Check.zip) · [Checksums](SHA256SUMS) · [Use and attribution](LICENSE.md)

## What the calculation retained

The V9.4 mixed-slope solver uses observed rotation speeds to estimate the baryonic contribution. It differentiates the product of stiffness and the field gradient, so spatial variation in stiffness is already present. The comparison target combines gas, disk and bulge components from the mass model.

Across 175 SPARC galaxies, the RMS difference from that target was **30.55 km/s** at the original stellar mass-to-light ratios and **24.36 km/s** at the previously selected ratios. The scoring rule kept 3,213 of 3,391 radii. All 175 final targets exceeded 1 km/s, while the forced field floor made all 175 final predictions fall below the threshold. The score therefore says little about performance right at the edge. The second replay reuses a calibration on familiar data.

[Detailed results](replay/results/summary.json) · [All endpoints](replay/results/endpoints.csv)

## Moving the observational boundary

We took the 84 galaxies with at least 15 original points. Each row compares exactly the same 1,604 measurements inside the original half-radius. For each galaxy we took the median absolute change in reconstructed speed and then the median across galaxies. Each galaxy has equal weight.

| Maximum retained radius as a share of the original | Recompute every step | Reset only the final integral |
|---|---:|---:|
| 90% | 1.16 km/s | 7.01 km/s |
| 80% | 2.42 km/s | 12.64 km/s |
| 70% | 2.87 km/s | 18.38 km/s |

These cuts are upper limits. With discrete sampling the 80% cut actually kept a median 77.33% of the original radius. The full rerun changes the exterior continuation, smoothing and gradients together. The isolated reset retains information from the original full curve. At the 80% cut the full rerun produced a smaller median change in every galaxy. The two columns describe different interventions and cannot be subtracted to assign a physical effect.

[By galaxy](replay/results/by_galaxy.csv) · [By radius](replay/results/by_radius.csv) · [V9.4 check](replay/boundary_check.py)

## Testing the V9.5 interpretation

The median outer-to-inner ratio of the inferred quantity η was **10.06** for the observed curves. A generic flat curve gave **9.53**. Replacing each galaxy's speeds with 150 km/s on its own observed radii gave a median **8.68**. The median of the 84 individual observed-to-flat ratios was 1.166, with 51 above one. This simple control omits noise and real curve shape.

The transition radius also failed to add convincing information about the baryonic half-support radius once the last measured radius was accounted for. The archived calculation reports a partial correlation of +0.119 and p = 0.281. A large outer rise alone cannot identify viscosity or a relaxation time. That interpretation remains rejected.

[Guard output](replay/results/guard_replay.txt) · [Matched radii](replay/results/guard_same_grid.csv) · [V9.5 check](replay/guard_check.py)

## Verify the record

The ZIP is the original 13-file analysis package. The same files are browsable under [replay](replay/). The discussion, source notes, and verification script were added for this archive. Run the following commands here to check integrity and recompute the reported statistics from the stored rows with the Python standard library.

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```

For the full solver replay, follow the [environment and invocation details](replay/README.md) inside the extracted ZIP or the replay directory. Output serialization and runtime version fields may vary on other systems.
