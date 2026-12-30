# Modpack design: Create x GregTech

> Werktitel: nog te kiezen. Dit document is de bron van waarheid voor het project.
> Laatst bijgewerkt: 29 december 2026.

## 1. Het idee

Een lange tech-pack waarin **Create van begin tot eind nodig blijft naast GregTech**. In veel packs vervalt Create zodra je stroom hebt. Hier loopt het mee tot en met ZPM.

**In één zin:** GregTech maakt de materialen, Create maakt er mechaniek van.

**Doelgroep:** eerst voor eigen gebruik, later misschien publiek.

## 2. Vaste keuzes

Wijzig deze alleen na overleg.

| Onderwerp | Keuze |
|---|---|
| Minecraft en loader | 1.20.1, Forge |
| Eindpunt | ZPM (UV en UHV vallen buiten de pack) |
| Moeilijkheid | Normaal: standaard GregTech-kosten, Mechanisms komen erbovenop |
| Rol van Create | Onderdelenfabriek + logistiek + krachtbron |
| AE2 | Opslag eind HV, autocrafting vanaf EV |
| Eigen inhoud | KubeJS-scripts, quests en één kleine eigen Java-mod |

## 3. Kernregels

1. **Elke tier heeft een eigen Mechanism** dat alleen met Create te maken is.
2. **Alles wat draait, vraagt stress. Alles wat verhit of chemie doet, vraagt EU.** Dit geldt voor grote multiblocks. Gewone single-block machines blijven op EU werken, zodat een speler nooit vastloopt.
3. **AE2 onthoudt en bestelt, Create maakt en vervoert.** Uitzondering: vanaf MV mag Create met de Factory Gauge zelf lokale voorraad bijhouden. Versturen tussen fabrieken met packages blijft EV.
4. **Alles moet volledig te automatiseren zijn.** Geen verplicht handwerk na de eerste paar stuks.
5. **Elke tier geeft een nieuwe puzzel,** niet hetzelfde recept met ander metaal.
6. **Stress kan niet terug naar EU.** Zo is een oneindige energielus onmogelijk.

## 4. Mods en versies

### Basis

| Mod | Versie | Opmerking |
|---|---|---|
| GregTech CEu Modern | 1.20.1-7.5.3 of nieuwer | Bevat sinds 1.6.0 geen Create-integratie meer |
| Create | 6.0.8 of nieuwer voor 1.20.1 | Versie 6 is nodig voor packages |
| Applied Energistics 2 | Nieuwste voor 1.20.1 | |
| KubeJS | 2001.x (KubeJS 6) | Voor alle recepten |
| KubeJS Create | 2001.3.0-build.8 | Alternatief: CreateJS, noemt expliciet Create 6.0.8+ op 1.20.1 |
| FTB Quests | Nieuwste voor 1.20.1 | Zie open punten over Modrinth |
| ProbeJS | Passend bij KubeJS 6 | Alleen voor development |

### Ondersteunend
JEI, Jade, Xaero's Minimap en World Map, Embeddium, ModernFix en FerriteCore, plus de gemaksmods uit `DECISIONS.md`. De vaste versies staan in `mods.lock.json`.

### Alleen na een test
- **Greate:** shafts met een maximale capaciteit per tier. Past bij het idee, maar de werking met Create 6 en GregTech 7.5.x is niet bevestigd. Beslis hierover vóór de publieke release: een limiet achteraf kan bestaande fabrieken stilleggen.

### Niet toevoegen zonder overleg
Andere tech-mods zoals Mekanism of Thermal, en mods met makkelijke opslag of teleportatie van items. Die omzeilen de progressie.

## 5. Progressie per tier

| Tier | Rol van Create | Stress komt van | Logistiek | Nieuw voor de speler |
|---|---|---|---|---|
| Steam/ULV | Energie, ertsen, eerste automatisering | Waterwielen, windmolens | Belts en chutes | Basis van beide mods |
| LV | Eerste Mechanism-lijn | Windmolens, steam engines | Belts, funnels | Sequenced assembly |
| MV | Vloeistoffen in de lijn | Steam engines | Belts, pipes | Spouts |
| HV | Eerste kinetische multiblock | Grote steam engines | **Treinen** | Mijnposten, daarna ME-opslag |
| EV | Meerdere varianten per lijn | Grote steam engines | **Packages** | AE2-autocrafting |
| IV | Zware productielijnen | Motor: EU naar stress | Losse fabrieken | Grote mechanical crafting |
| LuV | Input voor de assembly line | Motoren | Alles gekoppeld | Quantum Network Bridge |
| ZPM | Megafabriek | Eén groot netwerk | Alles samen | Einddoel |

