# Provision and probe without losing the evidence

Use this when provisioning a paid resource or investigating a Healthy service whose application calls fail. These are preparation and evidence-handling practices, not proof that a service defect has been fixed.

## Before provisioning

Verify DNS, HTTPS certificate validation and required egress discovery from the actual runner before creating paid infrastructure. Use bounded timeouts and record the sanitized outcome. A Python trust-store failure can differ from the operating system's HTTPS client; an alternate client is acceptable only with normal certificate and hostname verification. Never disable TLS verification. If separate permitted discovery endpoints return different public addresses, investigate the runner's routing and configure only the verified addresses needed by the authorized runtime. Do not broaden access to all IPs to bypass the failure.

Check the credential type, scope, expiry and current creation policy. Capella database credentials are separate from model and management keys. The [cluster access documentation](https://docs.couchbase.com/cloud/clusters/manage-database-users.html) requires a password of at least eight characters, with uppercase, lowercase, numeric and permitted special characters. Prefer the console's compliant generator when appropriate. For programmatic generation, use a cryptographically secure generator, explicitly include every required character class, fill the remaining length randomly, shuffle securely, and validate against the current API policy before sending. A random URL-safe token does not guarantee the required classes. Save directly to the authorized secret store; never print the candidate, payload or generated response containing it.

Price the resource and its maximum intended lifetime, confirm cleanup ownership, then provision. Local preflight success does not prove a database connection; check that separately after deployment. Recheck stale preflight evidence before mutation.

## Preserve responses before checking them

For each request, record a receipt with operation alias, UTC start/end, HTTP status, elapsed time and safe request ID before raising on status or parsing the body. Do not serialize exception objects or request headers indiscriminately. Secret-generation responses must never become general-purpose raw evidence: extract only safe metadata and save the secret through the private channel.

For synthetic model/query responses, scan and sanitize the envelope before storing it. Persist that safe envelope durably **before** parsing or semantic validation. If scanning finds a credential, withhold the raw body, record the redaction and stop the affected work. Otherwise, an unexpected shape or invalid answer should leave the response available for diagnosis. Never put validation inside the same expression that first assigns the raw response: argument evaluation can fail before the assignment occurs.

An HTTP 200 response may contain native SQL errors. Record both HTTP status and service status. Preserve sanitized error codes and query IDs without claiming a provider cause that the envelope does not establish.

## Keep readiness separate from quality

Connection readiness asks whether the intended authenticated native path returns the required response envelope with no service errors. Quality asks whether the answer is correct, complete or follows requested wording. Report separate fields, for example `connection_verified` and `quality_verified`, with the criteria stated before the probe.

A valid summary that misses a lexical phrase may fail a quality check without proving the connection is broken. Conversely, a useful-looking answer from the wrong endpoint does not prove the intended integration works. Never reinterpret a frozen benchmark quality gate after seeing an output. A changed readiness policy needs a labeled version; original results stay unchanged. Before allowing a workload to proceed, ensure its seed script and continuation controller consume the same declared readiness fields.

For the actual native SQL checks, continue with [SQL start to finish](../../couchbase-model-services/references/sql-start-to-finish.md). For run evidence and quality gates, use [Evaluation](../../couchbase-evaluation/references/protocol.md). For interruption and cleanup, use [Wait and resume](wait-and-resume.md).
