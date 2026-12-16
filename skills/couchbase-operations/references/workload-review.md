# Plan a workload test

## First, identify the operation

If the goal is unclear, ask **“What should each system do for one request, and what will you measure?”** Use the systems, workload and constraints the user describes. Ask only the next missing question. A product name alone cannot tell you which operation to test.

For a memory versus vector comparison, explain that vector retrieval finds nearby items, while Agent Memory stores, updates and recalls facts across sessions. A memory service may use retrieval internally. Ask whether the user wants search performance, memory behavior or both. For both, write two plans with separate results.

| User's goal | Continue with | Compare |
|---|---|---|
| Find similar documents or items | [Search](../../couchbase-search-cache/SKILL.md) | Retrieval time and throughput at matched recall |
| Remember or correct a fact | [Agent Memory comparison](../../couchbase-agent-memory/references/compare-memory.md) | Write, recall in a new session, correction, deletion and isolation between users |
| Find exact terms or combine methods | [Search](../../couchbase-search-cache/SKILL.md) | Relevance for the same judged queries, filters and ranking rules |
| Fetch a record or run SQL | Confirm the lookup or query plan | Correctness, throughput and tail latency at the same selectivity and durability |
| Assess a complete answer or workflow | [Evaluation](../../couchbase-evaluation/SKILL.md) | End-to-end correctness and latency, broken down by step |

Keep the selected operation and use that specialist for its configuration and checks. Keep the existing benchmark harness when possible. Use AIDP components only where the workload calls for them. For planning alone, stop after the review. For testing, follow the stages below. Answer follow-ups in place and resume at the last verified step.

For a memory comparison, identify the service or application on each side. Use the memory specialist's test and receipt checker. Retrieval hit rates cannot establish memory quality. If the user is deciding whether to add memory, compare the same application with and without it on tasks that require prior context.

## Ask about scale before sizing

- **How much data?** Separate source records, chunks, vectors, users and requests. Ask about record size, vectors per record, dimensions and representation where relevant.
- **How much traffic?** Get the read/write mix, update rate, peak concurrent clients and requests per second. Separate total requests from a sustained rate.
- **What counts as success?** Agree on the quality floor, throughput, latency percentile, error ceiling, availability and budget together.

