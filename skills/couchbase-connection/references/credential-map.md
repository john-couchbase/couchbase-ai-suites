# Choose the credential by the call

Never ask a user to paste a token into chat. Identify the request destination and operation first, then use the host's secure entry or approved secret manager. Keep examples to variable names. A credential is not interchangeable simply because both services belong to Couchbase.

| Call | Credential to verify | Minimum scope to establish | Probe |
|---|---|---|---|
| Project/cluster management | Capella management API credential | Authorized project and required lifecycle action | Read the named project's resource status |
| Database SDK / SQL Query | Cluster database user | Required bucket/scope/collection; Query permission when SQL is needed | Scoped read; authorized synthetic write/readback for imports |
| Model Service completion or embeddings | Regional Model Service key | Required models, approved runtime egress and expiry | One bounded synthetic request of each required capability |
| Native SQL AI Functions | Database caller plus configured Model Service binding | Query/function permission and binding's model/region | One real function call through Query; inspect embedded service errors |
| Agent Memory | Deployment's documented access | Correct deployment, user namespace and lifecycle operations | Add/recall/delete synthetic fact, then isolate another user |
| Managed MCP | MCP endpoint access plus backing database permissions | Read-only tools and collection scope by default | Allowed lookup and denied operation, with trace |
| Agent Tracer | Documented SDK destination and database access | Synthetic trace destination write and separately authorized readback | Write span, fetch same span |
| Billing | Official management/billing access | Read-only usage/export scope available in that account | Read the required period; 403 remains unavailable |
| S3 integration | Bucket-scoped AWS credentials | List bucket/prefix, GetObject, and KMS decrypt only if needed | Read a permitted synthetic object's metadata/content |

Confirm current role names in the service's documentation/console; this table describes operations, not a universal list of role strings. Prefer expiring, least-privilege access. Record scope and expiry without recording secret values. A read-only MCP setup cannot quietly become a write agent.

## Connection diagnostic order

1. Match runtime, region, hostname/TLS and endpoint type. Do not send a real key to a guessed hostname.
2. Check current provisioning state and approved runtime egress. Public web users do not need direct database access; the backend does.
3. Check credential type, expiration and service/model scope. Recheck configuration once after an authentication failure; repeated auth failures stop that path.
4. Check collection and operation permissions. A successful login does not prove Search, Query, memory or tracing access.
5. Run one bounded end-to-end probe and preserve a sanitized receipt. A console Healthy status and SELECT 1 do not validate model inference.
6. Return to the prior journey stage. Do not repeat an import or write until its existing receipt/state is checked.

## Console key entry and interrupted generation

A token field expects the raw secret, without `Bearer`, quotes or `NAME=`. An environment file uses `NAME=value`; the HTTP client adds the authorization scheme. Validate the selected format privately without displaying the value.

If the console signs out during generation, record the action and whether success was observed. After reauthentication, inspect the nonsecret key inventory for a partial creation before trying again. Reuse a securely saved authorized credential where possible; if its one-time secret was lost, follow the service's replacement procedure and revoke the unused key within the authorized scope. Repeated sign-outs stop generation rather than creating more keys.

A one-time secret panel can remain in the page or accessibility tree after a download. Do not capture the whole page, screenshot, tree or raw response to check whether generation finished. Use the host's supported private handoff and resume observation from a known nonsecret page. If a secret was exposed, report the affected credential by alias, preserve no copy in the incident, and follow the authorized rotation process.
