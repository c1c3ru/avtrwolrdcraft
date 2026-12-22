# Revisão independente — T026/STATE_MACHINE/02001060

- Máquina: `<SignUserWithCustomTokenWithAutoRefresh>d__31` — PWC.Multiplayer.MPRelayConnectionBase
- Veredito: **accept-partial**
- Claim: pending_candidate (U12, U3); bloqueadores: U12, U3
- Checks mecânicos: **57 PASS / 2 FAIL / 2 N/A** (script `review/_mech_check.py`, resultados em `review/_mech_results.json`)
- Base: main `357deda8`, índice rev 2405, fragmento T026 rev 2339 (SHA `5b01cfee…`).

## O que foi re-medido

- DiffableCs: SHA-256, blob SHA e tamanho recomputados do arquivo em `evidence/`; declaração da máquina, linhas por contagem de chaves, campos com offsets, interfaces, link `[AsyncStateMachine]`/`[IteratorStateMachine]` ao método declarante e stub vazio de MoveNext — todos conferem com o registrado.
- Pacote prévio (batch-04, sub-lote 19): cópia byte-idêntica ao original, arquivo a arquivo (bytes + SHA-256); veredito citado `accept-partial` re-lido no JSON de revisão citado; bloqueador U12 confirmado.
- `blocking_unknowns[]`: ['U12', 'U3']; U3 (scheduler) consta como bloqueador, conforme a regra do lote 26; ids U<n> com uma única definição cada no pacote prévio.
- Nenhum `file_offset`, nenhuma recontagem strict-taken/RET e nenhum hex escrito à mão na prosa deste pacote (hex conferido contra evidência/prévio/fila/revisão). Nenhum `done` proposto.
- Linhas da máquina (prévio vs re-medido): [131, 143] vs [131, 144] — DIVERGÊNCIA NÃO DOCUMENTADA.

## Defeitos (2)

### D-60-1 — severidade minor

**_evidence.json base omits shard_sha256; result.json base shard_counts is a string**

Same systematic worker-2 format divergence as D-43-1. _evidence.json base lacks shard_sha256 (result.json carries it); result.json base shard_counts is the string '353/0/97/0/0/450' instead of the dict form group A uses, and lacks queue_counts/drift_note. All values present are correct.

Fix-up EXIGIDO antes da proposta: Add shard_sha256 to _evidence.json base; normalize result.json base shard_counts to the dict form (or record the string form as the batch standard).

### D-60-2 — severidade minor

**Line-range divergence vs prior not documented**

The prior notes (batch-04/sub-batch-19/02001060/notes.md, 2 places) and prior result.json prose declare the struct on lines 131-143. Independent re-measurement by brace counting on the byte-identical evidence file gives lines 131-144: the declaration is line 131, the closing brace is line 144, line 143 is blank. The batch-27 package records the CORRECT range [131,144] everywhere, but — unlike worker 1 for 02001041, which registered the same class of divergence — it does not flag that the prior range was 131-143. Same off-by-one class as 02001041 (55-65 -> 55-66), which WAS documented there.

Fix-up EXIGIDO antes da proposta: Add a DIVERGENCIA line to notes.md (same form as 02001041): prior notes declare 131-143; re-measurement gives 131-144, closing brace on line 144, line 143 blank.

## Observações (não alteram o veredito)

- The 'merge PR #293, 2026-12-21 23:31 -03' base attribution in notes.md is not independently verifiable from files on disk; the head SHA is consistent across all 10 packages, the build script and STATUS.md. Observation only.
- The D1/D3/D5 divergence mentions match the cited review file's divergences_minor list.

## Checks com FAIL (detalhe em review.json)

- **6 base main_head 357deda8 + queue rev 2405 + shard rev 2339 + shard SHA (result/_evidence)** — result base={'main_head': '357deda8e82b2d3f4cfbe9c3f69f7f3b97bc8f10', 'main_head_short': '357deda8', 'queue_revision': 2405, 'shard_revision': 2339, 'shard_sha256': '5b01cfee3a2faea81ed6e90376f81996a8ddbd1b551696a6f60cfd5032c81a93', 'shard_counts': '353/0/97/0/0/450', 'shard': 'reports/recon/tasks/T026.json'} evid base={'main_head': '357deda8e82b2d3f4cfbe9c3f69f7f3b97bc8f10', 'queue_revision': 2405, 'shard_revision': 2339}
- **8d prior struct line-range vs re-measured range** — prior=[131, 143] measured=[131, 144] divergence-documented=False
