import re
KNOWN=re.compile(r'RuntimeDistCleaner/DISTXFORM\]: (Attempted to load class (?:net/minecraft/client/gui/GuiGraphics|net/minecraft/client/multiplayer/ClientLevel|com/lowdragmc/lowdraglib/client/scene/WorldSceneRenderer) for invalid dist DEDICATED_SERVER)$')
RHINO=('[Rhino] Failed to get declared methods for com.gregtechceu.gtceu.','[Rhino] Failed to get declared methods for com.lowdragmc.lowdraglib.')
def unknown_errors(lines):
    # The accepted errors (DECISIONS.md) are only known when the next line shows Rhino caused that same failure.
    return [l for l,after in zip(lines,lines[1:]+['']) if re.search(r'/(ERROR|FATAL)\]',l) and not ((m:=KNOWN.search(l)) and after.startswith(RHINO) and m[1] in after)]
