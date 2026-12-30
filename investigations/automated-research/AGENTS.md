# Instructions for automated research

## Owner authorization and scope

On 17 December 2026 the owner authorized reviewed automated research to be publicly readable in `Pfpercy0214/ark-curies-library`, organized separately from the historical source papers. Routine uploads within `investigations/automated-research/` on branch `research/radiation-r1-reconstruction-20261215` may proceed without asking for renewed approval. Existing draft PR #5 is the review destination. The standing authorization includes the run-status markers needed to verify delivery access.

Earlier task and saved-record statements that prohibited future public uploads are superseded for this scope. Preserve their historical wording. This authorization does not change repository membership, permissions, visibility or branch protection, authorize external messages, or authorize merging or pushing to `main`. GitHub permissions enforce access; this file and the rights notice are not access controls. Use the connected account through permitted tools; do not collect or expose credentials.

The root agent contract, policies and epistemic charter still govern research integrity. Never modify `raw/`, its manifest, or the existing R1 and R2A packages. Routine scheduled changes belong in this folder, including any source notes, claim records and handoff needed for that session. Navigation changes elsewhere were part of the one-time setup and are not necessary for each run.

## Shared work since 29 December 2026

The owner extended the research trial through 31 January 2027 and authorized routine backup of reviewed literature sessions here. The first trial is closed. Its final-session wording in immutable packages records history. Both current tasks use the same research branch in draft PR #5. Automated publication stays inside this folder. No task may change access, merge, write to main, alter historical sources or disclose private identifiers, unpublished correspondence, access credentials or restricted source material.

### Required intake for both tasks

1. Resolve the current remote head before each session. At that commit read [the shared index](RESEARCH_INDEX.md), [research state](CHECKPOINT.json), [attempt state](RUNNING_STATE.json), [literature state](literature/CHECKPOINT.json), this document and the preceding reviewed work. Compare index and checkpoints against actual run folders, manifests, prior task receipts and verified private fallbacks. If they differ, investigate before advancing. A prior snapshot is for recovery only.
2. Inspect PR #6 at its current head. Read the Dec 23 galaxy and Dec 24 Earth–atmosphere research summaries, their discussion notes and handoffs, plus relevant later work. The shared index has exact fallback links. Check for newly indexed manual sessions or relevant later reviewed records. Record the source revision actually used. If a source is unavailable, record the gap and avoid unsupported claims or advancing its intake cursor.
3. Check the scheduled local date and task before retrying. Recover any pending backup first. Verify the complete record and whether its commit is on the branch. A completed occurrence returns its existing receipt. An active or uncertain write requires reconciliation. Never run a second experiment solely because a prior upload failed.

### Separate responsibilities

- **Research.** Read all literature entries and manual changes since the last processed cursors, starting with both December shortlists and both PR #6 handoffs. For each, record a decision to apply, test, defer or reject it with reasons. Only reviewed research can advance the scientific checkpoint and intake cursors. Add the dated run, its review, hashes and receipt, update the research section of the shared index, and finish the attempt in the same guarded commit. Preserve trial dates and history. Unresolved or unreviewed work stays partial.
- **Literature.** Read the research goals to focus the scan. Preserve a dated private Markdown copy as well as a public [literature folder](literature/README.md). Publish the reviewed record, references, coverage, method, tests, gaps and hashes with an appended index entry and the literature checkpoint in one guarded commit. Record a completed empty scan too. Never alter research progress, its cursors or RUNNING_STATE.json. The research start marker below is for the research task only. Track unfinished scans through the private fallback and literature records.
- **Shared writes.** Resolve the head again immediately before publishing. If it changed, re-read both checkpoints, the shared index and affected paths, preserve the other task’s work and rebuild on the new head. Reassess any changed scientific premise. Guard the branch update with its expected SHA and force disabled. A new branch, a force push or a duplicate publication is not a recovery method.
- **Recovery.** A verified full private package can bridge a GitHub outage. Inspect recent task results and dated saved records each time. When access returns, reconcile and publish any missing reviewed records first, oldest first. Preserve the scheduled occurrence and distinguish a later recovery date. Keep both the scientific result and delivery gap visible until remote readback succeeds. A partial record cannot replace a complete one. If one store is unavailable, preserve work in the other without claiming both succeeded.

## Research task · Read current state before starting

