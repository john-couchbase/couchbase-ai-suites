# Compare memory across two setups

Ask what must survive a new session and which memory implementation each application uses. A database name alone leaves that open. Use the existing benchmark harness when available.

| Goal | Test |
|---|---|
| Personal preferences across sessions | Run the same memory cycle on both systems. |
| Read one known field by user ID | Use a direct lookup as a baseline. Include how the field gets updated. |
| Find shared passages | Use [Search](../../couchbase-search-cache/SKILL.md) with a retrieval sample. |
| Answer using both personal and shared information | Keep the memory test. Separately compare search alone with search plus memory on identical questions. |
| One side only stores vectors | Identify the application code that writes, updates, isolates and forgets facts. Compare complete applications if both can do the job. Otherwise report the capability gap and test retrieval separately. |

## Check the configuration offline

1. Identify the actual service, version, client, user scope, session scope, retention, correction and delete behavior for each side. Follow the [managed deployment guide](https://docs.couchbase.com/agent-mem/current/managed/deploy-agent-mem-managed.html) and the other implementation's documentation. Verify available client methods, access requirements and model dependencies from the configuration. Ask only for missing details. Use [Setup](../../couchbase-aidp-setup/SKILL.md) for missing Couchbase prerequisites.
2. Map the [seven steps](../assets/memory-sample.json) to each adapter. Preserve order, identity boundaries, prompts, settings and timeouts. For end-to-end runs keep the reader and context budget fixed. Disclose any model or extraction differences. Keep expected values out of prompts and indexed data. Use fresh synthetic accounts in an isolated test scope. Use a new client with no carried conversation history for each new session. On the documented [Couchbase REST API](https://docs.couchbase.com/agent-mem/current/agent-memory-api-reference/rest-api.html), set `filters.session_ids` to `"all"` for same-user cross-session recall. Verify the equivalent scope on the other side.
3. Check a local run or saved matching receipts. A fixture can verify adapter wiring only. If native access is hosted only, record native behavior as unknown. Never present a simulated result as evidence that either live service works. If the offline wiring, permissions plan or limits fail, stop and explain the first fix.

## Run the smallest authorized test

Use the [online limits](../../couchbase-operations/references/workload-review.md#check-online-before-adding-load). Count actual calls for **both** systems, including user/session setup, extraction checks, reads, writes, provider calls and cleanup. Seven logical steps can take more than seven requests. If the full cycle exceeds the proposed cap, show the minimum needed and agree on a separate limit first. Keep cleanup capacity in reserve.

- Verify each endpoint with one authorized, known read before writes. Confirm test-only write and deletion scope. Run serially. Start with add and fresh-session recall. Wait for extraction within the deadline. If either fails, stop before more traffic.
- Correct the preference, then recall again. Inspect native results before any application filtering. Test another user **before** forgetting the fact. Verify the forget operation removes both test values and check a fresh session. Stop on any leak, timeout, error or missed check. Clean up only the test records created for this run within approved scope.
- If the prior value returns alongside its correction, record it. If current-state selection is needed, try a separate assisted variant using trusted revisions or effective dates. Keep the native result visible. Never mask an isolation or deletion failure with a reader or filter.

## Check the evidence

Run the [local checker](../scripts/check_memory.py) once per system and mode from this skill's folder.

```sh
python3 scripts/check_memory.py /path/to/receipt.json
```

Use this shape for actual observations. Null means unverified. Record a verified mutation as true only after confirming the effect. Supply all observed delivery-window values for each successful recall, including stale values. Use an empty list only for a successful lookup that returned none. A timeout, unauthorized request or missing user cannot prove isolation or deletion.

```json
{
  "sample_id":"delivery-window-v1", "system_id":"A", "settings_id":"run-1",
  "source":"offline", "mode":"native",
  "results":{"store":null,"recall":null,"correct":null,"updated":null,"isolated":null,"forget":null,"forgotten":null}
}
```

The checker scores supplied observations only. Keep raw evidence private. Exit 0 means all sample checks passed, 1 means hold, and 2 means invalid input. With approved access and tools, perform the steps through each real client. Otherwise give the next command for the identified client and wait for its receipt.

Keep each report with its system, configuration and source aliases. Show one row per system and mode. Report first failed step, completed cycles, time to recall after write, stale values, leaks, errors, elapsed time and cost per successful cycle. Break provider work out from storage and recall. Compare speed only after matching behavior and scope. One cycle checks functionality. Use the [evaluation protocol](../../couchbase-evaluation/references/protocol.md) for repeated measurements. Require a successful native live check for each native claim and an explicit load budget before increasing traffic.
