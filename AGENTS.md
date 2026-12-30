# Werkafspraken

## Voor alle agents

- Lees eerst `MODPACK_DESIGN.md` en `DECISIONS.md`.
- Werk altijd op een feature branch, nooit direct op `main`.
- Maak bij grotere wijzigingen eerst een kort plan (structuur, risico's, te wijzigen bestanden) voordat je code aanpast.
- Voer na elke codewijziging de relevante checks, linters of tests uit. Tests: `development/test_*.py`, `development/check_kubejs.py` (recepten, quests en serverstart) en de gametests in `kinetic-mod/` (`gradlew runGameTestServer`; `gradlew build` draait ze niet). Minimaal: `git diff --check`, gewijzigde JSON-bestanden parsen en bij KubeJS-wijzigingen de testserver starten en de logs op scriptfouten controleren, bij wijzigingen in `kinetic-mod/` `gradlew build` met Java 17. Meld wat niet is gedraaid.
- Gebruik alleen de officiële CLI's met hun eigen login. Geen OAuth-proxies of API-gateways.

## Rollen

- **Main coder** — Claude Code, Opus 5.6, effort high: plannen, integreren, controleren en het werk dat niet los te delegeren is.
- **Tweede coder** — Codex, `gpt-6.3-astra`: afgebakende taken als agent (features, scripts, onderzoek), en altijd auth, security, data-integriteit, complexe bugs en architectuur.
- **Reviewer** — Codex, `gpt-6.1-terra`: alleen lezen en beoordelen.

Ben je Codex, dan geldt de rest van dit bestand niet voor jou: roep zelf geen reviewer of andere agent aan. Als reviewer wijzig je niets; controleer op bugs, security, edge-cases en ontbrekende checks.

## Alleen voor de main coder (Claude Code)

### Delegeren aan de tweede coder

Kies bij een taak die je aan een agent zou geven eerst Codex: de subagent `codex:codex-rescue` met `--model gpt-6.3-astra`. Neem een Claude-agent als de taak tools of context vraagt die Codex niet heeft, of als Codex niet draait (login, quota, fout); meld dat laatste.

- Die mag standaard bestanden wijzigen. Meerdere schrijvers tegelijk mag alleen als elke agent zijn eigen bestanden heeft; noem die in de opdracht en wijzig ze zelf niet tot de agent klaar is.
- Alleen de main coder draait `check_kubejs.py`, werkt gedeelde bestanden bij (`mods.lock.json`, `fetch.py`, `check_kubejs.py`, `DECISIONS.md`) en commit.
- Controleer daarna de diff.

### Review

Verplicht bij gevoelige wijzigingen (auth, security, data-integriteit, complexe bugs) en na elke feature of refactor:

```powershell
codex exec --ignore-user-config -c windows.sandbox=elevated -s read-only -m gpt-6.1-terra -c model_reasoning_effort=high review --uncommitted
```

- Al gecommit werk: vervang `--uncommitted` door `--base main`.
- `--ignore-user-config` houdt MCP-servers en plugins uit de review; de sandbox alleen beperkt die niet.
- Los kritieke en hoge bevindingen (P0 en P1) op en review opnieuw, vóór je de taak als afgerond meldt.
- Kan de review niet draaien (login, quota, fout), zeg dat dan. Meld nooit een review die niet is uitgevoerd.

### Ponytail-review

Naast de gewone review, vóór de commit, bij nieuwe recepten, machines, quests, scripts of code in `kinetic-mod/`. Niet bij teksten, iconen en andere kleine wijzigingen.

- Wie het niet schreef, reviewt: werk van Codex of een andere agent doet de main coder met de skill `ponytail:ponytail-review`; werk van de main coder doet Codex:

```powershell
codex exec --ignore-user-config -c windows.sandbox=elevated -s read-only -m gpt-6.1-terra -c model_reasoning_effort=high "Follow ~/.codex/plugins/cache/ponytail/ponytail/*/skills/ponytail-review/SKILL.md (newest version) for the uncommitted changes in this repository. Report only."
```

- Voor de bevindingen geldt hetzelfde: los "Must fix" op vóór je de taak als afgerond meldt.
