# 9. Operations and failure handling

## Job states

Proposed states: Draft → Priced → Admitted → Queued → Preparing → Running → Grading → Completed → In review → Approved/Published.

Alternative terminal or recovery states: Failed, Cancelled, Paused, Cleanup pending, Withdrawn. Record state transitions and reasons. Completion of computation is separate from approval and from verified cleanup.

## Failure scenarios

| Situation | Expected behavior |
|---|---|
| User closes the page | Work continues only if the durable backend is implemented; UI reconnects to saved job state |
| Worker times out | Lease expires; recovery resumes from durable checkpoint and receipts |
| Model request times out | Bound retry, count attempted cost, preserve uncertainty; do not fabricate output |
| A write's outcome is unknown | Read/reconcile the receipt before retrying |
| Service authentication fails | Halt dependent work, report service and required credential repair without printing secrets |
| Permission denies an action | Return refusal; model cannot override it |
| Retrieval is empty | Explain missing evidence; do not make up a sourced answer |
| Sources conflict | Show conflict and dates; request review rather than silently choosing |
| Source or permissions change | Invalidate affected reuse and approval as appropriate |
| Trace persistence fails | Record observability failure and its impact on acceptance; local logs are not remote proof |
| Cost information is incomplete | Report unknown components; stop new work if safe admission cannot be established |
| Temporary-resource cleanup fails | Escalate with resource ownership and estimated continuing cost; do not mark cleanup complete |

## Priority and fairness

One heavy job at a time is a starting policy, not a guarantee against overload. Bound interactive requests too. Track queue age, provide cancellation, and prevent one user from monopolizing capacity. Large experiments should not change or load the everyday application environment.

## Minimum evidence per run

Save job ID, definition version, dataset/question hashes, source/model versions, retrieval and concurrency configuration, frozen scorer, gates, start/end times, per-attempt outcomes, retries, raw timings, quality results, trace references, usage, cost labels and cleanup proof.

The exact raw content retained depends on data policy. Preserve enough evidence to reproduce a result without storing prohibited content.

## Cost and resource controls

Every temporary environment needs an owner, purpose, estimate, budget, expiry and cleanup mechanism. An independent cleanup schedule protects against a dead runner. Verify deletion rather than assuming the delete request succeeded.

Pause support differs by service and may leave storage charges or break dependencies. Do not assume pause equals zero cost. Application infrastructure is not temporary simply because a benchmark ends; cleanup must distinguish resources created for a run from the shared app and others' resources.

## Investigating a wrong answer

1. Was the source correct, fresh and accessible?
2. Did retrieval find the relevant evidence?
3. Did selection pass it intact to the model?
4. Did the model use it correctly?
5. Did grading evaluate the asked fact fairly?
6. Did the UI display the actual answer and source?

Fix the demonstrated failure layer. A reader improvement is not automatically a retrieval improvement. A scorer change creates a new labelled diagnostic or test version, not an overwrite of the old result.

## Refresh and restore

Monitor source age and failed imports. Re-embed changed content with a recorded embedding version. Rebuild or migrate indexes when compatibility requires it. Test restore, resumed jobs, cache invalidation and permissions before relying on a backup.

An operational handoff needs named owners for access, budgets, source quality, incident response and publication. Those assignments remain to be confirmed.
