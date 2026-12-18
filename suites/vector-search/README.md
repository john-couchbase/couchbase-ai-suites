# Couchbase Vector Search

Choose an index, set it up in Capella or Couchbase Server, and check your first search. Start with a [Search Explorer](https://couchbase-search-explorer.vercel.app/) plan or a question your users would ask.

**[Install once](../../README.md#install-once)** for Couchbase Setup, Vector Search and Build with AIDP. All three suites share 18 skills and one starting point.

## Start with your plan

In a new chat with your coding assistant, paste this prompt and any non-sensitive details from your plan.

> Use Couchbase AI to help me set up vector search. Start with my Search Explorer plan if I have one. Ask what someone would search for and what must come back. Explain which index fits and why. Offer to walk me through setup or do it with my approval. Test an expected match, an excluded result and a query with no matches.

**[Start the Vector Search suite](../../skills/couchbase-vector-search-suite/SKILL.md)** through [Couchbase AI](../../skills/couchbase-ai/SKILL.md). The assistant can use the following skills as needed.

| Layer | Purpose |
|---|---|
| [Vector Search router](../../skills/couchbase-vector-search-suite/SKILL.md) | Start from a question, plan or error and resume where you left off. |
| [Vector Search specialist](../../skills/couchbase-vector-search/SKILL.md) | Work through a recommendation, guided setup or authorized test. |
| [Index selection](../../skills/couchbase-vector-search/references/choices.md) | Check the workload, required filters, model, dimensions and metric. |
| [Connection and access](../../skills/couchbase-connection/SKILL.md) | Check the target, network and credentials for the selected setup. |
| [Bring your data](../../skills/couchbase-bring-your-data/SKILL.md) | Inspect a sample and map the fields you want to search. |
| [Model Service](../../skills/couchbase-model-services/SKILL.md) | Generate embeddings if you choose a Couchbase model. You can reuse your own embeddings. |
| [Index setup and first query](../../skills/couchbase-vector-search/references/setup.md) | Create or reuse the index and verify the results. |
| [Evaluation](../../skills/couchbase-evaluation/SKILL.md) | Check retrieval quality on labeled examples. |
| [Workload review](../../skills/couchbase-operations/references/workload-review.md) | Plan a bounded performance test when needed. |

## Example

> Use Couchbase AI to help me choose an index. When someone asks “How do I blur my background?”, they should only see instructions for their device. We have a million articles and just 400 apply. We already generate embeddings. Can you help me set this up in Capella?

**What the assistant should say**

> I'd test a [Composite Vector Index](https://docs.couchbase.com/cloud/vector-index/composite-vector-index.html). Your device filter can narrow a million articles to 400 before similarity search runs. That keeps laptop instructions out of a phone search. Are you using the Capella console or connecting from your app?

If you’re already connected, the next check is whether the stored vectors and your query use the same model, dimensions and metric. If you need access, the assistant guides you through the relevant [connection steps](../../skills/couchbase-vector-search/references/setup.md). Keep secrets in your own secure store.

**What a successful test looks like**

Search for the original question from a phone. Check for an expected phone article and verify that a similar laptop article stays out. Repeat with a device that has no eligible articles. Save the result and the next step, even if the test fails.

## When the answer changes

| Requirement | First option to check |
|---|---|
| Fetch a known document ID | Key-value lookup |
| Recommend similar articles across the collection | Hyperscale Vector Index |
| Restrict candidates by device before scoring | Composite Vector Index |
| Require text or a geographic boundary with similarity | Search Vector Index with an appropriate prefilter |

These are starting points from the [Couchbase index guide](https://docs.couchbase.com/cloud/vector-index/use-vector-indexes.html). Verify the target deployment and feature support. [See how the skill decides](../../skills/couchbase-vector-search/references/choices.md).

## Try the example offline

From the repository root, run the following with Python 3.

```sh
python3 skills/couchbase-vector-search/scripts/advise.py \
  --need similar --filter first --documents 1000000 --eligible 400 \
  --target capella --access sdk --embeddings supplied
```

This prints a suggested path and setup checks. The helper makes no network requests and reads no credentials. A live search requires a separate, authorized connection.

Need a connection? Start with [Couchbase Setup](../couchbase-setup/README.md). Building an AI app around your results? Continue with [Build with AIDP](../aidp-with-your-data/README.md).

[Installation and limits](../../README.md#install-once)
