# One canonical installation

Canonical repository: [john-couchbase/couchbase-ai-suites](https://github.com/john-couchbase/couchbase-ai-suites). Canonical entry point: `couchbase-ai`. Setup and AIDP are linked groups inside this repository, not separate installs.

Keep the existing skill names so external links and installed references can migrate without a new naming scheme. Replace old installation instructions with this repository, not a second copied skill collection. Preserve existing user modifications before updating installed folders.

## Legacy locations

- `john-couchbase/couchbase-aidp-setup`: dedicated legacy setup repository. Compare unique operational guidance before redirecting its README and archiving. Do not publish its private history or credentials into the public suite.
- `john-couchbase/agent-skills`: mixed repository containing unrelated design and workflow skills. Retire only duplicated Couchbase setup/AI entry points; do not delete the entire repository.
- `john-couchbase/codex-request-skills`: unrelated request/planning skills; not a duplicate Couchbase suite.
- The benchmark repository remains the evidence system of record. It is not an installation alternative and must not be removed.

Status: canonical public package is published on the review branch. Local installation of all 16 skills is complete, with verified hashes and private backups; unrelated skills were preserved. The default branch has not been merged. Legacy remote redirects/archival remain pending so external users are not redirected to an unmerged default-branch layout. Destructive deletion is unnecessary for a single entry point and would lose history.
