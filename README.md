# Couchbase AI suite

**One installation. One starting point. Separate skills for each job.**

Tell your assistant: **“Use Couchbase AI to help me build an app on my data.”** Or ask it to fix a connection, configure a service or explain the next step.

Start at [Couchbase AI](skills/couchbase-ai/SKILL.md). It routes between two groups without making you restart:

```mermaid
flowchart TD
    Person[Your question and current progress] --> Router[Couchbase AI router]
    Router --> Setup[Couchbase Setup]
    Router --> AIDP[Build with AIDP]
    Setup <--> AIDP
    Setup --> Access[Connection, credentials, readiness, operations, cost]
    AIDP --> Data[Import, search, models, memory, actions, tracing]
    Data --> Evaluate[Evaluate on your questions]
    Evaluate --> Result[Working app, evidence, cost and next step]
    Access --> Resume[Resume the unfinished step]
    Resume --> AIDP
```

The router retains a sanitized project handoff: your goal, data shape, confirmed choices, verified steps, current failure and budget. It can wait for provisioning, answer another question, repair a dependency and return to the same task. It does not retain credentials or upload private records into this repository.

## Install once

Install the 16-skill suite from the default branch:

```sh
git clone https://github.com/john-couchbase/couchbase-ai-suites.git
```

Copy its 16 folders in `skills/` to your assistant's supported skill directory, preserving their contents. For Codex that is `~/.codex/skills/`; compare and back up existing same-named folders before replacing them, then start a new session. All 15 existing skills remain; `couchbase-ai` is the new entry point. Other assistants' automatic routing and tools depend on their host.

You do not need to install the old setup or search repositories separately. These two indexes are views into the same installation:

- [Couchbase Setup](suites/couchbase-setup/README.md): connect, configure, troubleshoot and operate.
- [Build with AIDP](suites/aidp-with-your-data/README.md): load data, choose layers, build and evaluate.

## Benchmark quick start

> Use the AIDP suite to help me plan a fair benchmark. I'll describe my data, the systems I'm comparing and what the application needs to do. Ask me what's missing before suggesting a test. Keep it offline for now.

The [workload review](skills/couchbase-operations/references/workload-review.md) identifies the operation, asks about scale and builds a repeatable test plan. Use the optional [configuration worksheet](skills/couchbase-operations/assets/workload.json) for each system. Planning requires no account. Live tests require an authorized environment and budget.

## What we tested

| Test | Result | Scope |
|---|---|---|
| Vector retrieval | 84.62% of natural questions retrieved an expected passage in the top 10 | 300,000 records, 32 workers |
| Keyword retrieval | 200 of 200 exact codes appeared in the top 10 | Same corpus and worker count |
| Agent Memory | 999 of 1,000 users completed | One timeout. Old facts sometimes appeared alongside corrections. |
| Read-only agent tools (MCP) | 20 of 20 tasks completed, 41 trace events | Read-only operations |

Across keyword, vector and merged search, 32,868 query tasks completed with zero reported errors. The suite has no completed cross-vendor comparison or larger matched search run. Binary quantization was untested. Server 8.5 variants were labeled preview in this evaluation. See [test conditions and limits](skills/couchbase-operations/references/tested-scope.md).

## What works today

The included JSON/CSV preview and import adapter has offline tests. The suite supplies layered setup and build procedures; it is not an already-hosted app or a guarantee that every format/service works in every account. PDF/S3 Workflows, preview features, live agent paths and new comparisons require their own readiness and evidence.

See [RESULTS.md](RESULTS.md) for measured, pending and blocked work and [VALIDATION.md](VALIDATION.md) for the exact checks. Proposed improvements are not published as benchmark wins. Detailed benchmark evidence stays in the maintainer benchmark repository; accessible one-page summaries live here. Private evidence links may require maintainer access and are not a prerequisite for installation.

## Your environment stays yours

Internal and external users use the same public suite with their own authorized deployment. Keep data, keys and operational logs private and outside Git. The public demo accepts sample data only. Installing a skill grants no access, budget or permission to create/delete resources. Live operations use the user's authorization and current pricing; provisioning waits and manual security steps preserve progress.

This is an independently maintained guide, not an official Couchbase support commitment. Node 24 is needed only for the optional [own-data CLI](skills/couchbase-bring-your-data/tools/own-data/docs/BYOD.md), not for reading the skills.

Operational histories, private infrastructure settings, account credentials and customer data are excluded. Existing private maintainer notes are preserved separately. See [release checks](VALIDATION.md) for exactly what was tested.

## Compete leadership briefing

[Compete briefing for Claude and Codex](https://github.com/john-couchbase/compete-briefing-suite) is an optional, public planning reference, separate from the 16 setup/build skills. It explains the proposal, architecture, AIDP roles, costs, limitations and IT decisions. For a single attachment, use [COMPETE-BRIEFING.md](https://github.com/john-couchbase/compete-briefing-suite/blob/main/COMPETE-BRIEFING.md).
