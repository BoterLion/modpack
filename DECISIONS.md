# Besluiten — fase 0

- 29 december 2026: Nick kiest Prism en keurt de 7 basismods en 5 dependencies goed. Geen ondersteunende mods in de eerste test. `Create-GT-Dev` is alleen de naam van de testinstance.
- Minecraft 1.20.1, Forge 47.4.32 en Java 17. `mods.lock.json` bevat bronnen en SHA-256 van de gedownloade bestanden. ProbeJS is alleen voor de ontwikkelclient. KubeJS Create is de eerste kandidaat; geen CreateJS of Greate toegevoegd.
- Gebruik een aparte Prism-instance en een lokale dedicated server (127.0.0.1, online-mode). Geen binaries, accounts, logs of werelden in Git. Nick heeft op 29 december 2026 vóór de eerste serverstart uitdrukkelijk de Minecraft-EULA voor deze lokale testserver geaccepteerd. Alleen lokaal is `eula=true` gezet.
- Acceptatie fase 0: client en server starten, logs inclusief KubeJS controleren, testwereld opslaan en na herstart opnieuw laden. Geen vervolg naar fase 1 zonder die checks.

## Resultaat eerste test

- Client: Prism start met Java 17, venster reageert, geen ERROR of FATAL in latest.log. Nick bevestigde daarna de volledige Creative-checklist, inclusief opslaan en herladen. Een verbinding met de dedicated server is nog niet getest. Bij de automatische documentatiegeneratie traden twee fouten op: ProbeJS 6.0.1 verwacht LockHelper in plaats van CacheConcurrent, en Registrate vindt LootContextParamSets.REGISTRY niet. De generatie eindigde wel; beschouw met name de Forge-eventlijst als onvolledig.
- Server: twee keer gestart, met save-all flush opgeslagen en via stop afgesloten (exitcode 0). Dezelfde wereld en seed opnieuw geladen. KubeJS meldt geen scriptfouten.
- Nog open: Forge RuntimeDistCleaner logt 6 en 8 fouten bij het laden van clientklassen op de server (GuiGraphics, WorldSceneRenderer en bij herstart ClientLevel). Geen fouten onderdrukt. Fase 0 blijft open.

## Isolatietest 29 december 2026

- Twee aparte lokale testwerelden, zelfde Forge en Java. Alleen GTCEu: 0 ERROR. GTCEu + KubeJS, Rhino en Architectury: 8 RuntimeDistCleaner-fouten, ook zonder Create, AE2 en FTB. Beide servers starten en sluiten normaal af.
- Java Flight Recorder: Rhino JavaMembers.getAccessibleMethods:758 inspecteert bij startup en serverregistratie GTItems (GregTechKubeJSPlugin:307) en DraggableScrollableWidgetGroup, PhantomFluidWidget en SceneWidget (LDLibKubeJSPlugin:76/80/82). Hierbij probeert Forge clientklassen te laden. Rhino meldt daarnaast ItemColor bij GTMaterialBlocks en GTMaterialItems.
- Alleen in de testmap: in ServerEvents.recipes gaf GTItems.ELECTRIC_MOTOR_LV.getId().toString() de waarde `gtceu:lv_electric_motor` en Item.exists(id) gaf true. Dit bevestigt toegang tot dit veld, niet tot alle methoden. Geen recepten gewijzigd. KubeJS: 0 scriptfouten.
