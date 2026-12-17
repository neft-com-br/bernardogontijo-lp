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

## Delivery and next steps
Publication pending.

## Memory
Link reusable decisions and verified findings saved through the memory MCP; do not copy every log or invent a memory entry.