Leave unspecified node counts, hardware tiers and performance projections open. Consult [Capella sizing guidance](https://docs.couchbase.com/cloud/clusters/sizing.html) and the user's actual configuration. A single-node test describes that configuration only. Ask for a representative pilot or a sizing review before projecting capacity beyond [what we tested](tested-scope.md).

## Start offline

1. **Check the setup first.** Use the [worksheet](#offline-worksheet) or equivalent configuration evidence. Check the operation, input shape, compatible index and query settings, and matching controls below. If something essential is missing, ask for that one detail. Avoid provisioning resources or building the full index for this check.
2. **Test a small representative sample.** Agree on the quality target in advance. Freeze known answers and include an easy case and a likely failure case. Reuse local results from the same configuration or run the existing harness locally with saved inputs. For retrieval use the [sample check](#score-a-retrieval-sample). For memory use the [memory sample](../../couchbase-agent-memory/references/compare-memory.md). For other tasks use the specialist's correctness checks. For hosted-only services without saved receipts, check local adapter wiring with synthetic fixtures. A wiring pass permits proposing a diagnostic only. The first authorized live cycle must verify actual behavior before load testing. If no sample can be tested, say what is missing. Estimates, generated examples and past suite results cannot pass this step.
3. **Decide.** Report observed quality against the target, errors, missing cases and elapsed time. Stop on a mismatch, missing evidence, failed request or missed target. Preserve the result and explain the smallest change to try. If the checks pass, propose the live check. Local timing cannot predict hosted latency.

## Check online before adding load

- **Set the limits.** Confirm the authorized destination, data, allowed changes, request count, concurrency, rate, timeout, elapsed time and spending cap. Include setup, warm-up, any model calls and cleanup. Reuse approval already covering this scope. Otherwise ask before connecting or spending. If the host lacks tools or access, give the exact next step and wait for evidence.
- **Keep it quick.** For an existing, ready test deployment without user-specified limits, propose one client, at most one request per second and a shared ceiling of 10 requests or 60 seconds across all systems, whichever comes first. Count warm-up, probes, retries and fan-out. Use lower limits where needed. This is a proposed sanity check only. If the work will not fit, stop and explain what needs a larger window.
- **One known request.** Verify [readiness](../../couchbase-readiness/SKILL.md) and the intended dataset and index. Send one known request per approved system, serially, with retries disabled. Use a read-only query for retrieval. Check the expected result and timing. Stop immediately on error, timeout, wrong answer, unexpected side effects or a reached limit.
- **Short pilot.** Only after that check passes, warm up within the cap and run a small matched sample at low concurrency. Reuse the frozen inputs. Watch quality, latency, throughput, failures, resource pressure and [cost](../../couchbase-billing/SKILL.md). Stop at the first limit or sign of overload. Do not retry, increase traffic or change a shared deployment to rescue a failed run.
- **Review before scale.** Show actuals beside agreed targets and mark uncertain numbers, especially percentiles from tiny samples. If blocked, suggest one configuration change and explain why. For example, low recall calls for checking the metric, filters and index settings before adding nodes. For high cost, test one cheaper setting at the same quality. Preserve the baseline and verify savings on a matched rerun. If checks pass, propose a staged ramp to the target load within separately authorized scope. Apply the stop conditions at each step. Never jump straight to full scale or claim production capacity from a pilot.

Keep the update short. Give the stage, observed result against target, and the next action. If the user asks for help, explain that step and offer to perform it within their permissions.

## Checklist for a fair comparison

- [ ] Define the same operation, start and stop times for each system. Time indexing, embedding, retrieval, model generation and full application requests separately.
- [ ] Freeze the same authorized corpus and query set. For vector search reuse identical document and query embeddings, preprocessing, dimensions, metric, filters and top K. Record hashes and ground truth. Keep tuning queries separate from scored queries.
- [ ] Pick the comparison basis in advance, such as equal cost, equal resources or equal service targets. Match regions, client placement, durability and availability requirements. Record differences and client bottlenecks.
- [ ] For a distributed Search Service test, run Search on dedicated nodes in its own service group. If unavailable, disclose co-location as a constraint. For SQL++ vector indexes, verify the plan and document Index and Query placement instead. See [service groups](https://docs.couchbase.com/cloud/clusters/databases.html) and [vector index guidance](https://docs.couchbase.com/cloud/vector-index/vector-index-best-practices.html).
- [ ] Record both configurations before testing. Include versions, nodes and services, CPU, RAM, storage, I/O, replicas, index definitions, build options, quantization, query parameters, client versions, concurrency, timeouts, retries and cache state. Keep sanitized settings and defaults with each run.
- [ ] Check [readiness](../../couchbase-readiness/SKILL.md). Verify the indexed count and known results. Warm up each system with the same policy and exclude warm-up from measurements. Report cold runs separately. Repeat steady runs and vary one factor at a time.
- [ ] Compare speed at equal accuracy. For vector search, measure recall at K against exact neighbors. Agree on a tolerance first, then compare throughput and p50/p95/p99 latency only at matched recall. If the ranges do not overlap, report separate curves and withhold a winner. For other tasks match the appropriate correctness measure.
- [ ] Keep timeouts and errors in the denominator. Record build time, saturation, cost and run-to-run variation. Stop at the authorized limits. Use the [evaluation protocol](../../couchbase-evaluation/references/protocol.md) for scoring.

## Offline worksheet

Copy [workload.json](../assets/workload.json) outside Git for each setup. Leave unknowns null. Use positive numeric values and integer counts. Supported operation labels include `vector_search`, `agent_memory`, `hybrid_search`, `text_search`, `sql` and `key_value`. Record observed `recall_at_k` as a fraction from 0 to 1 only after measurement. Put the intended threshold in `quality_goal`. Use `settings_id` to identify the complete sanitized configuration. Use shared aliases for the same corpus, query set and embeddings. Use short descriptions for other fields. Keep credentials, raw records and private URLs out of the worksheet.

From the operations skill folder run the [local checker](../scripts/review_workload.py) with the target and optionally a baseline.

```sh
python3 scripts/review_workload.py /path/to/target.json --baseline /path/to/measured.json
```

For fixed-width vectors enter bits per component, such as 32 for Float32. Leave this null for variable-length encodings. The estimate rounds each vector up to whole bytes. Account separately for documents, metadata, index overhead, copies and build space. Avoid counting embedded fields twice. The checker cannot verify evidence, provision infrastructure or certify capacity.

For `agent_memory`, use `users`, `sessions_per_user`, `facts_per_user`, `memory_mode` (native or assisted), `session_scope`, `retention_policy` and `correction_policy`. Use `query_set_id` for the frozen conversation sequence. Record the same operation mix and session reset procedure. Use the memory receipt checker for measured outcomes.

## Score a retrieval sample

Use local aliases only. Save the frozen plan and observed results outside Git. Run the [sample checker](../scripts/check_sample.py) from this skill's folder. The values below are a format example only. Use the user's threshold and actual results.

`plan.json`

```json
{"sample_id":"sample-A","metric":"recall_at_k","k":2,"minimum":0.9,"expected":{"q1":["a","b"],"q2":["c","d"]}}
```

`results.json`

```json
{"sample_id":"sample-A","settings_id":"config-A","results":{"q1":["a","b"],"q2":["c","e"]}}
```

```sh
python3 scripts/check_sample.py /path/to/plan.json /path/to/results.json
```

This example stops at 75% recall against a 90% target. For `recall_at_k`, supply the exact K nearest IDs per query. For `hit_at_k`, supply accepted passage IDs and count a hit if any appears in the first K. Keep those metrics separate. Use ranked distinct IDs, an empty list for no matches and null for a failed request. Missing and failed queries score zero and block progression. Score each configuration separately and check its evidence against the frozen inputs.

The command only reads files. Exit 0 means the sample met its quality target, 1 means hold and 2 means fix the inputs. Check all other limits and authorization separately. Never chain a live command to the exit code.

## Return the decision

Summarize the operation and proposed test, measured evidence and its limits, any comparison blockers, then the next question or smallest useful pilot. Label estimates separately from measurements. If the user only needs a plan, stop there.
