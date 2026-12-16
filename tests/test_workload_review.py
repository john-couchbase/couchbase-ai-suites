import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'skills/couchbase-operations/scripts/review_workload.py'
spec = importlib.util.spec_from_file_location('review_workload', SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class WorkloadReviewTest(unittest.TestCase):
    def test_blank_template_works_without_cluster_or_account(self):
        out = subprocess.check_output([sys.executable, '-B', str(SCRIPT), str(checker.TEMPLATE)])
        report = json.loads(out)
        self.assertEqual(report['capacity'], 'unverified')
        self.assertIn('operation', report['missing_target'])
        self.assertIsNone(report['raw_vector_bytes'])

    def test_record_and_request_counts_never_substitute_for_vectors(self):
        target = dict(operation='vector_search', records=2000, requests=10000,
                      dimensions=32, bits_per_component=32)
        report = checker.review(target)
        self.assertIn('vectors', report['missing_target'])
        self.assertIn('qps', report['missing_target'])
        self.assertIsNone(report['raw_vector_bytes'])

    def test_large_payload_does_not_mark_capacity_verified(self):
        target = dict(vectors=10**9, dimensions=128, bits_per_component=32)
        report = checker.review(target, dict(target, vectors=10**5))
        self.assertEqual(report['raw_vector_bytes'], 512000000000)
        self.assertEqual(report['differences'], ['vectors'])
        self.assertIn('evidence', report['missing_baseline'])
        self.assertIn('exceeds', ' '.join(report['notes']))
        self.assertEqual(report['capacity'], 'unverified')

    def test_each_binary_vector_is_byte_aligned(self):
        target = dict(vectors=3, dimensions=9, bits_per_component=1)
        self.assertEqual(checker.review(target)['raw_vector_bytes'], 6)

    def test_memory_and_retrieval_have_different_boundaries(self):
        target = dict(operation='agent_memory', timed_steps='write and recall', nodes=1)
        baseline = dict(operation='vector_search', timed_steps='lookup')
        report = checker.review(target, baseline)
        self.assertIn('users', report['missing_target'])
        self.assertNotIn('dimensions', report['missing_target'])
        self.assertIn('separate tests', ' '.join(report['notes']))
        self.assertIn('Single-node', ' '.join(report['notes']))

    def test_profile_equality_never_certifies_performance(self):
        profile = dict(operation='key_value', records=42, evidence='pilot')
        report = checker.review(profile, profile)
        self.assertFalse(report['differences'])
        self.assertEqual(report['capacity'], 'unverified')
        self.assertIn('avg_record_bytes', report['missing_target'])

    def test_unknown_task_asks_for_measurement_first(self):
        result = checker.review({}, {})
        self.assertIn("what will you measure?", result["notes"][0])
        self.assertIn("operation", result["missing_target"])
        self.assertNotIn("vectors", result["missing_target"])

    def test_compare_at_matched_recall_and_inputs(self):
        first = dict(operation="vector_search", timed_steps="lookup",
                     embeddings_id="A", recall_at_k=.98, warmup_policy="cold")
        second = dict(first, embeddings_id="B", recall_at_k=.90, warmup_policy="warm")
        notes = " ".join(checker.review(first, second)["notes"])
        self.assertIn("Recall differs", notes)
        self.assertIn("different controls: embeddings_id, warmup_policy", notes)
        self.assertIn("corpus_id", notes)

    def test_quality_target_is_not_a_measurement(self):
        first = dict(operation="vector_search", timed_steps="lookup", quality_goal="high")
        self.assertIn("Measure recall", " ".join(checker.review(first, first)["notes"]))

    def test_invalid_inputs(self):
        for invalid in [[], {'recall_at_k': True}, {'recall_at_k': 95}, {'bad_field': 10}, {'qps': float('nan')},
                        {'nodes': True}, {'vectors': -1}, {'vectors': 1.5},
                        {'vectors': 'large'}, {'operation': ' '}, {'top_k': 0}]:
            with self.subTest(profile=invalid), self.assertRaises(ValueError):
                checker.review(invalid)

    def test_routes_resolve_to_the_same_guide(self):
        for name in ['ai', 'suite', 'operations', 'aidp-suite', 'evaluation']:
            route = ROOT / 'skills' / ('couchbase-' + name) / 'SKILL.md'
            self.assertIn('references/workload-review.md)', route.read_text())


class MemoryComparisonTest(unittest.TestCase):
    def test_do_not_mix_memory_configurations(self):
        base = dict(operation='agent_memory', timed_steps='cycle', users=2,
                    memory_mode='native', sessions_per_user=2, query_set_id='sample')
        target = dict(base, memory_mode='assisted', sessions_per_user=4)
        result = checker.review(target, base)
        self.assertIn('correction_policy', result['missing_target'])
        self.assertNotIn('embeddings_id', result['missing_target'])
        self.assertIn('sessions_per_user', result['differences'])
        self.assertIn('native and assisted', ' '.join(result['notes']))
        self.assertNotIn('recall_at_k', ' '.join(result['notes']))

    def test_invalid_memory_inputs(self):
        for item in [dict(memory_mode='unknown'), dict(facts_per_user=0), dict(sessions_per_user=True)]:
            with self.assertRaises(ValueError):
                checker.review(item)

    def test_memory_comparison_links(self):
        guide = 'couchbase-agent-memory/references/compare-memory.md'
        for route in ('couchbase-ai/SKILL.md', 'couchbase-operations/references/workload-review.md'):
            self.assertIn(guide, (ROOT / 'skills' / route).read_text())
        self.assertIn('references/compare-memory.md', (ROOT / 'skills/couchbase-agent-memory/SKILL.md').read_text())


if __name__ == '__main__':
    unittest.main()
