import json
from pathlib import Path
import subprocess
import sys
import unittest

from scripts.check_routes import DEFAULT, score


class RouteScoringTest(unittest.TestCase):
    def setUp(self):
        self.cases = json.loads(DEFAULT.read_text())["cases"]

    def test_requests_only(self):
        output = subprocess.check_output([sys.executable, "-B", "scripts/check_routes.py"],
                                         cwd=DEFAULT.parents[1])
        questions = json.loads(output)
        self.assertEqual(len(questions), 3)
        self.assertEqual([set(q) for q in questions], [{"id", "request"}] * 3)

    def test_missing_or_incorrect_results_stay_in_denominator(self):
        first = dict(id="B01", group="setup", skill="couchbase-operations", next_step="Ask what to time.")
        self.assertEqual(score(self.cases, [first]), {"total": 3, "matched": 1, "missed": ["B02", "B03"]})
        for change in [dict(group="aidp"), dict(skill="couchbase-suite"), dict(next_step=" ")]:
            self.assertEqual(score(self.cases, [dict(first, **change)])["matched"], 0)
        with self.assertRaises(ValueError):
            score(self.cases, [first, first])
