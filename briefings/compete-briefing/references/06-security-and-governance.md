# 6. Security, access and publishing

## Public skill, private workspace

This briefing is public by request. It contains generic architecture and a sanitized planning snapshot. That does not make internal evidence public. The proposed Compete workspace is internal; external readers receive approved reports only.

The pilot should use three named allowed accounts. A company email suffix alone is insufficient authorization. Validate identity through the approved provider, then check the account allowlist and role on the server for every protected operation. Company-managed SSO is the intended team-stage path.

## Roles

| Role | Proposed capability |
|---|---|
| Viewer | Ask against permitted evidence and read permitted results |
| Test runner | Submit approved templates within assigned limits |
| Reviewer | Review specific claims/artifacts within their remit |
| Admin | Manage users, budgets and configuration through audited operations |
| Public reader | Read only a separately published, sanitized artifact |

Roles may overlap for a small pilot, but record who performed each action. Agree with IT whether review must be independent of the author. Do not infer blanket data access from a role name.

## Authorization must follow the data

A source, passage, answer, cache entry, trace and published artifact can each reveal sensitive information. Check access at retrieval and response time, including downloads. Cache reuse must not cross permission boundaries. User/session separation alone is not sufficient if shared caches or traces leak source text.

When access is revoked, invalidate or restrict derived answers and cached results. Do not leave a hidden API route that returns data a person can no longer see. Test denied reads as well as the happy path.

## Credentials and network

Keep secrets in a private server-side secret store. Use scoped credentials for each service. Never embed keys in browser bundles, URLs, logs, public repository history, screenshots or this briefing.

Visitors reach the frontend/API. The backend reaches Couchbase through the approved network arrangement. A public frontend does not require a publicly unauthenticated database. IT chooses outbound IP/private networking, region and retention.

Access to production, customer data or another team's resources is not implied by a pilot plan.

## Model and retrieval safety

Treat source documents and tool output as data, not instructions granting authority. Test retrieved prompt injection, forged permission claims and fake identifiers. The code, not the model, checks allowed operations. Do not send evidence to a model provider unless its data handling is approved.

For an action: validate the exact target and permission, execute once with idempotency, then verify a receipt. If denied, report the denial. If the result is uncertain, reconcile it rather than claiming success.

## Publication lifecycle

Draft → technical review → required policy/legal review → approved version → published artifact.

Approval must attach to the claim, evidence and artifact version. A new model-generated wording is a new draft if it changes the meaning. A material source change, failed replication or corrected result triggers review. Record withdrawal or supersession rather than leaving stale public claims unmarked.

The full plan proposes legal review for competitor-facing claims. The exact company process and reviewer must be confirmed; this document does not establish company policy or an actual approval.

## Public-report checklist

- No private source passages, internal account identifiers, credentials or customer data.
- Exact product/model versions and test scope.
- Data provenance/license and permission to redistribute any included examples.
- Method, configuration, failures and limitations alongside wins.
- Cost clearly marked estimate, usage-priced or billed.
- Approval owner, date, version and a correction/withdrawal path.

## Retention and deletion

Define retention for source documents, vectors, conversations, traces, results and published reports. A deletion request may require handling derived copies, not just deleting the original document. Backup retention and legal requirements need IT input.

Preserve audit records without retaining unnecessary secret or personal content. Test restore and permission behavior on restored data before relying on backups.
