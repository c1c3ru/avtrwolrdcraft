# Revisão independente — T026/STATE_MACHINE/02001042

- Máquina: `<GetAvailableLobbies>d__10` — PWC.Multiplayer.MPLobby
- Veredito: **accept-partial**
- Claim: pending_candidate (U1, U3); bloqueadores: U1, U3
- Checks mecânicos: **62 PASS / 0 FAIL / 0 N/A** (script `review/_mech_check.py`, resultados em `review/_mech_results.json`)
- Base: main `357deda8`, índice rev 2405, fragmento T026 rev 2339 (SHA `5b01cfee…`).

## O que foi re-medido

- DiffableCs: SHA-256, blob SHA e tamanho recomputados do arquivo em `evidence/`; declaração da máquina, linhas por contagem de chaves, campos com offsets, interfaces, link `[AsyncStateMachine]`/`[IteratorStateMachine]` ao método declarante e stub vazio de MoveNext — todos conferem com o registrado.
- Pacote prévio (batch-04, sub-lote 19): cópia byte-idêntica ao original, arquivo a arquivo (bytes + SHA-256); veredito citado `accept-partial` re-lido no JSON de revisão citado; bloqueador U1 confirmado.
- `blocking_unknowns[]`: ['U1', 'U3']; U3 (scheduler) consta como bloqueador, conforme a regra do lote 26; ids U<n> com uma única definição cada no pacote prévio.
- Nenhum `file_offset`, nenhuma recontagem strict-taken/RET e nenhum hex escrito à mão na prosa deste pacote (hex conferido contra evidência/prévio/fila/revisão). Nenhum `done` proposto.
- Linhas da máquina (prévio vs re-medido): [69, 80] vs [69, 80].

## Defeitos (1)

### D-42-1 — severidade minor

**Reviewer attribution inconsistent with the other sb19 siblings**

result.json prior_work.reviewer is 'not recorded in review_sub-batch-19.json' and notes.md says 'The review file records no reviewer field.' Both statements are literally true of the JSON, but the reviewer IS recorded in the review record: review_notes_sub-batch-19.md line 5 attests 'Revisor: independent-review-sub-batch-19'. The other five sb19 children in this batch (02001043/44/45/4e/60) all cite 'independent-review-sub-batch-19'. The same review therefore carries two different reviewer strings inside one batch. The verdict itself (accept-partial, U1, in review_sub-batch-19.json) is verified and unaffected.

Fix-up EXIGIDO antes da proposta: Set result.json prior_work.reviewer to 'independent-review-sub-batch-19' (source: batch-04/review/review_notes_sub-batch-19.md) and adjust the notes.md line to cite the notes file as the reviewer source (one line each).

## Observações (não alteram o veredito)

- Reviewer divergence D4 (sb19, group A: 02001042/43/44/45/4e — evidence_provenance omits inputs/t026_flow_census.json; crosscheck representation only) is not mentioned in notes.md, while the four siblings do mention it. It is documented in the cited review file itself; no fix-up required.
- The hex token 0x4000 in the notes appears only inside the verbatim review-wording quote; it is attested in the cited review JSON (file_offset 0x20cca1c == vaddr - 0x4000). No hand-written hex.

## Checks com FAIL (detalhe em review.json)

Nenhum.
