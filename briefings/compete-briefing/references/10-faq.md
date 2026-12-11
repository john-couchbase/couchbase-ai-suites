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
