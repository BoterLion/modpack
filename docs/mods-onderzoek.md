# Onderzoek: QoL- en prestatiemods

30 december 2026. Voor Minecraft 1.20.1 Forge. Er is niets toegevoegd: jij kiest.

## Mijn voorstel

Deze zou ik eerst installeren:

| mod | waarom |
|---|---|
| Embeddium, ModernFix, FerriteCore | Staan al in je ontwerp. Meer FPS, korter laden, minder geheugen. |
| Entity Culling | Meer FPS in volle fabrieken. |
| spark | Laat zien waar lag vandaan komt. |
| FTB XMod Compat | Recepten via JEI in het questboek. |
| Jade Addons | Create-informatie in beeld. |
| Mouse Tweaks | Items sneller verplaatsen. |
| Controlling (+ Searchables) | Zoeken in de toetsinstellingen. |

**Eén keuze: de kaart.** Ik raad FTB Chunks aan, en dan nu al. Je had het goedgekeurd voor fase 4, dus eerder toevoegen verandert dat besluit. Zo installeer je geen tweede kaartmod die later weer weg moet.

Daarna, als je wilt: ImmediatelyFast, Dynamic FPS, AppleSkin, Crafting Tweaks.

Zelf kiezen, want dit verandert het spelgevoel: FTB Ultimine, Effortless Building, Corpse of GraveStone, shaders (Oculus + Colorwheel).

Voeg mods toe in kleine groepjes. Dan weet je welke iets breekt.

## Zo lees je de tabellen

- **Cijfer:** 1 tot 10, voor déze pack. Het *schuine* stukje is de reden.
- **client:** alleen op jouw pc. **server:** alleen op de server. **beide:** op allebei. **mag 1 kant:** werkt ook als je hem maar op één plek zet.
- **(ST):** staat ook in jouw geïnstalleerde Star Technology (1.20.1, Create 6.0.8, een aangepaste GregTech). Een goed teken, geen bewijs.
- Elke mod hieronder heeft een bestand voor 1.20.1 Forge.

## Performance (client)