## 6. Mechanisms

### Waar zit het Mechanism in?
Alleen in de **electric motor** van elke tier. Motors zitten in pumps, conveyors, pistons en robot arms, dus de eis werkt vanzelf door. Controleer dit eerst in de echte recepten van de gebruikte GregTech-versie.

- LV t/m IV: voeg het Mechanism toe aan de normale motorrecepten. Pas **alle** varianten aan (crafting table en assembler), anders kun je eromheen.
- LuV en ZPM: voeg het toe als input van het assembly line-recept.

### Keten
Elk Mechanism bevat **één Mechanism van de vorige tier**. Oude lijnen blijven zo nuttig en de kosten lopen niet exponentieel op.

### Conceptrecepten
Sequenced assembly ondersteunt pressing, deploying, filling en cutting. Andere stappen zijn losse recepten ervoor of erna.

| Mechanism | Basis | Stappen (concept) |
|---|---|---|
| Steam | Bronze plate | Press met shaft en cogwheel in een basin |
| LV | Steel plate | Deploy Steam Mechanism, deploy shaft, deploy cogwheel, press |
| MV | Aluminium plate | Deploy LV Mechanism, fill lubricant, deploy gear, press |
| HV | Stainless steel plate | Deploy MV Mechanism, fill lubricant, deploy screws, cut |
| EV | Titanium plate | Eén lijn maakt drie subonderdelen (Drive, Control, Frame). Sorteren en samenvoegen met een HV Mechanism |
| IV | Tungstensteel plate | Groot mechanical crafting-patroon, daarna afwerken met een EV Mechanism via sequenced assembly |
| LuV | Rhodium-plated palladium plate | Deploy IV Mechanism, fill soldering alloy, deploy fijne onderdelen, press. Output gaat naar de assembly line |
| ZPM | Naquadah alloy plate | Eén Mechanism van elke eerdere tier, meerdere vloeistoffen, langste lijn van de pack |

Een recept kan niet afdwingen dat de speler een bewegende contraption gebruikt. Bij IV is dat dus een handige bouwstijl, geen eis.

## 7. Eigen mod: stress in GregTech

Dit is het **grootste technische risico** en wordt daarom als eerste gebouwd.

### Blok 1: Kinetic Input Hatch (HV t/m ZPM)
- Is een multiblock-onderdeel van GregTech.
- Krijgt de rotatie van een los blok ernaast, de **Kinetic Coupler**, dat de as-aansluiting voor Create heeft. Eén coupler per hatch. Hij zit als aansluiting op de voorkant van de hatch en neemt diens behuizing over, zodat het als één onderdeel leest.
- Vraagt stress van het Create-netwerk, volgens de normale regel van Create: zolang de coupler wordt aangedreven, ook als de multiblock niets doet. Bij overbelasting staat het hele netwerk stil tot er weer genoeg capaciteit is.
- De multiblock draait alleen als het netwerk draait, niet overbelast is en snel genoeg gaat.
- Valt de stress weg, dan pauzeert het recept. Er gaan geen items verloren.
- Toont in Jade en in de multiblock-UI waarom hij stilstaat.

### Blok 2: Kinetic Motor (IV t/m ZPM)
- Zet EU om in stress, altijd met verlies.
- Heeft een instelbare draairichting en snelheid.
- Er komt **geen** blok voor stress naar EU.

### Startwaarden om te testen
Dit zijn voorstellen, geen geteste balans. Zet ze in één configbestand. De minimumsnelheid is 64 RPM. Zoals bij Create groeit de stress mee met de snelheid: de HV-hatch vraagt 64 SU per RPM.

| Tier | Stress per hatch bij minimumsnelheid |
|---|---|
| HV | 4.096 SU |
| EV | 8.192 SU |
| IV | 16.384 SU |
| LuV | 32.768 SU |
| ZPM | 65.536 SU |

