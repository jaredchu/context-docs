"""Published skill pair for harnesses written for the retired adoption companion.

Core 0.2.12 folds explicit adoption into `context-docs` and removes the separate
`adopt-context-docs` package from the active tree. The adoption builders, the
native Claude Code smoke test and other harnesses whose cases, prompts and
rubrics were written for the two-package workflow therefore read that pair from
its immutable published tag, never from the working tree, and record the tag,
commit and file hashes they used. They do not evaluate the current candidate.
"""
import hashlib
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TAG = 'v0.2.11'
PACKAGES = {'context-docs': '0.2.11', 'adopt-context-docs': '0.1.18'}
UNAVAILABLE = (f'Historical source {TAG} is unavailable in this checkout. Fetch the published '
               f'tag (for example: git fetch origin tag {TAG}) and retry. The retired '
               'adopt-context-docs package is never read from the working tree.')


def _git(*args):
    return subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, check=False)


def files():
    """Return {'<package>/<relative path>': bytes} for the published pair."""
    listed = _git('ls-tree', '-r', '-z', '--name-only', TAG, '--',
                  *('skills/' + name for name in PACKAGES))
    if listed.returncode:
        raise SystemExit(UNAVAILABLE)
    result = {}
    for name in listed.stdout.decode().split('\0'):
        if not name:
            continue
        shown = _git('show', f'{TAG}:{name}')
        if shown.returncode:
            raise SystemExit(UNAVAILABLE)
        result[name.removeprefix('skills/')] = shown.stdout
    for package, version in PACKAGES.items():
        if result.get(package + '/VERSION', b'').decode().strip() != version:
            raise SystemExit(f'{TAG} does not contain {package} {version}; refusing a substitute.')
    return result


def provenance(payload):
    commit = _git('rev-parse', TAG + '^{commit}').stdout.decode().strip()
    return dict(tag=TAG, commit=commit, packages=dict(PACKAGES),
                files={name: hashlib.sha256(body).hexdigest() for name, body in sorted(payload.items())})


def materialize(destination):
    """Write both package folders under destination and return their provenance."""
    payload = files()
    for name, body in payload.items():
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body)
    return provenance(payload)


def manifest_entries(history):
    """Package hashes in the repository-relative form earlier manifests used."""
    return {'skills/' + name: digest for name, digest in history['files'].items()}
