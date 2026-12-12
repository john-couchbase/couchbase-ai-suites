# Retrieval choices supported by the current test

On a fixed 300,000-record corpus, natural-question top-10 hit rates at 32 workers were 44.79% keyword, 84.62% vector and 74.94% merged. These measure whether the expected passage was retrieved, not whether an answer was correct. The mixed method beat keyword but underperformed vector on this set. In the same 300K comparison, exact-code top-10 rates were 100% keyword, 88.5% vector and 99% merged. A separate earlier 628K keyword run also found all 200 exact codes first; do not combine the two scales into one test.

Start natural-language retrieval with vectors, and codes or exact terms with keyword. Known document IDs can use direct lookup. Recommend merged retrieval only after a representative mixed workload demonstrates a benefit; a single offline follow-up with vector weighted twice as much as keyword reached 81.78% natural-question hit@10 and 97% exact-code hit@10 on saved candidate lists. It improved the original merge but still trailed vector alone on natural questions. This is an exposed-set replay with no new latency measurement, not an independent validation. Keep tenant filters and authorization identical across methods. Weight selection on exposed cases is development; validate on held-out questions.

A higher passage hit rate does not automatically fix the reader. Compare answers on the same questions, sources budget, model and rubric, changing only retrieval. When replaying saved native results, label the replay and do not report new live search latency. Cite only source IDs actually supplied and abstain when evidence is insufficient.

Memory may return both old facts and corrections. Resolve current facts using authoritative correction provenance and effective time or revision, not retrieval rank or ingestion time. Historical questions may legitimately need the old value.

Evidence: [300K search report](https://github.com/john-couchbase/couchbase-memory-benchmark/blob/bench/final-suite-program-20261210/research/final-ai-suites-20261210/t1-search/recovery-v3/FINAL-Search.md). Access to this benchmark repository may be restricted; the guidance above is self-contained. These are workload-specific observations, not a production capacity claim or a claim that every release gate passed.

A code-pattern router replay on the saved 3,652 queries produced 3,122 top-10 hits versus 3,098 for vector alone: 200/200 code hits and 2,922/3,452 natural hits. The code format was inspected before the rule was frozen, so this is development evidence only. No fresh search latency or independent validation is claimed.

The vector-answer follow-up graded all 50 answers and found 41 faithful (82%), below its 85% target. Inspect whether misses arise in retrieval, reader inference, or rubric scope before changing a component; abstention must be reported alongside answer coverage and false abstentions.

The final exposed-set attempt combined top-20 vector passages with stricter abstention and scored 40/50 faithful (80%), versus 41/50 with the earlier top-10 approach. Coverage at least 4/5 fell from 34/50 to 29/50. One of two abstentions overlooked retrieved evidence in an AI audit; human review remains pending. More context and stronger refusal wording are not established improvements. These paired development results cannot isolate the effect of either change or estimate run-to-run noise.
