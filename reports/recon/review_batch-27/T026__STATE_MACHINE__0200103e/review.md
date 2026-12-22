# Revisão independente — T026/STATE_MACHINE/0200103e

- Máquina: `<CleanupDemoLobbyAsync>d__9` — PWC.Multiplayer.MPLobby
- Veredito: **accept-partial**
- Claim: pending_candidate (U1, U3); bloqueadores: U1, U3
- Checks mecânicos: **60 PASS / 1 FAIL / 0 N/A** (script `review/_mech_check.py`, resultados em `review/_mech_results.json`)
- Base: main `357deda8`, índice rev 2405, fragmento T026 rev 2339 (SHA `5b01cfee…`).

## O que foi re-medido

- DiffableCs: SHA-256, blob SHA e tamanho recomputados do arquivo em `evidence/`; declaração da máquina, linhas por contagem de chaves, campos com offsets, interfaces, link `[AsyncStateMachine]`/`[IteratorStateMachine]` ao método declarante e stub vazio de MoveNext — todos conferem com o registrado.
- Pacote prévio (batch-04, sub-lote 18): cópia byte-idêntica ao original, arquivo a arquivo (bytes + SHA-256); veredito citado `accept-partial` re-lido no JSON de revisão citado; bloqueador U1 confirmado.
- `blocking_unknowns[]`: ['U1', 'U3']; U3 (scheduler) consta como bloqueador, conforme a regra do lote 26; ids U<n> com uma única definição cada no pacote prévio.
- Nenhum `file_offset`, nenhuma recontagem strict-taken/RET e nenhum hex escrito à mão na prosa deste pacote (hex conferido contra evidência/prévio/fila/revisão). Nenhum `done` proposto.
- Linhas da máquina (prévio vs re-medido): [6, 18] vs [6, 18].

## Defeitos (1)

### D-3e-1 — severidade minor

**Review-wording quote mislabels its source file**

notes.md says the U1 review wording is 'verbatim from batch-04/review/rereview_sub-batch-18.json', but the quoted text is the ORIGINAL review's reason ('how the runtime reaches the exception landing pad at 0x20cfd90 is unproven (23 identical `b 0x20cfd90` branch-table entries at 0x20cfd34..0x20cfd8c, ...)'). The rereview's reason for this child is different Portuguese text about the D5 off-by-one correction ('A contagem off-by-one do D5 esta corrigida e re-medida do zero: a tabela tem 23 entradas ...'). The quote itself is verbatim and correct; only the file label is wrong. The verdict citation in result.json (verdict_source=rereview_sub-batch-18.json, reviewer=independent-rereview-sub-batch-18, verdict=accept-partial) is correct and verified.

Fix-up EXIGIDO antes da proposta: In notes.md, change the label to 'verbatim from batch-04/review/review_sub-batch-18.json' (one line).

## Observações (não alteram o veredito)

- Reviewer divergence D4 (sb18, group D: 02001033/0200103e/0200103f/02001040/02001041 — evidence_provenance omits inputs/t026_flow_census.json; crosscheck representation only) is not mentioned in notes.md. It is documented in the cited review file itself; no fix-up required.
- D5 off-by-one handling is correct: the notes record the re-measured 23-entry table and the rereview tally (accept-partial 11, reject 0), both verified against rereview_sub-batch-18.json.

## Checks com FAIL (detalhe em review.json)

- **5f notes review-wording quote is verbatim from cited review JSON** — quote is verbatim from the OTHER sb18 review file, not the cited batch-04/review/rereview_sub-batch-18.json
