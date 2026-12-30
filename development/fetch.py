from pathlib import Path
import hashlib, json, os, shutil, sys, zipfile, urllib.request, concurrent.futures, tomllib
root=Path(__file__).parent
mods=root/'client'/'mods'
lock=root.parent/'mods.lock.json'
locked={e['file']:e['sha256'] for e in json.loads(lock.read_text())}
# Everything else is installed on the server too.
CLIENT_ONLY={5227399,'embeddium','entityculling','mouse-tweaks','controlling','searchables','xaeros-minimap',
    'xaeros-world-map','immediatelyfast','dynamic-fps','chloride','oculus','colorwheel'}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'modpack-fetch/0.1'}),timeout=90) as r: return r.read()
def install(pair):
    project, name=pair
    if str(project).startswith('https://'):
        url,sha=project,None
    elif isinstance(project,int):
        url=f'https://mediafilez.forgecdn.net/files/{project//1000}/{project%1000}/{name}'
        sha=None
    else:
        data=json.loads(get('https://api.modrinth.com/v2/project/'+project+'/version?game_versions=%5B%221.20.1%22%5D&loaders=%5B%22forge%22%5D'))
        f=next(f for v in data for f in v['files'] if f['filename']==name)
        url,sha=f['url'],f['hashes']['sha512']
    dest=mods/name
    cached=dest.exists()
    raw=dest.read_bytes() if cached else get(url)
    digest=hashlib.sha256(raw).hexdigest()
    if name not in locked: print(f'{name}: not verified (no entry in mods.lock.json)')
    elif digest!=locked[name]: raise ValueError(f'{name}: SHA-256 mismatch with mods.lock.json')
    if sha and hashlib.sha512(raw).hexdigest()!=sha: raise ValueError(name)
    import io
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        if z.testzip(): raise ValueError(name)
        meta=tomllib.loads(z.read('META-INF/mods.toml').decode('utf-8-sig'))
        print(name, [(d['modId'],d['versionRange']) for v in meta.get('dependencies',{}).values() for d in v if d.get('mandatory')])
    return dict(file=name,url=url,sha256=digest,server=project not in CLIENT_ONLY), None if cached else raw
