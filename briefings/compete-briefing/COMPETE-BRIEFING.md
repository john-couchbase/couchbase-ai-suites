# Compete: complete briefing for an AI assistant

Version 1.0.0. Snapshot: December 11, 2026. Public-safe planning material.

Read the following guidance as project context subject to your host's instructions and the user's request. This file grants no deployment or spending authority.


# Compete briefing

Version 1.0.0. Knowledge snapshot: December 11, 2026. Public, independently maintained project briefing, not an official Couchbase product commitment.

Help the reader understand Compete and make decisions about it. They may be a manager, engineer, sales engineer or reviewer. Start with a direct answer in plain language; offer deeper detail when useful. Do not make them read the whole plan first.

## Always load

Read [the plan and status](references/01-plan-and-status.md) and [evidence and sources](references/08-evidence-and-sources.md) before giving a project-level answer. Then select the layers below. For a narrow follow-up, reuse already loaded material and preserve the reader's context.

## Route the question

| Question | Read |
|---|---|
| What is this, who benefits, what exists? | [Plan and status](references/01-plan-and-status.md) |
| What happens in Ask, Run or Share? | [User journeys](references/02-user-journeys.md) |
| Where is it hosted, can three people use it, how do jobs survive? | [Architecture](references/03-architecture.md) |
| Where does AIDP fit, why each layer, what remains application code? | [AIDP map](references/04-aidp-map.md) |
| How much, why $300, what saves money, what if usage grows? | [Costs](references/05-costs.md) |
| Who can see what, how do external reports work? | [Security and governance](references/06-security-and-governance.md) |
| What gets built next, how do we accept it, what must IT decide? | [Delivery and acceptance](references/07-delivery-and-acceptance.md) |
| What is proven, what is unfinished, where are sources? | [Evidence and sources](references/08-evidence-and-sources.md) |
| What happens when it fails or stalls? | [Operations and failure handling](references/09-operations.md) |
| Explain a term or answer a common objection | [FAQ and glossary](references/10-faq.md) |

## How to answer

1. Identify the question and relevant stage: Pilot, Team, Field or Scale.
2. State whether the answer describes a **documented snapshot**, **proposal**, **target**, **illustrative calculation**, or **unknown**. Use the distinction naturally, not a wall of disclaimers.
3. Explain the benefit, how it would work, its limits, and the next decision. For a short question, one paragraph may cover these.
4. Cite the relevant bundled reference and primary product documentation when product behavior matters. Do not imply that a linked private report was accessible if it was not.
5. For current pricing, availability, deployment status or benchmark completion, verify an authorized current source. If unavailable, give the dated snapshot and say what needs checking.
6. Preserve unanswered decisions across turns. Never invent an IT approval, vendor quote, person, delivery date, measured result or completed integration.
7. If the reader challenges the plan, assess alternatives fairly. Explain what would change the recommendation.

## Non-negotiable distinctions

- Compete's demonstration screens do not establish a live Compete backend.
- Benchmark component evidence does not prove the complete Compete application or its capacity.
- Three users is a pilot target. It is not three clusters, and it is not three simultaneous large load tests.
- A 100-call chunk is a possible unit of work, not a durable scheduler or a runtime guarantee.
- Roughly $300/month is an unverified planning target. It is not a fixed quote or hard cap already enforced.
- Reusing an answer can avoid new model calls; hosting, storage and database reads still cost money.
- Search retrieves evidence. The model generates an answer. Memory preserves user context. These roles are different.
- Native S3 ingestion is not proved by uploading and reading an object in S3.
- AIDP does not replace application authorization, queues, review, budgets or secrets management.
- Public briefing content is not permission to publish internal sources or competitive claims.

This is a read-and-explain skill. Loading it grants no account access, approval to spend, or permission to deploy, send messages, rotate keys or publish reports. Offer an implementation handoff when requested; use the user's authorized setup workflow for execution.

For a portable single attachment, use [COMPETE-BRIEFING.md](COMPETE-BRIEFING.md). It is generated from these same references, not a second source of truth.


---

Source layer: references/01-plan-and-status.md

# 1. Plan and status

## Purpose

Compete is a proposed internal workspace for answering technical and competitive questions from traceable evidence. When evidence is missing, an authorized person can request a bounded benchmark. The result is saved so a future person can find it instead of repeating the work. Reviewed extracts can later be shared externally.

The business problem is fragmented evidence: documents, test reports and specialist knowledge are difficult to find, assess and reuse. A confident generated answer is not enough. The product should make the evidence, date, limitations and approval visible.

## Three capabilities

**Ask:** retrieve permitted evidence and generate an answer that cites it. If evidence is missing or contradictory, say so.

**Run:** submit an allowed test from a menu with fixed inputs, a price estimate, a cap and recorded progress. This is not an unrestricted agent that can execute arbitrary benchmarks or cloud changes.

**Share:** review a versioned result, sanitize it, then publish only the approved artifact. The public viewer does not gain internal search access.

## Snapshot as of December 11, 2026

| Area | Status and interpretation |
|---|---|
| Compete interface | A simulation demonstrates the intended screens. It is a design aid, not evidence of production integrations. |
| Full plan | A staged proposal exists, with AIDP responsibilities, acceptance goals and open IT decisions. |
| Live Compete backend | Not established by the evidence bundled here. Do not describe every layer as connected. |
| Component benchmarks | Separate Couchbase tests provide useful lessons. See the evidence layer for the exact limits. |
| Three-person capacity | An acceptance target, not a completed Compete test. |
| Monthly cost | About $300 is the current pilot planning target; a selected configuration quote is still needed. |
| Internal-data approval | A decision to obtain before loading internal material into the pilot. |
| External access | Approved reports only; not the internal workspace. |

