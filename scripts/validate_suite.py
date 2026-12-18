#!/usr/bin/env python3
"""Offline package validation and name-only installation inventory. Never installs."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import tempfile
from urllib.parse import unquote, urlsplit

DEFAULT_ROOT = Path(__file__).resolve().parents[1]


def contained(path, root):
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def load_manifest(root):
    return json.loads((root / 'scripts/suite-manifest.json').read_text())


def skill_names(root):
    directory = root / 'skills'
    if not directory.is_dir():
        return []
    return sorted(entry.name for entry in os.scandir(directory)
                  if entry.is_dir(follow_symlinks=False))


def frontmatter_name(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != '---':
        return None
    try:
        end = lines.index('---', 1)
    except ValueError:
        return None
    names = []
    for line in lines[1:end]:
        match = re.fullmatch(r'name:\s*([a-z0-9-]+)\s*', line)
        if match:
            names.append(match.group(1))
    return names[0] if len(names) == 1 else None


def link_targets(text):
    # Ignore literal examples in fenced code. Validate file destinations, not heading anchors.
    text = re.sub(r'^\s*(```|~~~)[\s\S]*?^\s*\1\s*$', '', text, flags=re.MULTILINE)
    targets = []
    for raw in re.findall(r'!?\[[^\]\n]*\]\(([^\n]*?)\)', text):
        raw = raw.strip()
        if raw.startswith('<') and '>' in raw:
            targets.append(raw[1:raw.index('>')])
        elif raw:
            targets.append(raw.split()[0])
    for raw in re.findall(r'^\s*\[[^\]\n]+\]:\s*(\S+)', text, flags=re.MULTILINE):
        targets.append(raw.strip('<>'))
    return targets


def validate_installed_layout(root):
    """Test the documented copy-only-skills installation in a clean directory."""
    errors = []
    checked = 0
    with tempfile.TemporaryDirectory(prefix='couchbase-suite-install-check-') as temp:
        installed = Path(temp)/'skills'
        shutil.copytree(root/'skills', installed, symlinks=True,
                        ignore=shutil.ignore_patterns('.git', 'node_modules', '.venv', '__pycache__'))
        for base, directories, filenames in os.walk(installed, followlinks=False):
            for name in directories[:]:
                path = Path(base)/name
                if path.is_symlink():
                    errors.append({'kind': 'installed_symlink', 'path': str(path.relative_to(installed))})
                    directories.remove(name)
            for name in filenames:
                path = Path(base)/name
                if path.is_symlink():
                    errors.append({'kind': 'installed_symlink', 'path': str(path.relative_to(installed))})
                    continue
                if not name.endswith('.md'):
                    continue
                for target in link_targets(path.read_text()):
                    url = urlsplit(target)
                    if url.scheme or url.netloc or not url.path:
                        continue
                    checked += 1
                    destination = path.parent/unquote(url.path)
                    if not contained(destination, installed):
                        errors.append({'kind': 'installed_link_outside_skills', 'source': str(path.relative_to(installed)), 'target': target})
                    elif not destination.exists():
                        errors.append({'kind': 'installed_missing_link', 'source': str(path.relative_to(installed)), 'target': target})
    return {'errors': errors, 'local_file_links_checked': checked}


def validate(root):
    root = root.resolve()
    manifest = load_manifest(root)
    expected = manifest['skills']
    errors = []
    if not expected or manifest.get('skill_count') != len(expected) or len(set(expected)) != len(expected):
        errors.append({'kind': 'manifest', 'message': 'Skill count must match the unique canonical names'})
    if 'entry_point' in manifest and manifest['entry_point'] not in expected:
        errors.append({'kind': 'manifest', 'message': 'Entry point missing from the skill list'})
    folders = skill_names(root)
    if sorted(expected) != folders:
        errors.append({'kind': 'folders', 'missing': sorted(set(expected)-set(folders)),
                       'unexpected': sorted(set(folders)-set(expected))})
    names = []
    for folder in folders:
        path = root / 'skills' / folder / 'SKILL.md'
        if not contained(path, root) or path.is_symlink() or not path.is_file():
            errors.append({'kind': 'skill_file', 'path': str(path.relative_to(root))})
            continue
        name = frontmatter_name(path.read_text())
        names.append(name)
        if name != folder:
            errors.append({'kind': 'name', 'folder': folder, 'message': 'Frontmatter name must match folder exactly'})
    if len(names) != len(set(names)):
        errors.append({'kind': 'duplicate_names'})
    checked = 0
    markdown_files = 0
    for base, directories, filenames in os.walk(root, followlinks=False):
        directories[:] = sorted(d for d in directories if d not in ('.git', 'node_modules', '.venv', '__pycache__')
                                and not (Path(base)/d).is_symlink())
        for filename in sorted(filenames):
            if not filename.endswith('.md'):
                continue
            path = Path(base)/filename
            if path.is_symlink() or not contained(path, root):
                errors.append({'kind': 'unsafe_markdown', 'path': str(path.relative_to(root))})
                continue
            markdown_files += 1
            for target in link_targets(path.read_text()):
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path:
                    continue
                destination = path.parent / unquote(url.path)
                checked += 1
                if not contained(destination, root):
                    errors.append({'kind': 'outside_package_link', 'source': str(path.relative_to(root)), 'target': target})
                elif not destination.exists():
                    errors.append({'kind': 'missing_link', 'source': str(path.relative_to(root)), 'target': target})
    installation = validate_installed_layout(root) if (root/'skills').is_dir() else {'errors': [], 'local_file_links_checked': 0}
    errors.extend(installation['errors'])
    return {'valid': not errors, 'installed_file_links_checked': installation['local_file_links_checked'], 'skill_folders': len(folders), 'unique_skill_names': len(set(names)),
            'markdown_files_checked': markdown_files, 'local_file_links_checked': checked,
            'scope': 'Offline package names plus repository and clean copy-only-skills links; not routing, live service or remote-link validation',
            'errors': errors}


def inventory(root, installed):
    """Read directory entry names only. Never open, follow or change installed files."""
    expected = sorted(load_manifest(root)['skills'])
    existing = set()
    symlinks = set()
    blockers = set()
    present = installed.is_dir()
    if present:
        with os.scandir(installed) as entries:
            for entry in entries:
                if entry.is_symlink():
                    symlinks.add(entry.name)
                elif entry.is_dir(follow_symlinks=False):
                    existing.add(entry.name)
                elif entry.name in expected:
                    blockers.add(entry.name)
    canonical = set(expected)
    occupied = existing | symlinks | blockers
    return {'mode': 'dry-run only; no files opened inside the installed directory and no mutations',
            'installed_directory_exists': present,
            'add': sorted(canonical-occupied),
            'replace_after_backup_and_comparison': sorted(canonical & existing),
            'preserve': sorted(existing-canonical | symlinks | blockers),
            'manual_review': sorted(canonical & (symlinks | blockers)),
            'delete': [],
            'note': 'Names alone cannot establish local modifications or version equality. Back up and compare before any authorized installation.'}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['validate','inventory'])
    parser.add_argument('--root', type=Path, default=DEFAULT_ROOT)
    parser.add_argument('--installed', type=Path, default=Path.home()/'.codex/skills')
    args = parser.parse_args(argv)
    result = validate(args.root) if args.action == 'validate' else inventory(args.root,args.installed)
    print(json.dumps(result, indent=2))
    return 1 if args.action == 'validate' and not result['valid'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
