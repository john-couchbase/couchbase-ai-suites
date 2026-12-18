"""Run the offline helper in a fresh, skills-only installation."""
from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class VectorPlanning(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        target = Path(cls.temp.name) / 'skills'
        shutil.copytree(ROOT / 'skills', target)
        cls.script = target / 'couchbase-vector-search/scripts/advise.py'

    def run_plan(self, *options, success=True):
        run = subprocess.run([sys.executable, '-IB', str(self.script), *options],
                             cwd=self.temp.name, capture_output=True, text=True,
                             timeout=5, env={'CB_PASSWORD': 'test-only-do-not-disclose'})
        self.assertNotIn('test-only-do-not-disclose', run.stdout + run.stderr)
        if not success:
            self.assertEqual(run.returncode, 2)
            return
        self.assertEqual(run.returncode, 0, run.stderr)
        return json.loads(run.stdout)

    def test_no_speculation(self):
        for args in ([], ['--need','similar'], ['--need','sparse'],
                     ['--need','similar','--filter','unsure']):
            with self.subTest(args=args):
                plan = self.run_plan(*args)
                self.assertIsNone(plan['candidate'])
                self.assertTrue(plan['next'])

    def test_avoid_vector_when_unneeded(self):
        for intent in ('key', 'terms'):
            plan = self.run_plan('--need',intent)
            self.assertIsNone(plan['candidate'])
            self.assertTrue(plan['alternative'])
            self.assertFalse(plan['checks'])

    def test_scale_alone_does_not_determine_index(self):
        for count in ('10000','1000000000'):
            for how, index in [('none','Hyperscale'),('broad','Hyperscale'),
                               ('first','Composite'),('selective','Composite')]:
                with self.subTest(count=count,how=how):
                    plan = self.run_plan('--need','similar','--filter',how,'--documents',count)
                    self.assertEqual(plan['candidate'],index+' Vector Index')
                    self.assertEqual(plan['status'],'offline plan')

    def test_device_filter_example(self):
        plan = self.run_plan('--need','similar','--filter','first','--documents','1000000',
                             '--eligible','400','--access','sdk','--target','capella',
                             '--embeddings','supplied')
        self.assertEqual(plan['candidate'],'Composite Vector Index')
        self.assertIn('0.04%',plan['remaining'])
        self.assertEqual(len(plan['guides']),1)
        checks = ' '.join(plan['checks']).lower()
        self.assertIn('database credentials',checks)
        self.assertNotIn('model service key',checks)
        self.assertNotIn('management key',checks)

    def test_combined_requirements(self):
        for args in (['--need','hybrid'],['--need','similar','--geo']):
            plan = self.run_plan(*args,'--filter','first')
            self.assertEqual(plan['candidate'],'Search Vector Index')
            self.assertIn('knn filter',' '.join(plan['checks']))
            self.assertNotIn('provider',plan['next'].lower())
            self.assertIsNone(self.run_plan(*args,'--documents','200000000')['candidate'])

    def test_required_terms_even_without_scalar_filter(self):
        plan = self.run_plan('--need', 'hybrid', '--filter', 'none')
        self.assertEqual(plan['candidate'], 'Search Vector Index')
        self.assertIn('knn filter', ' '.join(plan['checks']))

    def test_scoped_access_by_path(self):
        for model in ('supplied','local','capella','provider'):
            for access in ('offline','sdk','console'):
                with self.subTest(model=model,access=access):
                    plan = self.run_plan('--need','similar','--filter','none','--access',access,
                                         '--target','capella','--embeddings',model)
                    checks = ' '.join(plan['checks'])
                    self.assertEqual('database credentials' in checks,access=='sdk')
                    self.assertEqual('Model Service key' in checks,model=='capella' and access!='offline')
                    self.assertEqual('provider' in checks,model=='provider' and access!='offline')

    def test_server_doc_and_unknown_target(self):
        opts = ['--need','similar','--filter','broad','--access','sdk']
        unknown = self.run_plan(*opts)
        self.assertEqual(len(unknown['guides']),2)
        server = self.run_plan(*opts,'--target','server')
        self.assertEqual(len(server['guides']),1)
        self.assertIn('/server/',server['guides'][0])
        self.assertNotIn('Capella',' '.join(server['checks']))

    def test_revise_one_requirement_at_a_time(self):
        base = ['--target', 'capella', '--documents', '1000000', '--need', 'similar']
        wide = self.run_plan(*base, '--filter', 'broad')
        narrow = self.run_plan(*base, '--filter', 'first')
        mapped = self.run_plan(*base, '--filter', 'first', '--geo')
        self.assertEqual([r['candidate'] for r in (wide, narrow, mapped)],
                         ['Hyperscale Vector Index', 'Composite Vector Index', 'Search Vector Index'])
        for result in (wide, narrow, mapped):
            self.assertIn('synthetic', result['next'])
            self.assertNotIn('credentials', result['next'])
        live_plan = self.run_plan(*base, '--filter', 'first', '--geo', '--access', 'sdk')
        self.assertEqual(mapped['candidate'], live_plan['candidate'])
        self.assertIn('vectors', live_plan['next'])
        self.assertIn('database credentials', ' '.join(live_plan['checks']))

    def test_inconsistent_or_empty_filters(self):
        for args in (['--eligible','2'],['--documents','0'],['--documents','42','--eligible','43'],
                     ['--documents','42','--eligible','-1'],['--need','key','--geo'],
                     ['--need','similar','--filter','none','--documents','44','--eligible','2']):
            self.run_plan(*args,success=False)
        for n in ('0','100'):
            result = self.run_plan('--need','similar','--filter','selective','--documents','100',
                                   '--eligible',n)
            self.assertIsNone(result['candidate'])


if __name__ == '__main__':
    unittest.main()
