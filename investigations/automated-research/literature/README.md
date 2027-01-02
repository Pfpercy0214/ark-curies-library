# Weekly empirical literature

[Shared research index](../RESEARCH_INDEX.md) · [Literature checkpoint](CHECKPOINT.json) · [Research state, read only for this task](../CHECKPOINT.json)

Each scheduled local date has a folder. Save the dated Markdown with coverage dates and primary links, a distinct review, limitations, and one proposed test or missing input. Include the review in the shortlist or a separate file. Add a brief receipt with the scheduled occurrence, observed branch head, preceding coverage boundary, research revision read, manual research commit read, execution status and any gaps. List the files and their SHA-256 digests in `SHA256SUMS`, excluding the manifest itself. Each completed folder stays immutable. A correction gets a separate linked entry.

The literature coordinator updates its checkpoint and the literature section of the shared index in the same commit as the record. Append a record with date, coverage_start, coverage_end, state, record, papers and context. Use ISO local dates, a record path relative to this folder and a matching link in the shared index. Keep last_completed_shortlist and last_covered_local_date aligned with the latest complete entry. Increment the literature revision. Keep announcements distinct from substantive updates. A complete search with no qualifying papers still gets a reviewed record. Partial searches do not advance the last covered boundary. Check both the GitHub record and verified private fallbacks before rescanning. Preserve a full private copy of each shortlist as well.

The research coordinator reads all unprocessed shortlists, then records their use or deferral in the research handoff. Only that coordinator can advance the scientific checkpoint. See the [publication and recovery procedure](../AGENTS.md).