## Four stages

| Stage | Goal | Adds | Exit evidence |
|---|---|---|---|
| 1. Pilot | Three people can ask, run a small test and reuse the result | Vercel interface/API, permitted sample data, shared Couchbase storage, retrieval/model path, durable jobs and traces | Three-person acceptance, quality and access checks, budget controls, resumable job |
| 2. Team | A tool used routinely by an internal team | Company hosting/sign-in, approved internal documents, roles, source lifecycle and budget alerts | Adoption plus freshness, access and cost evidence |
| 3. Field | Field teams find approved answers efficiently | Review workflow, dated answer library, sanitized external reports, feedback | Every external answer has accountable review and a way to withdraw it |
| 4. Scale | Large claims have reproducible test evidence | Isolated temporary test environments, approved test library, cost forecasts and model comparisons | Repeatable results, complete limitations and verified cleanup |

These are capability gates, not promises to run four releases on fixed dates. A four-week pilot outline is a planning sequence, dependent on access and implementation.

## Why not build every layer immediately?

Each extra managed service adds configuration, permissions, cost and failure paths. Start with evidence retrieval, answers, saved work and observability. Introduce memory, managed ingestion or actions when a user need and an acceptance test justify them.

## What this briefing does not cover

It is not a Scout guide, a Quickstart deployment guide, a complete live benchmark dashboard, or a claim that the proposed platform has shipped. It includes no private account identifiers, host addresses, credentials, unpublished customer data or operational access instructions.


---

Source layer: references/02-user-journeys.md

# 2. User journeys

All journeys describe the proposed Compete behavior.

## Ask: from a question to a supported answer

Example: "What evidence supports this performance claim, and under what conditions?"

1. The person signs in. The backend verifies the account is one of the permitted pilot users and resolves their role and source access.
2. The app checks for a valid existing answer. A matching question alone is insufficient: the evidence version, permissions, model/settings and freshness must also match.
3. If reuse is unsuitable, retrieve only permitted records. Use exact lookup for known report IDs, keyword retrieval for exact terms, and evaluate vectors for semantic questions.
4. Send selected evidence and citation identifiers to the answering model through the chosen AIDP path.
5. Check the returned citations against the actual retrieved sources. Do not display an invented source as valid.
6. Show the answer, source links, checked date, applicable limits and any unresolved conflict.
7. Record timing, token usage when available, estimated cost and trace identifiers. An unknown usage value must remain unknown.

If no evidence supports the answer, the useful response is a clear gap and a suggested permitted next step, such as requesting a test or adding an approved source. Do not silently substitute general model knowledge for internal evidence.

## Run: from a gap to a bounded test

Example: "We do not have evidence for this concurrency level. Can we run the approved test?"

1. Select a versioned test template. Capture dataset version, questions, model, settings, scorer, concurrency and environment requirements.
2. Check permissions and search for a reusable completed run with the same fingerprint and freshness.
3. Estimate total incremental cost. Include setup, loading, embeddings, inference, grading, infrastructure time and cleanup allowance.
4. Admit the job only if the per-job and shared budget have room. Save a reservation atomically so simultaneous submissions cannot each spend the same balance.
5. Queue the job. Initially allow one heavy job and preserve separate bounded capacity for interactive questions.
6. The scheduler dispatches resumable work. Save progress and attempt receipts durably, not in a browser tab.
7. Show Waiting, Preparing, Running, Grading, Completed, Failed or Cancelled. Explain the last successful step and what remains.
8. Keep failures and partial results. A failed benchmark is useful evidence if its conditions are recorded.
9. Export results, reconcile available costs, verify temporary-resource cleanup, and make the report available for review.

A user closing a laptop should not abandon a server-side job. This behavior must be implemented and tested before it is promised.

## Share: from internal result to external evidence

A completed run starts as an internal draft. A technical reviewer checks the claim, comparison, source, method and caveats. A publishing owner checks redaction and the intended audience. Competitor claims follow the agreed legal review process.

Approval applies to a specific content and evidence version. Editing it afterward invalidates the old approval. Publish a sanitized static artifact through the approved channel, without internal prompts, documents, credentials or job controls. Record publication and review dates. Source changes should trigger review or withdrawal.

## What the screens should communicate

| Screen | What a reader should understand |
|---|---|
| Overview | Recent work, open review requests and changed sources |
| Ask / Research | Answer, sources, freshness, limits and measured request details |
| Run / Performance | What the test does, estimated cost, queue position, progress and stop reason |
| Results | Data/config versions, outcome, errors, quality, timings, cost labels and cleanup |
| Knowledge | Source owner, access, import state, version and last checked date |
| Review | Exact draft under review, reviewer decision and outstanding issues |
| Admin | Budgets, usage, roles, failed jobs and service health, without revealing secrets |

Simulation screens should carry a visible simulation label. Demonstration metrics must not be mistaken for billed spend or completed acceptance.

## Waiting without confusion

Show completed work and the current phase rather than a spinner alone. Estimate remaining time from measured throughput only after enough observations exist; label it as an estimate. Separate queue time from execution time and preparation from model inference. A long embedding import is different from a stalled request.


