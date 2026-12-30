"""Start a throwaway server with the repository's scripts and quests, export every recipe and check the result.

Uses the server mods of mods.lock.json (from development/client/mods, see fetch.py) and the built gtkinetic jar, with
the libraries and config of development/server; the world is thrown away each run.
Usage: python -I -B development/check_kubejs.py
"""
import functools
import hashlib
import json
import os
import pathlib
import re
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
    # Test the locked versions, not whatever happens to sit in the test server.
    for entry in json.loads((DEV.parent / 'mods.lock.json').read_text(encoding='utf-8')):
        if entry['server']:
            jar = DEV / 'client' / 'mods' / entry['file']
            if not jar.is_file() or hashlib.sha256(jar.read_bytes()).hexdigest() != entry['sha256']:
                sys.exit(f'{jar} is missing or differs from mods.lock.json; run development/fetch.py')
            shutil.copy(jar, RUN / 'mods')
    own = list((DEV.parent / 'kinetic-mod' / 'build' / 'libs').glob('*.jar'))
    if len(own) != 1:
        sys.exit('expected one gtkinetic jar; run kinetic-mod/gradlew build')
    shutil.copy(own[0], RUN / 'mods')
    for folder in ('config', 'defaultconfigs'):
        if (SERVER / folder).is_dir():
            # What sync manages comes from the repository only; the test server's synced copy would collide with it.
            shutil.copytree(SERVER / folder, RUN / folder, ignore=shutil.ignore_patterns('ftbquests', 'ftbchunks'))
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


@functools.cache
def all_recipes():
    """Read once: the checks go through every recipe many times."""
    return [json.loads(file.read_text(encoding='utf-8')) for file in (EXPORT / 'recipes').rglob('*.json')]


def producers(item):
    """Every exported recipe that yields this item."""
    return [r for r in all_recipes() if mentions([r.get(key) for key in OUTPUT_KEYS], item)]


def needs(recipe_json, item):
    return mentions([recipe_json.get(key) for key in INPUT_KEYS], item)


def lv_motors_need_the_mechanism():
    motors = producers('gtceu:lv_electric_motor')
    # Iron and steel, each by hand and in the assembler. A fifth recipe must be looked at before it is accepted.
    return len(motors) == 4 and all(needs(motor, 'kubejs:lv_mechanism') for motor in motors)


def one_way_to_the_mechanism():
    found = producers('kubejs:lv_mechanism')
    return len(found) == 1 and found[0]['type'] == 'create:sequenced_assembly'


def steam_mechanism_is_the_way_into_lv():
    made = producers('kubejs:steam_mechanism')
    hulls = producers('gtceu:lv_machine_hull')
    # By hand and in the assembler. A third recipe must be looked at before it is accepted.
    return (len(made) == 1 and made[0]['type'] == 'create:compacting'
            and len(hulls) == 2 and all(needs(hull, 'kubejs:steam_mechanism') for hull in hulls)
            and mentions([r.get('sequence') for r in producers('kubejs:lv_mechanism')], 'kubejs:steam_mechanism'))


def recipes_of(kind):
    return (r for r in all_recipes() if r.get('type') == kind)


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
    hammered = {}
    for r in recipes_of('gtceu:forge_hammer'):
        source = r['inputs']['item'][0]['content']['ingredient'].get('tag', '')
        if not source.startswith('forge:raw_materials/'):
            continue
        material = source.rsplit('/', 1)[1]
        out = r['outputs']['item'][0]['content']
        hammered[material] = out
        result = wheels.get(source) or wheels.get(f'create:raw_{material}') or wheels.get(f'minecraft:raw_{material}')
        if not result:
            return False
        # Iron, copper, gold and zinc keep Create's own washing chain; every other ore gives GregTech's crushed ore.
        if material not in ('iron', 'copper', 'gold', 'zinc') and (
                result['item'] != out['ingredient']['item'] or result.get('count', 1) > out['count']):
            return False
    # A block of raw ore is nine ore: without a recipe of its own the wheels eat all nine.
    for tag_file in (EXPORT / 'tags' / 'minecraft' / 'item' / 'forge' / 'storage_blocks').glob('raw_*.json'):
        material = tag_file.stem[len('raw_'):]
        block = wheels.get(f'forge:storage_blocks/raw_{material}') or wheels.get(f'minecraft:raw_{material}_block')
        if material in hammered:
            if not block:
                print(f'  no crushing recipe for blocks of raw {material}')
                return False
            out = hammered[material]
            if material not in ('iron', 'copper', 'gold', 'zinc') and (
                    block['item'] != out['ingredient']['item'] or block.get('count', 1) > 9 * out['count']):
                return False
    return len(hammered) > 50


