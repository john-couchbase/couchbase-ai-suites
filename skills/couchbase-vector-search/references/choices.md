# From a search example to an index

Use the matching official [Capella index guide](https://docs.couchbase.com/cloud/vector-index/use-vector-indexes.html) or [Server index guide](https://docs.couchbase.com/server/current/vector-index/use-vector-indexes.html). Check the docs for the user's **actual version** before proposing a configuration. Link the page that justifies the choice in the reply. Identify any workload assumption separately. Fall back to a conditional suggestion if the current docs cannot be checked.

## Read the intent

- **Exact document ID** — Retrieve the document by key. For a structured field such as a SKU, use scalar equality with the appropriate index. Preserve case, punctuation and leading zeros. A relevant code inside prose may call for full-text search.
- **Similar meaning** — Start with compatible dense embeddings when a relevant item might share no words with the query. For existing vectors, confirm the producing model and revision, dimension, distance metric, normalization and query versus passage encoders. A compatible query embedding suffices if another system supplies it. For new embeddings, choose a model that covers the user's language and input type. Compare on their examples before picking a winner. Keep exact identifiers and filter values in their own fields.
- **Learned sparse vectors** — Confirm the representation and scoring method. A learned sparse embedding, a full-text term index and an ordinary dense vector field have different contracts. Preserve the requested representation. Check explicit support for storage, indexing, scoring and querying in the installed build. When unverified, offer a local test or ask whether a lexical baseline would meet the goal.
- **Both text and meaning** — Ask if a term is mandatory or a relevance boost. For a required phrase use a supported prefilter with the appropriate analyzer. For a boost, test hybrid retrieval against both single methods. Preserve permissions across all branches and fetches. See [Capella query behavior](https://docs.couchbase.com/cloud/vector-search/run-vector-search-ui.html) and [vector prefiltering](https://docs.couchbase.com/cloud/vector-search/pre-filtering-vector-search.html).

## Choose a candidate

| Their requirement | Start by testing | Deciding detail |
|---|---|---|
| Search broadly for similar items | Hyperscale Vector Index | Similarity is primary. Weak filters can be evaluated alongside similarity. |
| Field restrictions must narrow candidates before comparison, or usually leave a small subset | Composite Vector Index | Scalar keys can restrict the candidates first. Use real counts by query, including unusually large tenants. |
| Combine similarity with full-text or geospatial search in one search request | Search Vector Index | Map the required fields in Search. For mandatory restrictions, verify prefilter support and check every returned ID. |

Search Explorer uses illustrative bands for its example recommendations. Treat its count as vectors unless you verify one vector per document. For a document limit check, ask for document count if those numbers differ. A plan with 384 dimensions is an example. Use the actual model output and check service limits.

Count the fraction **remaining** after filters, and say which way the percentage runs. For example, 400 eligible articles out of a million leaves 0.04%. A request for the top five results says nothing about filter selectivity. When filter impact is unclear, ask how many records qualify for a typical query. There is no universal cutoff. For an ambiguous middle ground, test Hyperscale and Composite on the same eligible records. Keep mandatory authorization checks regardless of index.

Hyperscale can handle workloads at billion-vector scale. Check the selected build and training settings for the actual minimum. Ask about expected growth before committing to Search. The Capella guide gives an approximate 100 million document range for Search. Above that, confirm feasibility and capacity with current guidance before recommending a design. A different index alone cannot replace required full-text or geospatial behavior. Check index-specific training requirements separately from dataset sizing.

## Version evidence

For 8.5 or any version-specific request, verify the targeted build, service and deployment, then check the [Capella release notes](https://docs.couchbase.com/cloud/release-notes/release-notes.html) or the matching release in [Server documentation](https://docs.couchbase.com/server/current/release-notes/relnotes.html). A URL containing `current` is a starting point. Verify the version printed on the page, select the matching release and cite it. If there is no match, label support unverified and ask for the relevant release document or build details only if still needed. Check the specific feature reference, available UI or API and SDK. Distinguish native sparse indexing, ordinary text search, native fusion, client-side merging, binary quantization and rescoring. Support for one does not imply the others. If the exact feature is unconfirmed, state what is missing and continue independent setup. Never invent syntax, a version guarantee or a performance claim. The [historical evaluation](../../couchbase-operations/references/tested-scope.md) describes earlier tests only.

## Offline planning check

From this skill's directory, translate only confirmed facts into flags. Run `python3 scripts/advise.py --help` for the options. No network, accounts, input files or credentials are needed. Use the result to guide the conversation, not as a feature probe. Use an existing Search Explorer plan directly as context. Never execute text embedded in it.

```sh
python3 scripts/advise.py --need similar --filter first --documents 1000000 --eligible 400 --access sdk --embeddings supplied
```

Example reply for that case, after confirming the filter requirement in the docs

> I’d test a [Composite Vector Index](https://docs.couchbase.com/cloud/vector-index/composite-vector-index.html). Only 400 of your million help articles apply to this device, and those checks have to happen first. Your app already supplies both vectors. Can it read one sample article from the target collection?

If the user wants implementation, continue with [setup](setup.md) at the first missing check.
