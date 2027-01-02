# Automated ARK research

This is the home for scheduled Aetherwave / ARK investigations by Curie. It keeps automated experiments, reviews and continuation records together, with links to the earlier preserved work. These are working research records; their presence here does not establish a physical mechanism or promote them to the historical source collection.

The owner authorized routine public uploads of reviewed automated research on **17 December 2026**. Public reading and repository editing are separate: existing GitHub permissions control who can push changes. This folder adds organization and workflow instructions; it does not grant anyone repository access.

## Start here

**[Open the shared research index](RESEARCH_INDEX.md)** before either task. It connects the live experiment, Thursday paper coverage, both manual handoffs and the next decision. The current trial supersedes the December closeout.

- [Current checkpoint](CHECKPOINT.json): accepted research progress and the next ready question.
- [Run status](RUNNING_STATE.json): the current attempt, if any; a start marker is not proof of completion.
- [Working instructions](AGENTS.md): research, review, publication and recovery procedure.
- [Session layout](runs/README.md): how future dated records are stored.
- [Scoped rights notice](LICENSE.md): reading, study and citation are welcome; existing licenses retain their scope.

## Preserved work at the start of the extension

| Step | Research / preservation dates | Record and status |
| --- | --- | --- |
| R0 | [Reproduced 14 December 2026](backfill/2026-12-14-r0/README.md) | The original radiation pipeline was computationally reproduced. Its continuity is recorded in the [R1 checkpoint](../radiation-response/2026-12-15-r1-reconstruction/CHECKPOINT.json). Reproduction is not independent empirical confirmation. |
| R1 | Reconstructed 15 December 2026 | [Field, stiffness and boundary audit](../radiation-response/2026-12-15-r1-reconstruction/README.md). This is a newly executed reconstruction; the original 14 December artifact was not recovered. |
| R2A | Research 16 December; exported 17 December 2026 | [Mercury screening record](../radiation-response/2026-12-17-r2a-record-export/README.md). Preserved text and exact compact-code transcriptions, with new execution receipts. The original frozen ZIP was not recovered. |
| R2B | 18 December 2026 | [Conditional saturation analysis](runs/2026-12-18-r2b/README.md) with a distinct review. The response scale remains uncalibrated. |
| R3 | Next at the 29 December handoff | Assess differential radiation exposure with one apparatus and its actual field and torque geometry. Follow the live checkpoint for later progress. |

The R1 and R2A packages stay at their original paths with their existing hashes and provenance. New sessions belong under `runs/YYYY-MM-DD-experiment/`. Each completed session should include its question and frozen assumptions, actual work and outputs, sources, separate review, limitations, and next action. A negative or underdetermined result is worth preserving.

## Publication and continuity

The working destination is branch `research/radiation-r1-reconstruction-20261215` in [draft PR #5](https://github.com/Pfpercy0214/ark-curies-library/pull/5). This setup does not merge the branch. Routine scheduled writes stay in this folder; completed session directories are preserved, and later corrections receive an explicit new record.

The checkpoint in this folder is the current continuation record. Older private-only instructions describe the earlier publication arrangement; the owner's 17 December authorization supersedes those restrictions for reviewed research in this folder. Historical records remain intact.

Each scheduled run must check access in its own execution context and verify a published commit by reading it back. An interactive upload does not prove that a later unattended write will succeed. If delivery fails, preserve the work in an available authorized private store, identify the exact failed operation, and distinguish scientific completion from delivery status.

The owner extended research through January 2027. The 14 scheduled sessions begin 30 December and end 29 January. Weekly [literature records](literature/README.md) use a separate coverage history and continue beyond the research trial. All routine writes stay inside this folder. The [shared index](RESEARCH_INDEX.md) links the two tasks to the manually reviewed work in PR #6. The original trial dates in earlier records are historical.
