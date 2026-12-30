# Opzet hoofdlijn: lege wereld tot eerste LV-motor en stoomturbine

Een eerste versie staat als quests in `config/ftbquests/`, zonder beloningen. Titels zijn Engels (zoals de quests), de uitleg is voor jou.
Beloningen, munten en zijpaden komen pas na jouw keuzes. De route komt uit de recepten; hij is niet gespeeld.

| # | Titel | Doel (item-ID) | Wat de quest moet uitleggen |
|---|---|---|---|
| 1 | Tools First | `gtceu:iron_hammer`, `gtceu:iron_file`, `gtceu:iron_saw` | Ertsaders vind je aan de steentjes op de grond. GregTech-gereedschap heb je overal voor nodig. |
| 2 | Something That Turns | `create:andesite_alloy`, `create:shaft`, `create:cogwheel` | IJzeren nuggets maak je nu met de zaag (of via zink). Zonder deze hint lijkt andesite alloy kapot. |
| 3 | Free Rotation | `create:water_wheel`, `create:millstone`, `create:depot` | Stress: wat levert een waterrad, wat vraagt een machine. |
| 4 | Bronze Age | `gtceu:bronze_ingot`, `gtceu:lp_steam_solid_boiler`, `gtceu:lp_steam_compressor` | **Waarschuwing:** water in een drooggekookte, hete boiler laat hem ontploffen. |
| 5 | Blocks Need a Machine | `minecraft:iron_block`, `create:mechanical_press` | IJzer- en koperblokken kunnen niet meer op de crafting table: gebruik de steam compressor. |
| 6 | Steel | `gtceu:primitive_blast_furnace`, `gtceu:steel_ingot` | Kool werkt direct. Zet hem vroeg aan: je hebt veel staal nodig. |
| 7 | Glass and Molds | `minecraft:glass`, `gtceu:lp_steam_extractor` | Glas komt niet meer uit de oven: kwartszand, flint en een alloy smelter met blokmal. |
| 8 | Into the Nether | `gtceu:raw_sulfur`, `gtceu:raw_nether_quartz` | Flint and steel vraagt staal. Zwavel is voor rubber, kwarts voor de deployer (zie keuze 5). |
| 9 | Rubber | `gtceu:sticky_resin`, `gtceu:rubber_plate`, `gtceu:tin_single_cable` | Dit is de grote vroege klus. Zet meerdere rubberbomen en een vaste lijn op. |
| 10 | Brass by Hand | `gtceu:brass_plate`, `create:brass_hand` | Koper- en zinkstof mengen, smelten, pletten. Geen blaze burner nodig. |
| 11 | The Deployer | `create:electron_tube`, `create:deployer` | Rose quartz polijsten met schuurpapier; papier komt uit de press. |
| 12 | Your First Mechanism | `kubejs:lv_mechanism` | Sequenced assembly: steel plate, shaft, cogwheel, press. Uitleggen waarom: elke tier heeft zijn eigen Mechanism. |
| 13 | The LV Motor | `gtceu:lv_electric_motor` | Eerste motor met ijzeren staven (magnetisch staal komt pas later). Zet de Mechanism-lijn zo dat hij blijft draaien. |
| 14 | First Power | `gtceu:lv_steam_turbine` | Turbine vraagt 2 motoren. De assembler daarna vraagt er 10: maak die lijn dus meteen goed. |

## Aandachtspunten voor het testen

- De eerste turbine en assembler samen vragen 12 Mechanisms. Als dat alleen wachten is, is het te duur (ontwerp §10).
- Rubber is volgens het onderzoek het langste stuk: ongeveer 70 rubberen platen voor turbine en assembler.
- Belts vragen gedroogde kelp, dus een oceaan. Sequenced assembly werkt ook op een depot.