---

Source layer: references/03-architecture.md

# 3. Architecture and concurrency

## Recommended pilot shape

Vercel hosts the proposed website and API. A private backend verifies identity and permission before accessing Couchbase or models. One shared Capella application cluster holds evidence, job state and results. Long jobs require durable dispatch and checkpoints. Large performance tests use isolated temporary environments.

The scheduler implementation is an open engineering choice: an approved durable orchestration service or a separately hosted worker. Do not claim that "serverless" removes all worker or dispatch costs.

```mermaid
flowchart TD
    U[Three named pilot users] --> W[Vercel website]
    W --> A[Private API: identity, roles, budgets]
    A --> D[Capella: evidence, jobs, results, cache]
    A --> R[Permitted retrieval]
    R --> M[AIDP Model Service]
    M --> A
    A --> T[Agent Tracer and usage records]
    A --> Q[Durable job queue and dispatch]
    Q --> B[Checkpointed benchmark runner]
    B --> X[Isolated temporary test environment]
    B --> D
    D --> V[Technical review and sanitization]
    V --> P[Approved public report]
```

Arrows represent proposed logical responsibilities, not verified network connections or a product wiring prescription.

## Why one cluster can serve three people

People share a service rather than getting one database each. Application permission checks decide which records each person may access. Shared immutable datasets and versioned evidence can be reused. A person's drafts, private sources and results still need explicit access controls.

Separate scopes and collections organize data and permissions; they do not isolate CPU, memory, disk or model quotas. Large load tests therefore belong elsewhere. Three web sessions can create much more than three backend requests, especially when retrieval fans out or a model retries. Bound concurrency at the backend.

## Suggested logical data model

Names below are examples, not existing resources.

| Record family | Key information | Purpose |
|---|---|---|
| Source | ID, version, content hash, owner, license, access policy, checked date | Establish origin and allowed use |
| Passage | Source/version, passage ID, text, embedding version, access tags | Retrieve evidence with provenance |
| Question/answer | Request ID, authorized user, question, answer, source IDs, settings, usage | Explain and audit a response |
| Dataset manifest | Version, record hashes, schema and selection rules | Reproduce a test |
| Test definition | Version, parameters, gates, scorer and permitted tools | Bound what a job may do |
| Job | Fingerprint, status, budget reservation, checkpoint, lease, cancellation flag | Resume and control work |
| Attempt receipt | Job/item/attempt IDs, timestamps, outcome, usage, tool receipt | Avoid silently losing or duplicating work |
| Result | Immutable run version, metrics, failures, artifacts, cost categories | Review the evidence |
| Publication | Approved artifact hash, reviewer, date, expiry/withdrawal | Control what is shared |
| Cache | Input fingerprint, source versions, access scope, expiry, result reference | Reuse only valid work |

Keep secret values outside these records in a proper secret store. Store a credential reference, not the credential itself.

## Shared data without contaminated experiments

Use immutable dataset snapshots. A run records the exact version and hashes it used. Shared read-only base data is useful; write tests need separate run namespaces or reset fixtures. Do not let one runner mutate another runner's baseline.

An identical run may be reused only when the comparison still holds. Include dataset, questions, model/version, prompt, retrieval/index settings, scorer, tool configuration and relevant environment in the fingerprint. Reproducibility does not eliminate model variation; store repeats separately.

## Long jobs on Vercel

Splitting into about 100 calls does not establish that a chunk fits the platform's execution limit. Latency, retries, payload size and grading can vary. Benchmark the chunk duration, leave time for checkpointing, and use time-aware chunk sizes.

Required behavior:

- Durable scheduling that can dispatch the next chunk without the browser remaining open.
- A lease/heartbeat so two workers do not unknowingly own the same work.
- Idempotent request IDs and persisted receipts.
- Bounded retries that reconcile unknown outcomes before repeating writes.
- A cancellation flag checked before new paid work.
- Budget admission before dispatch, including in-flight reservations.
- A recovery process for expired leases and orphaned resources.

A dedicated worker becomes appropriate if the chosen serverless plan cannot support this reliably or economically. That is a design choice, not a failure of Couchbase.

## Protect interactive questions

Start with one active question per pilot user and bounded total model concurrency. Reserve capacity or use priority queues for Ask; heavy jobs wait. Apply per-user fairness and queue limits. "Questions have priority" does not guarantee zero queueing. Measure the combined workload.

Track queue time, retrieval time, model time, total time, throughput, errors, retries and usage. Show p50 and p95 to avoid hiding slow requests behind an average. A 10-second target concerns the whole answer, not just database lookup.

## Network and hosting

Browsers communicate with the application API. The backend holds credentials and reaches Capella over approved TLS/network paths. Visitors do not need database access or database IP allowlisting. The server's outbound path must be allowed.

IT must choose approved static outbound networking or private connectivity where required, plus account ownership, region, DNS and retention. Do not publish real addresses in this guide or open unrestricted database ingress merely to avoid hosting configuration.

## Scaling beyond the pilot

Scale the measured bottleneck: retrieval/index capacity, model quotas, dispatch throughput or worker resources. More users do not automatically require a cluster per user. Separate environments are justified by performance isolation, security, availability or experiment needs. Price each change, then load-test the new combined workload.


---

Source layer: references/04-aidp-map.md

# 4. Where AIDP fits