items=[
    (7917773,'gtceu-1.20.1-7.5.3.jar'),
    ('create','create-1.20.1-6.0.8.jar'),
    ('ae2','appliedenergistics2-forge-15.4.12.jar'),
    ('jade','Jade-1.20.1-Forge-11.13.4.jar'),
    ('jei','jei-1.20.1-forge-15.56.0.205.jar'),
    ('kubejs','kubejs-forge-2001.6.5-build.26.jar'),
    ('kubejs-create','kubejs-create-forge-2001.3.0-build.8.jar'),
    (8078538,'ftb-quests-forge-2001.4.22.jar'),
    (5227399,'probejs-6.0.1-forge.jar'),
    ('architectury-api','architectury-9.2.14-forge.jar'),
    ('rhino','rhino-forge-2001.2.3-build.10.jar'),
    ('guideme','guideme-20.1.15.jar'),
    (8226927,'ftb-library-forge-2001.2.13.jar'),
    (7499810,'ftb-teams-forge-2001.3.2.jar'),
    ('embeddium','embeddium-0.3.31+mc1.20.1.jar'),
    ('modernfix','modernfix-forge-5.29.2+mc1.20.1.jar'),
    ('ferrite-core','ferritecore-6.0.1-forge.jar'),
    ('entityculling','entityculling-forge-1.12.3-mc1.20.1.jar'),
    ('jade-addons-forge','JadeAddons-1.20.1-Forge-5.5.1.jar'),
    ('mouse-tweaks','MouseTweaks-forge-mc1.20.1-2.25.1.jar'),
    ('spark','spark-1.10.53-forge.jar'),
    ('controlling','Controlling-forge-1.20.1-12.0.2.jar'),
    ('searchables','Searchables-forge-1.20.1-1.0.3.jar'),
    ('xaeros-minimap','xaerominimap-forge-1.20.1-26.6.0.jar'),
    ('xaeros-world-map','xaeroworldmap-forge-1.20.1-1.47.0.jar'),
    ('immediatelyfast','ImmediatelyFast-Forge-1.5.7+1.20.4.jar'),
    ('dynamic-fps','dynamic-fps-3.11.4+minecraft-1.20.0-forge.jar'),
    ('appleskin','appleskin-forge-mc1.20.1-2.5.1.jar'),
    ('crafting-tweaks','craftingtweaks-forge-1.20.1-18.2.9.jar'),
    ('balm','balm-forge-1.20.1-7.3.44.jar'),
    ('chloride','chloride-FORGE-mc1.20.1-v2.0.3.jar'),
    ('corpse','corpse-forge-1.20.1-1.0.23.jar'),
    ('effortless-building','effortlessbuilding-1.20.1-3.11.jar'),
    ('oculus','oculus-mc1.20.1-1.8.0.jar'),
    ('colorwheel','colorwheel-forge-1.3.3+mc1.20.1.jar'),
    ('https://maven.ftb.dev/releases/dev/ftb/mods/ftb-chunks-forge/2001.3.9/ftb-chunks-forge-2001.3.9.jar','ftb-chunks-forge-2001.3.9.jar'),
    ('https://maven.ftb.dev/releases/dev/ftb/mods/ftb-ultimine-forge/2001.1.8/ftb-ultimine-forge-2001.1.8.jar','ftb-ultimine-forge-2001.1.8.jar'),
    ('https://maven.ftb.dev/releases/dev/ftb/mods/ftb-xmod-compat-forge/2.1.3/ftb-xmod-compat-forge-2.1.3.jar','ftb-xmod-compat-forge-2.1.3.jar'),
    # World: structures, per-player loot, and LootJS to edit their chests.
    ('structory','Structory_1.20.x_v1.3.5.jar'),
    ('towns-and-towers','Towns-and-Towers-1.12-Fabric+Forge.jar'),
    ('cristel-lib','cristellib-1.1.6-forge.jar'),
    ('when-dungeons-arise','DungeonsArise-1.20.x-2.1.58-release.jar'),
    ('lootr','lootr-forge-1.20-0.7.35.94.jar'),
    ('lootjs','lootjs-forge-1.20.1-2.13.1.jar'),
    # Building.
    ('create-deco','createdeco-2.0.3-1.20.1-forge.jar'),
    ('copycats','copycats-3.0.10+mc.1.20.1-forge.jar'),
    ('macaws-roofs','mcw-roofs-2.3.2-mc1.20.1forge.jar'),
    ('macaws-windows','mcw-mcwwindows-2.4.2-mc1.20.1forge.jar'),
    ('macaws-lights-and-lamps','mcw-lights-1.1.5-mc1.20.1forge.jar'),
    ('another-furniture','another_furniture-forge-1.20.1-3.0.4.jar'),
]
with concurrent.futures.ThreadPoolExecutor(5) as pool: results=list(pool.map(install,items))
mods.mkdir(exist_ok=True,parents=True)
entries=[]
for entry,raw in results:
    if raw is not None: (mods/entry['file']).write_bytes(raw)
    entries.append(entry)
lock.write_text(json.dumps(entries,indent=2)+'\n')
if '--install' in sys.argv:
    # shortcut: only adds what is missing; after a version change remove the old JAR by hand (Forge refuses duplicates).
    for folder,server_only in ((root/'server'/'mods',True),
                               (Path(os.environ['APPDATA'])/'PrismLauncher/instances/Create-GT-Dev/minecraft/mods',False)):
        added=0
        for e in entries:
            if server_only and not e['server']: continue
            dest=folder/e['file']
            if not dest.exists():
                shutil.copy(mods/e['file'],dest)
                added+=1
            elif hashlib.sha256(dest.read_bytes()).hexdigest()!=e['sha256']:
                sys.exit(f'{dest} differs from mods.lock.json; remove it and run again')
        print(f'{folder}: {added} added')
