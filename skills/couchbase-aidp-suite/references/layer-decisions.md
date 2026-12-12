# Choosing between layers

## Retrieval

Exact product/order IDs: key-value or SQL first. Keyword is a candidate for codes, names and error strings; preserve case, punctuation and leading zeros where meaningful. Start with dense vectors for everyday natural-language questions and paraphrases. For genuinely mixed queries, test both baselines and a vector-weighted merge before recommending fusion. Freeze weights and any reciprocal-rank-fusion (RRF) constant, preserve stable source IDs and deterministic tie-breaking. Do not assume adding keyword results improves vector retrieval; see [measured retrieval choices](retrieval-evidence.md). Apply authorization to both candidate lists and source fetches, not only after fusion. Never mix raw keyword and vector scores as though they share a scale.

Compare keyword, full vectors, merged, binary quantization (BQ) and BQ plus full-vector rescoring only where the installed service actually supports each. Preserve full vectors for rescoring. The final-test protocol starts with a shortlist of at least 40 and permits one labeled 160-candidate rerun on a missed gate. These are test settings, not proven universal defaults. One-bit vectors have 32 times fewer raw component bits than float32; index structures, IDs, full-vector storage, rescoring and runtime overhead mean this is NOT a measured 32x reduction in total index memory or cost.

The requested Server 8.5 variants (single-request score fusion, bivf-flat BQ and GSI sparse vectors) are treated as private preview in this program. Verify availability, public documentation and permission before use or publication of preview-specific details. Do not recommend them as generally available or fabricate API syntax. If access is missing, mark the variant Not verified and test supported alternatives with separate labels.

## Models and SQL

Start with a small available Model Service model. Compare a larger allowed model only after pricing and freezing the same workload. Native SQL AI Functions suit batches; direct chat serves interactive answering. The recent public-data baseline was roughly 57% classification accuracy despite zero request errors. An allowed-label list is a proposed improvement, not proof it solves wrong or invented labels. Report both correct-but-wrong-choice and invalid-label failures.

Low summary coverage may involve truncation, prompt, model or evaluation issues. Measure input length and inspect ingestion/context before attributing cause. Temperature zero is not guaranteed determinism. Report repeated-run ranges.

## Loading and dependencies

JSON/CSV: shipped local preview and insert-only import. Nested fields need explicit flattening/mapping; do not stringify arbitrary objects into embeddings without consent. PDF: inspect text extraction, page provenance and unsupported/scanned content; a PDF is not a JSON row. S3: confirm the exact bucket/prefix, read permission, region, object access and any encryption-key dependency. Temporary AWS credentials also need their session token and unexpired lifetime. Capella Workflows has separate deployment/service prerequisites. A general AWS account login is not evidence that the Workflow can read an object.

Do not repeat an old “no AWS access” claim without a current probe. Distinguish AWS access, Capella integration credentials, Eventing prerequisites and billing permissions. Directly seeded documents do not establish PDF/S3 ingestion.

## Memory, actions and cache

Memory stores per-user context; Search retrieves shared evidence. Trace storage, recall, selection and reader errors separately. MCP read-only permission is enforced in database/application controls, not merely a tool description. A read-only tool cannot perform a write; a requested action needs separately authorized write scope and verified receipts. Exact caching applies to scoped repeats, not unseen questions; semantic caching remains off unless evaluated safely.

## Public references

- [AI Functions](https://docs.couchbase.com/ai/build/ai-functions.html)
- [Workflow data processing](https://docs.couchbase.com/ai/build/vectorization-service/data-processing.html)
- [S3 structured ingestion](https://docs.couchbase.com/ai/build/vectorization-service/vectorize-structured-data-s3.html)
- [Integration settings](https://docs.couchbase.com/ai/admin/manage-ai-integrations.html)

Documentation establishes supported setup guidance, not benchmark outcomes. Recheck versions and account capabilities before provisioning.