def no_dead_end_crushed_ore():
    recipes = all_recipes()
    metals = ('iron', 'copper', 'gold', 'zinc', 'tin', 'lead', 'nickel', 'silver', 'platinum')
    return all(not mentions([r.get(k) for r in recipes for k in OUTPUT_KEYS], f'create:crushed_raw_{m}')
               or any(needs(r, f'create:crushed_raw_{m}') for r in recipes) for m in metals)


def blaze_burner_waits_for_the_mechanism():
    found = producers('create:empty_blaze_burner')
    return len(found) == 1 and needs(found[0], 'kubejs:lv_mechanism')


def superheating_waits_for_hv():
    found = producers('create:blaze_cake_base')
    return len(found) == 1 and needs(found[0], 'forge:nuggets/stainless_steel')


def raw_zinc_doubles_like_other_ores():
    def dust(recipe_id):
        found = recipe(recipe_id)
        return found and found['outputs']['item'][0]['content'].get('count', 1)
    return all(dust(f'kubejs:{kind}/{kind_name}_{name}') == count * factor
               for name, count in (('raw_zinc', 1), ('raw_zinc_block', 9))
               for kind, kind_name, factor in (('forge_hammer', 'hammer', 1), ('macerator', 'macerate', 2)))


# Create's copies of GregTech items (DECISIONS.md): nothing may still make them, or ask for them by item ID.
CREATE_COPIES = ['create:zinc_ingot', 'create:zinc_nugget', 'create:zinc_block', 'create:brass_ingot', 'create:brass_nugget',
                 'create:brass_block', 'create:brass_sheet', 'create:copper_sheet', 'create:iron_sheet',
                 'create:golden_sheet', 'create:copper_nugget', 'create:wheat_flour', 'create:powdered_obsidian',
                 'create:cinder_flour']


def create_copies_are_gone_from_recipes():
    recipes = {f: json.loads(f.read_text(encoding='utf-8')) for f in (EXPORT / 'recipes').rglob('*.json')}
    wrong = []
    for item in CREATE_COPIES:
        for file, r in recipes.items():
            if mentions([r.get(key) for key in OUTPUT_KEYS], item):
                wrong.append(f'{item} made by {file.stem}')
            if needs(r, item) or mentions(r.get('sequence'), item):
                wrong.append(f'{item} needed by {file.stem}')
    for line in wrong[:8]:
        print(f'  {line}')
    return not wrong


PRIMARY_ITEMS = {copy.replace('create:', 'gtceu:').replace('_sheet', '_plate').replace('golden_', 'gold_')
                 for copy in CREATE_COPIES} | {'gtceu:wheat_dust', 'gtceu:obsidian_dust', 'gtceu:netherrack_dust'}


def create_recipes_still_take_both_mods_items():
    # Create asks for these through tags. A recipe that takes exactly GregTech's one had its tag narrowed.
    narrowed = [file.stem for file in (EXPORT / 'recipes' / 'create').rglob('*.json')
                for r in [json.loads(file.read_text(encoding='utf-8'))]
                if PRIMARY_ITEMS & set(item_inputs(r))]
    for name in narrowed[:8]:
        print(f'  only takes a GregTech item: {name}')
    return not narrowed


