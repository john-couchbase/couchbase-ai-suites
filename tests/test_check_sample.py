import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "skills/couchbase-operations/scripts/check_sample.py"
spec = importlib.util.spec_from_file_location("check_sample", SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class SampleCheck(unittest.TestCase):
    def setUp(self):
        self.plan = dict(sample_id="fixture", metric="recall_at_k", k=2,
                         minimum=.75, expected={"x": ["a", "b"], "y": ["d", "c"]})
        self.sample = dict(sample_id="fixture", settings_id="v1",
                           results={"x": ["b", "a"], "y": ["d", "b", "c"]})

    def test_local_nearest_neighbors(self):
        # Known answers on a tiny plane. No service, model call or downloaded input.
        vectors = dict(a=(0, 0), b=(1, 0), c=(0, 2), d=(0, 3))
        results = {}
        for name, (x, y) in {"x": (0, 0), "y": (0, 3)}.items():
            def distance(key):
                u, v = vectors[key]
                return (u - x)**2 + (v - y)**2
            results[name] = sorted(vectors, key=distance)[:2]
        out = checker.check(self.plan, dict(self.sample, results=results))
        self.assertEqual((out["sample_check"], out["quality"], out["capacity"]),
                         ("pass", 1, "unverified"))

    def test_hit_and_recall_at_cutoff_are_distinct(self):
        self.assertEqual(checker.check(self.plan, self.sample)["quality"], .75)
        hits = checker.check(dict(self.plan, metric="hit_at_k"), self.sample)
        self.assertEqual(hits["quality"], 1)
        self.assertEqual(checker.check(dict(self.plan, minimum=.76), self.sample)["sample_check"], "hold")

    def test_incomplete_runs_stop_even_above_floor(self):
        for extra, count in [({}, "missing"), ({"y": None}, "errors")]:
            out = checker.check(dict(self.plan, minimum=.4),
                                dict(self.sample, results={"x": ["a", "b"], **extra}))
            self.assertEqual((out["sample_check"], out[count], out["quality"]), ("hold", 1, .5))

    def test_wrong_sample_or_invalid_input(self):
        for key, value in [("k", True), ("k", 3), ("minimum", float("nan")),
                           ("minimum", 0), ("sample_id", "other"), ("expected", {}),
                           ("expected", {"x": ["a", "a"], "y": ["d", "c"]})]:
            with self.assertRaises(ValueError):
                checker.check(dict(self.plan, **{key: value}), self.sample)
        for change in [dict(settings_id=""), dict(results={"x": ["a", "a"]}),
                       dict(results={"z": ["a"]}), dict(results={"x": "a"})]:
            with self.assertRaises(ValueError):
                checker.check(self.plan, dict(self.sample, **change))

    def test_cli_exit_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan, sample = [Path(tmp) / name for name in ("plan.json", "result.json")]
            plan.write_text(json.dumps(self.plan))
            for text, status in [(json.dumps(self.sample), 0),
                                 (json.dumps(dict(self.sample, results={"x": [], "y": []})), 1),
                                 ('{"results":{"x":[],"x":[]}}', 2)]:
                sample.write_text(text)
                run = subprocess.run([sys.executable, "-B", str(SCRIPT), plan, sample],
                                     capture_output=True, text=True)
                self.assertEqual(run.returncode, status)
