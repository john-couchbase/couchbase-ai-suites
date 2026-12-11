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

Until the unified suite is merged, install the **[16-skill review branch](https://github.com/john-couchbase/couchbase-ai-suites/tree/feat/unified-ai-suite-final-tests)** rather than the default branch:

```sh
git clone --branch feat/unified-ai-suite-final-tests --single-branch https://github.com/john-couchbase/couchbase-ai-suites.git
```

Copy its 16 folders in `skills/` to your assistant's supported skill directory, preserving their contents. For Codex that is `~/.codex/skills/`; compare and back up existing same-named folders before replacing them, then start a new session. All 15 existing skills remain; `couchbase-ai` is the new entry point. Other assistants' automatic routing and tools depend on their host.

You do not need to install the old setup or search repositories separately. These two indexes are views into the same installation:

- [Couchbase Setup](suites/couchbase-setup/README.md): connect, configure, troubleshoot and operate.
- [Build with AIDP](suites/aidp-with-your-data/README.md): load data, choose layers, build and evaluate.

## What works today

The included JSON/CSV preview and import adapter has offline tests. The suite supplies layered setup and build procedures; it is not an already-hosted app or a guarantee that every format/service works in every account. PDF/S3 Workflows, preview features, live agent paths and new comparisons require their own readiness and evidence.

See [RESULTS.md](RESULTS.md) for measured, pending and blocked work and [VALIDATION.md](VALIDATION.md) for the exact checks. Proposed improvements are not published as benchmark wins. Detailed benchmark evidence stays in the maintainer benchmark repository; accessible one-page summaries live here. Private evidence links may require maintainer access and are not a prerequisite for installation.

## Your environment stays yours

Internal and external users use the same public suite with their own authorized deployment. Keep data, keys and operational logs private and outside Git. The public demo accepts sample data only. Installing a skill grants no access, budget or permission to create/delete resources. Live operations use the user's authorization and current pricing; provisioning waits and manual security steps preserve progress.

This is an independently maintained guide, not an official Couchbase support commitment. Node 24 is needed only for the optional [own-data CLI](skills/couchbase-bring-your-data/tools/own-data/docs/BYOD.md), not for reading the skills.
