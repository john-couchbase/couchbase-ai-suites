# Journey state and handoffs

## Returning to a search

When [Vector Search](../../couchbase-vector-search-suite/SKILL.md) pauses, retain the query shape, eligibility rules, embedding model, dimensions, metric, target index, last verified check and requested level of help. After repair, retry that check and return the evidence to the requesting suite. If the model, filters or target changed, repeat only affected checks. A working login still leaves the search unverified.

## What to retain

Keep one private record per user project, using a path the user controls outside source control. Do not upload company operational logs to this suite or the benchmark repository. Test evidence in the maintainer benchmark repository is limited to authorized synthetic or licensed public workloads.

| Field | Content |
|---|---|
| Goal | The user's outcome and acceptance criteria, in their words |
| Data shape | Format, field names/types, size band, language, sensitivity classification; no sample values |
| Choices | Confirmed source, intended audience, runtime, preferred region/model, constraints |
| Progress | Stage, status, verified receipts, configuration revision and verification time |
| Open issue | Failing stage, sanitized error category, attempted repair and its result |
| Budget | Authorized ceiling, phase ceiling, incurred estimate, retained unknown reservations, cleanup reserve |
| Resources | Private aliases, ownership and dependencies; never credentials |
| Next | Specialist, bounded action, unresolved user decision, return destination |

Do not retain keys, tokens, passwords, raw customer records, model outputs containing private facts, or secret-bearing URLs in this handoff. Store required sensitive artifacts only in their authorized private store and reference a local alias. Never dump the environment.

## Stages

Discover → inspect/preview → connect → import → retrieve/act → evaluate → deliver → operate.
A stage may be not started, running, verified, failed or blocked. Mark verified only with evidence. At a failure, record its stage and route to the relevant specialist. Resume that stage, not discovery.

Example: a user requests answers from tickets, chooses CSV and approves the private preview. Search fails authentication. Hand off to Connection with the goal, ticket field schema, preview receipt alias, failing Search probe and budget. After Connection verifies the runtime, resume Search; do not regenerate the preview unless mapping, target or embedding configuration changed.

Example: while building an order assistant, the user asks about memory. Explain whether persistent preferences are needed. If added, preserve the order path, create a separately scoped memory step, then return to order acceptance checks. Do not replace order authorization with memory.

## Resume after interruption

1. Confirm this is the same project and that the goal has not changed.
2. Read the sanitized state and relevant local receipts. Missing receipts mean unverified.
3. Check changed endpoints, scopes, expiry, data revisions, model/index dimensions and remaining budget.
4. Invalidate only dependent stages: changing embedding model invalidates embeddings/index compatibility; a prompt change invalidates answer comparisons, not an unchanged source import.
5. Explain the next action briefly and continue within existing authorization.

The host may not retain chat history. Save resumable state with the user's permission when needed; do not promise cross-session memory merely because a skill is installed.

## Waiting is part of the journey

Add a waiting reason, last observed status, next check, expected time range if known, and cleanup deadline. Follow [Wait and resume](../../couchbase-readiness/references/wait-and-resume.md). A person can ask questions while provisioning continues; answer without losing the pending stage. Do not promise monitoring after the host stops.