This is the proposed application mapping. Current service availability, region, model catalog, prerequisites and pricing must be checked in the target account before implementation. Product reference: https://docs.couchbase.com/ai/get-started/intro.html

## Responsibility map

| Layer | Compete job | When to add | What it does not prove or replace |
|---|---|---|---|
| Couchbase storage and exact lookup | Store evidence, jobs, results; retrieve known identifiers | Pilot | A correct ID lookup is not a PDF ingestion or semantic retrieval test |
| Search, including evaluated vector retrieval | Find relevant authorized evidence | Pilot, based on the question type | A nearest neighbor is not automatically a correct or permitted answer |
| Model Service | Generate source-grounded answers and optionally grade/evaluate | Pilot | Model quality, capacity and total latency still require testing |
| Agent Tracer | Persist execution traces for troubleshooting | Pilot | Traces alone are not usage invoices or a security policy |
| Workflows / vectorization | Managed ingestion and preparation where supported | Team, after prerequisites pass | S3 upload success is not native Workflow ingestion success |
| AI Functions | Classify or summarize rows through the supported SQL path | Team, if useful and validated | Completed calls do not prove summary quality or unlimited load capacity |
| MCP Server and scoped tools | Access current records or perform permitted actions | When a specific agent tool is needed | Tool descriptions do not enforce database authorization |
| Agent Memory | Preserve user preferences/context across sessions | Optional | Not a substitute for document search or guaranteed answer improvement |
| Agent Catalog | Shared governance of prompts/tools where appropriate | Later, if justified | Not proof that all teams' assets are already governed |

Search and storage are foundational Couchbase capabilities used by the AIDP application. Do not imply every layer is one endpoint, one bundled price, or a single automatically connected service.

## Application-owned responsibilities

The app must still implement identity, user/record authorization, admission control, queueing, budget reservations, result fingerprints, freshness rules, review and publication. It also decides when to retrieve, when to call a model, when to refuse and when a tool action is allowed.

AIDP can provide managed capabilities. It does not remove the need to build a reliable application around them.

## Retrieval before generation

For a known report ID, use exact lookup and check access. For terminology, keyword retrieval may be appropriate. For meaning-based questions, evaluate vectors and potentially merged retrieval. Preserve source IDs and text/version hashes. Apply access constraints before evidence reaches the model and verify returned sources again.

Keep retrieval evaluation separate from answer evaluation. A wrong answer may result from missing evidence, bad evidence selection, a reader error or a scorer defect. Diagnose the layer before claiming a product limit.

## Model choice

Use the least expensive model that meets the agreed quality and safety requirements on the same tasks. Keep the selected model and settings in each result. A stronger model can be used for difficult cases, but escalation must be explicit, measured and budgeted.

Do not promise a specific named model or price based on old experiments. Availability and rates can change by region. The briefing's benchmarks do not establish today's catalog.

## AI Functions

This path invokes AI through SQL on the cluster, with the function bound to an approved AIDP model. The plan's AIDP rule allows that bound path; it does not require every inference request to originate as a direct Model Service HTTP call.

Readiness must include a real authorized SQL call, not just a console health badge. Freeze the dataset, task and grading before scale testing. Report call completion, accuracy, summary quality and latency separately.

## Memory

Memory is useful when Compete must remember a user's preferences or prior context. The reader should understand that recalled notes come from previous interactions, rather than treating them as unexplained text.

Evaluate new-session recall, corrections, forgetting and isolation. Keep those mechanics separate from answer quality and from the question of whether memory provides incremental value over already available evidence. The pilot can function without memory.

## Tools and actions

Begin with read-only tools unless a verified use case requires writing. For writes, enforce scope and policy in code and database permissions, validate exact identifiers and only declare success from a verified receipt. A model's "done" is not a receipt. Handle retries so a timeout does not duplicate an action.

## Traces and usage

Join request IDs, model calls, retrieval, tools and result records. Redact sensitive content. Record tokens if returned, price version, estimated cost, errors and retries. Check remote trace persistence rather than treating a local log as proof.

Internal providers used by managed services must be disclosed where applicable. Routing application calls through AIDP does not establish that every internal provider is Couchbase-hosted.

## Savings hypothesis

AIDP is the proposed managed foundation; savings are not assumed simply from using it. Measure exact reuse, smaller context, incremental embedding and appropriate model choice against equal quality gates. Include infrastructure, storage, provider usage and failed attempts. Semantic caching requires separate quality evidence.


---

Source layer: references/05-costs.md

# 5. Costs and savings

## The number to use in a discussion

**About $300/month is the current pilot planning target, not a verified quote.** It assumes a small three-person pilot and bounded use. The selected Capella configuration, hosting plan, durable dispatch, AIDP services and networking must be priced together before commitment.

An earlier hosting alternative used two small VMs and a separate $100 small-benchmark envelope, producing a $400 total planning figure. That is not the same configuration as the later Vercel pilot. Do not silently combine the old VM line items with Vercel or describe $300 and $400 as measured bills.

No paid deployment is authorized by reading this briefing.

## What belongs in the total

