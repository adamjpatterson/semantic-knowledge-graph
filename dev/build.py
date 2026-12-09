#!/usr/bin/env python3
"""Synchronize managed package artifacts, or check them without writing files."""
import argparse
import os
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
PACKAGES = ('codex', 'claude-code', 'opencode')
MANAGED_DIRECTORIES = ('scripts', 'assets')
SHARED_FILES = (
    'requirements.txt',
    'references/modular-graphs.md',
    'references/update-graph.md',
    'references/visualization-template.md',
    'references/visualization-tools.md',
)


def raise_walk_error(error):
    raise error


def directory_files(directory):
    """Find managed files without following symlinks or including Python caches."""
    if directory.is_symlink():
        raise ValueError(f'Managed directory must not be a symlink: {directory}')
    if not directory.exists():
        return set()
    if not directory.is_dir():
        raise ValueError(f'Expected a managed directory: {directory}')
    result = set()
    for parent, directories, files in os.walk(directory, followlinks=False, onerror=raise_walk_error):
        directories[:] = sorted(name for name in directories if name != '__pycache__')
        for name in directories + files:
            path = Path(parent) / name
            if path.is_symlink():
                raise ValueError(f'Managed artifact must not be a symlink: {path}')
        for name in files:
            if not name.endswith(('.pyc', '.pyo')):
                result.add((Path(parent) / name).relative_to(directory))
    return result


def plan(root):
    """Return copies and obsolete files using one shared artifact definition."""
    sources = {Path(name): root / 'shared' / name for name in SHARED_FILES}
    sources[Path('LICENSE')] = root / 'LICENSE'
    managed = {}
    for name in MANAGED_DIRECTORIES:
        directory = root / 'shared' / name
        if not directory.is_dir() and name != 'assets':
            raise ValueError(f'Missing shared directory: {directory}')
        managed[name] = directory_files(directory)
        sources.update({Path(name) / file: directory / file for file in managed[name]})
    for source in sources.values():
        if not source.is_file() or source.is_symlink():
            raise ValueError(f'Missing or nonregular shared source: {source}')
    copies, obsolete = [], []
    for client in PACKAGES:
        package = root / 'skills' / f'semantic-knowledge-graph-{client}'
        if package.is_symlink():
            raise ValueError(f'Package directory must not be a symlink: {package}')
        for name, expected in managed.items():
            obsolete.extend(package / name / file
                            for file in sorted(directory_files(package / name) - expected))
        for name, source in sorted(sources.items()):
            destination = package / name
            if any(parent.is_symlink() for parent in (destination, *destination.parents)
                   if parent != root and root in parent.parents):
                raise ValueError(f'Managed destination must not traverse a symlink: {destination}')
            managed_destination = name.parts[0] in MANAGED_DIRECTORIES
            if destination.exists() and not destination.is_file() and not (
                    managed_destination and destination.is_dir()):
                raise ValueError(f'Expected a regular package file: {destination}')
            if not destination.is_file() or destination.read_bytes() != source.read_bytes():
                copies.append((source, destination))
    return copies, obsolete


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Report stale, missing, or obsolete copies without writing')
    args = parser.parse_args(argv)
    try:
        copies, obsolete = plan(ROOT)
        if args.check:
            for _, path in copies:
                print(f'Stale or missing: {path.relative_to(ROOT)}')
            for path in obsolete:
                print(f'Obsolete: {path.relative_to(ROOT)}')
            if copies or obsolete:
                print('Run python dev/build.py to synchronize package copies.')
                return 1
        else:
            for path in obsolete:
                path.unlink()
            # Replaced managed directories may still contain ignored Python caches.
            # Remove only directories whose exact path is becoming a shared file.
            for _, destination in copies:
                if destination.is_dir():
                    shutil.rmtree(destination)
            for source, destination in copies:
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, destination)
    except (OSError, ValueError) as exc:
        print(f'Synchronization failed: {exc}')
        return 1
    print('Package copies are current.' if args.check else 'Synchronized all three packages.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
