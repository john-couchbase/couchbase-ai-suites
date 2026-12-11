# 1. Plan and status

## Purpose

Compete is a proposed internal workspace for answering technical and competitive questions from traceable evidence. When evidence is missing, an authorized person can request a bounded benchmark. The result is saved so a future person can find it instead of repeating the work. Reviewed extracts can later be shared externally.

The business problem is fragmented evidence: documents, test reports and specialist knowledge are difficult to find, assess and reuse. A confident generated answer is not enough. The product should make the evidence, date, limitations and approval visible.

## Three capabilities

**Ask:** retrieve permitted evidence and generate an answer that cites it. If evidence is missing or contradictory, say so.

**Run:** submit an allowed test from a menu with fixed inputs, a price estimate, a cap and recorded progress. This is not an unrestricted agent that can execute arbitrary benchmarks or cloud changes.

**Share:** review a versioned result, sanitize it, then publish only the approved artifact. The public viewer does not gain internal search access.

## Snapshot as of December 11, 2026

| Area | Status and interpretation |
|---|---|
| Compete interface | A simulation demonstrates the intended screens. It is a design aid, not evidence of production integrations. |
| Full plan | A staged proposal exists, with AIDP responsibilities, acceptance goals and open IT decisions. |
| Live Compete backend | Not established by the evidence bundled here. Do not describe every layer as connected. |
| Component benchmarks | Separate Couchbase tests provide useful lessons. See the evidence layer for the exact limits. |
| Three-person capacity | An acceptance target, not a completed Compete test. |
| Monthly cost | About $300 is the current pilot planning target; a selected configuration quote is still needed. |
| Internal-data approval | A decision to obtain before loading internal material into the pilot. |
| External access | Approved reports only; not the internal workspace. |

## Four stages

| Stage | Goal | Adds | Exit evidence |
|---|---|---|---|
| 1. Pilot | Three people can ask, run a small test and reuse the result | Vercel interface/API, permitted sample data, shared Couchbase storage, retrieval/model path, durable jobs and traces | Three-person acceptance, quality and access checks, budget controls, resumable job |
| 2. Team | A tool used routinely by an internal team | Company hosting/sign-in, approved internal documents, roles, source lifecycle and budget alerts | Adoption plus freshness, access and cost evidence |
| 3. Field | Field teams find approved answers efficiently | Review workflow, dated answer library, sanitized external reports, feedback | Every external answer has accountable review and a way to withdraw it |
| 4. Scale | Large claims have reproducible test evidence | Isolated temporary test environments, approved test library, cost forecasts and model comparisons | Repeatable results, complete limitations and verified cleanup |

These are capability gates, not promises to run four releases on fixed dates. A four-week pilot outline is a planning sequence, dependent on access and implementation.

## Why not build every layer immediately?

Each extra managed service adds configuration, permissions, cost and failure paths. Start with evidence retrieval, answers, saved work and observability. Introduce memory, managed ingestion or actions when a user need and an acceptance test justify them.

## What this briefing does not cover

It is not a Scout guide, a Quickstart deployment guide, a complete live benchmark dashboard, or a claim that the proposed platform has shipped. It includes no private account identifiers, host addresses, credentials, unpublished customer data or operational access instructions.