| cijfer | mod | wat het doet | client/server | extra mods nodig | risico | link |
|---|---|---|---|---|---|---|
| 10 | Embeddium (ST) | Tekent de wereld sneller. *Staat in het ontwerp.* | client | geen | Open meldingen van kleine beeldfouten op GregTech-machines, zoals flikkerende lagen. | [Modrinth](https://modrinth.com/mod/embeddium) |
| 10 | ModernFix (ST) | Korter laden, minder geheugen, kleine reparaties. *Staat in het ontwerp; GregTech ondersteunt hem zelf.* | beide, mag 1 kant | geen | Nieuwste versie is van 26 december, dus heel vers. | [Modrinth](https://modrinth.com/mod/modernfix) |
| 9 | FerriteCore (ST) | Minder geheugengebruik. *Staat in het ontwerp.* | beide, mag 1 kant | geen | Klein. Laatste versie uit 2023. | [Modrinth](https://modrinth.com/mod/ferrite-core) |
| 8 | Entity Culling (ST) | Tekent niet wat achter muren zit. *Helpt in grote fabrieken.* | client | geen | Oude meldingen over onzichtbare Create-treinen zijn gesloten. | [Modrinth](https://modrinth.com/mod/entityculling) |
| 7 | ImmediatelyFast | Tekent tekst, menu's en losse voorwerpen sneller. *Winst zonder gedoe.* | client | geen | Geen conflict gevonden, niet getest. | [Modrinth](https://modrinth.com/mod/immediatelyfast) |
| 7 | Dynamic FPS | Minder FPS als het spel op de achtergrond staat. *Fijn als je fabriek draait en jij iets anders doet.* | client | geen (Cloth Config optioneel, voor het menu) | Klein. | [Modrinth](https://modrinth.com/mod/dynamic-fps) |
| 6 | Chloride (ST) | Extra instellingen voor Embeddium: zoom, mist, pop-ups uit, minder tekenen in de verte. *Handig, niet nodig.* | client | Embeddium | Start niet samen met Toast Control. Alleen niet-commercieel gebruik. | [Modrinth](https://modrinth.com/mod/chloride) |
| 5 | Sound Culling | Minder dubbele geluiden. *Create is luid, maar dit is een jonge, kleine mod.* | client | geen | Conflicten niet nagekeken. | [Modrinth](https://modrinth.com/mod/sound-culling) |
| 5 | Oculus (ST) | Shaders: mooier licht. *Mooi, maar kost FPS.* | client | Embeddium. Voor Create ook [Colorwheel](https://modrinth.com/mod/colorwheel) (ST) | Shaders met het gloei-effect van GregTech niet nagekeken. | [Modrinth](https://modrinth.com/mod/oculus) |
| 4 | Flerovium | Tekent items en deeltjes sneller. *Onzekere extra winst.* | client | Embeddium | Niet nagekeken met Create of GregTech. | [Modrinth](https://modrinth.com/mod/flerovium) |
| 3 | PartiCull | Haalt deeltjes weg als je FPS zakt. *Kleine winst.* | client | geen | Effecten verdwijnen soms. Niet nagekeken. | [Modrinth](https://modrinth.com/mod/particull) |
| 3 | Distant Horizons | Veel verder kijken. *Mooi, maar maakt niets sneller.* | beide, mag 1 kant | geen | Zwaar. Kan haperen. Niet elke shader werkt ermee. | [Modrinth](https://modrinth.com/mod/distanthorizons) |

## Performance (server)

| cijfer | mod | wat het doet | client/server | extra mods nodig | risico | link |
|---|---|---|---|---|---|---|
| 8 | spark (ST) | Meet waar lag vandaan komt. *Nodig zodra fabrieken groot worden.* | beide, mag 1 kant | geen | Maakt zelf niets sneller. | [Modrinth](https://modrinth.com/mod/spark) |
| 7 | Chunky | Maakt de wereld van tevoren. *Minder haperen bij verkennen.* | server | geen | Pas gebruiken als de ertsaders voor fase 4 vaststaan. Gemaakte stukken veranderen niet meer. | [Modrinth](https://modrinth.com/mod/chunky) |
| 6 | Radium | Snellere berekeningen op de server. *Nuttig als de server traag wordt.* | server | geen | Nooit samen met Canary. Een oude fout met hoppers en Create is gesloten. | [Modrinth](https://modrinth.com/mod/radium) |
| 5 | Clumps (ST) | Voegt XP-bolletjes samen. *Weinig XP in een tech-pack.* | beide, mag 1 kant | geen | Klein. | [Modrinth](https://modrinth.com/mod/clumps) |
| 5 | Noisiumed | Maakt nieuw terrein sneller. *Alleen merkbaar bij verkennen.* | server | geen | Niet getest met GregTech-ertsaders. | [Modrinth](https://modrinth.com/mod/noisiumed) |
| 5 | Let Me Despawn | Mobs die iets opraapten verdwijnen toch. *Klein voordeel.* | server | Almanac | Verandert het spel een beetje. | [Modrinth](https://modrinth.com/mod/lmd) |
| 4 | Canary | Hetzelfde soort mod als Radium. *Ouder.* | beide, mag 1 kant | geen (Saturn optioneel) | Laatste versie begin 2024. Geen openbare probleemlijst op de modpagina. | [Modrinth](https://modrinth.com/mod/canary) |
| 4 | Alternate Current | Snellere redstone. *Deze pack gebruikt weinig redstone.* | server | geen | Redstone kan zich anders gedragen. | [Modrinth](https://modrinth.com/mod/alternate-current) |
| 3 | Noisium | Voorloper van Noisiumed. *Niet meer onderhouden.* | server | geen | Neem dan Noisiumed. | [Modrinth](https://modrinth.com/mod/noisium) |
| 3 | Mobtimizations | Zuinigere mobs. *Mobs zijn hier geen groot probleem.* | beide | CoroUtil | Mobs gedragen zich iets anders. | [Modrinth](https://modrinth.com/mod/mobtimizations) |
| 2 | Starlight | Nieuwe lichtberekening. *Grote ingreep, weinig winst.* | beide, mag 1 kant | geen | Gestopt project. De maker waarschuwt dat hij vaker mods breekt. | [Modrinth](https://modrinth.com/mod/starlight-forge) |

## Interface, inventory en informatie

| cijfer | mod | wat het doet | client/server | extra mods nodig | risico | link |
|---|---|---|---|---|---|---|
| 9 | FTB XMod Compat (ST) | Het questboek toont recepten via JEI. *Past precies bij een quest-pack.* | beide | geen nieuwe | Niet getest met onze JEI-versie. | [CurseForge](https://www.curseforge.com/minecraft/mc-mods/ftb-xmod-compat) |
| 9 | Mouse Tweaks | Slepen en scrollen om items te verplaatsen. *Scheelt veel klikken.* | client | geen | Klein. | [Modrinth](https://modrinth.com/mod/mouse-tweaks) |
| 9 | Jade Addons | Jade toont Create-info, zoals inhoud van bewegende constructies en brandstof. *Direct nuttig.* | beide | geen nieuwe (Jade zit er al in) | Heeft Create 6-ondersteuning. Niet getest. | [Modrinth](https://modrinth.com/mod/jade-addons-forge) |
| 8 | Controlling (ST) | Zoekbalk bij de toetsen. *Veel mods, veel toetsen.* | client | Searchables | Klein. | [Modrinth](https://modrinth.com/mod/controlling) |
| 7 | AppleSkin | Toont hoeveel eten je vult. *Klein en prettig.* | beide, mag 1 kant | geen | Klein. | [Modrinth](https://modrinth.com/mod/appleskin) |
| 6 | Crafting Tweaks (ST) | Knoppen om een craftingraster te draaien, verdelen of legen. *Handig in het begin.* | beide, mag 1 kant | Balm | Klein. | [Modrinth](https://modrinth.com/mod/crafting-tweaks) |
| 5 | GregTech Modern QoL | Toont de inhoud van vaten en data sticks op het icoon. *Pas later nuttig, weinig gebruikt.* | client | geen nieuwe (verwacht) | Gebouwd voor GregTech 7.5.2. Niet getest. | [Modrinth](https://modrinth.com/mod/gtmqol) |
| 5 | JEI Enhancements | Bladwijzers groeperen en materialen optellen. *Rekenen helpt bij GregTech.* | client | geen | Nieuw, één versie. Werking met onze JEI onbekend. | [Modrinth](https://modrinth.com/mod/jei-enhancements) |
| 4 | Polymorph | Kiezen als twee recepten hetzelfde patroon hebben. *Liever lossen we dat in ons script op.* | beide | geen | Beta-versie. | [Modrinth](https://modrinth.com/mod/polymorph) |
| 4 | Inventory Profiles Next | Sorteren en vakjes vastzetten. *Veel extra voor wat het doet.* | client | libIPN, Kotlin for Forge | Overlapt met Mouse Tweaks. | [Modrinth](https://modrinth.com/mod/inventory-profiles-next) |
| 4 | Lighty | Toont waar het donker genoeg is voor mobs. *Handig bij het verlichten van je basis.* | client | geen | Conflicten niet nagekeken. | [Modrinth](https://modrinth.com/mod/lighty) |
| 4 | Just Zoom | Inzoomen met een toets. *Chloride kan dit ook.* | client | Konkrete | Dubbel met Chloride. | [Modrinth](https://modrinth.com/mod/just-zoom) |
| 3 | Toast Control | Minder pop-ups rechtsboven. *Klein nut.* | client | Placebo | Nooit samen met Chloride. | [Modrinth](https://modrinth.com/mod/toast-control) |
| 3 | Shulker Box Tooltip | Inhoud van shulker boxes zien. *Die komen pas uit de End.* | client | Cloth Config | Klein. | [Modrinth](https://modrinth.com/mod/shulkerboxtooltip) |
| 2 | Enchantment Descriptions | Uitleg bij betoveringen. *Weinig betoveren in deze pack.* | client | Bookshelf | Klein. | [Modrinth](https://modrinth.com/mod/enchantment-descriptions) |
| 2 | Better Compatibility Checker | Toont of server en client dezelfde packversie hebben. *Pas nuttig bij publicatie.* | beide | geen | Klein. | [Modrinth](https://modrinth.com/mod/better-compatibility-checker) |

## Wereld en gameplay

| cijfer | mod | wat het doet | client/server | extra mods nodig | risico | link |
|---|---|---|---|---|---|---|
| 9 | FTB Chunks (ST) | Kaart, minimap, waypoints, gebied claimen en geladen houden. *Al goedgekeurd; GregTech toont er ertsaders op.* | beide | geen nieuwe | Geladen houden hoort bij je mijnposten in fase 4. Stel de limiet dan bewust in. | [CurseForge](https://www.curseforge.com/minecraft/mc-mods/ftb-chunks-forge) |
| 7 | JourneyMap | Minimap en grote kaart. *Beste alternatief; ook GregTech-ertsaders.* | beide, mag 1 kant | geen | Dubbel zodra FTB Chunks komt. | [Modrinth](https://modrinth.com/mod/journeymap) |
| 7 | Corpse | Na je dood blijven je spullen in een lijk liggen. *Je raakt niets kwijt.* | beide | geen | Kies Corpse óf GraveStone. | [Modrinth](https://modrinth.com/mod/corpse) |
| 6 | GraveStone (ST) | Hetzelfde, met een grafsteen. *Even goed.* | beide | geen | Kies er één. | [Modrinth](https://modrinth.com/mod/gravestone-mod) |
| 6 | Xaero's Minimap | Minimap met waypoints; GregTech-ertsaders. *Je hebt twee mods nodig voor een volledige kaart.* | client (server optioneel) | geen | Dubbel met FTB Chunks. | [Modrinth](https://modrinth.com/mod/xaeros-minimap) |
| 6 | Xaero's World Map | De grote kaart bij Xaero's Minimap. *Zelfde reden.* | client (server optioneel) | geen | Dubbel met FTB Chunks. | [Modrinth](https://modrinth.com/mod/xaeros-world-map) |
| 6 | FTB Ultimine (ST) | Een hele ader in één keer hakken. *Minder saai, maar GregTech heeft al een hamer die 3x3 hakt.* | beide | geen nieuwe | Kan vroeg verzamelen te makkelijk maken. Oude GregTech-fout (verloren items) is in 2025 opgelost. | [CurseForge](https://www.curseforge.com/minecraft/mc-mods/ftb-ultimine-forge) |
| 6 | Effortless Building (ST) | Muren, vloeren en spiegelbeelden in één keer. *Gemak; Create heeft al een symmetriestaf en schematicannon.* | beide | geen | Niet getest met GregTech-blokken. | [Modrinth](https://modrinth.com/mod/effortless-building) |
| 5 | Building Wands | Bouwstaf. *Kies dit óf Effortless Building.* | beide | Cloth Config | Heeft ook een explosie- en kopieerstand. | [Modrinth](https://modrinth.com/mod/building-wands) |
| 5 | Nature's Compass | Zoekt biomes. *Af en toe handig.* | beide | geen | Klein. | [Modrinth](https://modrinth.com/mod/natures-compass) |
| 3 | Explorer's Compass | Zoekt gebouwen in de wereld. *Die doen er hier weinig toe.* | beide | geen | Klein. | [Modrinth](https://modrinth.com/mod/explorers-compass) |
| 3 | Auto Torch | Zet zelf fakkels. *Klein nut.* | client (server optioneel) | geen | Kleine mod. | [Modrinth](https://modrinth.com/mod/auto-torch-skr) |
| 3 | VeinMiner | Een hele ader hakken. *FTB Ultimine past beter.* | server | geen | Voor Forge 1.20.1 alleen een eenvoudige versie uit 2023. | [Modrinth](https://modrinth.com/mod/veinminer) |
| 3 | Visual Workbench | Items blijven zichtbaar in de werkbank. *Vooral uiterlijk.* | beide | Puzzles Lib | Grensgeval: 9 vakjes die vol blijven. | [Modrinth](https://modrinth.com/mod/visual-workbench) |

## Niet doen

| cijfer | mod | wat het doet | client/server | extra mods nodig | waarom niet | link |
|---|---|---|---|---|---|---|
| 3 | FallingTree | Hele boom in één keer. | server | geen | Overbodig: de GregTech-bijl en kettingzaag doen dit al. | [Modrinth](https://modrinth.com/mod/fallingtree) |
| 2 | Toggle Sprint | Blijven rennen. | client | geen | Overbodig: zit in Minecraft zelf (Options, Controls, Sprint: Toggle). | [Modrinth](https://modrinth.com/mod/toggle-sprint) |
| 2 | Carry On (ST) | Volle kisten optillen en meenemen. | beide | geen | Grensgeval: items verhuizen zonder logistiek. | [Modrinth](https://modrinth.com/mod/carry-on) |
| 2 | Traveler Tool Belt | Riem met tot 9 extra plekken. | beide | geen | Extra opslag op je lijf. Create heeft al de Toolbox. | [Modrinth](https://modrinth.com/mod/traveler-tool-belt) |
| 2 | Simple Toolbelt | Ook een gereedschapsriem. | beide | geen | Zelfde reden. Heel kleine mod. | [Modrinth](https://modrinth.com/mod/simpletoolbelt) |
| 2 | Very Many Players | Sneller bij heel veel spelers. | server | geen | Onaf (alpha, 2023). Het "Forge"-bestand heet "fabric". Geen nut op een kleine server. | [Modrinth](https://modrinth.com/mod/vmp-forge) |
| 1 | C2ME (Forge) | Terrein maken op meer processorkernen. | server | geen | **Laat het maken van terrein vastlopen met GregTech 7.5.3.** De reparatie zit nog niet in een uitgebrachte versie ([melding](https://github.com/GregTechCEu/GregTech-Modern/issues/4799)). | [Modrinth](https://modrinth.com/mod/c2mef) |
| 1 | Create: Quality of Life | Extra Create-blokken en uitrusting. | beide | Create | **Breekt de packregel:** de Ender Packager stuurt pakketjes draadloos. Heeft ook een Inventory Linker. | [Modrinth](https://modrinth.com/mod/create-qol) |
| 1 | Waystones | Teleporteren. | beide | Balm | Teleport. | [Modrinth](https://modrinth.com/mod/waystones) |
| 1 | Sophisticated Backpacks | Rugzakken. | beide | Sophisticated Core | Makkelijke opslag. | [Modrinth](https://modrinth.com/mod/sophisticated-backpacks) |
| 1 | Storage Drawers | Bulkopslag. | beide | geen | Makkelijke opslag; maakt ME-opslag minder belangrijk. | [Modrinth](https://modrinth.com/mod/storagedrawers) |

Niet te krijgen voor Forge 1.20.1 op Modrinth: Smooth Boot, LazyDFU, Enhanced Block Entities, Krypton, Lithium.

## Wat niet is nagekeken

- **Niets is geïnstalleerd of in de game getest.** Er zijn geen mods gedownload.
- "Geen conflict gevonden" is niet hetzelfde als "werkt samen". Ik heb gericht gezocht in de probleemlijsten van GregTech, Create en een paar mods, niet elke combinatie.
- Van Star Technology heb ik alleen de lijst met bestanden bekeken. Het gebruikt andere versies en een aangepaste GregTech.
- "client/server" en "extra mods nodig" komen van de modpagina's, niet uit de bestanden zelf.
- Voor FTB Chunks en Ultimine is het bestand bevestigd bij FTB en CurseForge. De FTB-mods staan niet op Modrinth.
- Licenties voor een publieke pack zijn niet nagekeken.
