# SQL AI Functions: from connection to a verified answer

Use this path when a user wants batch classification or summarization, or when an AI Function shows Healthy but queries fail. Check the [current prerequisites](https://docs.couchbase.com/ai/build/ai-functions.html) first. A historical successful configuration is not a current entitlement or quote.

## 1. Separate the two connections

The application authenticates to the cluster with database credentials. The function authenticates to Model Service with a regional model key. A management key creates resources; it is not either runtime credential. Privately record aliases for the project, owned cluster, bucket/scope/collection, model region and endpoint, key expiry, runtime origin and authorized budget. Do not put tokens in the handoff or command line.

## 2. Verify eligibility and cost

Current documented prerequisites include a paid Server 8.0+ cluster, Query Service, Developer Pro or Enterprise support and multiple availability zones. Recheck the actual console and documentation before spending. Price compute, storage, model calls and any networking. Changing an existing cluster requires authority for that specific resource. A new disposable cluster must have an ownership record and the user-authorized lifecycle: cleanup deadline and absence check, or an explicit retention horizon with ongoing-cost review. Retention does not authorize unlimited spending.

If deployment is in progress, follow [wait and resume](../../couchbase-readiness/references/wait-and-resume.md). Do not create a duplicate because the first takes time.

## 3. Verify the deployed model

Choose a model available in the user's account and region. Use an existing authorized key or create a narrowly scoped one with the permitted expiry and origins. Save it to the user's private secret store. Check one small synthetic completion from the actual runtime. Record only status, model, request ID, latency and returned usage. A successful completion does not verify embeddings.

## 4. Enable the native binding

In Capella, open AI Data Plane → AI Functions → Enable AI Functions. Select only the needed functions, choose AI Data Plane Model, select the deployed model, then provide the matching key ID and token using the supported private mechanism. Select the owned cluster and complete setup. Credential upload is not consent to broaden network access. Observe the host's secure-entry requirements.

Private networking is a separate decision with region constraints and possible irreversibility. Do not enable it automatically or guess service egress addresses. A laptop-origin allow rule does not prove function-to-model admission.

Wait for Healthy, then make a real SQL call. Healthy describes service/model status, not successful execution through the user's identity.

## 5. Scope the database identity

For an advanced credential, verify the privileges required for native function execution and Query CURL access. These may apply more broadly than one function; disclose that scope. Add document-read privileges only for the selected collections and add write privileges only when loading authorized test records. Keep administration out of the application identity. Network rules should cover the actual backend origins, not public frontend visitors.

## 6. Run a constant probe before importing

Use the documented signature of an installed function. For completion, a minimal example is:

```sql
SELECT RAW default:ai_completion({
  "system_prompt": "Reply only OK",
  "user_prompt": "Connection test",
  "max_tokens": 100
});
```

Run it through the same SDK identity and endpoint that the app uses. Verify transport with a non-inference query first if needed, then verify the installed native function separately. Do not replace native SQL with a direct-model call and count it as the same path. Parameterize user content. Inspect the entire returned envelope: HTTP 200 or a SQL row containing an embedded error is a failed inference. Save a sanitized failure category and request ID. Do not print raw exceptions that may contain secrets.

## 7. Diagnose the failing hop

| Observation | Next check |
|---|---|
| Direct model authentication fails | Key type, region, expiry, model permission and allowed origin |
| SQL privilege error | Database role, native-function execution and CURL privileges |
| Function missing / parser error | Installed function name and current payload signature |
| Healthy binding, embedded service error | Model association, function-origin networking and a fresh binding on the owned test resource |
| Model works, invalid labels | Complete label list, exact parsing, invalid-label count and paired model comparison |
| Summary omits content | Whether input was truncated, available context and rubric; do not assume truncation without evidence |

Preserve the failed attempt. A fresh binding that works does not establish the earlier root cause. A direct-model fallback can help an application, but it must be labelled and cannot count as a successful native SQL benchmark.

## 8. Load and test only after the probe

Preview field mappings, validate rows, load into the authorized collection and read back the inserted IDs. Freeze questions, ground truth, ordering, model parameters and scorer before inference. Start with bounded batches. Compare quality, errors and throughput separately; temperature zero can still vary. Classifier confidence intervals use unique examples, not repeated load calls. Several assertions over four answers still represent four classified examples. A native success envelope can contain `unknown` or another label outside the allowed set; preserve and score that output as an invalid label rather than changing the parser or retrying to improve the result.

In this benchmark, 8,080 calls each at 2 and 8 workers completed without errors, while sustained 32-worker SQL inference produced failures. Start this workload at 2 workers and evaluate up to 8 with bounded retries for transient read/inference failures. This is a conservative starting configuration, not a universal safe concurrency limit. Preserve first-attempt errors and report retries separately. The 36 low-rate direct-model probes are not a matched 32-worker control and do not establish the failure cause.

## 9. Report and close

Return the SQL path, model, input/output limits, worker count, failures, quality results and usage provenance. SQL may return text without provider token usage: result bytes and query latency are not tokens. Label derived costs as estimates or allowances until billing confirms them. Report direct Model Service calls separately from native AI Function calls; zero direct calls does not mean zero model inference. Export evidence, then follow the authorized lifecycle: remove only owned temporary resources and verify absence, or retain them with an explicit cost-review horizon. Keep the user's existing deployment running unless authorized otherwise.
