"""The shop check of check_kubejs.py must catch every way to sell progress. Usage: python -I -B development/test_check_kubejs.py"""
import contextlib
import io
import json
import pathlib
import runpy
import tempfile

check = runpy.run_path(str(pathlib.Path(__file__).with_name('check_kubejs.py')))['shop_sells_only_building_and_comfort']
COIN = '{ consume_items: true, id: "3", item: "kubejs:coin", type: "item" }'


def offer(item='minecraft:torch', task=COIN, extra=''):
    return (f'\t\t{{\n\t\t\tid: "1"\n\t\t\trewards: [\n\t\t\t\t{{ id: "2", item: "{item}", type: "item" }}\n{extra}\t\t\t]\n'
            f'\t\t\ttasks: [\n\t\t\t\t{task}\n\t\t\t]\n\t\t\ttitle: "T"\n\t\t}}\n')


CASES = [
    (True, offer()),
    (True, offer('createdeco:brass_catwalk')),
    (False, ''),
    (False, offer('minecraft:iron_ingot')),
    (False, offer('createdeco:industrial_iron_ingot')),
    (False, offer('gtceu:lv_electric_motor')),
    (False, offer(task=COIN.replace('kubejs:coin', 'minecraft:dirt'))),
    (False, offer(task=COIN.replace('consume_items: true, ', ''))),
    (False, offer(task='{ id: "3", item: "kubejs:coin", type: "item" }\n\t\t\t\t{ consume_items: true, id: "4", type: "checkmark" }')),
    (False, offer(extra='\t\t\t\t{ command: "/give @p diamond", id: "5", type: "command" }\n')),
    (False, offer() + offer('minecraft:diamond').replace('\t', '  ')),
]
with tempfile.TemporaryDirectory() as folder:
    root = pathlib.Path(folder)
    check.__globals__.update(RUN=root, EXPORT=root)
    tags = root / 'tags' / 'minecraft' / 'item' / 'forge' / 'ingots'
    chapters = root / 'config' / 'ftbquests' / 'quests' / 'chapters'
    tags.mkdir(parents=True)
    chapters.mkdir(parents=True)
    (tags / 'iron.json').write_text(json.dumps(['minecraft:iron_ingot']))
    for expected, offers in CASES:
        (chapters / 'shop.snbt').write_text('{\n\tquests: [\n' + offers + '\t]\n}\n')
        with contextlib.redirect_stdout(io.StringIO()):
            assert check() == expected, offers
print(f'ok: {len(CASES)} cases')
