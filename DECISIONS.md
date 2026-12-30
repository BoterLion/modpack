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

## Bekende serverfouten — 29 december 2026

- Nick accepteert drie `RuntimeDistCleaner`-meldingen op de dedicated server: `GuiGraphics`, `ClientLevel` en `WorldSceneRenderer`, telkens alleen als Rhino ze veroorzaakt bij een GTCEu- of LDLib-klasse. Elke andere ERROR of FATAL blijft blokkeren; `development/check_server.py` controleert dat. De meldingen worden niet onderdrukt.
- Reden: GTCEu 7.5.3, KubeJS 2001.6.5-build.26 en Rhino 2001.2.3-build.10 zijn de nieuwste stabiele versies, en de client-verwijzing staat ook nog in de 1.20.1-broncode van GTCEu.
- Gevolg: van klassen als `GTItems` kunnen serverscripts de methoden niet aanroepen. Velden werken (getest met `ELECTRIC_MOTOR_LV`).
- De client heeft op 29 december 2026 verbinding gemaakt met de dedicated server (serverlog: `joined the game`). Daarbij op de server alleen de drie bekende meldingen, geen clientfouten na het verbinden en geen KubeJS-scriptfouten. Daarmee is aan de eisen van fase 0 voldaan.

# Besluiten — fase 1

- 29 december 2026: Nick kiest voor het prototype plan B: een gewone GregTech-hatch met een losse Kinetic Coupler ernaast. Reden: een gecombineerd blok bouwt GregTech-machinelogica na in een Create-blok, met meer risico bij herstarten en synchroniseren. CTPP wordt niet als dependency gebruikt (extra mods, gebouwd tegen de GTCEu-fork van CTNH).
- Stilstand volgt de regel van Create: stress telt zolang de coupler wordt aangedreven, ook zonder recept en tijdens overbelasting. Gecontroleerd in de Create 6.0.8-jar: `KineticNetwork.calculateStress` rekent met `getTheoreticalSpeed`.
- Minimumsnelheid 64 RPM, mod-ID `gtkinetic`, licentie voorlopig LGPL-3.0 (zelfde als GTCEu; vóór publicatie opnieuw beoordelen).
- Buildbasis: Gradle-wrapper en ModDevGradle 2.0.91 uit `GregTechCEu/1.20.1-Addon-Template`, zonder mixins. Bouwen met Java 17: `kinetic-mod/gradlew build`. Create wordt tegen Maven-build 6.0.8-291 gecompileerd.

## Stap 2 — recept pauzeren zonder verlies

- De testmachine pauzeert in een eigen `RecipeLogic.serverTick`, vóór er iets verbruikt wordt. Niet via `onWorking()`: `false` daar roept `interruptRecipe()` aan, waarna de al verbruikte grondstoffen weg zijn.
- Een afgerond recept blijft in GTCEu gecachet; zonder de extra stap naar `IDLE` levert pauzeren op dat moment dubbele output (8 in plaats van 4 zaden in de test).
- Tijdelijke schakelaar: redstone op de hatch. Stap 3 vervangt `isKineticReady()` door de coupler.
- Bewijs: 3 ingame-tests (`kinetic-mod/gradlew runGameTestServer`), die alle drie falen als een van beide beveiligingen ontbreekt. Daarnaast handmatig een echte serverherstart halverwege een recept: voortgang 199/400 bleef staan, daarna precies 4 zaden en 800 EU verbruikt.

## Stap 3 t/m 5 — Kinetic Coupler

