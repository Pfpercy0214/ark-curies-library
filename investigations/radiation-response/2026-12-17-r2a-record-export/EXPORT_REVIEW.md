# R2A export integrity review

Review date: 2026-12-17. Scope: preservation of the supplied saved-record export, exact extraction of its Python transcriptions, and consistency of delivery descriptions. This is a delivery review, not a new scientific investigation or external empirical revalidation.

## Result

**No export-integrity defect found.**

- `SAVED_RECORD.md` contains 20 text blocks. Every block exactly matches the corresponding captured `source_block_hashes` value in `PROVENANCE.json`; no newline trimming was needed.
- The record contains two fenced Python blocks. `primary_transcription.py` and `review_transcription.py` match their respective blocks exactly, including their final newline.
- Both extracted scripts parse as Python. They use only standard-library modules; no source mutation or new numerical test was performed by this reviewer.
- The saved record contains 9,043 UTF-8 bytes, uses LF newlines, and has SHA-256 `9a51fb5316bec3486b7dc1c2a9b15621908f619925efdd267ef1a144f6228fd4`.
- Primary transcription SHA-256: `4cb81175b0af920c02a91e7045c3d3b4e9dae5e52ec6295b89bb6b14c11e4313`.
- Review transcription SHA-256: `c4e523c07bad820dd9780f083dafdf0d685d629c0f37bbf7f4b3a3d73e65e5f0`.

This checks the exported text against the source-block hashes captured by the delivery coordinator. The reviewer did not separately retrieve the private Page. The original frozen-file hashes quoted inside the historical record remain reported historical facts; this export does not verify inaccessible original bytes.

## Descriptions to preserve

1. The research record is dated 16 December; export and new execution receipts are dated 17 December. The original ZIP was not recovered.
2. Historical private-status and authorization wording belongs to the original record. The owner's later request authorizes the current GitHub delivery.
3. The five primary checks and two arithmetic-review checks are related checks, not seven independent empirical observations. The historical distinct derivation was performed by the same assistant, as the source explicitly states.
4. The numerical code samples the Gauss apsidal integral on a uniform angular grid. Calling this a Gauss integral is consistent with the perturbation equation; it should not be described as Gauss-Legendre quadrature.
5. The code integrates the specified force correction along an unperturbed Kepler orbit. Neither the record nor this export supplies exact perturbed-orbit integration, a global ephemeris fit, or a new observational confidence bound.
6. Source citations are faithfully carried forward. They were not independently re-opened for this delivery review.

No additional scientific testing is needed to complete this export review.

