import subprocess,os,pathlib,gzip,sys,re
KNOWN=re.compile(r'RuntimeDistCleaner/DISTXFORM\]: (Attempted to load class (?:net/minecraft/client/gui/GuiGraphics|net/minecraft/client/multiplayer/ClientLevel|com/lowdragmc/lowdraglib/client/scene/WorldSceneRenderer) for invalid dist DEDICATED_SERVER)$')
RHINO=('[Rhino] Failed to get declared methods for com.gregtechceu.gtceu.','[Rhino] Failed to get declared methods for com.lowdragmc.lowdraglib.')
def unknown_errors(lines):
    # The accepted errors (DECISIONS.md) are only known when the next line shows Rhino caused that same failure.
    return [l for l,after in zip(lines,lines[1:]+['']) if re.search(r'/(ERROR|FATAL)\]',l) and not ((m:=KNOWN.search(l)) and after.startswith(RHINO) and m[1] in after)]
base=pathlib.Path(__file__).parent/'server'
os.chdir(base)
java=pathlib.Path(os.environ['APPDATA'])/'PrismLauncher/java/java-runtime-gamma/bin/java.exe'
assert 'server-ip=127.0.0.1' in pathlib.Path('server.properties').read_text().splitlines()
level=pathlib.Path('world/level.dat')
if level.exists(): sys.exit('Use a new test world')
for i in [1,2]:
    p=subprocess.Popen([str(java),'-Xms1G','-Xmx6G','@libraries/net/minecraftforge/forge/1.20.1-47.4.32/win_args.txt','nogui'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,errors='replace')
    ready=saved=stopped=False
    with open(f'test{i}.log','w',encoding='utf8') as out:
        for line in p.stdout:
            out.write(line);out.flush()
            if 'Done (' in line and 'For help' in line and not ready:
                ready=True
                p.stdin.write('seed\nsave-all flush\nstop\n');p.stdin.flush()
            if 'Saved the game' in line:saved=True
            if 'Stopping server' in line:stopped=True
            if any(k in line for k in ['Done (','Seed:','Saved the game','Stopping server','FATAL','Starting Minecraft server on']):print(i,line.strip(),flush=True)
    code=p.wait()
    print(i,code,ready,saved,stopped,level.exists(),flush=True)
    bad=unknown_errors(pathlib.Path(f'test{i}.log').read_text(encoding='utf8').splitlines())
    for line in bad: print(i,'UNKNOWN',line,flush=True)
    if bad or code or not (ready and saved and stopped and level.exists()): sys.exit(1)
    with gzip.open(level) as f: assert f.read().startswith(b'\x0a')
