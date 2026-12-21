# T023/LAYOUT/dossier-contracts — notes

**Veredito proposto: accept-partial.**

## Contagens finais

- Estruturas: **13** (11 estruturas + 2 aninhadas: o state machine `PazuCore.Utils.<ExecuteNextFrameCoroutine>d__38` e `FixedArray3<T>.<Enumerate>d__10`).
- Campos: **70**. Justificados: **56**. Unknown: **14**.
- Divergências Cpp2IL vs tabela de metadata: **0**.
- Inputs faltando: nenhum.

## Contratos por estrutura

| estrutura | kind | value | campos | unknown |
|---|---|---|---|---|
| LevelMakerSwitcher (tdi 6003) | class | não | 1 | — |
| WorldMakerDataManager (tdi 3895) | class | não | 7 | `MAKER_HOUSE_DATA_PLAYER_PREFS_KEY_PREFIX`, `MAKER_STREET_DATA_PLAYER_PREFS_KEY_PREFIX` (consts) |
| GameSceneManager (tdi 3803) | class | não | 11 | `PLAYER_PREFS_CURRENT_WORLD_KEY` (const) |
| LevelDigHoleArea (tdi 2062) | class | não | 9 | — |
| LevelSpawnOnLevelPostInit (tdi 2284) | class | não | 9 | — |
| PDSceneObject (tdi 4923) | class | não | 3 | — |
| InventoryManager (tdi 4460) | class | não | 7 | `FILE_NAME` (const) |
| LevelUtils (tdi 5975) | class | não | 3 | — |
| InventoryItemsTracker (tdi 4474) | class | não | 2 | `STATE_KEY` (const) |
| PazuCore.Utils (tdi 636) | class | não | 6 | `EDITOR_FORCE_PLATFORM_KEY` (const) |
| PazuCore.Utils.\<ExecuteNextFrameCoroutine\>d__38 (tdi 629) | class | não | 3 | — |
| FixedArray3\<T\> (tdi 231) | struct | sim | 3 | Item1, Item2 |
| FixedArray3\<T\>.\<Enumerate\>d__10 (tdi 230) | class | não | 6 | todos os 6 (0x0 em classe) |

Contagem de campos da metadata e do dicionário concorda em todas as 13 estruturas (field_count_metadata == field_count_dictionary).

## Por que os 14 unknowns

- **6 consts** (sem armazenamento; 0x0 é placeholder, nunca offset real): as duas `MAKER_*_KEY_PREFIX`, `PLAYER_PREFS_CURRENT_WORLD_KEY`, `FILE_NAME`, `STATE_KEY`, `EDITOR_FORCE_PLATFORM_KEY`.
- **2 campos genéricos**: `FixedArray3<T>` Item1/Item2 — offsets dependem de T; Cpp2IL emite 0x0. Item0 é real a 0x0 (primeiro campo do struct).
- **6 campos do state machine `<Enumerate>d__10`**: todos 0x0 em classe — placeholder unknown pelo cabeçalho de objeto (0x10).

## Justificativas

- `cpp2il+metadata+assembly`: os 18 campos do corroborate-dossiers (casos 00002d72, 000032a8, 00008659, execute-next-frame), com a evidência de instrução citada no contrato (ex.: `LevelMakerSwitcher._directionType` 0x48 — `0x233d390: ldr w8, [x19, #0x48]`).
- `cpp2il+metadata`: demais campos justificados — Cpp2IL e tabela de metadata concordam; não foram re-medidos em corpo de método neste filho.
- `unknown`: os 14 acima.

## Managed vs nativo

Todos os 13 são tipos managed (classes/structs do DiffableCs). Offsets são relativos ao início do objeto managed (classes: após o cabeçalho de 0x10) ou ao início do valor (structs). Nunca confundidos com struct nativa. `FixedArray3<T>` é struct managed genérico; sua disposição nativa (se houver) não é afirmada aqui.

## Divergências entre dossiês — registradas, não corrigidas

- **D-chain-ItemsTracker**: o dossiê original de 000032a8 citava a cadeia como um "static +0xb8" solto; a versão corrigida (confirmada instrução por instrução no corroborate, 2 sítios) é Instance +8 e depois ItemsTracker +0x38. Dois registros do mesmo dossiê discordam; vale a cadeia corrigida (adotada neste contrato).
- **D5**: `T026/STATE_MACHINE/execute-next-frame/result.json` na main tem SHA 61f0bf29… mas a fila ainda cita f90b96c3… no `evidence_ref`. Registrado; correção da fila é decisão do coordenador.
- **D6**: em `t025_generic_bindings_investigation.json`, `tables.field_offsets.sha256 == tables.type_definition_sizes.sha256`. Não re-verificado aqui; este filho não depende daquele descritor.
- **Bloco não-token**: 0x42E55F8..0x42F1DA0 — contagem mecânica fresca 6.389 entradas; o T024 cita 6.390 (diferença de 1, possivelmente limite inclusivo). Registrado; identidade de classe do slot 0x41b4e60 (GameSceneManager) não re-estabelecida por token.

## Fontes e método

- Dicionário (72.682 entradas, `T023__FIELD_OFFSETS__dictionary/`) + corroborate-dossiers (4 casos, veredito accept-partial) + value-reference (kind) + tabela `MetadataRegistration.fieldOffsets` re-lida aqui (vaddr 0x4235148, padrão `qword 16859 | ptr | qword 16859`, via RELA).
- Script: `_t023a_scripts/dossier_contracts.py`.

## Artefatos

- `result.json` — 13 contratos com campo a campo (offset, kind, status, justificativa, Cpp2IL, metadata, assembly), contagens, divergências registradas, pending notes.
- `notes.md` — este arquivo.