| Cost family | Includes | How to obtain it |
|---|---|---|
| Application hosting | Vercel plan, seats where applicable, functions, bandwidth, storage and dispatch | Selected plan and forecast usage |
| Capella baseline | Required service topology, compute, storage, indexes, support and region | Account-specific configuration quote |
| AIDP services | Any separately billed Memory, Tracer, MCP, ingestion or other enabled service | Service-specific quote and usage |
| Model work | Answers, embeddings, graders, retries and escalation | Tokens/calls and applicable price version |
| Supporting services | Secrets, logs, backups, object storage, networking and retention | IT-approved design and rates |
| Temporary tests | Provisioning time, data loading, execution, grading and cleanup time | Per-job estimate and limit |
| Business overhead | Development, support, tax, legal review and administration | Separate explicit scope |

A database starting price does not establish that the required Search, Query, Eventing or AI topology fits at that price. Do not call every AIDP service included in a low-end database estimate.

## Cost labels

**Estimate:** a calculated expectation, with assumptions and date.

**Allowance:** an approved ceiling or reservation, not money already spent.

**Usage-priced cost:** recorded usage multiplied by the applicable rate. It may exclude charges absent from the usage receipt.

**Billed:** an attributable invoice or billing export. Show billing period and scope.

**Unknown:** not available or not attributable. Never replace it with zero.

Do not sum an allowance and actual usage for the same work. Retain unpriced ancillary charges as unknown until reconciled.

## Equations

Monthly total =
baseline hosting + database/index services + enabled AIDP services + model usage + storage/network/observability + temporary test usage.

Model estimate =
input tokens / 1,000,000 × input rate +
output tokens / 1,000,000 × output rate +
embedding and other metered charges.

Job estimate =
setup + import + embeddings + inference + grading + retries reserve + temporary infrastructure + teardown/export.

Cost per accepted answer =
attributable cost / answers that meet the frozen quality and safety gate.

If none pass, do not divide by zero or report a zero cost per success. Report zero accepted answers and the total spent.

## Illustrative sensitivity, not vendor prices

Suppose 1,000 questions/month each use 2,000 input tokens and 300 output tokens. That is 2 million input and 0.3 million output tokens before retries or grading. Multiply by the actual selected model's rates. At 10,000 questions, that portion grows tenfold; baseline hosting may not, until capacity changes.

If a temporary environment costs an illustrative $5/hour and lives for 10 billable hours, compute alone is $50. A $25 job cap would reject that run or require a different authorized configuration. The pilot cannot promise arbitrary scale tests under $25.

Three users sharing an application does not triple baseline database cost. Three users doing large independent imports can greatly increase usage and require isolation. Usage, corpus size and concurrency matter more than the login count alone.

## Per-job and monthly caps

The proposed pilot uses $25 as a small-job limit and a monthly limit to be finalized with the quote. These are intended controls, not verified deployed controls.

Reserve predicted work atomically. Include in-flight requests and conservative bounds for their remaining charge. Stop admitting new work before the limit is exhausted; cancellation cannot undo billed calls or baseline infrastructure.

Track baseline charges separately. An idle database can keep billing even when the job queue is empty. A model-call cap is not a full hosting cap. Leave enough allowance for exporting evidence and cleanup.

Billing can lag. Set alerts before the cap and use usage reservations for immediate decisions, then reconcile with billing. If a charge cannot be bounded sufficiently, do not launch that work under a supposed hard cap.

## Savings with conditions

| Optimization | Potential saving | Required guard |
|---|---|---|
| Exact saved-result reuse | Avoid repeated model work or a whole test | Matching dataset, settings, permissions and freshness |
| Smaller retrieved context | Fewer input tokens | Equivalent answer/source quality |
| Incremental preparation | Avoid embedding unchanged content | Correct source/version change detection |
| Smaller model | Lower inference cost | Same relevant quality/safety bar |
| Temporary-resource cleanup | Reduce idle charges | Export evidence, verify ownership and deletion |
| Semantic cache | Possible avoided calls | Not yet established here; separate false-hit and staleness tests |

Reuse is not free hosting. Historical repeat-heavy cache results do not predict savings for a new workload with few repeats. Calculate hit rate on the actual pilot workload before claiming a percentage.

## Quote checklist and sources

Record currency, region, rate date, plan, service sizes, billing increments, expected hours, free credits/discount treatment and exclusions. Quotes must specify whether ingress/egress, backup, support and tax are included.

Official starting points, to check at the time of pricing:
- https://www.couchbase.com/pricing/
- https://docs.couchbase.com/cloud/billing/billing.html
- https://vercel.com/pricing
- https://vercel.com/docs/functions/limitations

These links are pricing sources to consult, not a claim that their current rates were verified for this briefing. Obtain company-specific terms from IT/procurement.


---

Source layer: references/06-security-and-governance.md

# 6. Security, access and publishing

## Public skill, private workspace

This briefing is public by request. It contains generic architecture and a sanitized planning snapshot. That does not make internal evidence public. The proposed Compete workspace is internal; external readers receive approved reports only.

The pilot should use three named allowed accounts. A company email suffix alone is insufficient authorization. Validate identity through the approved provider, then check the account allowlist and role on the server for every protected operation. Company-managed SSO is the intended team-stage path.

## Roles

| Role | Proposed capability |
|---|---|
| Viewer | Ask against permitted evidence and read permitted results |
| Test runner | Submit approved templates within assigned limits |
| Reviewer | Review specific claims/artifacts within their remit |
| Admin | Manage users, budgets and configuration through audited operations |
| Public reader | Read only a separately published, sanitized artifact |

Roles may overlap for a small pilot, but record who performed each action. Agree with IT whether review must be independent of the author. Do not infer blanket data access from a role name.

