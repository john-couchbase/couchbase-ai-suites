# Public release checks

2026-12-09. This release contains two suite entry points and 15 skill folders. Both use the same public distribution for internal and external users.

- All 15 skill frontmatter/name checks passed.
- An independent assistant reviewed the hosted-connection and own-data routes, checked relative links and scanned the package for private identifiers and credential patterns.
- All 12 included own-data offline tests passed on Node 24.
- A separate offline walkthrough ran the shipped CSV preview (2 sources, 2 chunks), doctor without credentials, and index-definition generation in a temporary directory. No network or paid calls were made.
- Missing validation-page and simulated-demo links were fixed. Output-protection wording was corrected: the CLI blocks its own tool folder, while users must select paths outside the entire checkout.

These checks establish packaging and offline behavior, not live service readiness, production safety or answer quality. Each adopter must verify their own connection, selected layers, permissions and workload. The guide does not include PDF/S3/Workflows ingestion. Exact caching does not establish semantic-cache safety. Public instructions contain no account access.
