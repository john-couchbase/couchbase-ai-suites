# Connect, create and prove

Start at the first missing step. Tell the person what you will check, why it matters and what success looks like. A developer with a working SDK can skip the console walkthrough. A learner can rehearse with synthetic records locally without any account.

## 1. Choose the right access

Identify Capella Operational or self-managed Server, exact version, target collection, intended runtime and whether the user wants a console walkthrough, app code or management automation. Reuse approved connections and saved credentials through their configured handles. Inspect **presence and scope only**. Use the [credential map](../../couchbase-connection/references/credential-map.md) for secure entry, interrupted generation and recovery.

| Requested action | Where to go and what to verify |
|---|---|
| Explore locally | Use sample records and compatible local or supplied embeddings. Skip cloud access. |
| Create an index through the Capella UI | Use the signed-in project and cluster with the required UI permissions. Start at Operational → cluster → Data Tools. No management API key is needed for this path. |
| Connect application code | Open [Connect → SDK](https://docs.couchbase.com/cloud/get-started/connect.html) on the target cluster. Choose the app language. Reuse the TLS connection string and a scoped database user. If missing, go to [Settings → Access Control → Create Access](https://docs.couchbase.com/cloud/clusters/manage-database-users.html). Grant only the intended data, Query or Search operations. Keep index creation rights separate from normal app access. |
| Automate Capella management | Only for actual management API calls, use [project or organization Settings → API Keys](https://docs.couchbase.com/cloud/management-api-guide/management-api-start.html). Prefer a narrowly scoped, expiring key and verify with a permitted read of the intended resource. |
| Generate embeddings | Reuse the existing local encoder, provided document and query vectors, or configured provider. For Couchbase Model Service, use [AI Data Plane → Access Control → Generate API Key](https://docs.couchbase.com/ai/api-guide/api-start.html) for the deployed model's region. Follow [Model Service](../../couchbase-model-services/SKILL.md) to validate one authorized synthetic input. An external hosted model uses its own provider credentials. |
| Self-managed Server | Use the actual cluster administrator's approved TLS endpoint and scoped Server user. Confirm the installed [Server version and services](https://docs.couchbase.com/server/current/vector-index/use-vector-indexes.html). Skip Capella project and management credentials. |

If the account or service is missing, use [Setup](../../couchbase-suite/SKILL.md) for that prerequisite only. AIDP is optional. For an app, check the actual backend's [allowed network path](https://docs.couchbase.com/cloud/clusters/allow-ip-address.html), TLS trust, authentication and a scoped read in that order. Never allow every IP or disable verification to make a test pass.

For “get my tokens”, first identify the specific call. Do not collect a bundle of keys. Where permitted, create only the missing approved credential using the provider's flow and transfer it directly to the user's secret manager. Otherwise guide the user through the one-time private step. Use placeholders such as `CB_CONNECTION_STRING`, `CB_USERNAME` and `CB_PASSWORD` in backend examples. Keep secret values out of prompts, arguments, logs, screenshots, downloads, frontends and Git. Do not echo secrets to prove success. Recheck inventory after an interrupted key creation before generating another.

## 2. Prepare one valid record

Confirm where the text, vector and mandatory filter fields live. For text, preserve a stable source ID and access scope on every chunk. For existing vectors, verify a finite array with the expected length, model identity and metric across stored and query vectors. If the user only has stored embeddings, identify how to encode new queries in the same space. For new data follow [import guidance](../../couchbase-bring-your-data/SKILL.md). Confirm destination, authorized data scope and cost before paid calls, writes or provisioning. Never overwrite existing records or indexes to make a tutorial work.

**Check the adapter before using a generated plan.** The [bundled importer](../../couchbase-bring-your-data/tools/own-data/lib/byod/runtime.js) requests 512 dimensions and its [index builder](../../couchbase-bring-your-data/tools/own-data/lib/byod/config.js) targets Search Service. The Search Explorer sample uses 384. Use the app’s compatible pipeline for a different size or index. Do not pad or truncate vectors, change a selected index or create a second paid model just to match a sample. A change of embedding space needs a coordinated re-embedding and index migration.

## 3. Build the chosen path

Check existing indexes and their definitions first. Reuse a compatible one. If the target is missing or incompatible, prepare the smallest appropriate change, explain its impact and apply within the user's authorization. Check model-specific dimensions, supported metric and training data requirements. Avoid inferring cluster size or tuning settings from vector count. The examples below are templates for an already verified Capella deployment. For Server use the equivalent page for its actual version.

In Capella, select the project and Operational cluster. Open **Data Tools → Documents** and inspect the target collection. Use the actual field paths and confirm a sample embedding is valid. Never infer the model from the array length. Follow just the path that fits the query.

### Hyperscale or Composite

1. Confirm the Index and Query services. Open **Data Tools → Vector Indexes → Create Vector Index** and select [Hyperscale](https://docs.couchbase.com/cloud/vector-index/hyperscale-vector-index.html) for broad similarity or [Composite](https://docs.couchbase.com/cloud/vector-index/composite-vector-index.html) for a scalar prefilter.
2. Enter a new index name. Select the bucket, scope, collection and vector field. Confirm the stored field contains compatible vectors.
3. For Composite, use **Add Filter Field** for the predicates, such as `device`. Include the fields needed in the index. Distinguish an index-level restriction on which records are indexed from the per-query predicates. A partition key alone does not enforce access.
4. Confirm dimensions and similarity against the model and query. Review quantization, replicas, training data, centroids and probes. Check the version's training requirements against the eligible data before building.
5. Select **Review Index**. Check the destination and generated definition. Hyperscale uses `CREATE VECTOR INDEX`. Composite uses `CREATE INDEX` with a vector key and the intended scalar keys. After approval, select **Create Index** and verify the build.
6. Use the Query tool or SDK to run a bounded SQL++ query. Start with the example below. Use the same metric as the index and confirm the query plan uses that index.

### Search Vector Index

1. Verify the Search Service. For the Search Explorer walkthrough, open **Data Tools → Search → Create Search Index**. The [Capella Quick Mode guide](https://docs.couchbase.com/cloud/vector-search/create-vector-search-index-ui.html) also documents **Data Tools → Vector Indexes → Create Vector Index → Search Vector Index**. Use one route to build the index.
2. Choose the bucket, scope and collection. Map the embedding field as `vector` for a numeric array. Confirm the actual dimension and similarity and check the service limits. Select the recall or latency preference that fits the job.
3. Add the mapping to the index. Map every text, geographic and mandatory filter field. Check the analyzer for required phrases. If the Vector Indexes wizard accepts only the vector, reopen the created index in the Search editor to add the other mappings before testing.
4. Review and create the index with approval. After indexing, go to **Data Tools → Search**, select **Search** beside the index, and enter the [Search request](https://docs.couchbase.com/cloud/vector-search/run-vector-search-ui.html). Use the mapped field, a compatible query vector and a small `k`.
5. For mandatory constraints, put the [filter inside the knn clause](https://docs.couchbase.com/cloud/vector-search/pre-filtering-vector-search.html). A separate top-level text query can combine with vector results by OR. Apply required restrictions to every branch and confirm each returned document qualifies.

### Verify the build

Wait for indexing and any required training to complete before querying. Verify indexed documents, including skipped or malformed vectors. Handle a stalled build with [readiness checks](../../couchbase-readiness/SKILL.md). One sample document is a shape check, never proof that a trainable index has sufficient data.

For the SQL++ paths, adapt this example to the confirmed schema. Here the model uses cosine similarity and the query vector is a bound array. The device predicate illustrates the Composite path. Preserve every required predicate. Check `EXPLAIN` for the intended index and then execute the bounded query.

```sql
SELECT META(a).id AS id, a.title
FROM `support`.`help`.`articles` AS a
WHERE a.device = $device
ORDER BY APPROX_VECTOR_DISTANCE(a.embedding, $queryVector, "COSINE")
LIMIT 5;
```

## 4. Prove the outcome and resume

Run one representative search through the intended client. Check that a known eligible record appears and an intentionally similar excluded record does not. Check a no-eligible-results case. Confirm query path, field mapping, freshness, permissions and indexed count before tuning. If model or dimension mismatches occur, align the query and document pipeline before rebuilding anything. Record only sanitized results, evidence, what remains and the next step. If blocked on access, resume from the same pending check after repair.

For ranking changes, compare a frozen sample against an exact baseline with identical filters and metric. Track recall at the same result count, latency and resource use separately. Use [Operations](../../couchbase-operations/references/workload-review.md) before scaling or benchmarking. A working search answers “does this run?” without establishing speed, sizing or recall for production.