- De coupler is een gewoon Create-kinetisch blok met de as aan de voorkant; de hatch staat tegen de achterkant. Stress-impact = `hvStress / minimumRpm` (4096 / 64 = 64 SU per RPM), instelbaar in de serverconfig `gtkinetic-server.toml`.
- De redstone-schakelaar uit stap 2 is vervangen: de hatch leest elke tick de coupler. Een niet-geladen coupler pauzeert; er wordt geen chunk geforceerd geladen. Draait de motor in een niet-geladen chunk, dan geldt Creates eigen gedrag.
- Een hatch is niet deelbaar tussen multiblocks, zodat elke machine zelf stress betaalt.
- Uitzetten tijdens het wachten op aandrijving zet meteen uit; anders zou GTCEu nog één recept starten. Na een stroomtekort gaat de wachttijd (`runDelay`) op nul, anders blijft een oude reden staan.
- Een blok uit de multiblockstructuur breken tijdens een recept verliest de grondstoffen. Dat is standaardgedrag van GTCEu; de coupler breken pauzeert alleen.
- De reden staat in het multiblockscherm en in Jade (via GTCEu's eigen Jade-koppeling). Jade 11.13.4 is daarvoor aan het pakket toegevoegd.
- Bewijs: 6 ingame-tests met een echte Creative Motor. Voor richting, overbelasting, minimumsnelheid, stap naar `IDLE`, uitzetten en wachttijd is de beveiliging weggehaald en faalde telkens een test. Niet-deelbaar is alleen in de GTCEu-broncode nagegaan. Echte serverherstart tijdens een lopend recept over de chunkgrens: 162/400 liep door tot precies 4 zaden en 800 EU.
- GTCEu 7.5 genereert machinemodellen tijdens het spelen alleen voor KubeJS-machines. Onze modellen komen uit datagen (`kinetic-mod/gradlew runData`); de uitvoer in `src/generated/resources` staat in git, zonder de gegenereerde taalbestanden. Na een wijziging aan een GT-machinedefinitie opnieuw draaien.
- In de client gecontroleerd op de wegwerpserver: modellen, halve as, namen en de reden in Jade (`Rotation too slow (needs 64 RPM)`).
- Nog niet: craftingrecepten voor coupler en hatch, eigen textures, een speeltest door een mens en het multiblockscherm op het oog.


## Speeltest 30 december 2026

- Nick vond de coupler als los casingblok slordig en wilde hem in de hatch verwerkt. Gekozen: twee blokken houden, de coupler als aansluiting op de hatch. Eén gecombineerd blok moet GregTechs block entity nabouwen en is kwetsbaarder bij updates en herladen.
- De behuizing wordt alleen op de client overgenomen (`KineticCouplerModel`); blockstate, opslag en werking zijn niet veranderd.
- Bij stilstand staat er nu "No rotation" in plaats van "te langzaam".


# Besluiten — fase 2

- 30 december 2026: fase 1 is afgerond; Nick speelde het prototype en liet het naar `main` mergen.
- Receptenboek: JEI 15.56.0.205 (niet EMI). De nieuwere 15.75 vraagt een extra mod (`mezz_config`).
- Quests en namen van nieuwe items in het Engels.
- KubeJS staat in `kubejs/` in de repo. `development/sync.py` zet het in de testserver en de Prism-instantie en verwijdert daar alleen wat het zelf heeft neergezet.
- `development/check_kubejs.py` start een wegwerpserver met die scripts, exporteert alle recepten en controleert ze. De gewone testserver en zijn wereld blijven ongemoeid.
- LV Mechanism: `kubejs:lv_mechanism`, sequenced assembly op een steel plate (deploy shaft, deploy cogwheel, press), eigen textuur.
- LV-motor: in de assembler komt het Mechanism er als extra ingrediënt bij. Op de crafting table is het 3x3-raster vol: twee enkele draden worden daar één dubbele draad en het Mechanism krijgt de vrije plek. De GregTech-kosten blijven precies gelijk.
- Gevolg van het ontwerp, nog te beslissen: de deployer vraagt een electron tube en daarmee kwarts. Vóór de eerste LV-motor komt kwarts alleen uit de Nether. Brass kan wel zonder blaze burner (koper- en zinkstof met de hand mengen).
- De gebruiker wil dat de speelloop lijkt op Nomifactory / Star Technology. Onderzoek: `docs/speelloop-onderzoek.md`. De keuzes daaruit zijn nog niet gemaakt.
- Crushing wheels vernietigen wat geen recept heeft, en dat gold voor bijna elk GregTech-erts. Elk erts kan nu in de wheels, met dezelfde opbrengst als de forge hammer (dus nooit beter dan de macerator). Tin, lead, nickel, silver en platinum gaven een Create-item dat nergens voor diende; dat is nu GregTech's gemalen erts. Erts-blokken (silk touch) van de overige metalen zijn niet toegevoegd.
- Clientproef (30 dec, nacht): de game start en komt op de testserver met JEI en de nieuwe scripts; KubeJS 0 fouten, geen ontbrekende texturen. JEI meldt 11 kapotte `gtceu:rock_breaker`-recepten ("Missing tag minecraft:lava"); die zijn van GregTech zelf. Nog niet nagegaan of dit ook in singleplayer gebeurt.
- Dubbele materialen (ontwerp §10): GregTech's item is het hoofditem voor zinc (ingot, nugget, blok), brass (ingot, nugget, blok, plaat), de platen van koper, ijzer en goud, de koper-nugget, tarwebloem, obsidiaanstof en netherrackstof. Create-recepten geven en vragen nu die items; oude Create-stapels blijven via tags bruikbaar. Zinkerts en raw zinc blijven van Create.
- Niet veranderd: gemalen ijzer, koper en goud houden Create's eigen waslijn. Gemalen goud van GregTech wassen zou kwarts zonder Nether geven, en die keuze is aan de gebruiker.
- Open: zinc verdubbelt nergens, omdat GregTech-machines Create's raw zinc niet kennen.
- Create's advancement voor brass is overschreven (`kubejs/data/create/advancements/brass.json`) zodat elke brass ingot telt.
- Quests: eerste versie van de hoofdlijn (hoofdstukken `steam` en `lv`, 14 quests) in `config/ftbquests/`, zonder beloningen. Teksten en volgorde zijn een voorstel; munten, winkel en zijpaden wachten op de keuzes over de speelloop. Opzet: `docs/questlijn-opzet.md`.
- `sync.py` zet ook de quests in de game. Is een bestand daar gewijzigd (quest-editor), dan stopt hij in plaats van het te overschrijven of te verwijderen.
- Tweede clientproef (met materialen, advancement en quests): de game komt binnen zonder nieuwe fouten. Met `online-mode=true` mislukte het inloggen bij Mojang twee keer; gedaan met een offline wegwerpserver op 127.0.0.1.
- 30 december 2026: op Nicks verzoek is Steam Age iets langer en uitgebreider: zeven quests erbij, waarvan twee zijpaden (windmolen, coke oven), en iets meer uitleg. First Power eist nu ook het eerste circuit en de machine hull. Nog steeds zonder beloningen; de route is niet gespeeld.
- 30 december 2026, speelloopkeuzes van Nick: (1) munten uit quests kopen alleen bouwspul en gemak, nooit erts, onderdelen, circuits of Mechanisms; (2) later erts komt van verre mijnposten met treinen die blijven draaien als je weg bent, en daarvoor mag FTB Chunks erbij (toevoegen in fase 4); (3) einddoel is een groot eindbouwwerk dat alle Mechanisms en veel massaproductie vraagt, met daarna een creatief item als trofee. Nog open: automatische voorraad vóór AE2, en kwarts vóór de eerste LV-motor.
- 30 december 2026, Nick: automatische voorraad met Create mag vanaf MV. De Factory Gauge vraagt nu naast stock link en precision mechanism ook een LV Mechanism en een aluminium plate (aluminium vraagt MV-stroom); kernregel 3 is daarop aangepast. Nog open: kwarts vóór de eerste LV-motor.
- 30 december 2026: blokken ruw erts van GregTech kunnen nu ook in de crushing wheels (9x het losse recept). Ze verdwenen zonder opbrengst.
- 30 december 2026, Nick kiest mods uit `docs/mods-onderzoek.md`: Embeddium, ModernFix, FerriteCore, FTB XMod Compat, Jade Addons, Mouse Tweaks, Entity Culling, spark, Controlling met Searchables, ImmediatelyFast, Dynamic FPS, AppleSkin, Crafting Tweaks met Balm, Chloride, Corpse, FTB Ultimine, Effortless Building, Oculus en Colorwheel.
- Kaart: Xaero's Minimap en World Map. FTB Chunks komt er nu al bij (was fase 4), alleen voor claimen en geladen houden; zijn minimap gaat uit. Storage Drawers komt er niet in: makkelijke bulkopslag omzeilt de progressie.
- `check_kubejs.py` test sindsdien de vastgelegde servermods uit `mods.lock.json`. Met de nieuwe mods komt voor Rhino's meldingen een logprefix; `server_log.py` haalt alleen dat prefix weg en accepteert verder hetzelfde.
- 30 december 2026, Nick: de Nether is niet meer verplicht. In de gewone wereld staan nu kopieën van GregTechs zwavel- en kwartsader (`kubejs/server_scripts/worldgen/veins.js`, met steentjes op de grond). Alleen nieuwe chunks krijgen ze. Dit vervangt de eerdere vraag over kwarts vóór de eerste LV-motor.
- Nick: blaze burners pas na de LV Mechanism, en niet meteen op volle kracht. Het lege burner-recept vraagt nu een LV Mechanism. Superheating (blaze cake) vraagt een stainless steel nugget, dus een ingot uit de blast furnace op HV-stroom; zonder haalt een stoomketel 9 van de 18 niveaus. HV als grens is de invulling van Claude. De blaze zelf vang je nog in de Nether; stoommachines draaien ook op een kampvuur of lava, maar zwak.
- Nick: zink verdubbelt nu ook. Forge hammer en macerator nemen Create's raw zinc (en het blok) aan, met dezelfde opbrengst als andere ertsen.
- Nick: elke speler krijgt eenmalig een volle Ore Prospector (LV), zoals in Nomifactory. Dat is de beloning van de eerste vinkquest in het nieuwe hoofdstuk `Start Here`, dat ook de pack en de eigen regels van het begin uitlegt. De eerste quest van Steam hangt er niet achter.
- Open voor fase 4: FTB Chunks houdt geladen chunks standaard alleen vast zolang iemand van het team online is. Voor mijnposten die ook doorlopen als niemand speelt moet de serverconfig anders.
- Nick: een beetje verkennen hoort erbij (nog geen inhoud voor gemaakt); publiceren op CurseForge en Modrinth (per mod nog nagaan of dat mag); Greate eerst testen; de naam komt later.
- 30 december 2026: Greate 0.0.82 (alpha, met Create Repair 1.3.0) getest op een wegwerpserver. Zonder onze receptscripts start de server; zodra een KubeJS-script een Create-recept toevoegt, crasht hij bij het laden (`KubeJSGreatePlugin.injectRuntimeRecipes`, NullPointerException). Niet toegevoegd; bij een nieuwere versie opnieuw testen.
- 30 december 2026, Nick: zink komt ook uit een ader (Create-zinkerts met sphalerite, sphalerite-steentjes). Create's losse zinkgeneratie staat uit. Vanilla-ertsen blijven weg (GregTech-standaard).
- 30 december 2026, Nick: de starterkit van `Start Here` is nu prospector, GregTech iron mining hammer (3x3, zet torches), 32 brood en 64 torches, omdat naar de eerste ader graven met een stenen pickaxe te lang duurt. De hammer staat met zijn GregTech-gegevens in de quest; kaal weggegeven mist hij de 3x3.
- Fullbright is de optie `True Brightness` van Chloride (standaard uit, in Video Settings); geen extra mod.
- 30 december 2026, Nick: mijnposten komen op rijke aders (veel groter dan gewone, in bepaalde biomen), zodat een post tientallen uren meegaat. Op een gewone ader is een HV-miner (1 ertsblok per 2,7 s) na ongeveer 1–4 uur klaar (een flinke ader in de testwereld: ruwweg 1000–5000 ertsblokken). GregTechs Bedrock Ore Miner komt als late-game voorwerp; `doBedrockOres` staat nog uit. Boren kan met de GregTech-miner of met Create-boren, en een post draait alleen zolang iemand van het team online is (voorstel van Claude, niet tegengesproken). Nog niets gebouwd; open zijn de ertsen, biomen, adergrootte (nog niet geprobeerd) en de tier van de Bedrock Ore Miner.
- 30 december 2026, Nick vindt de pack nog leeg en kiest quests, wereld, bouwen én machines. Machines: het Steam Mechanism (bronze plate, shaft en cogwheel, met een press in een basin) zit in elke LV machine hull en in het LV Mechanism. Een shaft in plaats van andesite alloy, omdat een press vier losse alloys tot een trapdoor perst. Vrijwillige Create-lijnen met meer opbrengst dan met de hand: vacuum tubes, rubberplaten, tin- en koperkabel. Geen resistorlijn: met gewoon koper zou die de assembler verslaan, en annealed copper heb je pas als de assembler er bijna is.
- 30 december 2026, bouwmods: Create Deco, Copycats+, Macaw's Roofs, Windows en Lights, Another Furniture. Hun recepten vragen GregTechs metalen in plaats van Create's kopieën. Weggehaald: Create Deco's eigen zinkplaat en netherite nugget, en het recept dat via de stonecutter 18 industrial iron ingots uit één ijzer gaf.
- 30 december 2026, wereldmods: Structory, Towns and Towers (met Cristel Lib), When Dungeons Arise, Lootr en LootJS. Hun kisten geven geen ingots, nuggets, ertsen, edelstenen, redstone, glowstone of onderdelen van GregTech, Create en AE2; metalen gereedschap blijft, want dat is niet te recyclen. Alle kisten, ook die van vanilla, geven soms munten (gemiddeld 0,75 per kist, meer in schatkamers). Open: GregTech stopt zelf metaalstof in vanilla-kisten (`addLoot: true`), dat is zo gelaten.
- 30 december 2026, quests: elke quest in Steam en LV geeft munten (samen 250 per speler), Exploring nog 43. De Coin Shop heeft 16 herhaalbare aanbiedingen van één munt per bundel; zo kan een betaling nooit half blijven steken. LV heeft nu 18 quests, tot en met het eerste MV-circuit. `check_kubejs.py` bewaakt dat de winkel alleen bouwspul en gemak verkoopt. Prijzen en aantallen zijn een eerste gok en niet gespeeld.
