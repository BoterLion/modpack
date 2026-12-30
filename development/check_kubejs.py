"""Start a throwaway server with the repository's kubejs/, export every recipe and check the result.

Uses the mods, libraries and config of development/server; the world is thrown away each run.
Usage: python -I -B development/check_kubejs.py
"""
import json
import os
import pathlib
import runpy
import shutil
import subprocess
import sys
import threading

DEV = pathlib.Path(__file__).resolve().parent
SERVER = DEV / 'server'
RUN = DEV / 'kubejs-test'
EXPORT = RUN / 'local' / 'kubejs' / 'export'
JAVA = pathlib.Path(os.environ['APPDATA']) / 'PrismLauncher/java/java-runtime-gamma/bin/java.exe'
unknown_errors = runpy.run_path(str(DEV / 'server_log.py'))['unknown_errors']
sync = runpy.run_path(str(DEV / 'sync.py'))['sync']


def prepare():
    link = RUN / 'libraries'
    if os.path.lexists(link):
        try:
            os.rmdir(link)  # removes a junction itself, never its target; refuses a real folder with content
        except OSError:
            sys.exit(f'{link} is a real folder; not deleting it')
    if RUN.exists():
        shutil.rmtree(RUN)
    (RUN / 'mods').mkdir(parents=True)
    for jar in (SERVER / 'mods').glob('*.jar'):
        shutil.copy(jar, RUN / 'mods')
    for folder in ('config', 'defaultconfigs'):
        if (SERVER / folder).is_dir():
            shutil.copytree(SERVER / folder, RUN / folder)
    shutil.copy(SERVER / 'eula.txt', RUN)
    (RUN / 'server.properties').write_text(
        'server-ip=127.0.0.1\nserver-port=0\nonline-mode=true\nlevel-type=minecraft\\:flat\ngenerate-structures=false\n'
        'generator-settings={"layers":[{"block":"minecraft:bedrock","height":1}],"biome":"minecraft:plains"}\n')
    subprocess.run(['cmd', '/c', 'mklink', '/J', str(link), str(SERVER / 'libraries')], check=True,
                   stdout=subprocess.DEVNULL)
    sync(RUN)
    # KubeJS only exports recipes when some script listens for them; without this a "recipe is gone" check passes blindly.
    (RUN / 'kubejs' / 'server_scripts').mkdir(parents=True, exist_ok=True)
    (RUN / 'kubejs' / 'server_scripts' / 'zz_export_hook.js').write_text('ServerEvents.recipes(event => {})\n')


def run_server():
    """Boot, export, stop. Returns the console lines."""
    server = subprocess.Popen([str(JAVA), '-Xmx4G', '@libraries/net/minecraftforge/forge/1.20.1-47.4.32/win_args.txt',
                               'nogui'], cwd=RUN, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, text=True, errors='replace')
    watchdog = threading.Timer(900, server.kill)
    watchdog.start()
    lines, exported = [], False

    def send(command):
        server.stdin.write(command + '\n')
        server.stdin.flush()

    for line in server.stdout:
        lines.append(line.rstrip('\n'))
        if 'Done (' in line and 'For help' in line:
            send('kubejs export')
        elif 'Export in local/kubejs/export' in line:
            exported = True
            send('stop')
    code = server.wait()
    watchdog.cancel()
    (RUN / 'console.log').write_text('\n'.join(lines), encoding='utf-8')
    if code or not exported:
        sys.exit(f'server failed (exit {code}, exported {exported}); see {RUN / "console.log"}')
    return lines


def recipe(recipe_id):
    """The exported JSON of one recipe, or None when the pack does not have it."""
    namespace, path = recipe_id.split(':', 1)
    file = EXPORT / 'recipes' / namespace / (path + '.json')
    return json.loads(file.read_text(encoding='utf-8')) if file.is_file() else None


# (description, check) pairs; each feature adds its own. A check returns True when the pack is right.
CHECKS = []


def main():
    prepare()
    lines = run_server()
    failures = [f'server error: {line}' for line in unknown_errors(lines)]
    if not recipe('minecraft:stick'):
        failures.append('no recipes in the export; every recipe check below is meaningless')
    for name in ('startup', 'server'):
        log = RUN / 'logs' / 'kubejs' / f'{name}.log'
        text = log.read_text(encoding='utf-8', errors='replace') if log.is_file() else ''
        if not text:
            failures.append(f'no KubeJS {name} log')
        failures += [f'{name} script: {line}' for line in text.splitlines() if 'ERROR]' in line or 'WARN ]' in line]
    failures += [f'check failed: {description}' for description, check in CHECKS if not check()]
    for failure in failures:
        print(failure[:300])
    print(f'{len(CHECKS)} checks, {len(failures)} problems')
    sys.exit(1 if failures else 0)


if __name__ == '__main__':
    main()
