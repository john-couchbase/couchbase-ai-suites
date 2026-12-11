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
