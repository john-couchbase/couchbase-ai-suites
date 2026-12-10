---
name: couchbase-cache
description: Evaluate scoped exact-answer or evidence caching without overstating semantic-cache safety.
---

# Cache repeated requests

Start with exact scoped repeats. Key on tenant/user, corpus and source revision, model, prompt/policy and relevant settings. A changed authorization, revision or policy must miss. Define invalidation and deletion as well as TTL.

An evidence-packet cache skips retrieval but still calls the reader. An answer cache reuses the answer and may preserve a previous mistake. Measure actual repeat rate, lookup costs, model usage, misses, stale answers and cross-user behavior.

Semantic similarity is only a candidate, not proof the question means the same thing. Negation, dates, versions and action changes matter. Keep semantic reuse off unless its applicability and quality checks pass on the target workload. A verifier's failure or malformed answer must miss. No general semantic-cache safety claim is provided by this guide.

Use [Search](../couchbase-search-cache/SKILL.md) for evidence and [Billing](../couchbase-billing/SKILL.md) for honest cost reporting.
