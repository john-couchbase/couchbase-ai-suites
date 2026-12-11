---
name: couchbase-bring-your-data
description: Guide data-loading requests through format/access checks, private JSON/CSV preview and insert-only Couchbase import; preserve unsupported-format handoffs.
---

# Use your own data

Optionally try the public [Simulated demo](https://capella-ai-quickstart.vercel.app/), with sample data only and no private uploads. Then use the `tools/own-data` folder inside this skill on the user's computer. Read [the complete workflow](tools/own-data/docs/BYOD.md). No private repository access is required for this download.

Support UTF-8 CSV or a JSON array of document rows. Do not claim PDF, S3 or web ingestion is included. Keep data, credentials, previews and reports outside the downloaded tools and outside Git. Never upload private files into the shared demo.

Map stable source IDs, title and selected text fields. Generate a local preview without credentials or network calls; inspect rows, chunks and destination. Fix numbered row errors first. Do not substitute the sample seeder or silently discard data.

Use a dedicated collection and index in the user's own project. Confirm prices and bounded spend before connection/import. The importer is insert-only: preserve conflicting records and partial receipts instead of overwriting them. Preview hashes bind the mapping, target and embedding settings; re-preview after changes.

Freeze the user's questions, expected parent source IDs and reference answers before a live test. Include an unanswerable question. Report retrieved sources separately from answer correctness. The included tool reports source coverage but does not grade semantic correctness. Read it manually or agree a separately budgeted evaluation.

Show reported tokens, embedding/retrieval/answer time and usage-priced model estimates. Unknown usage remains unknown/reserved; infrastructure and invoices stay separate. A local per-invocation limit is not an account-wide spending ceiling.

Verify actual imported-record readback and a source-linked answer on the user's own approved deployment. Offline tests do not establish live readiness or accuracy. Add Memory or actions only for a real need; a document importer is not an order-action system.

## Unexpected formats and resume points

If the selected text is nested, explain the needed normalization and preview the proposed flat fields locally before changing data. Preserve original identifiers and Unicode. The shipped parser currently rejects nested selected values and does not always include row numbers for malformed CSV. State those limits instead of promising automatic repair.

For a PDF or S3 request, keep the user's source choice and route to Setup for the exact integration prerequisites. Inspect file type, text/scanned status, bucket/prefix access, session token expiry and service readiness. Do not describe local text extraction or direct seeding as a successful Workflows test. If blocked, offer a clearly labeled authorized JSON/CSV fallback while retaining the original unresolved step.

After connection repair, reuse a valid preview/receipt. Re-preview only when target, mapping, content or embedding settings changed. Never re-import an entire corpus merely because the user asked a follow-up question.