def item_inputs(node):
    """Item IDs a recipe asks for exactly (tags do not count)."""
    if isinstance(node, dict):
        found = [node['item']] if isinstance(node.get('item'), str) else []
        for key, value in node.items():
            if key not in OUTPUT_KEYS and key != 'transitionalItem':
                found += item_inputs(value)
        return found
    if isinstance(node, list):
        return [name for value in node for name in item_inputs(value)]
    return []


def flour_from_gregtech_works_in_create_dough():
    tag = EXPORT / 'tags' / 'minecraft' / 'item' / 'forge' / 'flour' / 'wheat.json'
    return tag.is_file() and 'gtceu:wheat_dust' in tag.read_text(encoding='utf-8')


def brass_advancement_takes_any_brass():
    # The server logs an ERROR when this override does not parse, which fails the run on its own.
    file = RUN / 'kubejs' / 'data' / 'create' / 'advancements' / 'brass.json'
    return file.is_file() and json.loads(file.read_text(encoding='utf-8'))['criteria']['0']['conditions']['items'] == [
        {'tag': 'forge:ingots/brass'}]


def factory_gauge_waits_for_mv():
    # The other recipe only clears a gauge you already have.
    made = [r for r in producers('create:factory_gauge') if not needs(r, 'create:factory_gauge')]
    return len(made) == 1 and needs(made[0], 'kubejs:lv_mechanism') and needs(made[0], 'forge:plates/aluminium')


def quests_are_sound():
    """FTB Quests drops unknown items, dependencies and IDs without a word, so look for them here."""
    chapters = {f.stem: f.read_text(encoding='utf-8')
                for f in (RUN / 'config' / 'ftbquests' / 'quests' / 'chapters').glob('*.snbt')}
    text = '\n'.join(chapters.values())
    # An id with a ':' belongs to an item stack written out in full, as for a reward with NBT.
    ids = re.findall(r'\bid: "([^":]*)"', text)
    items = re.findall(r'\b(?:item|icon): "([^"]*)"', text) + re.findall(r'\bid: "([^"]*:[^"]*)"', text)
    # Only a quest's own id sits three tabs deep; chapter, task and reward ids do not.
    quest_ids = set(re.findall(r'^\t\t\tid: "([^"]*)"', text, re.M))
    needed = {d for block in re.findall(r'dependencies: \[(.*?)\]', text, re.S) for d in re.findall(r'"([^"]*)"', block)}
    known = set(json.loads((EXPORT / 'registries' / 'item.json').read_text(encoding='utf-8')))
    problems = [f'duplicate or malformed id {i}' for i in set(ids) if ids.count(i) > 1 or not re.fullmatch('[0-7][0-9A-F]{15}', i)]
    problems += [f'dependency on no quest: {d}' for d in needed - quest_ids]
    problems += [f'unknown item: {i}' for i in set(items) - known]
    problems += [f'filename does not match {name}' for name, c in chapters.items() if f'filename: "{name}"' not in c]
    log = (RUN / 'logs' / 'latest.log').read_text(encoding='utf-8', errors='replace')
    loaded = re.search(r'Loaded \d+ chapter groups, (\d+) chapters, (\d+) quests', log)
    if not loaded or (int(loaded[1]), int(loaded[2])) != (len(chapters), len(quest_ids)):
        problems.append(f'FTB Quests loaded {loaded[0] if loaded else "nothing"}; expected {len(chapters)} chapters, {len(quest_ids)} quests')
    for problem in problems[:8]:
        print(f'  {problem}')
    return bool(chapters) and not problems


SHOP_MODS = {'minecraft', 'createdeco', 'copycats', 'mcwroofs', 'mcwwindows', 'mcwlights', 'another_furniture'}


