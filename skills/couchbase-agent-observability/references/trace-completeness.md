# Verify trace lifecycle and completeness

Use this procedure for short-lived workers, hosted requests, parallel agents or missing remote traces. Check the installed SDK's current lifecycle and export interfaces first. The names Begin, End and flush below describe required behavior, not invented SDK methods.

Consult [spans and callbacks](https://docs.couchbase.com/ai/build/agent-tracer/add-spans-callbacks.html) and [viewing traces](https://docs.couchbase.com/ai/build/agent-tracer/view-traces.html). Record the package version and actual destination requirements. Do not assume a local JSON record implements native Tracer.

## Instrument the operation

1. Start a root operation with an application correlation ID and the tenant/run scope derived from trusted server identity. Preserve parent-child relationships across independent tasks.
2. Create stage records for actual model, retrieval and tool work. Capture sanitized start/end times, outcome, request or receipt IDs, and usage when supplied. A selected tool is not an executed tool; a refused or skipped action is not success.
3. End each operation in a guaranteed cleanup path such as `finally`, using the SDK's documented lifecycle. Preserve the original exception category and actual outcome. A tracing failure must not convert a failed action into success.
4. If the SDK exports asynchronously, use its documented flush/drain/close behavior before the process exits. Bound that wait to the runtime's remaining lifetime. Where supported, record pending or dropped export counts; otherwise report them as unavailable.
5. Decouple trace persistence from the critical answer path only when the runtime has a supported way to finish export afterward. Do not launch an unawaited task and assume a serverless host will keep it alive after the response.

Do not log credential payloads, headers, raw configurations or unnecessary private source text. Allowlist diagnostic fields. Token counts, prices and inferred internal retries are unknown unless the service actually supplies them.

## Reconcile independently

For a bounded synthetic test, save an expected-operation manifest from the harness or application dispatch record. Keep it separate from the trace exporter; comparing an exporter against its own output can hide missing instrumentation.

| Check | Compare |
|---|---|
| Coverage | Expected operation IDs against remotely read-back IDs; list missing, duplicate and unexpected IDs. |
| Lifecycle | Every expected operation has its documented completion/error state, including a controlled failure and a refusal. |
| Relationship | Child operations belong to the correct root and user/run scope. |
| Tool evidence | Executed tool spans reference real results or receipts; skipped tools do not claim execution. |
| Usage | Available model usage matches saved call receipts; absent fields remain unknown. |
| Shutdown | Run a short-lived process through normal exit and a controlled failure, then verify remote persistence. |
| Isolation | A second synthetic session cannot read or change the first session's private traces. |

Read back the exact run through authorized access and the supported destination, allowing only the documented consistency delay within a bounded observation window. Record the deadline and last observed state. Missing records at that point remain missing or unverified; local console output does not fill the gap.

When required trace evidence is incomplete, preserve application results and identify the trace gap separately. Do not rerun paid application calls solely to recreate telemetry without a justified, authorized new attempt. Export permitted evidence before deleting resources owned by the run, and return the verified trace status to the user's pending application stage.

## Native tool and tracer integration checks

Inspect actual management response schemas and native tool discovery before invocation. Tool IDs in a create request may be strings while effective-access readback returns tool objects. Compare the intended IDs, collection scope and privilege sets semantically; do not require arbitrary array order or loosen access because the representation differs. Call the discovered native argument names, not an assumed wrapper signature.

Check the installed tracer package's TLS/CA-file and exception interfaces. A successful model call does not prove that a separate tracer client can persist. Verify a bounded synthetic write/readback and a controlled denial with the restricted credential, confirming the sentinel is unchanged. This establishes that tested operation, not all tenant isolation or prompt-injection defenses. Retain failed integration attempts separately from the final workload.
