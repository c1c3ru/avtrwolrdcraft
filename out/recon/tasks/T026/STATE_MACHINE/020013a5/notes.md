# Notas — T026/STATE_MACHINE/020013a5 (lote 20, veredito)
Máquina: `<DragAllVisibleLevelItemsToVisibleDropAreas>d__42`, typedef 5027, token `0x020013a5`, dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`, disposição `excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
**Veredito: accept_exclusion_record — hidden_dependency_proof PROVEN.** Every MoveNext BL target is accounted for: 13 resolved by census metadata (QA helpers, Unity engine, and two pure game read queries) and 5 distinct unresolved targets are all IL2CPP runtime (.text) stubs/wrappers. No unclassified substantial method, no virtual dispatch, no game-code caller.
Este registro é uma **revisão de exclusão de escopo**, não um contrato de lifecycle: nenhum estado, transição, efeito ou fronteira temporal de MoveNext foi certificado (complete_body_proven é falso, arestas de exceção não recuperadas).
## O que foi medido (nesta rodada)
1. **Censo verbatim** — `out/recon/t026-flow-census/020013a5.json` (SHA `37c3a1a654b4e29448ea9b0f3273e252c2bc105b99e7d1fc6682215239728975`, re-verificado contra a spec antes de usar): status `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine: false`, `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext: `method_definition_index` 28597, token `0x06006fb6`, rid 28598, slot 6, flags 481, `generic_container_index` 4294967295, `implementation_flags` 0, `parameter_count` 0, `vaddr` `0x21f3aac`, `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: início `0x21f3aac`, parada exclusiva `0x21f3d3c`, `656` bytes, `capped: false`, `complete_body_proven: false`, `next_metadata_start` `0x21f3d3c`. Instruções alcançáveis: 164. Arestas (contagem estrita, RET separado): fallthrough 160, taken 23, RET 1. `unknown_control: []`, `exception_edges_recovered: false`.
2. **Binário do censo** — `out/recon/t026-flow-census/020013a5.bin` (656 bytes, SHA `3fe15d9b827f14fe8b40419b2f7ef07a5528cc45e1cfc88e1aa1ae9eb8b5534e`, verificado contra `inspection.sha256` antes de desmontar). Desassembly independente com capstone 5.0.7 (ARM64): 164 instruções decodificadas linearmente; primeira `0x21f3aac sub sp, sp, #0x70`, última `0x21f3d38 bl #0x1b88988`; conjunto alcançável == conjunto decodificado: True; 23 sítios BL, idênticos aos `calls` do censo; único RET em `0x21f3c58`.
3. **Chamadas** — 23 sítios BL, 13 resolvidos pelo censo (metadata_targets, todos com delta file_offset 0x4000, re-derivado dos program headers ELF do libil2cpp.so e confirmado em cada alvo) e 10 não resolvidos (5 alvos distintos). `file_offset` de MoveNext: `0x21efaac` (vaddr `0x21f3aac` − 0x4000). Detalhe por alvo em `result.json` (`calls[]`); classificação dos não resolvidos:
   - `0x1b88694` — il2cpp runtime (.text): jump-stub table entry: first instruction b to a runtime address [contabilizado]
   - `0x1b886e8` — il2cpp runtime (.text): write-barrier/memory-barrier wrapper: str x30; bl to runtime; dmb ish; ret [contabilizado]
   - `0x1b8885c` — il2cpp runtime (.text): jump-stub table entry: first instruction b to a runtime address [contabilizado]
   - `0x1b88980` — il2cpp runtime (.text): runtime helper wrapper: str x30; bl to runtime helper [contabilizado]
   - `0x1b88988` — il2cpp runtime (.text): runtime helper wrapper: str x30; bl to runtime helper [contabilizado]
   - `0x21f3b20` → `0x21effb8` — PWC.QA.Autoplay.QAAutoPlayLevel.GetVisibleLevelItems (resolvido; file_offset `0x21ebfb8`)
   - `0x21f3b40` → `0x21f0170` — PWC.QA.Autoplay.QAAutoPlayLevel.GetVisibleDropAreas (resolvido; file_offset `0x21ec170`)
   - `0x21f3ba0` → `0x3ccb8d8` — UnityEngine.Object.op_Equality (resolvido; file_offset `0x3cc78d8`)
   - `0x21f3bb4` → `0x3cc79fc` — UnityEngine.Behaviour.get_isActiveAndEnabled (resolvido; file_offset `0x3cc39fc`)
   - `0x21f3c00` → `0x3ccb8d8` — UnityEngine.Object.op_Equality (resolvido; file_offset `0x3cc78d8`)
   - `0x21f3c14` → `0x3cc79fc` — UnityEngine.Behaviour.get_isActiveAndEnabled (resolvido; file_offset `0x3cc39fc`)
   - `0x21f3c68` → `0x227c294` — PWC.Level.LevelAreaBase.GetWorldBounds (resolvido; file_offset `0x2278294`)
   - `0x21f3ca8` → `0x2083e3c` — PWC.PWCUtils.GetRandomNumberInRange (resolvido; file_offset `0x207fe3c`)
   - `0x21f3cbc` → `0x2083e3c` — PWC.PWCUtils.GetRandomNumberInRange (resolvido; file_offset `0x207fe3c`)
   - `0x21f3ccc` → `0x3cc84a8` — UnityEngine.Component.get_transform (resolvido; file_offset `0x3cc44a8`)
   - `0x21f3cd8` → `0x3cd4584` — UnityEngine.Transform.get_position (resolvido; file_offset `0x3cd0584`)
   - `0x21f3d04` → `0x21f0770` — PWC.QA.Autoplay.QAAutoPlayLevel.DragLevelItemTo (resolvido; file_offset `0x21ec770`)
   - `0x21f3d14` → `0x3ccbf8c` — UnityEngine.MonoBehaviour.StartCoroutine (resolvido; file_offset `0x3cc7f8c`)