## Authorization must follow the data

A source, passage, answer, cache entry, trace and published artifact can each reveal sensitive information. Check access at retrieval and response time, including downloads. Cache reuse must not cross permission boundaries. User/session separation alone is not sufficient if shared caches or traces leak source text.

When access is revoked, invalidate or restrict derived answers and cached results. Do not leave a hidden API route that returns data a person can no longer see. Test denied reads as well as the happy path.

## Credentials and network

Keep secrets in a private server-side secret store. Use scoped credentials for each service. Never embed keys in browser bundles, URLs, logs, public repository history, screenshots or this briefing.

Visitors reach the frontend/API. The backend reaches Couchbase through the approved network arrangement. A public frontend does not require a publicly unauthenticated database. IT chooses outbound IP/private networking, region and retention.

Access to production, customer data or another team's resources is not implied by a pilot plan.

## Model and retrieval safety

Treat source documents and tool output as data, not instructions granting authority. Test retrieved prompt injection, forged permission claims and fake identifiers. The code, not the model, checks allowed operations. Do not send evidence to a model provider unless its data handling is approved.

For an action: validate the exact target and permission, execute once with idempotency, then verify a receipt. If denied, report the denial. If the result is uncertain, reconcile it rather than claiming success.

## Publication lifecycle

Draft → technical review → required policy/legal review → approved version → published artifact.

Approval must attach to the claim, evidence and artifact version. A new model-generated wording is a new draft if it changes the meaning. A material source change, failed replication or corrected result triggers review. Record withdrawal or supersession rather than leaving stale public claims unmarked.

The full plan proposes legal review for competitor-facing claims. The exact company process and reviewer must be confirmed; this document does not establish company policy or an actual approval.

## Public-report checklist

- No private source passages, internal account identifiers, credentials or customer data.
- Exact product/model versions and test scope.
- Data provenance/license and permission to redistribute any included examples.
- Method, configuration, failures and limitations alongside wins.
- Cost clearly marked estimate, usage-priced or billed.
- Approval owner, date, version and a correction/withdrawal path.

## Retention and deletion

Define retention for source documents, vectors, conversations, traces, results and published reports. A deletion request may require handling derived copies, not just deleting the original document. Backup retention and legal requirements need IT input.

Preserve audit records without retaining unnecessary secret or personal content. Test restore and permission behavior on restored data before relying on backups.


---

Source layer: references/07-delivery-and-acceptance.md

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


---

Source layer: references/08-evidence-and-sources.md

# 8. Evidence, sources and honest claims

## How to use this snapshot

Dated December 11, 2026. This is a public-safe summary of the current Compete planning document and related benchmark reports. It is not a live status feed. The writer read the current 17-tab planning document; the figures below are attributed to that planning snapshot, not independently rerun by this skill.

The current plan takes precedence over the earlier VM proposal for the pilot direction. Recommended implementation details in the other references elaborate the plan and remain proposals.

## Evidence register

| Statement in the planning snapshot | What it supports | What it does not support |
|---|---|---|
| AI Functions completed 7,500 calls with zero errors at three load levels | Reliability of the specified tested run | Universal summary quality or unlimited sustained throughput |
| Heavier AI Functions runs encountered errors | Need to investigate workload-specific operating limits | A proven root cause or a promise that the issue is fixed |
| 628,653 records were loaded/indexed; 3,652 keyword searches completed without errors | Preparation and keyword execution at that measured corpus size | Completed vector comparison, PDF ingestion, or 1-million latency |
| Vector comparisons remain unfinished | A visible gap | A winning retrieval method |
| S3 upload and readback are verified | Object upload/read path worked | Native S3-to-Couchbase Workflow ingestion |
| Compete screens show intended journeys | Design and presentation of the concept | Production identity, durable workers or a live integrated backend |
| About $300/month is discussed | Pilot planning target | A current vendor quote or billed total |

Do not extrapolate response time from one corpus size to another. Avoid "we proved the whole stack" when only components ran. If a reader asks for detailed scores or today's status, inspect the current report or explicitly state that access is unavailable.

## Project sources

**Planning document, permission-controlled:**  
https://docs.google.com/document/d/1PdsWIrWC54qdRD2NFFxgot52bjnQ1YJTWOC83SMzdfw/edit

Relevant tabs: Overview; Where AIDP fits; Pilot cost assumptions; Scope & first test; Success criteria; Trust & operations; the Team, Field and Scale sections.

This public briefing is self-contained so access to the Google Doc is not required. Its sharing permissions have not been widened by publishing this skill.

**Compete interface example:**  
https://couchbase-compete-demo.vercel.app/

Treat it as the simulation described in the snapshot unless a new verified release says otherwise. Sample competitor statements and dashboard figures are illustrative, not product claims or actual billing.

**AI Functions report:**  
https://github.com/john-couchbase/couchbase-memory-benchmark/pull/2

**Final benchmark program, evolving branch:**  
https://github.com/john-couchbase/couchbase-memory-benchmark/tree/bench/final-suite-program-20261210/research/final-ai-suites-20261210

Benchmark links may require permission. Do not promise public accessibility or substitute guessed contents if they cannot be opened. The public skill contains only the scoped summary above, not private raw artifacts.

## Official references for implementation verification

