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
