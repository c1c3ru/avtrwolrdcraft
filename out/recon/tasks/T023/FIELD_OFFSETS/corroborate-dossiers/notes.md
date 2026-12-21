# T023/FIELD_OFFSETS/corroborate-dossiers — notes

Veredito proposto: **accept-partial**. Nada marcado done (revisão independente pendente).
Base: main `80f4ba81…` (rev 2379). Nenhuma escrita no GitHub.

## Método

- Desmontagem com capstone 5.0.7 (AArch64) a partir dos bytes locais de
  `libil2cpp.so` (SHA verificado). `vaddr → file_offset` derivado
  mecanicamente dos LOADs do ELF — o segmento de texto tem delta **0x4000**
  (re-derivado; os três contratos citam o mesmo delta e os três
  `file_offset` conferem com o ELF).
- Tabela `MetadataRegistration.fieldOffsets` localizada pelo padrão
  `qword 16859 | ptr | qword 16859` em `.data.rel.ro`: endereço re-derivado
  **0x4235148**. Arrays `int32` por tipo lidos via RELA.
- Tabela de fields do metadata localizada por tiling (par **11**,
  87.759 × 12 B, tokens 0x04) — a armadilha do T024 foi re-verificada:
  o par 10 é parameters (120.178 × 12 B, tokens 0x08 no word 1).
- Regra de match: um offset só conta como corroborado em assembly quando
  há `ldr`/`str` com aquele imediato **e** o registrador-base é rastreado
  até o objeto dono (`this` ou bloco `static_fields` via `class+0xb8`).
  Imediatos soltos em outras bases (pilha, caminho de exceção, offset de
  slot GOT) **não** contam. Isso mudou dois vereditos durante o trabalho
  (ver § Resíduos).

## Resultado por caso (18 campos únicos; 15 assembly, 18 metadata, 0 refutados)

### 00008659 — accept (4/4)

`LevelMakerSwitcher.OnBeforeSceneLoadStage3`, 0x233d360, 380 B, 95 insns.
Última instrução `0x233d4d8: b 0x1b88694` confere com o contrato.

| Campo | Citado | Assembly | Metadata |
|---|---|---|---|
| `_directionType` | 0x48 | `ldr w8,[x19,#0x48]` @0x233d390, x19=this | 0x48 |
| `WorldMakerDataManager.<CurrentMakerHouseID>` (static) | 0x0 | `ldr x20,[x8]` @0x233d470, x8=statics | 0x0 |
| `WorldMakerDataManager.<CurrentMakerLevelID>` (static) | 0x10 | `ldr w9,[x8,#0x10]` @0x233d3dc/0x233d418, `str w20,[x8,#0x10]` @0x233d43c, `ldr w1,[x8,#0x10]` @0x233d494 | 0x10 |
| `GameSceneManager.CurrentSceneSuffix` (static) | 0x18 | `str x19,[x0,#0x18]!` @0x233d4cc, x0=statics; seguido do branch p/ write barrier | 0x18 |

Slots GOT resolvidos por pares ADRP+LDR: 0x41c8f18 → token tag 1 →
WorldMakerDataManager (4 loads); 0x41b4e60 → bloco não-token (ver § D5/não-token);
2 loads. Âncora `class+0xb8` observada 6 vezes no corpo.

### 00002d72 — accept-partial (assembly 2/4, metadata 4/4)

`OnBeforeSceneLoadStage1` é um thunk de 4 bytes (`b 0x1e299b4`); o trabalho
foi medido no helper `DetachContainerAreaChildrenIfNeeded`, 0x1e299b4,
596 B, 149 insns.

| Campo | Citado | Assembly | Metadata |
|---|---|---|---|
| `_containerAreaLevelItems` | 0x78 | `ldr x8,[x19,#0x78]` @0x1e29a34; `ldr x0,[x19,#0x78]` @0x1e29ab8 | 0x78 |
| `_containerArea` | 0x68 | `ldr x0,[x19,#0x68]` @0x1e29a60 | 0x68 |
| `_spawner` | 0x70 | **não corroborado**: o único imediato 0x70 é `ldr x2,[x8,#0x70]` @0x1e29b14, no caminho de falha do bounds-check; x8 ali é estrutura de runtime (`[x9,#0x20]` → `[x8,#0xc0]`), não `this` | 0x70 |
| `_index` | 0x98 | **não corroborado**: nenhum acesso com imediato 0x98 nos 596 B | 0x98 |