### Welke multiblocks?
- **Wel stress:** maceration, centrifuge, mixer, press, cutter, wiremill.
- **Geen stress:** blast furnace, chemical reactor, distillation tower, fusion reactor.
- Een kinetische multiblock vraagt stress **en** een lagere hoeveelheid EU.
- De bestaande grote multiblocks komen waarschijnlijk pas rond IV vrij. Maak daarom twee kleine eigen multiblocks: een **Kinetic Crusher** (HV) en een **Kinetic Mixer** (EV).

### Technische aanpak
Het prototype gebruikt **plan B** (punt 3). Eén gecombineerd blok kan later alsnog. De mod-ID is `gtkinetic`; wijzig die niet meer zodra er werelden mee zijn.

1. Bekijk de oude Create-integratie in de GregTech-broncode van vóór versie 1.6.0, bijvoorbeeld de laatste 1.5.x-tag voor 1.20.1. Zoek op `Kinetic` en `Stress`. Die code is gemaakt voor een oudere Create, dus kopiëren werkt niet zomaar.
2. Lastig punt: het blok moet tegelijk een GregTech-machine en een kinetisch blok van Create zijn.
3. **Plan B:** maak een los Create-blok, de Kinetic Coupler, dat tegen de hatch aan staat. De hatch leest dan alleen de snelheid en stress uit.
4. GregTech Modern valt onder LGPL-3.0. Neem je code over, houd je dan aan die licentie en vermeld de bron.

## 8. AE2

| Onderdeel | Tier | Eis |
|---|---|---|
| ME Controller, Drive, terminals | Eind HV | HV Mechanism |
| Pattern Provider, Molecular Assembler, Crafting CPU | EV | EV Mechanism |
| Quantum Network Bridge | LuV | LuV Mechanism |

**Mogelijke omwegen:** GregTech heeft Ender-covers die items of vloeistoffen op afstand delen. Zet die ook op LuV of schakel ze uit, anders zijn treinen overbodig. Controleer elke mod op dit soort trucs.

Autocrafting van Mechanisms loopt zo: Pattern Provider levert onderdelen aan de Create-lijn, en het resultaat gaat terug het ME-netwerk in.

## 9. Logistiek

- **HV:** mijnposten. In bepaalde biomen liggen rijke aders waarop een post met één miner tientallen uren speeltijd meegaat; die zoek je op, claim je en houd je geladen. Treinen vervoeren ruw erts in bulk naar de basis.
- **Late game:** GregTechs Bedrock Ore Miner, voor posten die nooit leeg raken.
- **EV:** packages leveren onderdelen op bestelling tussen fabrieken.
- **IV en hoger:** aparte fabrieken voor metaal, chemie, circuits en Mechanisms.
- Test hoe ver spelers echt moeten reizen. Te dichtbij maakt treinen zinloos, te ver is saai.

## 10. Balans en dubbele materialen

- Create en GregTech hebben allebei onder andere zinc, brass en metalen platen. Kies per materiaal **één** hoofditem en laat recepten via tags werken.
- Create-crushing mag in Steam/LV handig zijn, maar daarna niet beter worden dan ertsverwerking van GregTech.
- Mechanisms mogen extra tijd kosten om op te zetten, niet extreem veel grondstoffen.
- Houd per tier bij hoe lang testen duurt. Is een tier alleen maar wachten, dan is het recept te duur.

## 11. Quests

- Eén hoofdstuk per tier, plus aparte hoofdstukken voor treinen, stress en AE2.
- De hoofdlijn is duidelijk herkenbaar. Zijpaden zijn optioneel.
- Leg bij elke nieuwe mechanic kort uit **waarom** de speler dit nodig heeft.
- Geen beloningen die een productielijn overslaan.

## 12. Bouwfases

