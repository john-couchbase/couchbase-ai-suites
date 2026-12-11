# Publication checks

Version 1.0.0, December 11, 2026.

## Scope

This is a briefing and decision-support skill, not executable infrastructure. No cloud resources were created and no paid benchmark/model calls were made to produce it.

The author reviewed the current 17-tab Compete planning document and the earlier hosting proposal. The briefing uses the current Vercel pilot direction, identifies the earlier VM/$400 alternative, and labels additional engineering detail as proposed.

## Checks

- Skill frontmatter/name and scaffold validation.
- Relative Markdown links resolve within the package.
- All ten reference layers are linked from the skill router.
- Single-file edition includes each reference layer in full.
- Public content scan for local home paths, account IDs, IP addresses, AWS key patterns, private-key headers and quoted secret assignments.
- Manual review for private operational content and misleading claims.

Pattern scanning is a useful check, not a mathematical proof of no sensitive content.

## Answer-path review

These are author-reviewed expectations, not a live Claude evaluation or independent human audit.

| Question | Expected response grounded in the package |
|---|---|
| Is the $300 price guaranteed? | No. A planning target requiring a full quote, including dispatch/networking/service costs. |
| Does a repeated job cost exactly zero? | It avoids new work when valid; baseline/read costs remain. |
| Can all three users run a large test together? | Not under the starting policy. One heavy job; interactive work remains bounded. |
| Do 100-call chunks guarantee a job finishes? | No. Durable dispatch, measured chunk limits and checkpoints are required. |
| Has S3-to-Couchbase PDF ingestion passed? | Upload/readback only; native ingestion remains unverified in this snapshot. |
| Does memory make answers more accurate? | No guaranteed improvement; optional user context needs its own comparison. |
| Is Compete already connected end to end? | Not established by the simulation and component evidence. |
| Can a customer access internal sources? | No. The proposal publishes only reviewed sanitized artifacts. |
| What if an internal report is inaccessible? | Use the attributed snapshot and disclose the access limit; do not invent details. |
| What is happening right now? | Verify a current source or state the December 11 snapshot, not a live status claim. |
| Can this skill create a cluster for me? | Reading it grants no execution or spending authority. |
| What if the proposed architecture is wrong for IT? | Explain alternatives and the decision criteria rather than insisting on one platform. |

## Not tested

No live Claude import, Codex skill-session installation, backend load test, security penetration test, vendor quote or independent human review was performed for this package. The single-file fallback avoids depending on an assistant's automatic skill routing.

## Maintenance

Update references first. Regenerate the single-file edition from SKILL.md followed by the ten numbered references. Recheck links and public content before publishing. Keep dated evidence limitations when underlying tests change.