O contrato já sinalizava este caso como Cpp2IL-only; a tabela de metadata
agora fornece a corroboração que faltava para os 4 campos.

Observação lateral (para o filho ARRAYS, Grupo B): o helper mostra o layout
de `List<T>` em uso — `_items` +0x10, `_size` +0x18, versão +0x1c — e de
SZARRAY — comprimento +0x18 (`ldrsw`), elementos a partir de +0x20.
Também há `ldrb w8,[x19,#0x51]` — um byte em 0x51, antes do primeiro campo
próprio listado (_plants 0x58); provavelmente campo herdado, fora do escopo
deste filho.

### 000032a8 — accept; dupla corroboração MANTIDA (6/7 assembly, 7/7 metadata)

`DestroyCurrentItems`, 0x1e64abc, 208 B, 52 insns; callee `DestroyLevelItem`,
0x232b9ac, 1512 B, 378 insns.

Corpo próprio: `_points` 0x30 (`ldr x20,[x19,#0x30]` @0x1e64af4) e
`_isNewEveryLoad` 0x38 (`ldrb w8,[x19,#0x38]` @0x1e64aec), x19=this.

Campos do doc `RECON_FIELD_OFFSETS_2026-11-23.md`, re-medidos no callee:

| Campo | Citado | Assembly | Metadata |
|---|---|---|---|
| `PDSceneObject.sceneGuid` | 0x20 | `ldr x0,[x8,#0x20]` @0x232bc4c — a forma exata citada no doc | 0x20 |
| `InventoryManager.<Instance>` (static) | 0x8 | `ldr x9,[x8,#8]` @0x232bde0/0x232be6c; statics via slot 0x41ad7b8 → token → InventoryManager | 0x8 |
| `InventoryManager.<ItemsTracker>` | 0x38 | `ldr x0,[x9,#0x38]` @0x232bdf8/0x232be7c; x9 = Instance (o +8 acima) | 0x38 |
| `LevelUtils.OnBeforeDestroyLevelItemAction` (static) | 0x8 | `ldr x8,[x8,#8]` @0x232bb8c; statics via slot 0x41da0b8 → token → LevelUtils. O valor é null-checked e invocado como `Action<LevelItem>` @0x232bba0–0x232bbb0 (idioma delegate: methodPtr `[x26,#0x18]`, `blr`), com fallback p/ o handler anterior em x26 | 0x8 |
| `InventoryItemsTracker._itemsState` | 0x10 | **não corroborado neste corpo, por desenho**: os únicos +0x10 são spills de pilha (`[sp,#0x10]`); o próprio doc registra "(não usado aqui)" | 0x10 |

A cadeia corrigida do doc (Instance +8, depois ItemsTracker +0x38 — e não
um "static +0xb8" solto) é confirmada instrução por instrução nos dois
sítios (0x232bdb8 e 0x232be4c, ambos via slot 0x41ad7b8).

### execute-next-frame — accept (3/3, corroboração tripla)

Tipo `PazuCore.Utils+<ExecuteNextFrameCoroutine>d__38`, tdi 629.
**Atenção:** a busca por nome aninhado via `type_full_name` falha —
`declaring_type_index` é índice no array runtime `types` (46.980), não em
typeDefs. O tipo foi resolvido varrendo os typeDefs pelo nome aninhado e
conferindo o declarante via array (índice 32683 → CLASS, data 636 =
PazuCore.Utils).

| Campo | Citado | Assembly | Metadata | offset_address |
|---|---|---|---|---|
| `<>1__state` | 0x10 | MoveNext `ldr w8,[x0,#0x10]` @0x1cbed58; `str w9,[x19,#0x10]` @0x1cbed98; ctor `str w19,[x20,#0x10]` @0x1cbed40 | 0x10 | 0xb59b5c ✓ |
| `<>2__current` | 0x18 | MoveNext `str xzr,[x19,#0x18]!` @0x1cbed6c (limpa current; x19=this, reutilizado como this+0x18 p/ os stores de state via `stur [x19,#-8]`) | 0x18 | 0xb59b60 ✓ |
| `action` | 0x20 | MoveNext `ldr x8,[x19,#0x20]` @0x1cbed90; factory `str x19,[x0,#0x20]!` @0x1cb844c (x0 = objeto recém-alocado) + write barrier | 0x20 | 0xb59b64 ✓ |

