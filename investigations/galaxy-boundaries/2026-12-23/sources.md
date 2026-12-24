# Evidence and provenance

The question is whether restricted exchange could leave structure in a galaxy even when its radial profile appears steady. The archived tests constrain our interpretation of that profile. No physical transfer coefficient has been measured here.

## Evidence used in the numerical checks

**Data.** Federico Lelli, Stacy S. McGaugh and James M. Schombert, [SPARC mass models for 175 disk galaxies](https://doi.org/10.3847/0004-6256/152/6/157), 2016. The [Zenodo v1 record](https://doi.org/10.5281/zenodo.16284118) identifies the authors and lists [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The dataset record and file list were consulted on 23 December 2026.

The actual input is the project's saved `SPARC_175_rotmod(20260830-044843).zip` with 175 rotation-model tables. Its SHA-256 is `e7fb899a0a41d93f2f29ce4722e3c772cedc61f0bca39fe778670e931e257377`. Its MD5 is `8ef4fe1ea365c2a75637be5cf84a13fe`. Zenodo lists `e4c8b92766026770ed35e5889064e12b` for `Rotmod_LTG.zip`. Archive bytes differ. Member-by-member equivalence to that public download is unverified. Compression or metadata alone can change an archive hash. We retained the supplied ZIP without modification and identify derived outputs separately.

**Versioned model sources.** The two scripts in [replay/inputs](replay/inputs/) match the following Git blobs exactly, including line endings. The filenames in the analysis package differ from their historical GitHub names.

| Input | Git blob | Role |
|---|---|---|
| [V9.4 solver](https://github.com/Pfpercy0214/aetherwave-unified-theory/blob/f0b462de9870af4bd2f1cf8ffae8be5415289aa2/ark_v94_scalar_geom.txt#L161-L243) | `59a3df1aefe3e57591a6fec207f223a7c9d4b240` | Mixed-slope reconstruction, exterior assumptions, field floor and scoring mask |
| [V9.5 guard](https://github.com/Pfpercy0214/aetherwave-unified-theory/blob/7437edf8add8af83ffc58853d3d33fc9a10c74c2/modeling/galaxy/recovered/v9.5-negative-result/v95_guard_photometry.py) | `0d39c47a88619a48080bb868d22801c116bd58c8` | Synthetic curves and comparison against the last measured radius |

**What was run.** The V9.4 mixed-slope solver and V9.5 guard were executed using the supplied data. The coverage test and the flat curve on each observed grid are exploratory additions. The proxy used for the V9.4 RMS comparison was constructed from the supplied gas, disk and bulge velocities. No external mass labels were used to choose each shortened edge. Earlier work had already seen the data and chosen the replay mass-to-light ratios. Distance, inclination and stellar mass modeling can introduce shared uncertainty. The cut comparisons are descriptive, with no population uncertainty or new blind performance estimate.

## Relevant earlier results

These are prior records. The 23 December package does not rerun the exterior grid, the H I study, the M33 study or the December displacement analysis.

- V5.4 is an early historical reference. V9.4 and V9.5 supply the executable record used here. The stiffness gradient is present through the differentiated product in V9.4. The V9.5 quasi-static inverse reconstructs quantities from the observed rotation curve and adopts its own exterior continuation. Do not conflate its input potential boundary with the V9.4 final integral.
- The [V9.4 H I envelope test, step 6](https://github.com/Pfpercy0214/aetherwave-unified-theory/blob/7437edf8add8af83ffc58853d3d33fc9a10c74c2/modeling/galaxy/recovered/v9.4-audit-mid20s/v94_sb_correction_record.md#L139-L156) predicted an anticorrelation at fixed surface brightness. The primary result was +0.315. The simple envelope explanation failed its sign test.
- The [Stowe comparison](https://github.com/Pfpercy0214/aetherwave-unified-theory/blob/7437edf8add8af83ffc58853d3d33fc9a10c74c2/modeling/galaxy/recovered/v9.4-audit-mid20s/stowe_v95_comparison.md) found that an amplitude-weighted radius control slightly outperformed the candidate attenuation law on the refined grid, 23.6299 versus 23.6481 km/s. Changing the exterior acceleration exponent from 2 to 1 at a horizon of 20 last radii changed the uncorrected baseline from 24.360 to 60.348 km/s. The proposed coefficient was sensitive to an exterior choice.
- The [V9.5 record](https://github.com/Pfpercy0214/aetherwave-unified-theory/tree/7437edf8add8af83ffc58853d3d33fc9a10c74c2/modeling/galaxy/recovered/v9.5-negative-result) preserves the failed viscosity interpretation, the artificial rise on simple curves and the separate question of directional information. A one-dimensional curve alone leaves that question open.
- The project note `ARK_Radiation_and_Galaxy_Rotation.pdf`, 12 December, pp. 1–2 and 4, reported that changing the assumed vertical geometry while holding the in-plane light fixed moved the M33 outer prediction from 132.9 to 118.0 km/s, against 116.3 ± 3.1 km/s measured. Across the eleven test points the flattened prescription had RMS 8.6 km/s, versus 8.1 for constant response. The 123-galaxy infrared prescription also trailed the mass baseline, with median absolute speed errors of 17.1% versus 9.4%. These were different tests with different targets. See the [related December research record](https://github.com/Pfpercy0214/ark-curies-library/pull/5) for the subsequent response-law work.
- The December project note `ARK_Displacement_Balance.pdf`, sections “One interface, one transfer rate” and “Memory can make the path matter,” distinguishes exchange across a moving interface from storage on it. A path-dependent integral also needs a physically admissible cycle. These two project PDFs are referenced from the earlier review. The backup includes the present discussion and its experiment, with no republication of the earlier PDFs.

## Sources for the motivating examples

Consulted on 23 December 2026. These sources support particular reference points in the discussion. None tests an ARK galaxy mechanism.

- [NIST single-photon sources](https://www.nist.gov/noac/technology/quantum-optics-and-radiometry/single-photon-sources). The laboratory description provides a counterexample to the idea that all light sources must emit a continuous many-photon stream.
- [IUPAC Gold Book, ion](https://goldbook.iupac.org/terms/view/I03158). The indexed definition distinguishes the charged entity from the flow of charge.
- [National Weather Service, relative humidity](https://forecast.weather.gov/glossary.php?word=relative+humidity). Saturation changes with temperature, so equal relative humidity need not imply equal water-vapor content.
- K. W. Biegaj and colleagues, [Surface Chemistry and Humidity in Powder Electrostatics](https://doi.org/10.1021/acsomega.7b00125), 2017. The abstract reports that the humidity dependence of charge decay varied by surface chemistry. The experiment involved treated particles. It cannot determine a person's voltage, discharge energy or room-specific spark probability.

The graphene recollection remains an unverified lead. It supplied no numerical input. No private correspondence or personal conversation log is included.
