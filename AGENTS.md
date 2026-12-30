# Werkafspraken

## Voor alle agents

- Lees eerst `MODPACK_DESIGN.md` en `DECISIONS.md`.
- Werk altijd op een feature branch, nooit direct op `main`.
- Maak bij grotere wijzigingen eerst een kort plan (structuur, risico's, te wijzigen bestanden) voordat je code aanpast.
- Voer na elke codewijziging de relevante checks, linters of tests uit. Tests: `development/test_*.py`, `development/check_kubejs.py` (recepten, quests en serverstart) en de gametests in `kinetic-mod/` (`gradlew runGameTestServer`; `gradlew build` draait ze niet). Minimaal: `git diff --check`, gewijzigde JSON-bestanden parsen en bij KubeJS-wijzigingen de testserver starten en de logs op scriptfouten controleren, bij wijzigingen in `kinetic-mod/` `gradlew build` met Java 17. Meld wat niet is gedraaid.
- Gebruik alleen de officiële CLI's met hun eigen login. Geen OAuth-proxies of API-gateways.

## Rollen

- **Main coder** — Claude Code, Sonnet 5.6, effort xhigh: features, refactors en aanpassingen.
- **Tweede coder** — Codex, `gpt-6.3-astra`: alleen auth, security, data-integriteit, complexe bugs en architectuur.
- **Reviewer** — Codex, `gpt-6.1-terra`: alleen lezen en beoordelen.

Ben je Codex, dan geldt de rest van dit bestand niet voor jou: roep zelf geen reviewer of andere agent aan. Als reviewer wijzig je niets; controleer op bugs, security, edge-cases en ontbrekende checks.

## Alleen voor de main coder (Claude Code)

### Delegeren aan de tweede coder

Gebruik de subagent `codex:codex-rescue` met `--model gpt-6.3-astra`. Die mag standaard bestanden wijzigen: één schrijver tegelijk, dus wijzig zelf niets tot Codex klaar is. Controleer daarna de diff.

### Review

Verplicht bij gevoelige wijzigingen (auth, security, data-integriteit, complexe bugs) en na elke feature of refactor:

```powershell
codex exec --ignore-user-config -c windows.sandbox=elevated -s read-only -m gpt-6.1-terra -c model_reasoning_effort=high review --uncommitted
```

- Al gecommit werk: vervang `--uncommitted` door `--base main`.
- `--ignore-user-config` houdt MCP-servers en plugins uit de review; de sandbox alleen beperkt die niet.
- Los kritieke en hoge bevindingen (P0 en P1) op en review opnieuw, vóór je de taak als afgerond meldt.
- Kan de review niet draaien (login, quota, fout), zeg dat dan. Meld nooit een review die niet is uitgevoerd.
