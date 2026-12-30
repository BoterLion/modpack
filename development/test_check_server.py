import gzip, io, os, runpy, shutil, tempfile
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

def error(cls):
    return f'[00:00:00] [main/ERROR] [ne.mi.fm.lo.RuntimeDistCleaner/DISTXFORM]: Attempted to load class {cls} for invalid dist DEDICATED_SERVER'

def rhino(cls):
    return f'[Rhino] Failed to get declared methods for com.gregtechceu.gtceu.common.data.GTItems: java.lang.RuntimeException: Attempted to load class {cls} for invalid dist DEDICATED_SERVER'

boot = ['Done (1.0s)! For help, type "help"', 'Saved the game', 'Stopping server']
known = [line for cls in ('net/minecraft/client/gui/GuiGraphics',
                          'net/minecraft/client/multiplayer/ClientLevel',
                          'com/lowdragmc/lowdraglib/client/scene/WorldSceneRenderer')
         for line in (error(cls), rhino(cls))]

def run(lines):
    """Run check_server.py against a fake server that prints these lines."""
    class Server:
        def __init__(self, *args, **kwargs):
            Path('world').mkdir(exist_ok=True)
            with gzip.open('world/level.dat', 'wb') as level:
                level.write(b'\x0a')
            self.stdin, self.stdout = io.StringIO(), [line + '\n' for line in lines]
        def wait(self):
            return 0

    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / 'check_server.py'
        shutil.copy(Path(__file__).with_name('check_server.py'), script)
        shutil.copy(Path(__file__).with_name('server_log.py'), Path(tmp) / 'server_log.py')
        (Path(tmp) / 'server').mkdir()
        (Path(tmp) / 'server' / 'server.properties').write_text('server-ip=127.0.0.1\n')
        cwd = os.getcwd()
        try:
            with patch('subprocess.Popen', Server), redirect_stdout(io.StringIO()):
                runpy.run_path(str(script))
        except SystemExit as stop:
            return stop.code
        finally:
            os.chdir(cwd)
    return 0

assert run(boot + known) == 0
assert run(boot + known + ['[00:00:00] [main/ERROR] [KubeJS Server/]: broken script']) == 1
assert run(boot + ['[00:00:00] [main/FATAL] [x/]: boom']) == 1
gui, screen = 'net/minecraft/client/gui/GuiGraphics', 'net/minecraft/client/gui/screens/Screen'
assert run(boot + [error(screen), rhino(screen)]) == 1
assert run(boot + [error(gui), 'not from Rhino']) == 1
assert run(boot + [error(gui), rhino(screen)]) == 1
# Some mods send stderr through the logger, which puts a log prefix before Rhino's own line.
def logged(line, source='dev.latvian.mods.rhino.JavaMembers:getDeclaredMethodsSafe:836'):
    return f'[00:00:00] [Server thread/INFO] [STDERR/]: [{source}]: {line}'
assert run(boot + [error(gui), logged(rhino(gui))]) == 0
assert run(boot + [error(gui), logged(rhino(screen))]) == 1
assert run(boot + [error(gui), logged(rhino(gui), source='some.other.Mod:run:1')]) == 1
