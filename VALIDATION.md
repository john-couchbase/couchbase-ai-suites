# Public release checks

Current package: one top router and 16 skill folders, published to the default branch. See RESULTS.md for current live evidence. The dated entries below are historical checkpoints, not the current release status.

## Offline sample check, December 16, 2026

A local nearest-neighbor fixture passed. The documented sample stopped at 75% recall against its illustrative 90% minimum. Missing queries, failed requests, mismatched samples and invalid data blocked progression. The checker only reads local files. Live traffic limits, authorization and the staged ramp are instructions for the operator and their test harness. No live benchmark ran as part of this check.

The memory sample uses synthetic aliases. Offline tests exercise the receipt checker with success, stale corrections, leaks, failed writes and missing steps. No provider comparison or live memory measurement is implied.

## Workload review, December 16, 2026

The local author review matched the expected group and specialist on 20 of 20 previously authored requests and 2 of 2 new benchmark requests. The original hosted test is recorded separately in [Results](RESULTS.md). The local review reuses known cases and provides no independent or new hosted-model score.

Run the offline checks from the repository root.

```sh
python3 -B scripts/validate_suite.py validate
python3 -B -m unittest discover -s tests
python3 -B scripts/check_routes.py
```

The last command emits the three benchmark requests and their IDs. The third covers two memory implementations. It was added after the two-case review above. Give each request separately to an assistant with the suite installed. Capture a JSON array of responses with fields `id`, `group`, `skill` and `next_step`. Keep responses outside Git. Score with `python3 -B scripts/check_routes.py --responses /path/to/responses.json`.

The scorer checks the group, specialist and presence of a next step. Review that step against the [behavior criteria](tests/benchmark_routes.json) separately. A correct first step clarifies the operation before sizing and separates memory from retrieval when their goals differ.

## Earlier checks

2026-12-09. This release contains two suite entry points and 15 skill folders. Both use the same public distribution for internal and external users.

- All 15 skill frontmatter/name checks passed.
- An independent assistant reviewed the hosted-connection and own-data routes, checked relative links and scanned the package for private identifiers and credential patterns.
- All 12 included own-data offline tests passed on Node 24.
- A separate offline walkthrough ran the shipped CSV preview (2 sources, 2 chunks), doctor without credentials, and index-definition generation in a temporary directory. No network or paid calls were made.
- Missing validation-page and simulated-demo links were fixed. Output-protection wording was corrected: the CLI blocks its own tool folder, while users must select paths outside the entire checkout.

These checks establish packaging and offline behavior, not live service readiness, production safety or answer quality. Each adopter must verify their own connection, selected layers, permissions and workload. The guide does not include PDF/S3/Workflows ingestion. Exact caching does not establish semantic-cache safety. Public instructions contain no account access.

## Unified suite update, December 10, 2026

The 15 existing skill folders are preserved. A sixteenth folder, `couchbase-ai`, adds one entry point; Setup and AIDP remain separate routing groups inside one repository. Detailed journey, waiting, credential, decision, failure and evaluation references were added. All live benchmark targets remain explicitly pending until measured.

Executed locally on Node 24.22.3: all 12 shipped own-data tests passed; 15/15 additional synthetic parser/preview expectations passed. This includes deliberate rejection of selected nested values, not support for arbitrary nested import. No paid calls or new cloud resources were made for these checks. T8 routing-only calls subsequently scored 15/20, then 16/20 on a labelled development retry, below the 19/20 gate. No further routing retries are planned. T7 independent app builds remain untested.

Public README/evidence contains no customer records or account credentials. Internal and external users install the same package and supply their own permissions. Private benchmark links are optional provenance, not setup dependencies. This branch is a partial program deliverable, not the final live-test closeout.

## Packaging and recovery guidance, December 10

The offline package validator found 16 unique skills and 111 valid local links before the internal audit reports were moved to private benchmark evidence. Ten package tests passed. Eight interrupted-journey scenarios are frozen but not yet executed. New operation-evidence, hosted acceptance and trace completeness guidance does not establish live service readiness.

## Clean installation layout, December 10

The documented installation copies only the 16 skill folders. A temporary installation test found that the AIDP router's former repository-root evidence link did not survive that copy. It now uses the public review-branch evidence URL, and installation instructions explicitly select the 16-skill review branch until it is merged. No installed user folders or default branch were changed.

The validator now checks both the checkout and a clean copy-only-skills layout. Thirteen package tests passed, including a regression that rejects a root-relative evidence link even when it exists in the checkout, a working cross-skill reference and an external evidence link. The current package passes 101 repository-local links and 67 installed-layout links. Remote URL availability and live routing remain separate checks.

## Local unified installation, December 10

The reviewed 16-skill package was installed locally: seven additions and nine replacements, with the replaced folders backed up privately. All installed file hashes match the reviewed source. Twenty-seven unrelated skill directories were outside the migration target. Six migration regression tests passed; package validation passed 109 repository links and 75 installed-layout links. This verifies file installation, not live routing or discovery inside already-running assistant sessions. The default GitHub branch remains unchanged pending review.
