# Couchbase AI skill suites

Two connected suites, **15 skills**, one public repository. For internal teams and external developers using their own authorized Couchbase environment.

| Start here | What it helps you do |
|---|---|
| [Getting started with Couchbase](suites/couchbase-setup/README.md) | Choose services, connect securely, check readiness and understand costs. |
| [AIDP with your data](suites/aidp-with-your-data/README.md) | Import your data, find sources, answer questions, remember context and add verified actions. |

Each suite routes to the relevant layers and can hand off to the other. You do not need to run every skill.

## Use with your assistant

Download this repository and copy all 15 folders from `skills/` into your assistant's supported skills directory, keeping each folder's contents intact. For Codex, use `~/.codex/skills/` and start a new session. If a same-named skill already exists, compare and back it up before replacing it. Other assistants may read these Markdown guides; automatic routing and tool execution depend on the host.

Start with “Use the Couchbase Setup suite to help me get connected” or “Use the AIDP with your data suite to help me answer questions from my data.” Instructions are public; your credentials and data remain in your own private deployment. The suite cannot access an account merely because it is installed.

The optional JSON/CSV tool needs Node 24. Its commands, dependencies and examples are [inside the own-data skill](skills/couchbase-bring-your-data/tools/own-data/docs/BYOD.md). Instructions alone do not require installing those packages.

## Scope and evidence

This is an independently maintained guide, not an official Couchbase support commitment. The local own-data tool is offline-tested; live setup, permissions and answer quality must be verified in each deployment. PDF/S3/Workflows ingestion is not included. Paid services require the user's authorization and budget. Downloading or reading the suite makes no paid calls.

Operational histories, private infrastructure settings, account credentials and customer data are excluded. Existing private maintainer notes are preserved separately. See [release checks](VALIDATION.md) for exactly what was tested.

## Compete leadership briefing

[Compete briefing for Claude and Codex](https://github.com/john-couchbase/compete-briefing-suite) is an optional, public planning reference, separate from the 15 setup/build skills. It explains the proposal, architecture, AIDP roles, costs, limitations and IT decisions. For a single attachment, use [COMPETE-BRIEFING.md](https://github.com/john-couchbase/compete-briefing-suite/blob/main/COMPETE-BRIEFING.md).
