# Empty usage and attributable costs

A successful billing response can contain no posted usage. Treat HTTP 200 with empty periods/categories, missing amounts and blank currency as **usage unavailable**, not zero spend and not an authentication failure. Preserve the requested period and fetch time. Do not invent a currency. A populated response with invalid currency or amount types remains a schema error; do not hide it as an empty period.

Use scoped project totals for project reporting. For a single experiment, prefer verified owned-resource IDs and the official cluster billing CSV endpoint. Check the current [Management API billing contract](https://docs.couchbase.com/cloud/management-api-reference/index.html). A CSV containing only a Total row, zero amounts and blank currency does not establish that the resource was free. Inspect whether itemized charge rows and a trustworthy completeness date exist.

Keep overlapping historical project totals separate from per-run allowances. Do not add a project total to its cluster components, or count credits and their currency equivalent twice. Requesting an end date does not prove charges through that date have arrived. Preserve conservative allowances while charges are pending; see [usage and invoices](https://docs.couchbase.com/cloud/billing/usage-invoices.html).

Record creation, deployment and verified deletion timestamps. Apply the current provider's billing increments to quoted compute rates; do not assume elapsed-minute pricing when clock-hour billing applies. Label a conservative creation-to-absence allowance as such, since provisioning time may not be billed. Reconcile against posted usage later.

Infrastructure billing does not necessarily identify individual model calls. Report missing dimensions precisely: model/deployment ID, input/output token counts, request IDs, or usage-through time. Keep model receipt estimates separate from resource charges until attribution is supported. Never publish raw billing bodies or credentials merely to diagnose the schema.