Os três `offset_address` citados são exatamente as três entradas `int32`
do array `fieldOffsets` do tipo: array em vaddr 0xb59b5c (primeiro LOAD,
delta 0, logo vaddr == file offset), com valores 0x10/0x18/0x20.
Fábrica 0x1cb83f8 (29 insns): aloca via 0x1b88970 com a classe do slot
0x41b0220 (token → `<ExecuteNextFrameCoroutine>d__38`), chama o ctor,
grava `action` com write barrier. `Dispose` 0x1cbed50 é um único `ret` —
confirma que Dispose é no-op.

## Divergências registradas (não corrigidas em silêncio)

- **D5**: `execute-next-frame/result.json` na main tem SHA
  `61f0bf29…` e a fila ainda cita `f90b96c3…` no `evidence_ref`. Registrado;
  a correção da fila é decisão do coordenador.
- **D6 (nota)**: em `t025_generic_bindings_investigation.json`,
  `tables.field_offsets.sha256 == tables.type_definition_sizes.sha256`.
  Não re-verificado aqui (fora do escopo); este filho não depende daquele
  descritor — a tabela foi localizada por busca de padrão e cruzada com o
  Cpp2IL em 18 campos.
- **Bloco não-token** (0x42E55F8..0x42F1DA0): contagem mecânica fresca =
  **6.389** entradas (o T024 cita 6.390 — diferença de 1, possivelmente
  limite inclusivo). Amostra: u64s de alta entropia, 3.117/6.389 com bit0=1,
  só 3 "token-like" por acaso, 0 entradas RELA no bloco. Conteúdo não
  decodificado neste passo; a identidade de classe do slot 0x41b4e60
  (GameSceneManager, cf. 0000849c) não foi re-estabelecida por token aqui —
  o store +0x18 em si continua corroborado por instrução + tabela.
- **Nome de tipo aninhado**: ver § execute-next-frame acima.

## Resíduos / armadilhas encontradas

1. O extrator inicial de `ldr`/`str` perdia três formas: `str …,[x0,#0x18]!`
   (pre-index), `str x19,[x0,#0x20]!` e `str xzr,…` (registrador zero `xzr`/
   `wzr` não casava o regex). Sem o fix, `CurrentSceneSuffix` (0x18) e
   `<>2__current` (0x18) teriam sido dados como sem evidência — falso
   negativo. Corrigido em `t023_common.py` (formas plain/pre-index/
   post-index/pair + `xzr`/`wzr`) e a evidência foi regenerada.
2. O resolvedor ADRP+LDR somava o PC ao imediato do capstone — mas o
   capstone já imprime a página final. Também faltava o `#` no parse
   (`int('#0x…', 0)` levanta). Ambos corrigidos; os 6 loads de slots GOT
   do 00008659 resolvem corretamente agora.
3. Soma manual errada: o slot do site A de DestroyLevelItem é **0x41da0b8**
   (0x41da000 + 0xb8), não 0x41dab8. A derivação mecânica (token → LevelUtils)
   pegou o erro. O endereço 0x4121d90 investigado a partir do erro não tem
   relação com o caso.
4. Imediato 0x20 em `0x232ba30` (`ldr x0,[x0,#0x20]`) é offset de slot GOT
   (carga p/ o helper de init), não o campo `sceneGuid` — não contado.
   Da mesma forma, `[sp,#0x10]`/`[sp,#0x20]` são spills/restauração de
   pilha, não campos.

## Artefatos

- `result.json` (este veredito + tabelas), `evidence.json` (todos os
  acessos, claims, linhas de metadata e resoluções GOT, legível por máquina),
  `asm_*.txt` (desmontagem completa dos corpos medidos).
- Scripts: `work/scripts/t023_common.py`, `work/scripts/child3_corroborate.py`.
