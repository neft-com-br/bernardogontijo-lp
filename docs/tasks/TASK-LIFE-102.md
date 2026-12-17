# LIFE-102

## Objective
Rewrite the CDL second-brain kit prompts for real, lasting use: no workshop/CDL/fictitious-data framing, one task file per task holding the original request and full history (no separate entrada/), plus a daily-use prompt; align the presenter deck.

## Scope
Public guide public/cdl/index.html, its ZIP (scripts/pack-cdl.py) and the private presenter deck (~/brain/artifacts/LIFE-101/CDL-Segundo-Cerebro-v7.html, delivered on the card). Anchors #drive #pasta #regras #decisao #tarefa #rotina #revisao are preserved for the deck QR codes; #dia-a-dia is new.

## Definition of done
bernardogontijo.com/cdl/ and segundo-cerebro.zip contain no CDL/oficina/fictício wording in rules or prompts, no entrada/ folder, tarefas template holds original request + history, a daily-use prompt exists; deck v7 HTML/PDF delivered on the card without fictício/entrada references.

## Decisions and findings
- Bernardo (audio, 17/12): participants must leave with a working second brain, not a test; no CDL/workshop wording inside prompts; real work instead of fictitious data.
- Bernardo (audio, 17/12): do not separate intake from tasks. One task file holds the original request and grows with all history, like OPS issues. Removed entrada/; T-NNN now has original request, origin/date, applied decisions, history and proof.
- Kept 01-contexto, 02-permissoes, decisoes/, processos/, rotinas/ (deck slides reference them). Permissions can mark folder writes green to drop per-write approval.
- Added step 07, a daily-use prompt to save as a ChatGPT/Claude Project or Gemini Gem.
- Safety kept without fiction: no passwords, bank data or sensitive client data in the folder; record where they live.

## Readers of changed state
scripts/pack-cdl.py reads prompts/rules/templates from index.html: updated to 8 prompts and 8 files.

## Implementation and verification
ops delivery tests: exit 0 (build). ZIP unpacked and grepped: no cdl/oficina/fict/entrada/treino/simulad matches; 8 files.
Frontend light tier (copy-only, existing styles): contrast on #faf9f5 — body #414854 8.74, text #151921 16.71, link #214bd7 6.53, button #fff/#214bd7 6.88, pre #151921/#eeefe9 15.22; all pass AA.
Deployed screenshots (commit 9ba12b2): /tmp/life102/desk-dia.png, desk-tarefa.png (1440x900), mob-tarefa.png, mob-dia.png (390x844).

## Delivery and next steps
Pushed 9ba12b2 to master; Woodpecker #14 success; https://bernardogontijo.com/version.json serves 9ba12b2; live ZIP re-downloaded and grepped clean. Deck v7 PDF/HTML/ZIP attached to LIFE-102.

## Memory
agent:20261217181326893045 (kit structure and real-use decision).

<!-- delivery-proof:start -->
## Collector deployment evidence

Source: revision-bound delivery receipt. This proves only the recorded path; it does not imply an authenticated end-to-end user journey.

```json
{
  "url": "https://bernardogontijo.com/version.json",
  "expected": "9ba12b21a103187c4b3b13dec56421cee4060ebb",
  "actual": "9ba12b21a103187c4b3b13dec56421cee4060ebb",
  "status": 200,
  "source": "served_version"
}
```
<!-- delivery-proof:end -->
