import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1]/'scripts/validate_suite.py'
spec=importlib.util.spec_from_file_location('suite_validator',SCRIPT)
validator=importlib.util.module_from_spec(spec);spec.loader.exec_module(validator)

class PackageTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/'package';self.root.mkdir()
        self.names=['skill-'+str(i) for i in range(16)]
        (self.root/'scripts').mkdir()
        (self.root/'scripts/suite-manifest.json').write_text(json.dumps({'skill_count':16,'skills':self.names}))
        for name in self.names:
            p=self.root/'skills'/name;p.mkdir(parents=True)
            (p/'SKILL.md').write_text('---\nname: '+name+'\ndescription: Example\n---\n# Example\n')
    def test_valid_package(self):
        self.assertTrue(validator.validate(self.root)['valid'])
    def test_missing_skill(self):
        (self.root/'skills/skill-0/SKILL.md').unlink()
        self.assertFalse(validator.validate(self.root)['valid'])
    def test_duplicate_frontmatter_name(self):
        (self.root/'skills/skill-1/SKILL.md').write_text('---\nname: skill-0\n---\n')
        result=validator.validate(self.root)
        self.assertIn('duplicate_names',[e['kind'] for e in result['errors']])
    def test_broken_local_link(self):
        (self.root/'README.md').write_text('[missing](missing.md)')
        self.assertFalse(validator.validate(self.root)['valid'])
    def test_link_to_private_external_path_rejected_without_read(self):
        (self.root/'README.md').write_text('[outside](../private.md)')
        result=validator.validate(self.root)
        self.assertEqual(result['errors'][0]['kind'],'outside_package_link')
    def test_markdown_external_anchor_and_code_examples(self):
        (self.root/'README.md').write_text('[site](https://example.com/) [anchor](#hello)\n```md\n[example](missing.md)\n```\n[real](skills/skill-0/SKILL.md#example)')
        result=validator.validate(self.root)
        self.assertTrue(result['valid']);self.assertEqual(result['local_file_links_checked'],1)
    def test_reference_style_missing(self):
        (self.root/'README.md').write_text('[test][ref]\n\n[ref]: missing.md')
        self.assertFalse(validator.validate(self.root)['valid'])
    def test_repo_root_evidence_link_fails_documented_installation(self):
        (self.root/'RESULTS.md').write_text('Valid repository-only evidence')
        (self.root/'skills/skill-0/SKILL.md').write_text('---\nname: skill-0\ndescription: Example\n---\n[evidence](../../RESULTS.md)')
        result=validator.validate(self.root)
        self.assertFalse(result['valid'])
        kinds=[e['kind'] for e in result['errors']]
        self.assertIn('installed_link_outside_skills',kinds)
        self.assertNotIn('missing_link',kinds)  # Repo target exists; installed copy does not carry it.
    def test_cross_skill_reference_survives_clean_installation(self):
        (self.root/'skills/skill-0/SKILL.md').write_text('---\nname: skill-0\ndescription: Example\n---\n[other](../skill-1/SKILL.md)')
        result=validator.validate(self.root)
        self.assertTrue(result['valid']);self.assertEqual(result['installed_file_links_checked'],1)
    def test_public_evidence_link_needs_no_installed_root_file(self):
        (self.root/'skills/skill-0/SKILL.md').write_text('---\nname: skill-0\ndescription: Example\n---\n[evidence](https://github.com/example/suite/blob/review/RESULTS.md)')
        self.assertTrue(validator.validate(self.root)['valid'])
    def test_installed_inventory_only_names_no_reads_or_mutations(self):
        installed=Path(self.temp.name)/'installed';installed.mkdir()
        (installed/'skill-0').mkdir();(installed/'unrelated').mkdir()
        (installed/'skill-0/private.env').write_text('synthetic-private-content')
        before=(installed/'skill-0/private.env').read_bytes()
        original=Path.read_text
        def safe_read(path,*args,**kwargs):
            if str(path).startswith(str(installed)):
                raise AssertionError('Installed file read')
            return original(path,*args,**kwargs)
        with patch.object(Path,'read_text',safe_read):result=validator.inventory(self.root,installed)
        self.assertEqual(result['replace_after_backup_and_comparison'],['skill-0'])
        self.assertEqual(result['preserve'],['unrelated']);self.assertEqual(result['delete'],[])
        self.assertEqual((installed/'skill-0/private.env').read_bytes(),before)
        self.assertEqual(len(result['add']),15)
    def test_symlink_is_preserved_not_followed(self):
        installed=Path(self.temp.name)/'installed';installed.mkdir()
        (installed/'skill-0').symlink_to('/nonexistent-private-directory')
        result=validator.inventory(self.root,installed)
        self.assertEqual(result['manual_review'],['skill-0']);self.assertEqual(result['preserve'],['skill-0'])
        self.assertNotIn('skill-0',result['add'])
    def test_missing_installed_directory_is_only_add_plan(self):
        result=validator.inventory(self.root,Path(self.temp.name)/'missing')
        self.assertFalse(result['installed_directory_exists']);self.assertEqual(len(result['add']),16)

if __name__=='__main__':unittest.main()
