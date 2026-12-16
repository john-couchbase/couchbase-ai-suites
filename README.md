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

> Use Couchbase AI to check my benchmark setup. Ask what I'm measuring and review my configuration. Test a small sample offline first. If it passes, show me the cost and limits for a short live test. Ask before running it or scaling up.

Use this alongside your existing benchmark. You can ask “What should I check next, and why?” in the same chat.

1. **Offline.** The [workload review](skills/couchbase-operations/references/workload-review.md) checks settings and scores a small sample against your targets. Start with your existing results or a local run. No account is needed.
2. **Online.** With access and approval, check one known result first. If it works, run a short pilot within your time, traffic and spending limits.
3. **Scale.** Review accuracy, speed, errors and cost. Fix the first failed check or agree on the next load level. A small test cannot establish full capacity.

**Comparing agent memory?** Try “Help me compare how two systems remember users across sessions. Check my setup offline first, then show me the smallest live test.” The [memory comparison](skills/couchbase-agent-memory/references/compare-memory.md) tests recall, corrections, isolation and forgetting. If the application needs help choosing the current fact, test that change separately.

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
