"""Exercise the published handoff graph in a fresh skills-only install."""
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / 'scripts/suite-manifest.json').read_text())
ROUTERS = MANIFEST['suite_routers']
VECTOR = ROUTERS['vector-search']


class RouterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.skills = Path(cls.tmp.name) / 'skills'
        shutil.copytree(ROOT / 'skills', cls.skills)

    def destinations(self, owner):
        entry = self.skills / owner / 'SKILL.md'
        links = re.findall(r'\]\((\.\./[a-z0-9-]+/SKILL\.md)\)', entry.read_text())
        targets = [(entry.parent / link).resolve() for link in links]
        for target in targets:
            self.assertTrue(target.is_file(), target)
            self.assertEqual(target.parent.parent, self.skills.resolve())
        return {target.parent.name for target in targets}

    def test_shared_entry_and_each_guide_reach_their_router(self):
        self.assertEqual(set(ROUTERS), {'couchbase-setup', 'vector-search', 'aidp-with-your-data'})
        self.assertEqual(len(set(ROUTERS.values())), 3)
        entry = MANIFEST['entry_point']
        targets = self.destinations(entry)
        for suite, router in ROUTERS.items():
            with self.subTest(suite=suite):
                self.assertIn(router, targets)
                guide = (ROOT / 'suites' / suite / 'README.md').read_text()
                self.assertIn(f'](../../skills/{router}/SKILL.md)', guide)
                self.assertIn('](../../README.md#install-once)', guide)
                self.assertIn(f"{MANIFEST['skill_count']} skills", guide)

    def test_vector_jobs_enter_through_the_vector_router(self):
        for owner in [MANIFEST['entry_point'], ROUTERS['couchbase-setup'],
                      ROUTERS['aidp-with-your-data'], 'couchbase-search-cache']:
            with self.subTest(owner=owner):
                links = self.destinations(owner)
                self.assertIn(VECTOR, links)
                self.assertNotIn('couchbase-vector-search', links)

    def test_search_can_resume_after_each_prerequisite(self):
        targets = self.destinations(VECTOR)
        for name in ['vector-search', 'connection', 'readiness', 'bring-your-data',
                     'model-services', 'evaluation', 'operations', 'billing',
                     'search-cache', 'aidp-suite', 'aidp-setup']:
            self.assertIn('couchbase-' + name, targets)
        self.assertNotIn(VECTOR, targets)
        self.assertNotIn(MANIFEST['entry_point'], targets)
        self.assertIn(VECTOR, self.destinations('couchbase-vector-search'))

    def test_specialists_for_saved_cases_still_exist(self):
        cases = json.loads((ROOT / 'tests/vector_routes.json').read_text())['cases']
        groups = {'setup': ROUTERS['couchbase-setup'], 'vector': VECTOR,
                  'aidp': ROUTERS['aidp-with-your-data']}
        for case in cases:
            with self.subTest(case=case['id']):
                self.assertIn(case['expected_skill'], self.destinations(groups[case['expected_group']]))