def shop_sells_only_building_and_comfort():
    """Coins never buy ore, metal, parts, circuits or Mechanisms (DECISIONS.md), and every offer really costs coins."""
    chapter = (RUN / 'config' / 'ftbquests' / 'quests' / 'chapters' / 'shop.snbt').read_text(encoding='utf-8')
    forge = EXPORT / 'tags' / 'minecraft' / 'item' / 'forge'
    material = {item for kind in ('ingots', 'nuggets', 'plates', 'dusts', 'gems', 'ores', 'raw_materials', 'storage_blocks')
                for file in (forge / kind).rglob('*.json') for item in json.loads(file.read_text(encoding='utf-8'))}
    offers = re.findall(r'^\t\t\{$(.*?)^\t\t\}$', chapter, re.M | re.S)
    problems = []
    if len(offers) != len(re.findall(r'\btasks:', chapter)):
        problems.append('an offer is laid out differently, so it was not checked')
    for offer in offers:
        title = re.search(r'title: "([^"]*)"', offer)[1]
        rewards = re.search(r'^\t\t\trewards: \[(.*?)^\t\t\t\]', offer, re.M | re.S)
        tasks = re.search(r'^\t\t\ttasks: \[(.*?)^\t\t\t\]', offer, re.M | re.S)
        sold = re.findall(r'\b(?:item|id): "([^"]*:[^"]*)"', rewards[1]) if rewards else []
        paid = re.findall(r'\bitem: "([^"]*)"', tasks[1]) if tasks else []
        # One task, so the coins and consume_items belong together; only items, because a command could give anything.
        if (not sold or paid != ['kubejs:coin'] or 'consume_items: true' not in tasks[1]
                or re.findall(r'\btype: "([^"]*)"', tasks[1]) != ['item']
                or set(re.findall(r'\btype: "([^"]*)"', rewards[1])) != {'item'}):
            problems.append(f'{title}: must take coins in its only task and give only items')
        problems += [f'{title}: sells {i}' for i in sold if i.split(':')[0] not in SHOP_MODS or i in material
                     # Create Deco leaves its own metal out of the forge tags.
                     or re.search('_(ingot|nugget|sheet|coin|coinstack)$', i)]
    for problem in problems[:8]:
        print(f'  {problem}')
    return bool(material) and bool(offers) and not problems


# (description, check) pairs; each feature adds its own. A check returns True when the pack is right.
CHECKS = [
    ('every LV motor recipe needs the LV Mechanism', lv_motors_need_the_mechanism),
    ('the LV Mechanism only comes from its Create sequenced assembly', one_way_to_the_mechanism),
    ('the Steam Mechanism only comes from a press, and every LV hull and LV Mechanism needs it', steam_mechanism_is_the_way_into_lv),
    ('the LV motor by hand costs what it did in GregTech, plus the Mechanism', shaped_motors_cost_gregtech_plus_the_mechanism),
    ('the crushing wheels take every GregTech ore and never beat the forge hammer', crushing_wheels_take_every_gregtech_ore),
    ('no recipe makes a crushed ore that nothing can use', no_dead_end_crushed_ore),
    ("no recipe makes or needs Create's copy of a GregTech item", create_copies_are_gone_from_recipes),
    ("GregTech's flour is flour to Create", flour_from_gregtech_works_in_create_dough),
    ('Create recipes still accept either mod through tags', create_recipes_still_take_both_mods_items),
    ("Create's brass advancement accepts GregTech's brass", brass_advancement_takes_any_brass),
    ('a Factory Gauge needs the LV Mechanism and MV aluminium', factory_gauge_waits_for_mv),
    ('the blaze burner asks for the LV Mechanism', blaze_burner_waits_for_the_mechanism),
    ('superheating waits for HV', superheating_waits_for_hv),
    ('raw zinc doubles in a macerator, like other ores', raw_zinc_doubles_like_other_ores),
    ('the shop takes coins and sells only building blocks and comfort', shop_sells_only_building_and_comfort),
    ('the quests load completely and point at things that exist', quests_are_sound),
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
