# Notas — T026/STATE_MACHINE/020013ac (lote 21)

Máquina: `<DragLevelItemToRandomConsumer>d__26`, typedef 5034, token `0x020013ac`, dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`, disposição `excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

**Este filho é um VEREDITO PARCIAL de revisão da exclusão registrada, não um contrato de lifecycle.** A exclusão QA/automation/lobby está documentada na fila e no censo, mas a prova de que ela não esconde nenhuma dependência exigida **não fecha** (ver U1 e demais unknowns). Nenhum estado, transição, efeito ou endereço além da janela medida foi inventado.

## O que foi medido (nesta rodada)

1. **Censo do slot** — `batch-21/020013ac/evidence/020013ac.json` (29249 bytes, SHA `493d8320…`, re-verificado contra a spec): status `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine: false`, `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext: `method_definition_index` 28639, token `0x06006fe0`, rid 28640, slot 6, flags 481, `generic_container_index` 4294967295, `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f4b58`, `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção `0x21f4b58`–`0x21f4d4c`, 500 bytes, `capped: false`, `complete_body_proven: false`.
2. **.bin** — `batch-21/020013ac/evidence/020013ac.bin` (500 bytes, SHA `1ae0e248…`, re-verificado contra `inspection.sha256`): desmontado com capstone 5.0.7; 125 instruções; endereços alcançáveis idênticos ao censo (sim) e 22 sites BL idênticos à lista de calls do censo (sim). Arestas do censo, recontadas: 136 no total — 1 RET, 122 fallthrough, 13 taken (RET nomeado separadamente, nunca contado como taken).
3. **Chamadas** — 22 BL no censo: 7 com `metadata_targets` (nomeadas) e 15 sem (não nomeadas). Alvos não resolvidos: `0x1b88694`, `0x1b886e8`, `0x1b8885c`, `0x1b88970`, `0x1b88980`, `0x25cb4f8`, `0x2eae6ec`.
5. **.cs do dono** — `batch-21/shared/QAAutoPlayLevel.cs` (56562 bytes, SHA `e0654096…`, idêntico à cópia já presente em `batch-21/evidence/`). Classe `<DragLevelItemToRandomConsumer>d__26` linhas 937-974; campos com offsets recuperados; métodos com corpo vazio no Cpp2IL; função de início linhas 1726-1727 com `[IteratorStateMachine]`. **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o arquivo** (grep: 0 ocorrências) — nada mostra como, ou se, a máquina é acionada.
6. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies." Lido apenas; não modificado.
7. **coroutines.jsonl** — linha 245: vaddr e bytes batem com o censo; `callee_count` 2 registrado verbatim (reproduzível como nº de callees QA nomeados nas calls do censo).
8. **file_offset** — delta 0x4000; MoveNext em `0x21f0b58` (derivado do próprio censo do filho).
9. **Sondas dos dois callees sem nome fora da faixa de runtime** — `batch-21/shared/probe_2eae6ec.bin` (SHA `2d43a79b…`) e `batch-21/shared/probe_25cb4f8.bin` (SHA `eaafb4a0…`), 64 bytes cada, via Range em `il2cpp_in/libil2cpp.so`: ambos decodificam como prólogos reais de função gerenciada (não thunks); identidade desconhecida sem `metadata_methods.jsonl`.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, janela, método, arestas, calls | `batch-21/020013ac/evidence/020013ac.json` | `493d8320…` |
| .bin + desmontagem capstone | `batch-21/020013ac/evidence/020013ac.bin` + `020013ac.asm.txt` | `1ae0e248…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `batch-21/shared/QAAutoPlayLevel.cs` | `e0654096…` |
| Linha coroutines.jsonl (vaddr/bytes/callee_count) | `batch-21/evidence/coroutines.jsonl` | `cd2f04fb…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Identidade/dono/máquina/token, aceite | `specs_batch-21.json` | `fd47d6cd…` |

## A exclusão de escopo registrada

