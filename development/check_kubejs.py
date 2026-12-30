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


INPUT_KEYS = ('ingredient', 'ingredients', 'inputs', 'tickInputs', 'key', 'base', 'addition', 'input')
OUTPUT_KEYS = ('result', 'results', 'output', 'outputs', 'tickOutputs')


def mentions(node, item):
    if isinstance(node, dict):
        return any(mentions(value, item) for value in node.values())
    if isinstance(node, list):
        return any(mentions(value, item) for value in node)
    return node == item


def producers(item):
    """Every exported recipe that yields this item."""
    recipes = (json.loads(file.read_text(encoding='utf-8')) for file in (EXPORT / 'recipes').rglob('*.json'))
    return [r for r in recipes if mentions([r.get(key) for key in OUTPUT_KEYS], item)]


def needs(recipe_json, item):
    return mentions([recipe_json.get(key) for key in INPUT_KEYS], item)


def lv_motors_need_the_mechanism():
    motors = producers('gtceu:lv_electric_motor')
    # Iron and steel, each by hand and in the assembler. A fifth recipe must be looked at before it is accepted.
    return len(motors) == 4 and all(needs(motor, 'kubejs:lv_mechanism') for motor in motors)


def one_way_to_the_mechanism():
    found = producers('kubejs:lv_mechanism')
    return len(found) == 1 and found[0]['type'] == 'create:sequenced_assembly'


def recipes_of(kind):
    for file in (EXPORT / 'recipes').rglob('*.json'):
        found = json.loads(file.read_text(encoding='utf-8'))
        if found.get('type') == kind:
            yield found


def shaped_motors_cost_gregtech_plus_the_mechanism():
    shaped = [r for r in producers('gtceu:lv_electric_motor') if r['type'] == 'minecraft:crafting_shaped']
    for motor in shaped:
        used = [motor['key'][letter] for row in motor['pattern'] for letter in row if letter != ' ']
        names = [entry.get('item') or entry['tag'] for entry in used]
        metal = 'steel' if 'forge:rods/steel' in names else 'iron'
        copper = names.count('gtceu:copper_single_wire') + 2 * names.count('gtceu:copper_double_wire')
        if (copper, names.count('gtceu:tin_single_cable'), names.count(f'forge:rods/{metal}'),
                names.count(f'forge:rods/magnetic_{metal}'), names.count('kubejs:lv_mechanism')) != (4, 2, 2, 1, 1):
            return False
    return len(shaped) == 2


def crushing_wheels_take_every_gregtech_ore():
    wheels = {}
    for r in recipes_of('create:crushing'):
        for ingredient in r['ingredients']:
            wheels[ingredient.get('tag') or ingredient.get('item')] = r['results'][0]
    hammered = 0
    for r in recipes_of('gtceu:forge_hammer'):
        source = r['inputs']['item'][0]['content']['ingredient'].get('tag', '')
        if not source.startswith('forge:raw_materials/'):
            continue
        hammered += 1
        material = source.rsplit('/', 1)[1]
        out = r['outputs']['item'][0]['content']
        result = wheels.get(source) or wheels.get(f'create:raw_{material}') or wheels.get(f'minecraft:raw_{material}')
        if not result:
            return False
        # Iron, copper, gold and zinc keep Create's own washing chain; every other ore gives GregTech's crushed ore.
        if material not in ('iron', 'copper', 'gold', 'zinc') and (
                result['item'] != out['ingredient']['item'] or result.get('count', 1) > out['count']):
            return False
    return hammered > 50


def no_dead_end_crushed_ore():
    recipes = [json.loads(f.read_text(encoding='utf-8')) for f in (EXPORT / 'recipes').rglob('*.json')]
    metals = ('iron', 'copper', 'gold', 'zinc', 'tin', 'lead', 'nickel', 'silver', 'platinum')
    return all(not mentions([r.get(k) for r in recipes for k in OUTPUT_KEYS], f'create:crushed_raw_{m}')
               or any(needs(r, f'create:crushed_raw_{m}') for r in recipes) for m in metals)


# (description, check) pairs; each feature adds its own. A check returns True when the pack is right.
CHECKS = [
    ('every LV motor recipe needs the LV Mechanism', lv_motors_need_the_mechanism),
    ('the LV Mechanism only comes from its Create sequenced assembly', one_way_to_the_mechanism),
    ('the LV motor by hand costs what it did in GregTech, plus the Mechanism', shaped_motors_cost_gregtech_plus_the_mechanism),
    ('the crushing wheels take every GregTech ore and never beat the forge hammer', crushing_wheels_take_every_gregtech_ore),
    ('no recipe makes a crushed ore that nothing can use', no_dead_end_crushed_ore),
]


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