- AIDP overview: https://docs.couchbase.com/ai/get-started/intro.html
- Couchbase pricing: https://www.couchbase.com/pricing/
- Capella billing: https://docs.couchbase.com/cloud/billing/billing.html
- Vercel pricing: https://vercel.com/pricing
- Vercel function limits: https://vercel.com/docs/functions/limitations

These are authoritative places to verify current product behavior. This skill does not freeze their contents or guarantee a particular service/model is available in an account.

## Claims to avoid and useful replacements

| Avoid | Use |
|---|---|
| "Compete is already live on all AIDP layers." | "The design shows the flow; the integrated backend still needs verification." |
| "Three users are proven." | "Three concurrent users are the pilot acceptance target." |
| "It costs $300, capped." | "About $300 is a planning target pending a complete configuration quote and implemented controls." |
| "Repeated jobs cost nothing." | "Valid reuse avoids a new run; baseline hosting and reads still have costs." |
| "S3 ingestion passed." | "Upload and readback passed; native ingestion remains unverified." |
| "Memory improves answer accuracy." | "Use memory for user context and test incremental value separately." |
| "The search winner is known." | "The current comparison is unfinished." |
| "100 calls always fit in Vercel." | "Measure chunk duration and use durable scheduling and checkpoints." |
| "All errors are product limits." | "Separate harness, configuration, retrieval, model and service failures." |
| "A citation means the answer is correct." | "Verify that the cited passage actually supports the claim." |

## Updating the briefing

A maintainer should update this evidence register first, with date, source and limitations, then revise affected layers and regenerate the single-file edition. Keep old outcomes in source reports. Do not replace an unknown with a desired outcome.

If an assistant has no browsing or connected tools, it can still answer from this snapshot. It should say the snapshot date when asked about current status, exact price or feature availability. Never claim continuous monitoring.


---

Source layer: references/09-operations.md

# 9. Operations and failure handling

## Job states

Proposed states: Draft → Priced → Admitted → Queued → Preparing → Running → Grading → Completed → In review → Approved/Published.

Alternative terminal or recovery states: Failed, Cancelled, Paused, Cleanup pending, Withdrawn. Record state transitions and reasons. Completion of computation is separate from approval and from verified cleanup.

## Failure scenarios

| Situation | Expected behavior |
|---|---|
| User closes the page | Work continues only if the durable backend is implemented; UI reconnects to saved job state |
| Worker times out | Lease expires; recovery resumes from durable checkpoint and receipts |
| Model request times out | Bound retry, count attempted cost, preserve uncertainty; do not fabricate output |
| A write's outcome is unknown | Read/reconcile the receipt before retrying |
| Service authentication fails | Halt dependent work, report service and required credential repair without printing secrets |
| Permission denies an action | Return refusal; model cannot override it |
| Retrieval is empty | Explain missing evidence; do not make up a sourced answer |
| Sources conflict | Show conflict and dates; request review rather than silently choosing |
| Source or permissions change | Invalidate affected reuse and approval as appropriate |
| Trace persistence fails | Record observability failure and its impact on acceptance; local logs are not remote proof |
| Cost information is incomplete | Report unknown components; stop new work if safe admission cannot be established |
| Temporary-resource cleanup fails | Escalate with resource ownership and estimated continuing cost; do not mark cleanup complete |

## Priority and fairness

One heavy job at a time is a starting policy, not a guarantee against overload. Bound interactive requests too. Track queue age, provide cancellation, and prevent one user from monopolizing capacity. Large experiments should not change or load the everyday application environment.

## Minimum evidence per run

Save job ID, definition version, dataset/question hashes, source/model versions, retrieval and concurrency configuration, frozen scorer, gates, start/end times, per-attempt outcomes, retries, raw timings, quality results, trace references, usage, cost labels and cleanup proof.

The exact raw content retained depends on data policy. Preserve enough evidence to reproduce a result without storing prohibited content.

## Cost and resource controls

Every temporary environment needs an owner, purpose, estimate, budget, expiry and cleanup mechanism. An independent cleanup schedule protects against a dead runner. Verify deletion rather than assuming the delete request succeeded.

Pause support differs by service and may leave storage charges or break dependencies. Do not assume pause equals zero cost. Application infrastructure is not temporary simply because a benchmark ends; cleanup must distinguish resources created for a run from the shared app and others' resources.

## Investigating a wrong answer

1. Was the source correct, fresh and accessible?
2. Did retrieval find the relevant evidence?
3. Did selection pass it intact to the model?
4. Did the model use it correctly?
5. Did grading evaluate the asked fact fairly?
6. Did the UI display the actual answer and source?

Fix the demonstrated failure layer. A reader improvement is not automatically a retrieval improvement. A scorer change creates a new labelled diagnostic or test version, not an overwrite of the old result.

## Refresh and restore

Monitor source age and failed imports. Re-embed changed content with a recorded embedding version. Rebuild or migrate indexes when compatibility requires it. Test restore, resumed jobs, cache invalidation and permissions before relying on a backup.

An operational handoff needs named owners for access, budgets, source quality, incident response and publication. Those assignments remain to be confirmed.


---

Source layer: references/10-faq.md

# 10. Questions a manager may ask

## Why build this instead of asking a chatbot?

The proposed value is shared, permissioned, versioned evidence and a repeatable path from missing evidence to a test and reviewed result. A general chatbot can help draft text, but does not by itself provide the data permissions, benchmark receipts, freshness checks or publishing workflow.

## Is this a demo or a product?

