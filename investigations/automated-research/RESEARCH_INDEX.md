# Shared ARK research index

[Automated research](README.md) · [Research checkpoint](CHECKPOINT.json) · [Attempt status](RUNNING_STATE.json) · [Literature checkpoint](literature/CHECKPOINT.json) · [Workflow](AGENTS.md) · [Draft PR #5](https://github.com/Pfpercy0214/ark-curies-library/pull/5)

**Start here every session.** Read the live branch head, this index, both checkpoints and the relevant records. Check for later reviewed work and unsynced private copies before choosing the next step. The research and literature coordinators share this index. Each owns only its own progress records. The index identifies what to read. An experiment counts as accepted only after review, and delivery requires a successful remote readback.

## Research handoff

**Accepted through R3B (reviewed exposure gate; empirical R3 open) · Next R3C · Trial ends 31 January 2027.** [1 Jan R3B record](runs/2027-01-01-r3b/README.md) · [review](runs/2027-01-01-r3b/REVIEW.md) · [intake](runs/2027-01-01-r3b/INTAKE.md). Source heads PR5 883352b65a92ad2b69153623901671d08d024fee and PR6 2d2fb4f76cdfc5942892ddf1e1edfba4a89a6e89. The documented 12.7 mm optical opening of Fleischer 2022 gives a direct-ray control: at chosen 63.5 mm, 5/295 K ideal bath, grey transmission 7.03% reaches arbitrary local saturation; ideal 5 and 7 micrometre passbands give u/s 0.163 and 1.097. Actual filter spectrum, material stiffness, full radiation map and same-apparatus paired gravity series missing. No actual torque solution or empirical bound. R3C: derive a spatial sensitivity kernel and test against finite-shell and localized perturbation controls, keeping actual R3 empirical gate open.

Dec 31 shortlist reviewed and dispositions recorded; literature intake through Dec 31, PR #6 unchanged. R3A record [here](runs/2026-12-30-r3/README.md); its 11 entries and Dec 31 literature's two entries verified. Preserve prior negative galaxy cutoff/proxy tests, correction-dependent Earth result, original Dec 17 reconstruction gap and Dec 24 unverified excluded lead. Direct task-history lookup unavailable; targeted private search found no missing research delivery. Defer galaxy, lensing, clock and relaxation fits until signed mapping and independent inputs.

| Research step | Record | What carries forward |
| --- | --- | --- |
| R0 · 14 Dec 2026 | [Scientific files and reproduction receipt](backfill/2026-12-14-r0/README.md) | The archived calculation reproduced. Physical validation remains open. |
| R1 · 15 Dec | [Reconstructed field audit](../radiation-response/2026-12-15-r1-reconstruction/README.md) | The exterior conclusion is conditional on the boundary and acceleration mapping. |
| R2A · 16 Dec | [Mercury screening record](../radiation-response/2026-12-17-r2a-record-export/README.md) | Conditional sensitivity. The screening allowance carries no statistical confidence level. |
| R2B · 18 Dec | [Saturation and normalization](runs/2026-12-18-r2b/README.md) · [Review](runs/2026-12-18-r2b/REVIEW.md) · [Commit](https://github.com/Pfpercy0214/ark-curies-library/commit/5c0c90624401f502433106e6bf623a22c48e9c6a) | A plateau can hide a local force-shape change. Mixed exposure and cross-environment normalization remain unresolved. |

| R3A · 30 Dec | [Enclosure sensitivity](runs/2026-12-30-r3/README.md) · [Review](runs/2026-12-30-r3/REVIEW.md) | Exact finite idealized interface and torque calculation; warm leakage can remove contrast. Actual R3 remains untested. |

| R3B · 1 Jan 2027 | [Exposure gate](runs/2027-01-01-r3b/README.md) · [Review](runs/2027-01-01-r3b/REVIEW.md) | Measured aperture dimension and conditional spectral/solid-angle sensitivity; actual radiation map and torque missing. |

## Manual research handoffs

Check the live [discussion branch in PR #6](https://github.com/Pfpercy0214/ark-curies-library/pull/6) each time. Inspect the linked summaries and research notes, then check the live head for later handoffs. Resolve any later verified successor without changing that branch. Record the commit actually consulted. These links preserve the baseline for recovery.

- [23 Dec · Galaxy boundary investigation](https://github.com/Pfpercy0214/ark-curies-library/blob/2d2fb4f76cdfc5942892ddf1e1edfba4a89a6e89/investigations/galaxy-boundaries/2026-12-23/README.md) · [Discussion](https://github.com/Pfpercy0214/ark-curies-library/blob/2d2fb4f76cdfc5942892ddf1e1edfba4a89a6e89/investigations/galaxy-boundaries/2026-12-23/research-note.md) · [Handoff](https://github.com/Pfpercy0214/ark-curies-library/blob/2d2fb4f76cdfc5942892ddf1e1edfba4a89a6e89/sessions/2026-12-23-galaxy-boundaries.md). V9.4 is sensitive to the observational cutoff. A flat-speed control reproduces an outer rise in the V9.5 proxy. Test a physical boundary independently of data coverage.
- [24 Dec · Earth, atmosphere and clocks](https://github.com/Pfpercy0214/ark-curies-library/blob/2d2fb4f76cdfc5942892ddf1e1edfba4a89a6e89/investigations/earth-atmosphere/2026-12-24/README.md) · [Discussion](https://github.com/Pfpercy0214/ark-curies-library/blob/2d2fb4f76cdfc5942892ddf1e1edfba4a89a6e89/investigations/earth-atmosphere/2026-12-24/research-note.md) · [Handoff](https://github.com/Pfpercy0214/ark-curies-library/blob/2d2fb4f76cdfc5942892ddf1e1edfba4a89a6e89/sessions/2026-12-24-earth-atmosphere.md). Avoid double-counting shared interfaces. Distinguish a clock offset from a spatial tilt. Atmospheric residuals depend on corrections and covariance. Absolute environmental coupling remains unidentified.

## Literature handoff

**Last completed coverage through 31 December 2026, Chicago time.** Start the next review at that boundary and deduplicate overlapping announcements. The literature coordinator appends one dated row and updates this coverage line, the candidate test and its own checkpoint. Leave all research decisions to the research coordinator. An unprocessed lead is a prompt for review, never an automatic change to the model.

| Covered interval | Record | Constraint to consider |
| --- | --- | --- |
| 10–17 Dec | [Three selections, partial reconstruction](literature/2026-12-17/README.md) | Test radial coverage and foreground controls before interpreting an apparent outer transition. One context citation remains unidentified. |
| 17–24 Dec | [Original shortlist](literature/2026-12-24/ARK_Literature_2026-12-24.md) · [Import note](literature/2026-12-24/README.md) | Distinguish lensing, tracers and dynamics. Freeze the map to observable quantities before comparing datasets. |
| 24–31 Dec | [Four-paper shortlist](literature/2026-12-31/README.md) · [Receipt](literature/2026-12-31/RECEIPT.json) · [Checksums](literature/2026-12-31/SHA256SUMS) | Plasma transport, mapped feedback interface, Gaia reference contamination and aperture dependence. IDs 2611.30001v1 (journal Dec 30), 2612.47303v1, 2612.42364v2, 2612.44676v1. |

**Candidate test for research review.** R3B priority unchanged: obtain independent enclosure radiance/view-factor maps and material boundary parameters before torque comparison. Defer galaxy comparisons until signed mapping and independent geometry; control pressure support and reference frames. Earlier lensing candidate remains in the Dec 24 record.

## Recovery and closeout

- The original research trial concluded on 18 December. The owner authorized 14 further slots from 30 December through 29 January. The [planned dates](CHECKPOINT.json) govern this extension. The weekly literature search continues beyond January.
- If a GitHub write fails, verify a complete private backup, disclose the failure and retry delivery before starting new work. Keep private recovery locations out of this public index. A recovered original should supplement the historical reconstruction.
- After either task writes, verify the dated files, manifest and updated handoff against the branch. Return the commit link and separate scientific and delivery status. The [continuity check](verify_continuity.py) can also be run on a checkout.