A fila registra para este filho a disposição `excluded_reimplementation_scope_only` com o motivo "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies.", e o censo concorda (`scope_disposition: excluded_reimplementation_scope_only`). Este registro **revê a exclusão como registrada**, mas **não prova que ela não esconde nenhuma dependência exigida**. (a) Named callees: System.Object..ctor (mscorlib.dll), UnityEngine.Object.op_Equality (twice), UnityEngine.Component.get_transform, UnityEngine.Transform.get_position (UnityEngine.CoreModule.dll, engine APIs) plus QAAutoPlayLevel.GetVisibleObjects and QAAutoPlayLevel.DragLevelItemTo (Assembly-CSharp.dll, QA; DragLevelItemTo is sibling machine 020013aa, itself a partial verdict in this batch). No metadata-resolved call reaches a namespace outside QA/lobby/automation, UnityEngine or mscorlib. BUT 15 of the 22 BL targets have no metadata_targets: the five runtime thunks (0x1b886e8, 0x1b88694, 0x1b8885c, 0x1b88970, 0x1b88980) plus two targets outside the runtime range (0x2eae6ec, 0x25cb4f8) that take game-entity arguments and whose identity is unestablished — either could be game code (U1, U2). (b) Trigger: the start function DragLevelItemToRandomConsumer is private (owner.cs lines 1726-1727); no caller of it and no StartCoroutine/StopCoroutine mention exists anywhere in the owner file (grep counts 0/0), and Cpp2IL bodies are empty, so no driver is visible in this run (U3). (c) Shared types: the machine's fields are game entity types (Predicate<MonoBehaviour> condition at offset 0x20, LevelItem at offset 0x28) held alongside the QA owner; the measured calls pass those objects to the QA helpers and to two unnamed callees, so no claim is made that game code is untouched (U1, U2). (d) The recorded reason matches the owner's namespace (PWC.QA.Autoplay) as a scope label, but the bytes do not close the hidden-dependency check, so the reason does not by itself verify the exclusion.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Identity of the 13 unresolved runtime-helper BL targets (0x1b886e8 x5, 0x1b88694 x4, 0x1b8885c x2, 0x1b88970 x2, 0x1b88980 x1 — 5 distinct addresses) — what runtime helpers they are and whether any of them reaches game c
- **U2** — Identity of the two unresolved BL targets outside the runtime range: 0x2eae6ec (site 0x21f4c74, four arguments including the freshly allocated object) and 0x25cb4f8 (site 0x21f4ca0, called with the GetVisibleObjects resu
- **U3** — Trigger/activation — who calls the private DragLevelItemToRandomConsumer factory, what passes the LevelItem/condition arguments, and how (or whether) the returned enumerator is driven as a coroutine. No StartCoroutine ca
- **U4** — Lifecycles of the QA callees: QAAutoPlayLevel.GetVisibleObjects (BL 0x21efb58 at site 0x21f4c88) and QAAutoPlayLevel.DragLevelItemTo (BL 0x21f0770 at site 0x21f4d28, sibling machine 020013aa — itself a partial verdict in
- **U5** — All lifecycle behaviour beyond the measured MoveNext window: entry/factory/ctor bytes, full state/yield set in semantic terms, completion, error, cancel, Dispose, Current, Reset, and any memory/callback/dependency effect
- **U6** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. No required dependency is hidden or fabricated: 
- **U7** — QA/autoplay boundary — whether anything in the game runs this machine at all, on what timing, and what happens on stop/host destruction. No claim is made that it is a running Unity coroutine.
- **U8** — Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## O que falta para resolver o veredito

1. metadata_methods.jsonl (SHA 7d6a73ce…) + global-metadata.dat to name all 15 unresolved BL targets, above all 0x2eae6ec and 0x25cb4f8; libil2cpp.so is now in the repo at il2cpp_in/libil2cpp.so for read-only callee bytes.
2. Verified verdicts for the QA callees GetVisibleObjects and the sibling 020013aa (DragLevelItemTo).
3. A codebase-wide call-site search for DragLevelItemToRandomConsumer plus the driver/scheduler contract for the returned enumerator.
4. Independent review of this partial verdict, then of the future full review once U1/U2/U3/U4/U6 resolve.

## Divergências encontradas

- **spec_outdated_location** (`out/recon/il2cpp/libil2cpp.so vs il2cpp_in/libil2cpp.so`): The spec (and the queue input_refs) list out/recon/il2cpp/libil2cpp.so as '404 on main (not versioned; user PC/Drive only)'. That path is still 404 (verified by Range request in this run), but libil2cpp.so IS now on main at il2cpp_in/libil2cpp.so (Range request returns 206; commit d59ef7f3 per the batch BASE_NOTE, SHA b63661fa… — the full SHA was not re-verified in this run, as that would need a full 74 MB download). The spec statement is outdated as a location claim; the file's availability at the new path does not change this verdict, because metadata_methods.jsonl (needed to name the unresolved BL targets) is still 404.
- **local_libil2cpp_copy_unverified** (`batch-21/libil2cpp.so`): A local copy named libil2cpp.so exists in batch-21/ (66,744,320 bytes, SHA 53f3f641d7706cd929881904b8d4b37346a1d4ead2d19dffcf228c9b14a17966), which does NOT match the pinned SHA b63661fa… / 74,680,624 bytes from the BASE_NOTE. It was NOT used in this run; every .so read here was a Range request against the repo file at il2cpp_in/libil2cpp.so.

## Nota sobre o padrão aplicado (para o coordenador do lote)

Este veredito aplica a regra literal da tarefa: qualquer das checagens (a)–(d) que não fecha completamente implica `hidden_dependency_proof: NOT PROVEN` e recomendação `partial`. É o mesmo padrão dos vereditos do lote 20 (02001389), do lote 22 e do lote 24. O lote 21 e outros lotes contêm vereditos `accept_exclusion_record` sob uma leitura limitada ('bounded proof': nenhuma dependência exigida FOI ENCONTRADA escondida na janela medida + metadados nomeados; os unknowns residuais limitam o alcance, não contradizem a prova) — por exemplo 020013ae e 020013b3 neste lote. Sob essa leitura limitada, 020013a9 e 020013ab seriam `accept` (callees nomeados só UnityEngine/QA; 4 BLs sem nome caem em stubs curtos de runtime sondados nesta rodada; função de início privada; nenhum StartCoroutine no arquivo do dono), enquanto 020013ac, 020013aa e 020013ad continuariam `partial` em qualquer das duas leituras (callees sem nome fora da faixa de runtime, sem caracterização — e, em 020013ad, um delegate invocado via BLR). O coordenador precisa decidir um único padrão para a proposta de fila; este registro contém tudo o necessário para reavaliar sob qualquer dos dois (callees nomeados vs. sem nome, sondas, sweep de callers, função privada, tipos de campo).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro **ainda não passou por revisão independente** — o done deste filho depende dela, e o aceite do pai (T026) continua bloqueado por T024/T025 e pelos demais blockers.
- O aceite do pai **não** está atendido por este registro: ele revê a exclusão, não certifica lifecycle. A exclusão QA/automation/lobby está registrada, mas a prova de que ela não esconde dependência exigida **não** foi feita.
- A função de início sozinha NÃO certifica a coroutine: tem `[IteratorStateMachine]` no Cpp2IL, mas o corpo é vazio, não há bytes de factory/ctor e não há `StartCoroutine` no arquivo do dono.
