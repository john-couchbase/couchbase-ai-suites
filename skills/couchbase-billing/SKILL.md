---
name: couchbase-billing
description: Report Couchbase usage, invoices and infrastructure estimates separately using scoped read-only access.
---

# Understand costs

Prefer the official [Management API billing reference](https://docs.couchbase.com/cloud/management-api-reference/index.html) and [usage/invoice guidance](https://docs.couchbase.com/cloud/billing/usage-invoices.html). Verify current roles, schema and reporting delay before integration. Use the smallest authorized read-only billing access for the intended projects.

Keep credentials private and server-side. A billing permission does not authorize publishing an organization's finances. Publish only approved figures and destinations.

Separate provider-reported usage, credits, invoices, usage-priced model estimates and monthly infrastructure forecasts. Shared resources count once. Do not sum totals and their component rows, or add spending reservations to usage as though both were charges. Unknown usage is not zero. Show currency, reporting period, last fetched time and stale status.

On API failure retain last-good values with their dates and explain what is unavailable. Model call latency does not establish cost. Compute serving estimates from reported tokens and verified rates, disclose unmetered services, and reconcile invoices when available. Paused resources may retain storage charges.
