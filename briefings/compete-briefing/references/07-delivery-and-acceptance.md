# 7. Delivery, acceptance and IT handoff

## Pilot sequence

A four-week outline was proposed. Treat it as an indicative work order, not a committed schedule or evidence that development has started.

| Sequence | Deliverable | Dependency |
|---|---|---|
| Week 1 | Sample-data setup and Ask with sources | Hosting owner, named users, service readiness and quote |
| Week 2 | Durable jobs, saved-result reuse and caps | Idempotency, usage logging and dispatch mechanism |
| Week 3 | Three-user acceptance and reviewable results | Integrated backend, access tests and failure recovery |
| Week 4 | Demonstration, findings and company-hosting decision | Honest pass/miss report and ongoing owner |

Do not begin by exposing internal material on a personal hosting account. Sample data can support design and development while IT decisions are pending.

## Acceptance matrix

The full plan states broad goals. The operational checks below elaborate those goals; they are proposed checks, not completed results. Freeze exact datasets, sample sizes and quantitative quality thresholds before testing.

| Goal | Test | Evidence |
|---|---|---|
| Three people can use it | Three named accounts ask while one permitted job runs | Per-request outcomes, queue times, errors and traces |
| Answers under 10 seconds | Measure full-answer latency under the agreed workload | p50/p95, sample count, model and retrieval split |
| Useful supported answers | Check correctness, source support and appropriate refusals | Frozen rubric, reviewed examples and disagreements |
| Access boundaries hold | Attempt cross-user/source reads, downloads and cache reuse | Denied outcomes and no leaked content |
| Saved results are reused correctly | Repeat identical authorized request, then change source/access/settings | Zero new model calls on valid hit; invalidation on change |
| Budget control works | Concurrent admissions and a near-limit job | Atomic reservations, in-flight accounting and stop evidence |
| Jobs survive interruption | Close browser, interrupt worker, expire lease | Resume from checkpoint, no duplicate writes |
| Every request is observable | Compare completed requests/jobs with persisted traces | Trace IDs, missing-count report and usage join |
| Publishing is controlled | Attempt unapproved publish; change an approved draft | Denial or re-review, versioned approvals |
| Cleanup is reliable | Finish/cancel/fail a temporary test | Resource inventory before/after and retained artifacts |

"Under 10 seconds" needs a specified statistic and workload. Prefer p95 for an acceptance discussion, but do not retroactively claim the plan already froze p95 or a sample size. Display streaming first-token time separately if later measured; it is not the full-answer time.

A higher answer score does not excuse a privacy or authorization failure. A successful model request does not prove the answer is correct. A report should publish misses rather than replacing the gate after seeing results.

## IT decision register

| Decision | Needed from | Why |
|---|---|---|
| Hosting account and platform | IT/platform owner | Ownership, billing, runtime and operations |
| Pilot identities and SSO path | Identity/security owner | Three named users, then controlled expansion |
| Data approval and provider policy | Data/security owner | Which documents and model paths are permitted |
| Region and networking | Platform/security owner | Residency, backend connectivity and cost |
| Secret storage and rotation | Security/platform owner | Prevent leaked or overbroad credentials |
| Durable scheduler/worker | Engineering/platform owner | Long jobs survive request limits |
| Actual configuration quote | Budget owner/procurement | Replace the $300 planning target |
| Usage/billing export | Finance/platform owner | Reconcile estimates and actuals |
| Retention, backup and restore | IT/data owner | Recovery and deletion obligations |
| Technical and external review | Product/field/legal owners | Approved, accurate competitive statements |
| Support and alert owner | Engineering manager | Someone acts on failures and cost alerts |

No names or dates are assigned in this public brief because they have not been confirmed.

## Readiness before the first live run

Confirm account, model/region, authentication, database access, indexes, network route, trace destination, usage receipts and a small end-to-end canary. A Healthy console badge is not enough. Confirm the cleanup mechanism and spending admission before creating temporary resources.

For PDF/S3 ingestion, separately verify storage access, file parsing, ingestion completion, indexed content and a source-linked answer. Do not collapse these into one "S3 works" checkbox.

## Handoff to engineering

Provide approved user journeys, interface examples, data schemas, access matrix, job state machine, API contracts, failure states, budget rules and the acceptance matrix. Mark unresolved choices plainly. Include a versioned set of sample data so the team can reproduce the demo without internal content.

Recommended artifacts: a decision log, setup checklist, configuration schema without secret values, test definitions, run manifests, result format, cost ledger and operations runbook. Do not treat this briefing itself as executable infrastructure.

## Stage gates after the pilot

Team: approved internal data, company operations, freshness monitoring, roles and budget alerts.

Field: reliable reviewer workflow, sanitized publication, legal guidance and withdrawal.

Scale: isolated environments, dataset/config/scorer freezes, repeatability, separately priced large runs and verified teardown.

A stage may be delayed without hiding successful work in earlier stages. Report the precise missing dependency and continue only work that does not depend on it.
