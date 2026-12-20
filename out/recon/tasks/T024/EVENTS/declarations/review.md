# Revisão independente — T024/EVENTS/declarations

**Veredito: accept-partial** (igual ao proposto). Nenhum defeito encontrado.

## Método da revisão

- Recontagem independente de `events_resolved.jsonl` (458 linhas) e verificação
  cruzada contra `shared/bl_map.jsonl` (38.917 alvos) e
  `metadata_methods.jsonl` (120.743 linhas; SHA `7d6a73ce…` conferido).
- SHA do censo-fonte conferido: `events.jsonl` =
  `488d1b84b40169fc166a753e2021e5baac78350ce01a9b089f565424b2fafd04`,
  idêntico ao citado na definição do filho.
- Amostras verificadas por item contra o índice de métodos (mdi → nome/vaddr):
  mdi 1338 `ListPositionCtrl.add_OnInitAction` = `0x1fbd120`, mdi 1339
  `remove_OnInitAction` = `0x1fbd1d8`; delta `vaddr − file_offset` = `0x4000`
  em ambos. Metadados copiados verbatim (token, metadata_offset,
  declaring_type, accessors conferem com o censo).

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| C1 | Censo recontado: 458 linhas | PASS |
| C2 | `add_` resolvidos 449 / vaddr nulo 9 | PASS (recontado: 449 `resolved`, 9 `unknown_null_vaddr`) |
| C3 | `remove_` resolvidos 449 / vaddr nulo 9 | PASS (idem) |
| C4 | Com subscriber estático 359; sem subscriber e `add_` resolvido 90 (359+90+9=458) | PASS |
| C5 | Com remover estático 354; sem remover e `remove_` resolvido 95 (354+95+9=458) | PASS |
| C6 | Arestas de subscriber 1.281 — todos os 1.281 sites existem em `bl_map.jsonl` para o vaddr do `add_` correspondente; nenhum site anterior ao `caller_vaddr` | PASS |
| C7 | Arestas de remover 1.306 — todos os 1.306 sites existem em `bl_map.jsonl` para o vaddr do `remove_` | PASS |
| C8 | `effects: unknown` nos 458 | PASS (motivo exato registrado: evidência STATIC, sem runtime) |
| C9 | 90 sem subscriber ficam `unknown`, não "sem subscribers"; ordem de invocação não determinada | PASS (registrado em notes.md e por item) |
| C10 | `evidence: STATIC`, `game_executed: false` | PASS |

## Defeitos

Nenhum.

## Observações (não-defeitos)

- Os 9 eventos com accessors de vaddr nulo são métodos de interface
  (`PWC.Level.IItemsHolderArea.add_OnItemsHolderItemEndDropAction`, mdi 31007,
  verificado por amostra) — sem corpo nativo, logo sem levantamento por BL.
  Correto registrá-los como `unknown_null_vaddr`.
- O `unknown` dos 90 sem subscriber estático está corretamente qualificado
  (registro por `stfld` direto / delegate indireto / reflexão / código morto);
  distinguir é trabalho de Onda B, fora deste acceptance.
- `result.json` não lista `T024/invocation_order_unknown` em `unknown_ids`
  (lista 6 ids, sem ele), embora a ordem seja unknown declarado em notes.md
  e por item. Cosmetico: vale incluir o id na lista na montagem final.
  Não afeta o veredito.
