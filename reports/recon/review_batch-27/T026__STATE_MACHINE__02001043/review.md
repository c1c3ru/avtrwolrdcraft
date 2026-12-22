# Revisão independente — T026/STATE_MACHINE/02001043

- Máquina: `<GetPlayerFromAnonymousLoginAsync>d__13` — PWC.Multiplayer.MPLobby
- Veredito: **accept-partial**
- Claim: pending_candidate (U1, U3); bloqueadores: U1, U3
- Checks mecânicos: **58 PASS / 1 FAIL / 2 N/A** (script `review/_mech_check.py`, resultados em `review/_mech_results.json`)
- Base: main `357deda8`, índice rev 2405, fragmento T026 rev 2339 (SHA `5b01cfee…`).

## O que foi re-medido

- DiffableCs: SHA-256, blob SHA e tamanho recomputados do arquivo em `evidence/`; declaração da máquina, linhas por contagem de chaves, campos com offsets, interfaces, link `[AsyncStateMachine]`/`[IteratorStateMachine]` ao método declarante e stub vazio de MoveNext — todos conferem com o registrado.
- Pacote prévio (batch-04, sub-lote 19): cópia byte-idêntica ao original, arquivo a arquivo (bytes + SHA-256); veredito citado `accept-partial` re-lido no JSON de revisão citado; bloqueador U1 confirmado.
- `blocking_unknowns[]`: ['U1', 'U3']; U3 (scheduler) consta como bloqueador, conforme a regra do lote 26; ids U<n> com uma única definição cada no pacote prévio.
- Nenhum `file_offset`, nenhuma recontagem strict-taken/RET e nenhum hex escrito à mão na prosa deste pacote (hex conferido contra evidência/prévio/fila/revisão). Nenhum `done` proposto.
- Linhas da máquina (prévio vs re-medido): [83, 94] vs [83, 94].

## Defeitos (1)

### D-43-1 — severidade minor

**_evidence.json base omits shard_sha256; result.json base shard_counts is a string**

Systematic worker-2 format divergence (same in 02001043/44/45/4e/60, vs group A). _evidence.json base has only main_head/queue_revision/shard_revision — it lacks shard_sha256, which result.json carries ('5b01cfee3a2faea81ed6e90376f81996a8ddbd1b551696a6f60cfd5032c81a93'). result.json base shard_counts is the string '353/0/97/0/0/450' instead of the dict form group A uses ({done:353, ready:0, pending:97, blocked_external:0, rejected:0, total:450}), and result.json base lacks queue_counts/drift_note. All values present are correct; the defect is the missing pin in _evidence.json and the inconsistent type.

Fix-up EXIGIDO antes da proposta: Add shard_sha256 to _evidence.json base; normalize result.json base shard_counts to the dict form (or record the string form as the batch standard).

## Observações (não alteram o veredito)

- The 'merge PR #293, 2026-12-21 23:31 -03' base attribution in notes.md is not independently verifiable from files on disk (no on-disk source names PR #293); the head SHA 357deda8... itself is consistent across all 10 packages, the build script and STATUS.md. Observation only.

## Checks com FAIL (detalhe em review.json)

- **6 base main_head 357deda8 + queue rev 2405 + shard rev 2339 + shard SHA (result/_evidence)** — result base={'main_head': '357deda8e82b2d3f4cfbe9c3f69f7f3b97bc8f10', 'main_head_short': '357deda8', 'queue_revision': 2405, 'shard_revision': 2339, 'shard_sha256': '5b01cfee3a2faea81ed6e90376f81996a8ddbd1b551696a6f60cfd5032c81a93', 'shard_counts': '353/0/97/0/0/450', 'shard': 'reports/recon/tasks/T026.json'} evid base={'main_head': '357deda8e82b2d3f4cfbe9c3f69f7f3b97bc8f10', 'queue_revision': 2405, 'shard_revision': 2339}
