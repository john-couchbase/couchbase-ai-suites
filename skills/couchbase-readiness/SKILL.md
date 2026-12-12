---
name: couchbase-readiness
description: Verify the exact runtime, services and evidence needed before a Couchbase live demo or test; separate unverified layers from working ones.
---

# Day-zero readiness

Build a small status table for only the selected path: capability, runtime/region, resource alias, permission, probe, result and next step. Use pass, failed, not tested or not needed. A console Healthy label is not an end-to-end test.

- Database: scoped read; if import is requested, authorized synthetic insert and readback.
- Search: index Online, correct collection/filter/vector dimension, and a known source retrieved. Confirm native search rather than a local scan.
- Model Service: requested model/region and permitted key; bounded synthetic completion and usage receipt. Do not silently switch provider or model.
- Memory: add, new-session recall, correction, deletion and second-user isolation using synthetic facts.
- Actions: inspect database scope, test a permitted action and a denial, verify receipts.
- Tracer: create one permitted synthetic span and read it back from the SDK-required destination. Local console output is not proof of persistence.

Do not make paid probes until destination and budget are authorized. Price fixed resources separately, bound calls and avoid repeated retries. Missing Workflows prerequisites or unavailable model features stay explicit; a fallback must be labeled and tested separately.

Deliver a redacted readiness table and the smallest next step. Use [Connection](../couchbase-connection/SKILL.md) for network/auth failures and [AIDP suite](../couchbase-aidp-suite/SKILL.md) once ready.

For provisioning, indexing, manual steps or session interruptions, follow [Wait and resume](references/wait-and-resume.md). Preserve the pending goal and keep the user informed without interpreting a delay as failure or silently creating a replacement.

Before enabling a hosted Live path, follow [hosted acceptance checks](references/hosted-acceptance.md) for real runtime access, failure behavior, durable limits and independent visitors.

For paid provisioning and Healthy-but-failing probes, use [Provision and probe](references/provision-and-probe.md) for TLS preflight, compliant credential generation, durable safe receipts and separate connection/quality checks.

If the selected adapter depends on local tokenization, check [tokenizer readiness](references/tokenizer-readiness.md) before offline checks or token-budget claims. Other paths do not need this dependency.
