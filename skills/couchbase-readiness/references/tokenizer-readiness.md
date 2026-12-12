# Prepare tokenizer dependencies only when needed

Use this check when the selected adapter counts tokens or chunks text with a local tokenizer. It is not a requirement for every Couchbase application or suite installation.

Record the tokenizer package version, encoding/model mapping and vocabulary revision expected by that adapter. Verify existing cache files against the package's published checksums or a previously verified manifest. If files are missing, make any permitted download an explicit preparation step using the authoritative source; then test loading the pinned tokenizer offline in the same runtime that will run the workload. Do not silently download dependencies during a supposedly offline test.

If preparation is unavailable, mark dependent checks unrun and state what is missing. Do not substitute a different encoding or call a byte-based estimate an exact token count. Preserve successful independent checks separately. Provider-reported usage remains distinct from local tokenizer counts, which can omit service-added prompts and other overhead.
