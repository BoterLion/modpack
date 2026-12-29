from pathlib import Path
import os,subprocess,shutil,tempfile
base=Path(__file__).resolve().parent
server=base/'server'
java=Path(os.environ['APPDATA'])/'PrismLauncher/java/java-runtime-gamma/bin/java.exe'
for name,mods in [('gt',['gtceu']),('gt-kjs',['gtceu','kubejs-forge','rhino','architectury'])]:
    root=Path(tempfile.mkdtemp(prefix=name+'-',dir=base)); print(root,flush=True)
    (root/'mods').mkdir()
    for prefix in mods:
        f,=(server/'mods').glob(prefix+'*.jar'); shutil.copy(f,root/'mods')
    shutil.copy(server/'eula.txt',root/'eula.txt')
    (root/'server.properties').write_text('server-ip=127.0.0.1\nserver-port=0\nonline-mode=true\nlevel-type=minecraft\\:flat\ngenerator-settings={"layers":[{"block":"minecraft:bedrock","height":1}],"biome":"minecraft:plains"}\n')
    subprocess.run(['cmd','/c','mklink','/J','libraries',str(server/'libraries')],cwd=root,check=True)
    opts=['-XX:FlightRecorderOptions=stackdepth=96','-XX:StartFlightRecording=filename=trace.jfr,settings=../trace.jfc,dumponexit=true'] if name=='gt-kjs' else []
    with (root/'console.log').open('wb') as log:
        p=subprocess.run([java,'-Xmx4G',*opts,'@libraries/net/minecraftforge/forge/1.20.1-47.4.32/win_args.txt','nogui'],cwd=root,input=b'stop\n',stdout=log,stderr=subprocess.STDOUT,timeout=140)
    lines=(root/'console.log').read_text(errors='replace').splitlines()
    print(p.returncode,[x for x in lines if '/ERROR' in x or 'Done (' in x or 'Stopping server' in x][:10],lines[-1][:160],flush=True)
