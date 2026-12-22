# T024/VTABLE/census: reconstrução com os entregáveis versionados (#187)

O registro voltou para pendente porque `vtable_census.jsonl` e `vtable_slots.jsonl`, que a aceitação exige, nunca foram versionados. Esta reconstrução gera os dois a partir do `global-metadata.dat` e do `libil2cpp.so` fixados (`tools/recon_t024_vtable_census.py`).

## Contagens

| Contagem | Agora | Registro |
|---|---:|---:|
| types_total | 16859 | 16859 |
| types_with_vtable | 16114 | 16114 |
| types_without_vtable | 745 | 745 |
| slots_total | 221020 | 221020 |
| slots_resolved | 219605 | 219605 |
| slots_unknown | 1415 | 1415 |
| interface_offsets_total | 18868 | 18868 |

Todas iguais: **sim**. Resolvidos 99.36%. Uso por slot: MethodDef 215759, MethodRef 3846, invalid 1415.

## Conferências

- `System.Object`, slots 0–3: Equals, Finalize, GetHashCode, ToString (conferem).
- `LevelItem` (vtable_count 103): slot 96 = `OnBeforeDestroyWhileInGameplay`, 97 = `AddToCustomRestoreDataBeforeDestroyWhileInGameplay`, 61 = `DetachFromParentIfExists`.
- `interface_offsets.jsonl` versionado: 18868 linhas; 0 tipos com contagem diferente do metadata.
- Slots resolvidos cujo método não tem token de MethodDef (0x06): 0.
- MethodSpecs lidos da MetadataRegistration em 0x40d10c0 (97827 entradas).

## Formato

`vtable_census.jsonl`: um tipo com vtable por linha (nome, token, início e tamanho da vtable, resolvidos, unknown, interface offsets). `vtable_slots.jsonl`: um slot por linha, compacto; o nome do tipo vem do censo pelo `type_index` e o deslocamento de chamada é `0x138 + 16 * slot`. Slot sem método traz o campo `unknown`.

## Limites

Slots `MethodRef` apontam para a especificação genérica; o endereço nativo dela é trabalho de `T024/GENERICS/instantiation-identity`. Os 1.415 `unknown` têm `vtableMethods = 0x1` (uso 0, sem método): ficam `unknown`, sem nome presumido. Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até revisão independente.
