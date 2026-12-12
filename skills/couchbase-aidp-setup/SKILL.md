---
name: couchbase-aidp-setup
description: Set up and verify a user-owned Couchbase Capella AI Data Plane connection without copying another deployment's settings.
---

# Set up Couchbase

This is an independently maintained practical guide, not an official support policy. Use the current [AI Data Plane documentation](https://docs.couchbase.com/ai/get-started/intro.html) for available services, region requirements and account pricing.

1. Identify the user's goal, own organization/project, intended runtime and existing resources. Start with the smallest set of layers. Do not reuse the public demo's backend.
2. Confirm target bucket, scope, collection and model region. Inspect names and readiness without exposing credentials. A Healthy badge alone does not prove the application works.
3. Separate management API, database, Model Service, Agent Memory and MCP credentials. Scope each to the needed operations. Keep keys in the user's secret manager or a private environment file outside source control. Never put them in chat, screenshots, command arguments, frontend code or logs.
4. Establish network access for the backend that connects to Couchbase. Website visitors do not need database access. Confirm actual hosted egress; do not substitute the developer laptop's IP for the hosted runtime. Keep the public frontend separate from authenticated backend operations.
5. Before paid writes or model calls, confirm payload, destination, current price and budget. Reuse authorization already given for that exact scope; this skill itself grants none. Show infrastructure separately from per-request model estimates.
6. Run the smallest authorized synthetic test through the actual runtime: database read, native Search with correct vector dimensions, and a bounded Model Service call as applicable. Check the response, source IDs and reported usage, not only HTTP status.
7. Report connected, failed, disabled and unverified layers separately. On failure preserve sanitized status, time and request ID. Do not print raw provider errors that may echo secrets. Avoid repeated paid retries.

For documents continue with [Use your own data](../couchbase-bring-your-data/SKILL.md). For SQL inference use [Models](../couchbase-model-services/SKILL.md). Verify each optional service independently.

A public app needs authenticated/isolated visitor data, server-side authorization, durable shared rate and spend limits, a Live off switch and an honest Simulated mode. The included local importer is not a public API and does not provide those controls.

Before pause, resize or cleanup, inventory dependencies and confirm scope. Pausing a database may break services using it; storage may still bill. Preserve required data and restore settings. Do not change existing resources merely to finish a tutorial.

References: [API keys](https://docs.couchbase.com/ai/api-guide/api-start.html), [Model API](https://docs.couchbase.com/ai/api-guide/api-use.html), [database roles](https://docs.couchbase.com/cloud/clusters/cluster-rbac.html).

Before provisioning, follow [Provision and probe](../couchbase-readiness/references/provision-and-probe.md) to verify runner transport and credential policy before infrastructure starts billing.
