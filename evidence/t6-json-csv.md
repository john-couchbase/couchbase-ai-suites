# T6 JSON/CSV offline checks

December 10, 2026. Project-authored synthetic records only. No network, model or cloud resource calls.

15/15 explicit parser/preview expectations passed: Unicode JSON/CSV, BOM, multiline quoted CSV, exact leading-zero IDs, unselected nested metadata, missing IDs/text, duplicate IDs, malformed CSV, duplicate headers, broken quotes, malformed/empty JSON and object-versus-array input. The existing own-data suite also passed 12/12 tests on Node 24.

Important limit: nested selected text is rejected, not automatically flattened. Some malformed CSV errors are general rather than row-numbered. These checks establish local input handling and mocked adapter contracts, not actual cloud ingestion, semantic quality, PDF/S3 or Workflows.

New program cost: $0 paid service usage. No resources created; no cleanup required.

[Raw checks and rerun script](https://github.com/john-couchbase/couchbase-memory-benchmark/tree/bench/final-suite-program-20261210/research/final-ai-suites-20261210/t6-json-csv)
