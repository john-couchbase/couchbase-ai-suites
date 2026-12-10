---
name: couchbase-cache
description: Evaluate scoped exact-answer or evidence caching without overstating semantic-cache safety.
---

# Cache repeated requests

Start with exact scoped repeats. Key on tenant/user, corpus and source revision, model, prompt/policy and relevant settings. A changed authorization, revision or policy must miss. Define invalidation and deletion as well as TTL.

An evidence-packet cache skips retrieval but still calls the reader. An answer cache reuses the answer and may preserve a previous mistake. Measure actual repeat rate, lookup costs, model usage, misses, stale answers and cross-user behavior.

Semantic similarity is only a candidate, not proof the question means the same thing. Negation, dates, versions and action changes matter. Keep semantic reuse off unless its applicability and quality checks pass on the target workload. A verifier's failure or malformed answer must miss. No general semantic-cache safety claim is provided by this guide.

Use [Search](../couchbase-search-cache/SKILL.md) for evidence and [Billing](../couchbase-billing/SKILL.md) for honest cost reporting.

## Guided comparison

Establish uncached quality first. Freeze the repeat rate and reference answers, then test the same requests with an exact cache keyed by identity, source revision and policy/model revision. Include a changed source, a forget request, a different user and an expired entry. Each must invalidate or miss as designed. Report saved model calls and costs at that workload's observed repeat rate. Do not advertise a two-thirds-repeat saving as a saving on novel traffic. Persist any required invalidation before returning to the application journey.
