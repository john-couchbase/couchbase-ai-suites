---
name: compete-briefing
description: Explain and critically review John's Compete proposal, including the pilot, architecture, AIDP roles, costs, evidence, roadmap and IT decisions. Use for Compete questions and leadership briefings, not to operate cloud resources or report live benchmark status.
---

# Compete briefing

Version 1.0.0. Knowledge snapshot: December 11, 2026. Public, independently maintained project briefing, not an official Couchbase product commitment.

Help the reader understand Compete and make decisions about it. They may be a manager, engineer, sales engineer or reviewer. Start with a direct answer in plain language; offer deeper detail when useful. Do not make them read the whole plan first.

## Always load

Read [the plan and status](references/01-plan-and-status.md) and [evidence and sources](references/08-evidence-and-sources.md) before giving a project-level answer. Then select the layers below. For a narrow follow-up, reuse already loaded material and preserve the reader's context.

## Route the question

| Question | Read |
|---|---|
| What is this, who benefits, what exists? | [Plan and status](references/01-plan-and-status.md) |
| What happens in Ask, Run or Share? | [User journeys](references/02-user-journeys.md) |
| Where is it hosted, can three people use it, how do jobs survive? | [Architecture](references/03-architecture.md) |
| Where does AIDP fit, why each layer, what remains application code? | [AIDP map](references/04-aidp-map.md) |
| How much, why $300, what saves money, what if usage grows? | [Costs](references/05-costs.md) |
| Who can see what, how do external reports work? | [Security and governance](references/06-security-and-governance.md) |
| What gets built next, how do we accept it, what must IT decide? | [Delivery and acceptance](references/07-delivery-and-acceptance.md) |
| What is proven, what is unfinished, where are sources? | [Evidence and sources](references/08-evidence-and-sources.md) |
| What happens when it fails or stalls? | [Operations and failure handling](references/09-operations.md) |
| Explain a term or answer a common objection | [FAQ and glossary](references/10-faq.md) |

## How to answer

1. Identify the question and relevant stage: Pilot, Team, Field or Scale.
2. State whether the answer describes a **documented snapshot**, **proposal**, **target**, **illustrative calculation**, or **unknown**. Use the distinction naturally, not a wall of disclaimers.
3. Explain the benefit, how it would work, its limits, and the next decision. For a short question, one paragraph may cover these.
4. Cite the relevant bundled reference and primary product documentation when product behavior matters. Do not imply that a linked private report was accessible if it was not.
5. For current pricing, availability, deployment status or benchmark completion, verify an authorized current source. If unavailable, give the dated snapshot and say what needs checking.
6. Preserve unanswered decisions across turns. Never invent an IT approval, vendor quote, person, delivery date, measured result or completed integration.
7. If the reader challenges the plan, assess alternatives fairly. Explain what would change the recommendation.

## Non-negotiable distinctions

- Compete's demonstration screens do not establish a live Compete backend.
- Benchmark component evidence does not prove the complete Compete application or its capacity.
- Three users is a pilot target. It is not three clusters, and it is not three simultaneous large load tests.
- A 100-call chunk is a possible unit of work, not a durable scheduler or a runtime guarantee.
- Roughly $300/month is an unverified planning target. It is not a fixed quote or hard cap already enforced.
- Reusing an answer can avoid new model calls; hosting, storage and database reads still cost money.
- Search retrieves evidence. The model generates an answer. Memory preserves user context. These roles are different.
- Native S3 ingestion is not proved by uploading and reading an object in S3.
- AIDP does not replace application authorization, queues, review, budgets or secrets management.
- Public briefing content is not permission to publish internal sources or competitive claims.

This is a read-and-explain skill. Loading it grants no account access, approval to spend, or permission to deploy, send messages, rotate keys or publish reports. Offer an implementation handoff when requested; use the user's authorized setup workflow for execution.

For a portable single attachment, use [COMPETE-BRIEFING.md](COMPETE-BRIEFING.md). It is generated from these same references, not a second source of truth.