| Fase | Wat | Klaar als |
|---|---|---|
| 0 | Basismods samen laten starten | Client en server starten zonder errors (behalve de drie bekende serverfouten in `DECISIONS.md`), en een wereld blijft na herstart werken |
| 1 | Prototype Kinetic Input Hatch | Testmultiblock draait op stress, pauzeert bij overbelasting en verliest niets na een herstart |
| 2 | Steam t/m LV | Volledig speelbaar in survival, met quests |
| 3 | MV | MV Mechanism volledig automatisch |
| 4 | HV | Treinen zijn echt nuttig, Kinetic Crusher werkt, ME-opslag vrij |
| 5 | EV | Packages en AE2 bestellen samen een Mechanism |
| 6 | IV en LuV | Kinetic Motor en assembly line-integratie werken |
| 7 | ZPM en einddoel | De pack is van begin tot eind uit te spelen |
| 8 | Publieke release | Licenties, serverpack en changelog zijn in orde |

**Belangrijk:** ga niet door naar MV voordat Steam t/m LV leuk is om te spelen.

## 13. Regels voor de AI-agent

1. **Verzin nooit item-, fluid- of recept-ID's.** Haal ze uit ProbeJS, de gamebestanden of de broncode. Niet gevonden? Vraag het.
2. Gebruik alleen documentatie voor 1.20.1, KubeJS 6 en GregTech 7.x. De API van oudere versies werkt anders.
3. Werk aan **één tier of één onderdeel tegelijk**.
4. Controleer na elke wijziging `logs/latest.log` en de KubeJS-logs. Meld fouten eerlijk, ook als het script lijkt te werken.
5. Verwijder recepten op ID, niet breed op output, tenzij dat bewust de bedoeling is.
6. Zet balanswaarden op één plek, niet verspreid door scripts.
7. Voeg geen mods toe en wijzig geen vaste keuzes zonder toestemming.
8. Maak een git-commit per werkende stap, en noteer keuzes in `DECISIONS.md`.
9. Zeg duidelijk wat je **niet** in-game hebt getest. Nick doet de speeltest.

### Voorgestelde mapstructuur

```
modpack/
  MODPACK_DESIGN.md
  DECISIONS.md
  config/
  kubejs/
    startup_scripts/   # eigen items: Mechanisms en halffabricaten
    server_scripts/
      tiers/           # lv.js, mv.js, hv.js, ...
      gating/          # ae2.js, ender_covers.js
      unify/           # dubbele materialen
    assets/            # textures en vertalingen
kinetic-mod/           # eigen Java-mod
```

## 14. Open punten

- [ ] Naam van de pack
- [ ] Wat is het einditem of eindbouwwerk op ZPM?
- [ ] Werkt KubeJS Create goed met de gekozen Create-versie, of wordt het CreateJS?
- [ ] Wel of geen Greate?
- [ ] GregTechs eigen grote multiblocks (maceration, centrifuge, mixer, press, cutter, wiremill) ook om stress laten vragen: de Kinetic Input Hatch aan hun patroon toevoegen en het pauzeren aan hun receptlogica hangen. Nu pauzeert alleen de testmachine. Uiterlijk bij fase 6.
- [ ] Welke ertsaders komen verder weg te liggen?
- [ ] Publiceren op CurseForge en Modrinth (gekozen). Controleer nog per mod of die daar in een pack mag, vooral de FTB-mods op Modrinth.
- [x] Alleen tech, of ook een beetje exploration? Een beetje; de invulling volgt.

## 15. Eerste opdracht voor opencode

> Lees MODPACK_DESIGN.md volledig. Voer alleen fase 0 uit. Zoek voor elke mod uit de basislijst de nieuwste compatibele versie voor 1.20.1 Forge, en controleer de dependencies. Geef mij eerst de lijst met versies en mogelijke conflicten. Installeer pas iets nadat ik akkoord geef.

## Bronnen

- GregTech CEu Modern: https://www.curseforge.com/minecraft/mc-mods/gregtechceu-modern
- GregTech 1.6.0, Create-integratie verwijderd: https://github.com/GregTechCEu/GregTech-Modern/releases/tag/v1.6.0-1.20.1
- Create: https://modrinth.com/mod/create
- KubeJS Create: https://www.curseforge.com/minecraft/mc-mods/kubejs-create
- CreateJS: https://github.com/hp3081925122/CreateJS
- Greate: https://modrinth.com/mod/greate
- Vergelijkbare pack, Create: New Horizon: https://www.curseforge.com/minecraft/modpacks/ctnh
