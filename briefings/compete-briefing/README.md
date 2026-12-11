# Compete briefing for Claude and Codex

A detailed, public briefing on the Compete plan: what it is, how it would work, where AIDP fits, what it might cost, what is proven and what still needs a decision.

**Start here:** [single-file briefing](COMPETE-BRIEFING.md) · [skill entrypoint](SKILL.md) · [reference layers](references)

## Easiest way to use it in Claude

Download [COMPETE-BRIEFING.md](COMPETE-BRIEFING.md) using GitHub's download button, then attach it to your Claude conversation or project knowledge. Use this message:

> Use the attached Compete briefing to answer my questions about the plan, architecture, costs and AIDP. Start simple and go deeper when I ask. Distinguish proposed behavior from tested results, cite the relevant section, and tell me when something is unknown or needs current verification.

If Claude can read GitHub links, you can give it the single-file link instead. If it cannot access the link, attach the downloaded file. A link alone does not install a skill or guarantee the assistant has read the references.

## As a folder-based skill

Download this repository and keep the entire `compete-briefing` folder together, including `SKILL.md` and `references/`. Use your assistant's supported custom-skill import mechanism. For Codex, the conventional user skill location is `~/.codex/skills/compete-briefing/`; start a new session and ask it to use `$compete-briefing`. Back up any existing same-named folder before replacing it.

No credentials, paid model calls, cloud account access or package installation are needed to read this material. An assistant's own subscription or usage costs are separate.

## What is covered

1. Plan, scope, current snapshot and four stages.
2. Ask, Run and Share journeys, screens and waiting states.
3. Hosting, data records, concurrency, queues, retries and isolation.
4. AIDP services and the controls the application still owns.
5. Cost categories, formulas, illustrative scenarios, caps and savings.
6. Access, source permissions, review, publication and retention.
7. Delivery sequence, acceptance tests, IT decisions and developer handoff.
8. Evidence, source links and claims that are not supported.
9. Operations, failure recovery and cleanup.
10. Management questions and a plain-language glossary.

## Important limits

Knowledge snapshot: **December 11, 2026**. This is a detailed project briefing, not a live status feed, deployment tool or official Couchbase commitment. The Compete interface is described as a simulation; a complete live backend is not established. About $300/month is a planning target, not a quote.

Public content is intentionally separated from private operations. Linked benchmark reports or the planning Google Doc may require permission; the briefing itself can be used without them. No secret values, private host addresses or account identifiers are included.

The detailed folder is the source of truth. The single-file edition contains the same material for easy attachment. See [validation](VALIDATION.md) for what was checked.
