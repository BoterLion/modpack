from pathlib import Path
import hashlib, json, zipfile, urllib.request, concurrent.futures, tomllib
root=Path(__file__).parent
mods=root/'client'/'mods'
lock=root.parent/'mods.lock.json'
locked={e['file']:e['sha256'] for e in json.loads(lock.read_text())}
def get(url):
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'modpack-fetch/0.1'}),timeout=90) as r: return r.read()
def install(pair):
    project, name=pair
    if isinstance(project,int):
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
        meta=tomllib.loads(z.read('META-INF/mods.toml').decode())
        print(name, [(d['modId'],d['versionRange']) for v in meta.get('dependencies',{}).values() for d in v if d.get('mandatory')])
    return dict(file=name,url=url,sha256=digest,server=project!=5227399), None if cached else raw
items=[(7917773,'gtceu-1.20.1-7.5.3.jar'),('create','create-1.20.1-6.0.8.jar'),('ae2','appliedenergistics2-forge-15.4.12.jar'),('jade','Jade-1.20.1-Forge-11.13.4.jar'),('jei','jei-1.20.1-forge-15.56.0.205.jar'),('kubejs','kubejs-forge-2001.6.5-build.26.jar'),('kubejs-create','kubejs-create-forge-2001.3.0-build.8.jar'),(8078538,'ftb-quests-forge-2001.4.22.jar'),(5227399,'probejs-6.0.1-forge.jar'),('architectury-api','architectury-9.2.14-forge.jar'),('rhino','rhino-forge-2001.2.3-build.10.jar'),('guideme','guideme-20.1.15.jar'),(8226927,'ftb-library-forge-2001.2.13.jar'),(7499810,'ftb-teams-forge-2001.3.2.jar')]
with concurrent.futures.ThreadPoolExecutor(5) as pool: results=list(pool.map(install,items))
mods.mkdir(exist_ok=True,parents=True)
entries=[]
for entry,raw in results:
    if raw is not None: (mods/entry['file']).write_bytes(raw)
    entries.append(entry)
lock.write_text(json.dumps(entries,indent=2)+'\n')
