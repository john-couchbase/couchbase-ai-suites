import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/couchbase-agent-memory/scripts/check_memory.py"
spec = importlib.util.spec_from_file_location("check_memory", SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class MemorySample(unittest.TestCase):
    def setUp(self):
        self.receipt = dict(sample_id="delivery-window-v1", system_id="a", settings_id="baseline",
                            source="offline", mode="native",
                            results=dict(store=True, recall=["Tuesday morning"], correct=True,
                                         updated=["Friday evening"], isolated=[], forget=True, forgotten=[]))

    def test_expected_order_and_fresh_sessions(self):
        steps = checker.PLAN["steps"]
        self.assertEqual([s["id"] for s in steps], list(self.receipt["results"]))
        self.assertEqual([s["user"] for s in steps], list("AAAABAA"))
        self.assertEqual([s["session"] for s in steps], list("1223134"))
        report = checker.check(self.receipt)
        self.assertEqual((report["sample_check"], report["capacity"]), ("pass", "unverified"))

    def test_every_missing_or_failed_step_blocks(self):
        for step in self.receipt["results"]:
            for value in [None, False if step in ("store", "correct", "forget") else ["wrong"]]:
                observed = dict(self.receipt["results"], **{step: value})
                self.assertEqual(checker.check(dict(self.receipt, results=observed))["sample_check"], "hold")

    def test_isolation_and_forget(self):
        for step in ("isolated", "forgotten"):
            self.receipt["results"][step] = ["Tuesday morning"]
            self.assertEqual(checker.check(self.receipt)["checks"][step], "leak")

    def test_distinct_native_and_assisted_results(self):
        assisted = dict(self.receipt, mode="assisted", results=self.receipt["results"].copy())
        self.receipt["results"]["updated"] = ["Tuesday morning", "Friday evening"]
        self.assertEqual(checker.check(assisted)["sample_check"], "pass")
        self.assertEqual(checker.check(self.receipt)["checks"]["updated"], "stale")

    def test_cli_missing_evidence_and_invalid_types(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.json"
            for results, code in [(self.receipt["results"], 0), ({}, 1), ({"forget": 1}, 2),
                                  ({"isolated": "timeout"}, 2), ({"unknown": True}, 2)]:
                path.write_text(json.dumps(dict(self.receipt, results=results)))
                run = subprocess.run([sys.executable, "-B", SCRIPT, path], capture_output=True)
                self.assertEqual(run.returncode, code)
                self.assertNotIn(b"Tuesday", run.stdout)
