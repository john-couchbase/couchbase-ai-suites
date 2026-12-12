# Wait patiently and resume safely

Provisioning is a normal stage, not automatically a failed connection. A twenty-minute wait may be expected for a particular resource; use the provider's observed status and any supplied estimate, not a promised completion time.

## While waiting

- Explain what is being created, why it is needed, whether it is billing, and the next observable ready condition. Distinguish provisioning, ready, degraded, failed, and unknown/unreachable.
- Poll a supported read-only status endpoint at a bounded interval with backoff (for example 30 seconds, then 60, then up to two minutes, respecting provider limits). This is workflow guidance; follow the host's maximum blocking-wait interval so conversation stays responsive.
- Give a concise update when status changes or a meaningful delay occurs. For long unchanged waits, a periodic short update is appropriate; do not flood the user or invent progress percentages. State what remains and whether the user needs to act.
- Continue independent local preparation where useful. Never start inference/import just because enough time elapsed. Avoid repeated paid probes while provisioning.
- At an expected time-window boundary, inspect the current service event/error and cost forecast. Extend the wait only within the authorized budget and ownership scope; do not recreate resources reflexively.

## Manual steps and external teams

If login, MFA, policy approval or secure credential entry needs the person, explain one concrete step and preserve progress. Waiting is not consent. No response does not authorize a more permissive role or network rule. Internal employees and external customers follow their own organization policies; a public skill grants neither privileged access nor a bypass.

## If the person leaves

Record the resource alias, creation receipt, last observed state/time, spend estimate, dependent stages and next read-only check. Say whether this host can actually keep monitoring. Do not claim unattended background execution unless a running executor is verified. For temporary benchmarks, provision only with a verified independent cleanup mechanism or enough active-session time to delete before the approved deadline. Do not leave a test cluster running overnight under a no-overnight rule.

On return, read the saved state, refresh status, check remaining budget and credential expiry, then run the smallest authorized real readiness probe. A Healthy control-plane badge is only the start. Return to the pending data/application task after the probe passes.
