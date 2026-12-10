---
name: couchbase-aidp-suite
description: Route a user from documents, conversations or orders to a small AIDP workflow, selecting and combining the relevant skills.
---

# AIDP with your data

Ask one missing question at a time: What data do you have? What should it do? Where is it? How many people will use it together? Recommend the smallest path in plain language; users do not need to choose service names first.

| Goal | Layers to use |
|---|---|
| Answer from JSON/CSV documents | [Import and preview](../couchbase-bring-your-data/SKILL.md) → [Search](../couchbase-search-cache/SKILL.md) → [Model Service](../couchbase-model-services/SKILL.md) → [Evaluate](../couchbase-evaluation/SKILL.md) |
| Search conversations | Search with tenant, date and source filters; evaluate current versus superseded facts |
| Remember a customer across sessions | [Memory](../couchbase-agent-memory/SKILL.md), plus Search for document knowledge |
| Look up orders or take an action | [Actions](../couchbase-actions/SKILL.md), exact IDs, authorization and receipts |
| Reuse repeated questions | [Cache](../couchbase-cache/SKILL.md), after establishing a baseline |
| Sort or summarize database rows | Model Service's native SQL AI Functions path; verify a real binding |
| Inspect tool calls and latency | [Observability](../couchbase-agent-observability/SKILL.md) |
| Track the cost | [Billing](../couchbase-billing/SKILL.md) |

Missing an account, endpoint, key scope or connection? Use the [Getting started suite](../couchbase-suite/SKILL.md), then resume at the same step. Keep a sanitized handoff: goal, data shape, target aliases, verified layers, open failures and budget. Never transfer secrets or raw private records in the handoff.

The included executable importer supports JSON/CSV only. PDF, S3 and Workflows ingestion are not provided by this package; describe missing prerequisites instead of pretending they ran. Suggested layers are guidance, not deployed integrations. Verify each chosen layer in the user's environment before calling it ready. No benchmark score guarantees another user's answer quality.
