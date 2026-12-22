# Revisão independente — T026/STATE_MACHINE/02001041

- Máquina: `<DeleteInstance>d__7` — PWC.Multiplayer.MPLobby
- Veredito: **accept**
- Claim: pending_candidate (U1, U3); bloqueadores: U1, U3
- Checks mecânicos: **61 PASS / 0 FAIL / 0 N/A** (script `review/_mech_check.py`, resultados em `review/_mech_results.json`)
- Base: main `357deda8`, índice rev 2405, fragmento T026 rev 2339 (SHA `5b01cfee…`).

## O que foi re-medido

- DiffableCs: SHA-256, blob SHA e tamanho recomputados do arquivo em `evidence/`; declaração da máquina, linhas por contagem de chaves, campos com offsets, interfaces, link `[AsyncStateMachine]`/`[IteratorStateMachine]` ao método declarante e stub vazio de MoveNext — todos conferem com o registrado.
- Pacote prévio (batch-04, sub-lote 18): cópia byte-idêntica ao original, arquivo a arquivo (bytes + SHA-256); veredito citado `accept-partial` re-lido no JSON de revisão citado; bloqueador U1 confirmado.
- `blocking_unknowns[]`: ['U1', 'U3']; U3 (scheduler) consta como bloqueador, conforme a regra do lote 26; ids U<n> com uma única definição cada no pacote prévio.
- Nenhum `file_offset`, nenhuma recontagem strict-taken/RET e nenhum hex escrito à mão na prosa deste pacote (hex conferido contra evidência/prévio/fila/revisão). Nenhum `done` proposto.
- Linhas da máquina (prévio vs re-medido): [55, 65] vs [55, 66] — divergência documentada.

## Defeitos

Nenhum defeito material. Veredito `accept`: evidência ancorada, claim `pending_candidate (U1, U3)` sustentado.

## Observações (não alteram o veredito)

- Divergence correctly registered by worker 1 and confirmed by this review: prior notes declare the struct on lines 55-65; independent brace-count re-measurement on the byte-identical file gives 55-66 (declaration line 55, closing brace line 66, line 65 blank). The prior range was off by one; the batch-27 value is correct.
- The 'Review wording' quote omits the leading 'Partial contract, pending justified: ' prefix of the cited reason; the quoted body is verbatim from the correctly cited file. Trivial; no fix-up required.
- Reviewer divergence D4 (sb18, group D) is not mentioned in notes.md; it is documented in the cited review file itself. No fix-up required.

## Checks com FAIL (detalhe em review.json)

Nenhum.