4. **.cs do dono** — `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` (56562 bytes, SHA `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`, 1819 linhas, baixado da main): namespace `PWC.QA.Autoplay` (linha 1), classe `public class QAAutoPlayLevel` (linha 3). Classe da máquina `<DragAllVisibleLevelItemsToVisibleDropAreas>d__42` (linhas 656–694), campos <>1__state (int, offset 0x10), <>2__current (object, offset 0x18), <>4__this (QAAutoPlayLevel, offset 0x20), <levelItems>5__2 (LevelItem[], offset 0x28), <dropAreas>5__3 (LevelDropArea[], offset 0x30), <i>5__4 (int, offset 0x38), métodos com corpo vazio no Cpp2IL (MoveNext linha 680, .ctor 678, get_Current 683/686, Reset 689, Dispose 692). Função de início `private IEnumerator DragAllVisibleLevelItemsToVisibleDropAreas()` (linhas 1705–1706) com `[IteratorStateMachine]`; corpo vazio no Cpp2IL. **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o arquivo (grep: 0)** e nenhum chamador da função de início visível no arquivo. A função de início sozinha NÃO certifica a coroutine.
5. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json` (SHA `c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies." Lido apenas; não modificado.
6. **Classificação dos alvos não resolvidos com libil2cpp.so** — `il2cpp_in/libil2cpp.so` (74.680.624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`, ELF ARM64, entrada `0x1914d6c`; LOAD R E offset `0x1910d6c` vaddr `0x1914d6c`, delta 0x4000; .text `0x1914d6c`–`0x1c51210`, seção `il2cpp` `0x1c51210`–`0x3f939a0`). Invariante medido: 3495 resolved metadata_targets in local census files; 0 outside the il2cpp section [0x1c51210, 0x3f939a0). Alvos em `.text`/`.plt` não são métodos gerenciados; alvos na seção `il2cpp` sem entrada de metadados permanecem sem nome (ver unknowns).
## A exclusão de escopo registrada
A fila registra disposição `excluded_reimplementation_scope_only` com o motivo "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies", e o censo concorda. Checagem central: (a) callees alcançam código de jogo — sim, como consumidora de leituras puras de jogo (ver U4); (b) acionamento por código de jogo — nenhuma evidência (dono QA, função de início privada, sem chamador no arquivo, sem StartCoroutine no arquivo; a máquina chama StartCoroutine só em corotinas irmãs de QA); (c) tipos/campos compartilhados — referências a objetos de jogo como operandos de automação (ver campos acima), sem implementação de regras de jogo na máquina; (d) motivo registrado bate com bytes + .cs — sim. **hidden_dependency_proof: PROVEN.**
## Unknowns explícitos (resumo; detalhe no result.json)
- **U1** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
- **U2** — All lifecycle behavior: entry, states, yields, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effects; the inspection window is a bound, not a proven complete body.
- **U3** — Entry/driver — which QA code creates and drives this machine, on what timing, and what happens on stop/host destruction. The start function alone would not certify the coroutine even if it were measured.
- **U4** — No runtime observation of the machine was made; the claim that these game methods are pure reads rests on their names, their census metadata, and (for GetWorldBounds) a prologue that only reads a field. The machine is recorded as a CONSUMER of these game methods, which remain separate scope items.
- **U5** — Global async/event/coroutine coverage — no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas
- libil2cpp.so location: the spec says '404 on main' for out/recon/il2cpp/libil2cpp.so. That path IS 404 (confirmed by read attempt in this run), but the same binary (SHA b63661fa…) IS on main at il2cpp_in/libil2cpp.so (200, 74,680,624 bytes, SHA verified in this run). The spec's status is outdated for the binary; it is correct only for the old path.

## De onde veio cada afirmação (arquivo + SHA)
| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim: método, status, janela, bytes | `out/recon/t026-flow-census/020013a5.json` | `37c3a1a654b4…` |
| Binário + desassembly capstone | `out/recon/t026-flow-census/020013a5.bin` | `3fe15d9b827f…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` | `e065409612cc…` |
| Classificação de alvos (seção/forma, libunwind, __cxa, PLT) | `il2cpp_in/libil2cpp.so` | `b63661fa60c2` |
…| Estado pending, deps, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa866c` |
…| Aceite do filho / escopo | `specs_batch-20.json` | — |

## Ressalvas para a revisão
- A fila tem `attempts=[]`, `review=null` para este filho. Este registro **ainda não passou por revisão independente** — o done deste filho depende dela.
- O aceite do pai **não** está atendido por este registro: ele verifica a exclusão de escopo, não certifica lifecycle. Nenhum contrato semântico foi fabricado.
