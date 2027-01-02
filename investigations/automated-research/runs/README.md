# Dated automated sessions

Future sessions live in a directory named for the scheduled local date and experiment, for example `2026-12-18-r2b/`. The [reviewed R2B record](2026-12-18-r2b/README.md) is preserved. Consult the [shared index](../RESEARCH_INDEX.md) and the live research checkpoint for the next step. Reuse the same run key when resuming the same occurrence; record a correction or materially changed candidate explicitly instead of overwriting a completed experiment.

## Record contents

| File or area | Purpose |
| --- | --- |
| `README.md` | Question, scientific status, actual result, limitations and links. |
| `REPORT.md` | Frozen assumptions, derivation or investigation, evidence, alternatives, interpretation and next falsifier. |
| `REVIEW.md` | Distinct challenge pass, reviewer/method, objections and resolutions. |
| `specification.json` or equivalent | Model version, independent inputs, target exposure, calibration, metric, failure criteria and boundaries. |
| Code, inputs and `results/` where applicable | Reproduction commands, dependency versions, input provenance, actual outputs and execution receipts. Respect source licenses. |
| `RUN.json` | Run key, scheduled occurrence and timezone, actual start/end, predecessor checkpoint revision and observed parent commit, scientific status and delivery attempt. |
| `SHA256SUMS` | Hashes of the frozen record's files; exclude the manifest itself. |

Use only the files needed for the work actually performed. An analytical or evidence-only session should not invent numerical outputs. Preserve meaningful failed attempts and mark unexecuted or partial work plainly.

Keep complete records in this folder, with any source or claim notes needed for the session. Update the folder's top-level checkpoint only when the actual work and its review justify the new state. A reviewed negative or underdetermined result can complete a research question without supporting the hypothesis.

Include the manual-branch revision and the disposition of each new literature and manual record. Publish the completed record, shared index, updated checkpoint and attempt state atomically after any start marker. Verify the committed files and branch state before reporting success. If delivery is blocked, preserve the complete record in an authorized verified fallback and distinguish that storage outcome from the scientific result. See the [working instructions](../AGENTS.md).
