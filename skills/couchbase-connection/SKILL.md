---
name: couchbase-connection
description: Diagnose backend connectivity and separate Capella credential types while keeping network and data access scoped.
---

# Connection and access

First identify the process making the database call: laptop, hosted backend or worker. Public website visitors use that backend; they do not receive database keys or need database allowlist entries.

1. Inspect sanitized configuration: region, TLS hostname, bucket/scope/collection, SDK version and intended operations. Keep values that identify private deployments out of public examples.
2. Distinguish management API, database user, Model Service, Agent Memory and MCP credentials. A successful management request does not prove database or model access.
3. Determine the runtime's actual outbound IP mechanism. Use its approved egress addresses; do not substitute the laptop's IP or widen to all IPs as a troubleshooting shortcut. Describe hosting costs separately.
4. Check DNS/TLS, then network reachability, authentication, collection permission and service readiness in order. Use a bounded read or authorized synthetic write/readback. Record sanitized status and request IDs; never dump environment variables or raw responses that may echo credentials.
5. When the official SDK connects but a separate HTTP client fails certificate validation, inspect the latter client's trust store and hostname handling. A service ping can expose an IP endpoint that is not interchangeable with the SDK connection string. Prefer the supported SDK transport or documented CA configuration; never disable TLS or treat `SELECT 1` as an AI inference check. Preserve the failed request before a labelled transport repair.
6. On repeated authentication failure, stop that connection path and identify the required credential type/scope or expiry. Do not try unrelated credentials.

Store credentials in the user's own secret manager or private environment file, never in a frontend bundle, chat or repository. Scope operations to the actual collection and use read-only access when sufficient. Follow the host's secure credential-entry workflow.

Return to [Readiness](../couchbase-readiness/SKILL.md) after repair, or [Setup suite](../couchbase-suite/SKILL.md) for service selection.

For “I need an API key” or a mismatched credential, use [Credential map and probes](references/credential-map.md). Identify the call before choosing the credential; return to the existing journey after verification.

When moving to hosting or repairing a public demo, verify the [hosted acceptance checks](../couchbase-readiness/references/hosted-acceptance.md) from the deployed backend before calling the connection complete.
