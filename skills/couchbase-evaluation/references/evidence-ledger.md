# Record what each operation actually proves

Use this ledger when checking product capabilities, comparing documentation with a deployment, or handing a partially completed setup to another person. A single status for an entire product hides different results for authentication, ingestion, inference, deletion and billing.

Keep one row per concrete operation and target. Save sensitive environment details in the user's private workspace; use aliases in shared reports.

| Field | Record |
|---|---|
| Operation | A testable claim, such as recalling a stored fact in a new session |
| Target | Private environment alias, runtime, relevant service/SDK version and configuration revision |
| Evidence state | One of the states below, with a separate execution constraint if needed |
| Observed | UTC timestamp or documentation-check date |
| Evidence | Authorized artifact path or public documentation link, plus the relevant request/trace ID when safe |
| Meaning | What the evidence establishes and what it does not |
| Next step | The smallest missing check, its access/cost prerequisites, and the journey stage to resume |

## Evidence states

| State | Use when |
|---|---|
| Documented | A dated authoritative source describes the operation, but it was not executed here. |
| Local SDK verified | The installed package version, signature or offline behavior was inspected; remote service behavior remains unproven. |
| Historically observed | Saved evidence establishes the operation for an earlier target, version and date. |
| Currently observed | This check executed the operation against the identified current target. Record its actual outcome separately. |
| Unverified | Evidence does not establish the precise claim. State what is missing. |
| Access blocked | A specific authentication, role, network or other access prerequisite prevents execution. |
| Out of scope | The user's authorized work excludes this operation. |
| Not provided | A required artifact, setting or receipt was not found in the inspected sources. This does not prove the product lacks it. |

An operation can be documented and access blocked. Currently observed can mean a successful call or an observed failure. Keep evidence state separate from pass/fail and from a product's readiness badge.

## Update without erasing history

- Link the earlier row when a new observation supersedes it. Preserve the old date, configuration and outcome.
- Recheck only dependencies affected by a change. A new embedding model invalidates vector compatibility; it does not erase an unchanged import receipt.
- Missing token usage is unknown cost, not zero. No search hit does not prove the original record was never stored. A Healthy badge does not prove the application request succeeds.
- Resolve conflicting documentation by comparing versions, dates and exact operation semantics. If the target cannot be tested, preserve the discrepancy rather than choosing the more favorable claim.
- Do not create resources, spend money or widen access merely to complete the ledger. Continue within existing authorization and preserve a resumable next step when blocked.

Example: a memory add receipt proves request acceptance. Extraction, native recall, reader use, deletion and isolation each need their own evidence. Use the relevant specialist and the [evaluation protocol](protocol.md); do not turn one passing request into an overall accuracy claim.
