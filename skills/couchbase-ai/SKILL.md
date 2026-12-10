---
name: couchbase-ai
description: Guide a Couchbase setup or AI application request through the relevant layers, preserving progress across setup, data, evaluation and troubleshooting handoffs.
---

# Couchbase AI

This is the single entry point for the Couchbase AI suite. Install this repository once; the original specialist skills remain separate, reusable layers.

If the goal is unclear, ask: **Are you setting up or fixing Couchbase, or building an AI app on your data?** Offer Setup or repair, Build an AI app, and Other. Put the contextually recommended choice first. Do not ask again when the user already supplied the answer.

- Account, keys, connectivity, readiness, service configuration or cost issue: [Setup router](../couchbase-suite/SKILL.md).
- Data import, retrieval, answers, classification, memory or agents: [AIDP router](../couchbase-aidp-suite/SKILL.md).
- Route by the immediate problem, not the product name: repairing an AI service is Setup even when its specialist also serves the AIDP suite.
- Mixed request: resolve the prerequisite, then resume the original goal. A database connection fix is not completion of an application request.

## Carry the conversation forward

Read [Journey state and handoffs](references/journey.md) before a multi-step workflow. Keep a private, sanitized progress record in the user's workspace, outside Git. Reuse the user's choices, constraints, completed receipts and current failure. Do not restart the four questions after every specialist handoff. Separate user decisions from suggested defaults.

Every layer returns: what was verified, evidence location, what failed, and the exact next step. A new question may temporarily branch the journey; preserve the pending goal. Recheck expiring access and environment changes before resuming. If a user says a key was fixed, verify that connection first, then resume the saved data step without repeating the interview. Never equate an old pass with current readiness.

Use only relevant skills. A user should not need to know layer names, install another repository, or repeat their data description. Setup and AIDP may call each other repeatedly. Use the user's tools and approved environment; installation does not grant account access or spending permission.

## Finish with proof

Return a working artifact only after its acceptance checks pass. Otherwise name the unfinished step and preserve a resumable state. Report chosen layers, measured results, cost labels, limitations and next action on one screen. A guide, mock, generated scaffold or offline contract test is not a deployed app or a live benchmark.