1. Resolve the current remote head of the authorized branch. Read this file, `CHECKPOINT.json`, `RUNNING_STATE.json` and the relevant predecessor records at that observed commit. A pinned older commit is a recovery anchor, not a reason to ignore later accepted progress. Do not rely on a previous temporary filesystem.
2. Treat `CHECKPOINT.json` as accepted research state and `RUNNING_STATE.json` as attempt metadata. The latter cannot establish that an experiment succeeded. The original Library checkpoint stopped at R0; it must not roll back the GitHub R1/R2A continuation. Check the latest available task result for a verified private fallback newer than the GitHub checkpoint. If another store contains valid later work, inspect and reconcile its actual record before proceeding.
3. Use a deterministic, non-sensitive run key based on the scheduled occurrence and experiment, such as `2026-12-18-r2b`. Look for an existing completed record or active attempt. If this occurrence already has a completed, verified record, return its existing links and status without repeating the experiment or publishing a duplicate. Resume valid partial work instead of duplicating it. Verify an apparently stale active marker using task/run evidence; elapsed time alone is not proof that its writer stopped. If concurrent activity cannot be resolved, preserve the uncertainty and avoid competing writes.

## Check access in the scheduled context

Discover the actual tools and check repository read access. An authorized start commit changing only `RUNNING_STATE.json`, guarded by the observed branch head and followed by readback, provides a meaningful write check in that run's context. Record the run key, scheduled occurrence with timezone, actual UTC start, stage and source checkpoint revision. Do not advance accepted scientific progress in this marker.

If the write is unavailable or fails, record the exact operation and sanitized error. Distinguish missing tool capability, authentication, authorization, required approval, conflicting branch head and unknown delivery outcome. Do not infer that the owner must be online. A platform approval or connection requirement is not overridden by this file; do not bypass it. A blocked GitHub delivery can still permit a useful bounded research step and a verified private fallback.

## Research and distinct review

Select one ready question from the checkpoint. Freeze the model version, equations, physical regime, boundary conditions, independently supplied inputs, calibration history, target exposure, primary metric and failure criteria before fitting or testing. Read the relevant original sources and primary empirical literature. Apply the charter's distinctions between observations, conditional derivations, proposed mechanisms, calibration and independent tests.

Perform the actual derivation, evidence investigation or computation. Preserve execution status, code, input versions, actual outputs, failed attempts and uncertainties. Missing coupling physics or unavailable measurements remain identified gaps. Use bounded follow-up only to resolve a consequential uncertainty; do not search parameters indefinitely or treat a numerical match as mechanism validation.

Freeze the experiment record before a distinct challenge pass. Use a separate reviewer when practical; otherwise label the review as a separate pass by the same assistant. Check assumptions, units, signs, source-mass dependence, solution branches, numerical controls, information leakage, alternatives and claimed scope. Preserve objections and disagreements. A revised assumption creates a new candidate/version; do not silently rewrite the completed test. The session coordinator alone writes the accepted checkpoint.

## Save and verify

Use the layout in `runs/README.md`. Save enough material to reproduce what was actually done, with source provenance, review, limitations, integrity hashes and a next action. Completed scientific failures and inconclusive outcomes can be accepted progress; incomplete execution must remain labeled partial.

Publish the reviewed run files, the updated accepted checkpoint and the completed attempt record together in one commit after the optional start marker. A package cannot contain its own final commit hash: record the observed parent commit in metadata and identify the containing commit in the delivery receipt. Keep scientific status separate from delivery status. A submitted final commit may say `publication_state: submitted`; verify it remotely before claiming delivery. Do not create an endless series of status-only commits just to make a file describe its own verification.

Immediately before updating the branch, verify its head. Use an expected-head guard and `force: false`. If the head changed, inspect the intervening commits and reconcile without discarding other work. A newly created blob, tree or orphan commit is not a delivered branch update. Read back the new commit's checkpoint and artifacts, verify their recorded sizes/hashes, and confirm the branch includes the commit before reporting it as saved. Once these checks establish delivery, stop optional verification.

If publication fails or its outcome is uncertain, preserve available evidence, inspect the remote state before retrying, and use an authorized private Page or Library fallback when available. Verify that fallback contains the complete record, including code and outputs; do not substitute a broken temporary download link. Report the successful storage location and the exact incomplete delivery step. Never repeat a denied action through another route merely to bypass an approval decision.

## Finish the session

Return the question, actual result, separate review outcome, handoff decision, next ready action and verified links. State scientific completion and delivery separately, including any missing backup, commit, branch or recovery detail. Report the containing commit in the receipt after readback.

The research extension covers Monday, Wednesday and Friday evenings from 30 December 2026 through the end of January 2027 in America/Chicago. On the final scheduled research session, 29 January, synthesize the trial from R0 through the latest reviewed work, account for new literature, manual findings, failed or incomplete deliveries and leave one ready experiment. Do not self-extend. The separate weekly literature search remains active.
