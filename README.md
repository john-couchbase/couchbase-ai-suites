# Couchbase AI suites

**One installation connects three suites and 18 skills.** Start with [Couchbase AI](skills/couchbase-ai/SKILL.md). Describe what you want to do and it will guide you to the right skill.

| Suite | Start here when you want to… |
|---|---|
| [Couchbase Setup](suites/couchbase-setup/README.md) | Connect to a cluster, check access or troubleshoot. |
| [Vector Search](suites/vector-search/README.md) | Turn a Search Explorer plan or sample query into an index choice and test it. |
| [Build with AIDP](suites/aidp-with-your-data/README.md) | Build and evaluate an AI application with your own data. |

## Install once

Install **Couchbase Setup**, **[Vector Search](suites/vector-search/README.md)** and **Build with AIDP** together.

1. Clone this repository. If you already have a clean checkout, update it with `git pull --ff-only` from the repository folder instead.

   ```sh
   git clone https://github.com/john-couchbase/couchbase-ai-suites.git
   ```

2. Copy all 18 folders inside `skills/` into your assistant’s skills directory. For Codex, use `~/.codex/skills/`. Keep the contents of each folder together. Compare and back up any local changes before updating an earlier installation.
3. Start a new session and ask **“Use Couchbase AI to help me get started.”** If you have a Search Explorer plan, use the [Vector Search prompt](suites/vector-search/README.md#start-with-your-plan) instead.

The shared entry point is `couchbase-ai`. Available tools and automatic skill selection depend on your assistant. Installing the skills grants no access to your database.

## How the suites work together

[Couchbase AI](skills/couchbase-ai/SKILL.md) sends your request to the [Setup router](skills/couchbase-suite/SKILL.md), [Vector Search router](skills/couchbase-vector-search-suite/SKILL.md) or [AIDP router](skills/couchbase-aidp-suite/SKILL.md). If an index check fails because the connection expired, the assistant checks access and resumes the same search with your filters intact.

```mermaid
flowchart TD
    Person[Your question and current progress] --> Router[Couchbase AI router]
    Router --> Setup[Couchbase Setup]
    Router --> Vector[Vector Search router]
    Router --> AIDP[Build with AIDP]
    Vector --> Pick[Choose or reuse an index for one real query]
    Pick --> Verify[Connect and test a match and an exclusion]
    Verify --> Result
    Setup <--> AIDP
    Setup --> Access[Connection, credentials, readiness, operations, cost]
    AIDP --> Data[Import, search, models, memory, actions, tracing]
    Data --> Evaluate[Evaluate on your questions]
    Evaluate --> Result[Working app, evidence, cost and next step]
    Access --> Resume[Resume the unfinished step]
    Resume --> AIDP
    Resume --> Vector
    Vector --> Access
    Verify --> AIDP
```

The router retains a sanitized project handoff: your goal, data shape, confirmed choices, verified steps, current failure and budget. It can wait for provisioning, answer another question, repair a dependency and return to the same task. It does not retain credentials or upload private records into this repository.

## Choose a search approach

> Use Couchbase AI to help me choose a search index and set it up. Customers describe a problem in their own words. We can only show instructions for their device. Can you explain the recommendation and check the first result with me?

You can also share the non-sensitive details from a Search Explorer plan. The assistant checks your constraints against Couchbase documentation, reuses existing connections and identifies any missing access. Keep passwords and tokens in your own secure store.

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

[Compete briefing for Claude and Codex](https://github.com/john-couchbase/compete-briefing-suite) is an optional, public planning reference, separate from the three Couchbase AI suites. It explains the proposal, architecture, AIDP roles, costs, limitations and IT decisions. For a single attachment, use [COMPETE-BRIEFING.md](https://github.com/john-couchbase/compete-briefing-suite/blob/main/COMPETE-BRIEFING.md).
