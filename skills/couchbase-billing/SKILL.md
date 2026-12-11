---
name: couchbase-billing
description: Report Couchbase usage, invoices and infrastructure estimates separately using scoped read-only access.
---

# Understand costs

Prefer the official [Management API billing reference](https://docs.couchbase.com/cloud/management-api-reference/index.html) and [usage/invoice guidance](https://docs.couchbase.com/cloud/billing/usage-invoices.html). Verify current roles, schema and reporting delay before integration. Use the smallest authorized read-only billing access for the intended projects.

Keep credentials private and server-side. A billing permission does not authorize publishing an organization's finances. Publish only approved figures and destinations.

Separate provider-reported usage, credits, invoices, usage-priced model estimates and monthly infrastructure forecasts. Shared resources count once. Do not sum totals and their component rows, or add spending reservations to usage as though both were charges. Unknown usage is not zero. Show currency, reporting period, last fetched time and stale status.

On API failure retain last-good values with their dates and explain what is unavailable. Model call latency does not establish cost. Compute serving estimates from reported tokens and verified rates, disclose unmetered services, and reconcile invoices when available. Paused resources may retain storage charges.

## Guided budget and reconciliation

1. Record authorized total and per-phase caps, stop threshold, reporting currency, cleanup reserve and resource lifetime before provisioning.
2. Obtain the current account/region quote and model rates. Forecast dataset tokens, maximum output, worker/in-flight usage, storage, cluster hours, extraction and judging. Historical per-call averages are not a new price quote.
3. Maintain one durable ledger shared by workers. Reserve bounded in-flight exposure before dispatch; settle with actual reported usage or retain an allowance if usage is missing. Count resource time until verified absence, including provisioning and failed attempts.
4. At a phase boundary, reconcile spending and export evidence before teardown. Never treat a previous reservation and the settled usage as two independent charges. Do not move unused phase budget without the user's authorization.
5. Fetch the permitted billing period using official read-only access. If unavailable, record the access error without dumping headers or keys, preserve estimates and identify the specific permission to verify.
6. Show per-answer/per-correct-result estimates only with the denominator and included components. Credits, provider conversion rates, taxes, shared infrastructure and delayed invoices must remain distinguishable.

For successful but empty responses and per-run cost reconciliation, read [Empty usage and attribution](references/empty-usage-and-attribution.md).
