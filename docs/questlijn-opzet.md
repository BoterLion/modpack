# Questlijn tot de eerste MV-schakeling

De vijf hoofdstukken staan in `config/ftbquests/quests/chapters/`. Zeshoeken vormen de hoofdlijn, cirkels zijn optioneel. De route is nog niet gespeeld.

Vooraan staat het hoofdstuk `start` (Start Here): acht vinkjes-quests met uitleg over de pack en het begin. De eerste, Welcome, geeft elke speler een volle `gtceu:prospector.lv`, een `gtceu:iron_mining_hammer`, 32 brood en 64 torches. Steam Age wacht er niet op.


| # | Titel | Doel (item-ID) | Wat de quest moet uitleggen |
|---|---|---|---|
| 1 | Tools First | `gtceu:iron_hammer`, `gtceu:iron_file`, `gtceu:iron_saw` | Ertsaders vind je aan de steentjes op de grond of met de Ore Prospector uit het hoofdstuk Start Here. GregTech-gereedschap heb je overal voor nodig. |
| 2 | Something That Turns | `create:andesite_alloy`, `create:shaft`, `create:cogwheel` | IJzeren nuggets maak je nu met de zaag (of via zink). Zonder deze hint lijkt andesite alloy kapot. |
| 3 | Free Rotation | `create:water_wheel`, `create:millstone`, `create:depot` | Stress: wat levert een waterrad, wat vraagt een machine. |
| 4 | Wrench and Cutter | `gtceu:iron_wrench`, `gtceu:iron_wire_cutter` | Boilers en leidingen vragen een wrench. |
| 5 | Bronze Age | `gtceu:bronze_ingot`, `gtceu:lp_steam_solid_boiler`, `gtceu:lp_steam_compressor` | **Waarschuwing:** water in een drooggekookte, hete boiler laat hem ontploffen. |
| 6 | Blocks Need a Machine | `minecraft:iron_block`, `create:mechanical_press` | IJzer- en koperblokken kunnen niet meer op de crafting table: gebruik de steam compressor. |
| 7 | Steam Workshop | `gtceu:lp_steam_forge_hammer`, `gtceu:lp_steam_alloy_smelter` | Forge hammer: 3 ingots worden 2 platen. |
| 8 | Steel | `gtceu:primitive_blast_furnace`, `gtceu:steel_ingot` | Kool werkt direct. Zet hem vroeg aan: je hebt veel staal nodig. |
| 9 | Catch the Wind (zijpad) | `create:windmill_bearing`, `create:white_sail` | Meer stress; minimaal 8 zeilen. |
| 10 | Coke Oven (zijpad) | `gtceu:coke_oven`, `gtceu:coke_gem` | Cokes maakt staal sneller dan kool. |
| 11 | Glass and Molds | `minecraft:glass`, `gtceu:lp_steam_extractor` | Glas komt niet meer uit de oven: kwartszand, flint en een alloy smelter met blokmal. |
| 12 | Sulfur and Quartz | `gtceu:raw_sulfur`, `gtceu:raw_nether_quartz` | Gele en witte steentjes wijzen de aders in de gewone wereld aan. Zwavel is voor rubber, kwarts voor de deployer. De Nether mag, maar hoeft niet. |
| 13 | Rubber | `gtceu:sticky_resin`, `gtceu:rubber_plate`, `gtceu:tin_single_cable` | Dit is de grote vroege klus. Zet meerdere rubberbomen en een vaste lijn op. |
| 14 | Brass by Hand | `gtceu:brass_plate`, `create:brass_hand` | 3 koperstof op 1 zinkstof mengen, smelten, pletten. Geen blaze burner nodig. |
| 15 | The Deployer | `create:electron_tube`, `create:deployer` | Rose quartz polijsten met schuurpapier; papier komt uit de press. |
| 16 | Wood Plates | `gtceu:lp_steam_macerator`, `gtceu:wood_plate` | De printplaat vraagt houten platen; de macerator kost 2 diamanten. |
| 17 | Your First Circuit | `gtceu:vacuum_tube`, `gtceu:resistor`, `gtceu:basic_electronic_circuit` | De turbine en de assembler vragen circuits. |
| 17a | Steam Mechanism | `kubejs:steam_mechanism` | Pers een bronzen plaat, shaft en cogwheel in een basin voor de hull en het LV Mechanism. |
| 18 | Machine Hull | `gtceu:lv_machine_hull` | Staal, smeedijzer, tinkabel en een Steam Mechanism. |
| 19 | LV Mechanism | `kubejs:lv_mechanism` | Sequenced assembly: steel plate, Steam Mechanism, shaft, cogwheel, press. Uitleggen waarom: elke tier heeft zijn eigen Mechanism. |
| 20 | The LV Motor | `gtceu:lv_electric_motor` | Eerste motor met ijzeren staven (magnetisch staal komt pas later). Zet de Mechanism-lijn zo dat hij blijft draaien. |
| 21 | First Power | `gtceu:lv_steam_turbine` | Turbine vraagt 2 motoren. De assembler daarna vraagt er 10: maak die lijn dus meteen goed. |

## Zijpaden, LV en munten

- Steam heeft ook zijpaden voor de stoomminer, zinkader, akker, rubberbomen en dubbele vacuumbuizen. De laatste vraagt twee buizen. De itemtaak controleert de opbrengst, niet de bouwmethode.
- Na First Power komen de assembler, draad en ertsverwerking samen bij printplaten en diodes. Ready for MV vraagt de eerste goede elektronische schakeling. De bandlijn, kabels, brander, buigmachine, draaibank, batterijbuffer en mijnpost zijn optioneel.
- Steam en LV geven elk teamlid samen 250 munten. Exploring geeft nog 43 voor vijf bezoeken. Thornborn Towers telt ook als algemene kerker. Nieuwe bouwwerken verschijnen alleen in nieuwe chunks.
- Coin Shop heeft vier rijen voor bouw, meubels, licht en eten. Een munt koopt een hele bundel, want FTB Quests accepteert ook deelbetalingen. De teambeloning gaat automatisch naar de betaler en de taak wordt direct gereset. Houd munten in dezelfde stapel om meerdere aankopen per klik te voorkomen.

## Aandachtspunten voor het testen

- Test met twee spelers, losse stapels en een volle inventaris. Controleer ook bestaande voortgang en de structuurdetectie.
- De eerste turbine en assembler samen vragen 12 LV Mechanisms. Als dat alleen wachten is, is het te duur (ontwerp §10).
- Rubber is volgens het onderzoek het langste stuk: ongeveer 70 rubberen platen voor turbine en assembler.
- Belts vragen gedroogde kelp, dus een oceaan. Sequenced assembly werkt ook op een depot.
