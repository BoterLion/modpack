import hashlib, io, json, os, runpy, sys, tempfile, zipfile
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

jar = io.BytesIO()
with zipfile.ZipFile(jar, 'w') as archive:
    archive.writestr('META-INF/mods.toml', '')
raw = jar.getvalue()
digest = hashlib.sha256(raw).hexdigest()

with tempfile.TemporaryDirectory() as tmp:
    script = Path(tmp) / 'development' / 'fetch.py'
    script.parent.mkdir()
    source = Path(__file__).with_name('fetch.py').read_text()
    before, after = source.split('\nitems=')
    script.write_text(before + "\nitems=[(1001,'new.jar'),(1002,'known.jar')]\n" +
                      after.split('\n]\n', 1)[1])
    lock = Path(tmp) / 'mods.lock.json'
    mods = script.parent / 'client' / 'mods'
    known = mods / 'known.jar'
    lock.write_text(json.dumps([dict(file=known.name, sha256=digest)]))

    def run():
        output = io.StringIO()
        with patch('urllib.request.urlopen', side_effect=lambda *a, **kw: io.BytesIO(raw)), redirect_stdout(output):
            runpy.run_path(str(script))
        return output.getvalue()

    def check_mismatch():
        original = lock.read_bytes()
        try:
            run()
        except ValueError as error:
            assert 'known.jar' in str(error) and 'SHA-256 mismatch' in str(error)
        else:
            raise AssertionError('accepted a mismatched JAR')
        assert lock.read_bytes() == original

    good = raw
    raw = good + b'changed'
    check_mismatch()
    assert not mods.exists()
    mods.mkdir(parents=True)
    known.write_bytes(raw)
    raw = good
    check_mismatch()
    assert list(mods.iterdir()) == [known] and known.read_bytes() == good + b'changed'
    known.unlink()
    assert 'new.jar: not verified' in run()
    assert known.read_bytes() == (mods / 'new.jar').read_bytes() == good
    assert {e['file']: e['sha256'] for e in json.loads(lock.read_text())} == {
        'known.jar': digest, 'new.jar': digest}

    # --install fills the server and the game, and refuses a JAR that differs from the locked one.
    appdata = Path(tmp) / 'appdata'
    game = appdata / 'PrismLauncher/instances/Create-GT-Dev/minecraft/mods'
    server = script.parent / 'server' / 'mods'
    game.mkdir(parents=True)
    server.mkdir(parents=True)
    with patch.object(sys, 'argv', ['fetch.py', '--install']), patch.dict(os.environ, {'APPDATA': str(appdata)}):
        run()
        assert (server / 'known.jar').read_bytes() == (game / 'new.jar').read_bytes() == good
        (server / 'known.jar').write_bytes(b'other')
        try:
            run()
        except SystemExit as stop:
            assert 'known.jar' in str(stop)
        else:
            raise AssertionError('kept a JAR that differs from the lock')
