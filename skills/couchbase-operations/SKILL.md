---
name: couchbase-operations
description: Review Couchbase or Capella capacity, workload sizing, service placement and benchmark configurations. Troubleshoot applications and plan safe lifecycle operations.
---

# Review workloads and troubleshoot deployments

For a sizing question, scale estimate or benchmark setup, start with the [workload review](references/workload-review.md). First identify the operation, then ask about scale. Leave unknown hardware sizes open. For a test, [start offline](references/workload-review.md#start-offline), check one known request live only after a pass and authorization, then run a short bounded pilot. Report the first blocker or the next load level. A passing sample never authorizes more traffic.

| Symptom | First check |
|---|---|
| Works on laptop, fails on hosted site | Runtime egress and credential type in [Connection](../couchbase-connection/SKILL.md) |
| Correct source, wrong answer | Reader prompt/context and [Evaluation](../couchbase-evaluation/SKILL.md), not a database accuracy claim |
| Missing source | Import receipt, collection/index/filter and Search evidence |
| Memory recalls correctly but reader abstains | Explain that the notes come from earlier conversations; test again as a labeled variant |
| App says done, state unchanged | [Action](../couchbase-actions/SKILL.md) receipts and code authorization |
| Slow with more users | Separate queue, model, retrieval and packing times; do not attribute whole-app latency to Search |
| Spend differs from dashboard | Billing period, delayed provider usage, credits and estimate versus invoice |

Preserve original evidence and reproduce the smallest failure in the user's permitted environment. Read only relevant configuration; do not collect credential folders or full private logs. Changes stay within the user's authorized resources and budget.

Before pause or cleanup, list resource ownership, dependent services, stored data, current cost and resume steps. Check supported pause behavior and continuing storage charges in the account. Export needed synthetic evidence without secrets. Only delete resources explicitly in cleanup scope, then verify absence; do not infer permission to delete existing shared infrastructure.

For another teammate, provide a sanitized handoff with goal, data schema, resource aliases, tested versions, run command, result links and unresolved issues. Access is granted separately through the organization, not by embedding keys. Return to [Setup](../couchbase-suite/SKILL.md) or [AIDP](../couchbase-aidp-suite/SKILL.md).

Use [Known issues and bounded repairs](references/known-issues.md) when a symptom matches. Preserve uncertainty about root causes and return to the user's pending stage after repair.

For lost error details or failures during provisioning, follow [Provision and probe](../couchbase-readiness/references/provision-and-probe.md); preserve safe HTTP receipts before status assertions and keep connection failures distinct from quality misses.
