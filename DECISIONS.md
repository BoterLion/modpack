# Besluiten — fase 0

- 29 december 2026: Nick kiest Prism en keurt de 7 basismods en 5 dependencies goed. Geen ondersteunende mods in de eerste test. `Create-GT-Dev` is alleen de naam van de testinstance.
- Minecraft 1.20.1, Forge 47.4.32 en Java 17. `mods.lock.json` bevat bronnen en SHA-256 van de gedownloade bestanden. ProbeJS is alleen voor de ontwikkelclient. KubeJS Create is de eerste kandidaat; geen CreateJS of Greate toegevoegd.
- Gebruik een aparte Prism-instance en een lokale dedicated server (127.0.0.1, online-mode). Geen binaries, accounts, logs of werelden in Git. Nick heeft op 29 december 2026 vóór de eerste serverstart uitdrukkelijk de Minecraft-EULA voor deze lokale testserver geaccepteerd. Alleen lokaal is `eula=true` gezet.
- Acceptatie fase 0: client en server starten, logs inclusief KubeJS controleren, testwereld opslaan en na herstart opnieuw laden. Geen vervolg naar fase 1 zonder die checks.

## Resultaat eerste test

- Client: Prism start met Java 17, venster reageert, geen ERROR of FATAL in latest.log. Geen handmatige speeltest of verbinding met server uitgevoerd.
- Server: twee keer gestart, met save-all flush opgeslagen en via stop afgesloten (exitcode 0). Dezelfde wereld en seed opnieuw geladen. KubeJS meldt geen scriptfouten.
- Nog open: Forge RuntimeDistCleaner logt 6 en 8 fouten bij het laden van clientklassen op de server (GuiGraphics, WorldSceneRenderer en bij herstart ClientLevel). LDLib/KubeJS is een mogelijke oorzaak, niet bewezen. Geen fouten onderdrukt. Fase 0 blijft open.
