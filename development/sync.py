"""Copy the repository's scripts and quests into a game folder.

Removes only files an earlier sync put there, and never overwrites or removes one that was changed in the game since.

Usage: python -I -B development/sync.py [server|client]   (default: both)
"""
import hashlib
import json
import os
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MANAGED = ['kubejs', 'config/ftbquests']
MANIFEST = '.modpack-sync.json'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sync(target, source=ROOT):
    """Mirror the managed folders of source into target. Returns (copied, removed)."""
    target = pathlib.Path(target).resolve()
    manifest = target / MANIFEST
    old = json.loads(manifest.read_text(encoding='utf-8')) if manifest.exists() else {}
    if isinstance(old, list):
        old = dict.fromkeys(old)  # written before hashes were recorded
    files = {path.relative_to(source).as_posix(): path
             for top in MANAGED for path in (source / top).rglob('*') if path.is_file()}
    foreign = [rel for rel, path in files.items()
               if rel not in old and (target / rel).is_file() and (target / rel).read_bytes() != path.read_bytes()]
    if foreign:
        raise SystemExit(f'{target} has its own version of {", ".join(sorted(foreign))}; move it away first')
    # The in-game quest editor writes into the game folder; copy such work back into the repository first.
    # That includes files the repository has dropped in the meantime.
    edited = [rel for rel, was in old.items() if was and (target / rel).is_file()
              and digest(target / rel) not in (was, digest(files[rel]) if rel in files else was)]
    if edited:
        raise SystemExit(f'{target}: {", ".join(sorted(edited))} was changed in the game; copy it back or delete it')
    # Owned = what a sync created. A file that was already there, identical or not, is never ours to remove.
    owned = {rel for rel in files if rel in old or not (target / rel).is_file()}
    for rel in owned:
        (target / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(files[rel], target / rel)
    removed = 0
    for rel in set(old) - set(files):
        stale = (target / rel).resolve()
        if stale.is_relative_to(target) and stale.is_file():
            stale.unlink()
            removed += 1
    manifest.write_text(json.dumps({rel: digest(files[rel]) for rel in sorted(owned)}, indent=1), encoding='utf-8')
    return len(owned), removed


if __name__ == '__main__':
    targets = {
        'server': ROOT / 'development' / 'server',
        'client': pathlib.Path(os.environ['APPDATA']) / 'PrismLauncher/instances/Create-GT-Dev/minecraft',
    }
    for name in sys.argv[1:] or targets:
        copied, removed = sync(targets[name])
        print(f'{name}: {copied} files copied, {removed} removed')