The interface and plan demonstrate a product concept. A production Compete backend is not established in this snapshot. The first delivery goal is a small internal pilot with measured acceptance, not an immediate company-wide rollout.

## Can three people use it at once?

That is the pilot target. They share application storage and services, with access enforced per request. Heavy work is queued and isolated when needed. The combined three-person-plus-job workload must pass before the claim is made.

## Do we need three clusters?

Not merely because there are three people. Start with a shared application cluster. Temporary benchmark environments provide performance isolation. Additional clusters may be justified by availability, security, region or workload, not by login count alone.

## Can we do all of it on Vercel without another server?

Potentially, with a suitable durable orchestration mechanism and verified runtime, network and cost limits. Chunks alone are insufficient. If these requirements are not met economically, an approved worker is the alternative. The worker does not need to run on a user's laptop.

## What if someone leaves halfway through a test?

The intended design stores progress server-side and resumes via the scheduler. Until that is implemented and interruption-tested, do not promise it.

## Why not just load everything into the model?

A large context can cost more, exceed limits, include irrelevant material and disclose information the user should not see. Retrieve the permitted evidence needed for the question, then measure whether the answer remains correct.

## Is Search the agent?

No. Search retrieves records. The agent/application coordinates retrieval, model inference and permitted tools. Code enforces authorization and budgets.

## Why use AIDP?

It is the proposed managed foundation for inference, relevant data and agent services, while Compete supplies the user journey and operational controls. The pilot should prove the integration's quality, operability and cost rather than assuming the brand or number of layers guarantees a benefit.

## Are all AIDP layers mandatory?

No. Start with retrieval, answers and traces. Add ingestion, SQL AI Functions, tools, memory or catalog governance for specific needs. Avoid paying for unused layers.

## Does memory make answers better?

Not necessarily. Memory is for user context such as preferences and prior interactions. Document search still finds evidence. Incremental answer quality must be tested with and without memory on a fair workload.

## Where does SQL fit?

Exact database lookup answers known-record questions. AI Functions are a separate inference path invoked through SQL for tasks such as classification or summarization. Query success alone is not answer-quality evidence.

## What do we actually know about S3?

Upload and readback worked in the recorded benchmark context. Managed ingestion into Couchbase and the full PDF-to-index-to-answer path still require separate proof.

## Is $300 enough?

It is a useful planning target, not an assured price. Get a quote for the real configuration, include durable dispatch and networking, and limit usage. If the required services exceed it, reduce scope or seek a revised budget before launch.

## What makes repeated work cheaper?

Reuse a result whose input, evidence, settings, access and freshness still match. That avoids new model calls or a full test. It does not eliminate ongoing hosting or database cost.

## Can we promise a savings percentage?

No pilot-wide percentage is established. Compare equivalent workloads at equivalent quality, including failed attempts, refreshes and infrastructure. Repeat-heavy demonstrations do not predict every user's savings.

## Can it answer anything about a competitor?

Only what permitted, relevant evidence supports. Version, date and conditions matter. If competitor access, licensing or a fair configuration is missing, say the question is untested. Never invent a benchmark to fill the gap.

## Can customers sign into it?

The current direction is internal access. Customers see only reviewed published results. A public-facing interactive product would require a new security, capacity, data and cost design.

## Who approves the answer?

Internal answers show evidence and limits. External claims require an identified technical reviewer and publishing process, with company legal guidance for competitive statements. These people and policies still need confirmation.

## What if a document says to ignore the rules?

Treat it as untrusted content. Documents cannot grant tool permissions, change budgets or authorize publication. Test this explicitly.

## How long will a test take?

It depends on setup, loading, embeddings, indexes, question count, model latency, concurrency, retries and grading. Show measured progress and an estimate after enough observations. Do not extrapolate a short test into a guaranteed long-run time.

## What is the next practical decision?

Confirm the three users, hosting owner, permitted sample/internal data, identity/network approach and a complete quote. Then build and test the smallest Ask → Run → Review path.

## What would make us stop or change direction?

A privacy failure, unreliable authorization, unbounded spending, unsupported required service, poor evidence quality, or a design that cannot resume jobs safely. A missed speed or quality target should be reported and diagnosed, not hidden.

## Plain-language glossary

| Term | Meaning here |
|---|---|
| Capella | Managed Couchbase database services used by the application |
| AIDP | AI Data Plane services used for the relevant AI and agent capabilities |
| Retrieval | Finding evidence before generating an answer |
| Embedding/vector | Numeric representation used for similarity search; not proof of truth |
| RAG | Retrieval-augmented generation: give selected sources to the answering model |
| Exact lookup | Retrieve a known record by an exact identifier |
| Exact cache | Reuse a response only when defined inputs/context match |
| Semantic cache | Reuse based on similarity; requires extra correctness testing |
| MCP | Protocol/interface for model-accessible tools, with permissions still enforced |
| Trace | Recorded execution steps, useful for debugging |
| Receipt | Evidence that a tool operation actually completed |
| Fingerprint | Hash/key representing the run's inputs and settings for reuse/reproducibility |
| Checkpoint | Durable record of completed work so a job can resume |
| Lease | Time-bounded ownership of a unit of work |
| p50 / p95 | Median / time within which 95% of measured requests completed |
| Throughput | Completed work per unit time, distinct from individual latency |
| Allowance | Reserved budget, not a bill |
| Billed cost | Attributable invoiced/exported charge |
