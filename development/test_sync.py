import pathlib
import runpy
import tempfile

sync = runpy.run_path(str(pathlib.Path(__file__).with_name('sync.py')))['sync']

with tempfile.TemporaryDirectory() as tmp:
    repo, game = pathlib.Path(tmp) / 'repo', pathlib.Path(tmp) / 'game'
    (repo / 'kubejs' / 'server_scripts').mkdir(parents=True)
    (game / 'kubejs' / 'server_scripts').mkdir(parents=True)
    (repo / 'kubejs' / 'server_scripts' / 'a.js').write_text('a')
    (repo / 'kubejs' / 'server_scripts' / 'b.js').write_text('b')
    (game / 'kubejs' / 'server_scripts' / 'own.js').write_text('mine')
    outside = pathlib.Path(tmp) / 'outside.txt'
    outside.write_text('keep')

    assert sync(game, repo) == (2, 0)
    (repo / 'kubejs' / 'server_scripts' / 'b.js').unlink()
    assert sync(game, repo) == (1, 1)
    assert sorted(p.name for p in (game / 'kubejs' / 'server_scripts').iterdir()) == ['a.js', 'own.js']

    # A file the game folder already had is never overwritten, and nothing else is copied either.
    (repo / 'kubejs' / 'server_scripts' / 'own.js').write_text('theirs')
    (repo / 'kubejs' / 'server_scripts' / 'c.js').write_text('c')
    try:
        sync(game, repo)
        raise AssertionError('overwrote a foreign file')
    except SystemExit:
        pass
    assert (game / 'kubejs' / 'server_scripts' / 'own.js').read_text() == 'mine'
    assert not (game / 'kubejs' / 'server_scripts' / 'c.js').exists()
    (repo / 'kubejs' / 'server_scripts' / 'own.js').unlink()
    (repo / 'kubejs' / 'server_scripts' / 'c.js').unlink()

    # A file that happened to be identical already stays when the repository drops it again.
    (repo / 'kubejs' / 'server_scripts' / 'own.js').write_text('mine')
    sync(game, repo)
    (repo / 'kubejs' / 'server_scripts' / 'own.js').unlink()
    sync(game, repo)
    assert (game / 'kubejs' / 'server_scripts' / 'own.js').read_text() == 'mine'

    # A tampered manifest must not reach outside the game folder.
    (game / '.modpack-sync.json').write_text('["../outside.txt"]')
    sync(game, repo)
    assert outside.read_text() == 'keep'

print('sync ok')
