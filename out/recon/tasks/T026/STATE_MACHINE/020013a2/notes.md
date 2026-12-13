# Notas — T026/STATE_MACHINE/020013a2 (lote 20, veredito)

Máquina: `<ClickPhoneButton>d__9`, typedef 5024, token `0x020013a2`,
dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

**Veredito: PARTIAL — hidden_dependency_proof NOT PROVEN; o filho segue pending.** Census graph covers the full linear window (42/42, no BR) and 1 call target resolves to QAAutoPlayLevel::Click, but the direct target 0x25cb0d0 plus the 0x1b88xxx helper-range targets have no metadata mapping; no caller/StartCoroutine is visible; metadata_methods.jsonl is absent (404).
Nenhum contrato semântico de lifecycle foi fabricado. A exclusão registrada foi revista como registrada, não certificada.

## O que foi medido (nesta rodada)

1. **Censo verbatim** — `out/recon/t026-flow-census/020013a2.json` (168 bytes, SHA `6044217822f568d2b23b0ca50e075da9d38ccfb175b34cc24a18ce51a3f79d7f`,
   re-baixado e re-verificado): status `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext: `method_definition_index` 28579,
   token `0x06006fa4`, rid 28580, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f33e4`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: `0x21f33e4`–`0x21f348c` (168 bytes,
   `capped: false`, `complete_body_proven: false`, `next_metadata_start: 0x21f348c`).
   Alcançáveis no censo: 42 instruções. Arestas (contagem strict): fallthrough=40, taken=5, RET=1 — RET nomeado separadamente, nunca contado como taken.
   Taken: 0x21f33f8→0x21f3410, 0x21f341c→0x21f3474, 0x21f3420→0x21f347c, 0x21f3430→0x21f3488, 0x21f3470→0x21f3478. RET: 0x21f3484. BR: nenhum.
   Chamadas no censo: 5, com metadata_targets em 1 delas.
2. **Desassembly independente (.bin)** — `out/recon/t026-flow-census/020013a2.bin` (168 bytes, SHA `57b488d47f295e2d23b7ee0bdd5e1b2fcdac3caa7da4bd9a546ba304697d0bed`,
   re-baixado e re-verificado): capstone 5.0.7, ARM64 little-endian, linear sobre a janela inteira: 42 instruções,
   5 BL para 5 alvos distintos, 0 BLR, RET em 0x21f3484, BR em nenhum.
   Alvos BL (contagens): 0x1b88694 ×1, 0x1b886e8 ×1, 0x1b88980 ×1, 0x21ef684 ×1, 0x25cb0d0 ×1.
   Resolvidos: 0x21ef684 = PWC.QA.Autoplay.QAAutoPlayLevel::Click.
   NÃO resolvidos: 0x1b88694, 0x1b886e8, 0x1b88980, 0x25cb0d0.
3. **file_offset** — MoveNext `0x21f33e4` → `0x21ef3e4` (delta 0x4000). CONFIRMED from this child's own census metadata_targets (1/1: vaddr - file_offset = 0x4000).
   file_offset incluído em methods.move e em cada entrada de calls[] (site e alvo).
4. **Jump table** — nenhuma instrução BR na janela linear; o dispatch de estados é por branches condicionais diretos.
5. **.cs do dono — EXISTE e foi lido** — `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs`
   (56562 bytes, SHA `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`, 1819 linhas, re-baixado nesta rodada). Namespace `PWC.QA.Autoplay` (linha 1),
   `public class QAAutoPlayLevel` (linha 3). Classe `<ClickPhoneButton>d__9` (linhas 541–576):
   - campo linha 543: `private int <>1__state; //Field offset: 0x10`
   - campo linha 544: `private object <>2__current; //Field offset: 0x18`
   - campo linha 545: `public QAAutoPlayLevel <>4__this; //Field offset: 0x20`
   - método linha 550: `private get { } //Length: 8`
   - método linha 556: `private get { } //Length: 8`
   - método linha 560: `public <ClickPhoneButton>d__9(int <>1__state) { }`
   - método linha 562: `private override bool MoveNext() { }`
   - método linha 565: `private override object System.Collections.Generic.IEnumerator<System.Object>.get_Current() { }`
   - método linha 568: `private override object System.Collections.IEnumerator.get_Current() { }`
   - método linha 571: `private override void System.Collections.IEnumerator.Reset() { }`
   - método linha 574: `private override void System.IDisposable.Dispose() { }`
   Função de início (linhas 1696–1697) com `[IteratorStateMachine(typeof(<ClickPhoneButton>d__9))]`, corpo vazio no Cpp2IL.
   **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o arquivo** (grep: 0 ocorrências) — nada mostra como, ou se, a máquina é acionada.
   Nenhum call site da função de início visível no arquivo.
6. **Fila (rev 2210)** — registro do filho lido em `batch-20-24/tasks_main.json` (SHA `c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd`): estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review dependencies." Lido apenas; não modificado.
7. **Censo global** — `inputs/t026_flow_census.json` (SHA `f1cdf5e525fde533a974be72e6ad32aa5e3300bbfb13950a8d95fe7f3b5c3e56`): a entrada de `020013a2` bate exatamente com o arquivo
   do slot (mesmo status, bytes, alcançáveis, mesmo SHA).

## Checagem central (dependência requerida oculta)

- **(a) a_callees_reach_game_code**: NOT CLOSED — 1 of 5 distinct BL targets resolvable (0x21ef684); 4 targets unresolvable without metadata_methods.jsonl, including 0x1b88694, 0x1b886e8, 0x1b88980, 0x25cb0d0. Whether any callee reaches game code the reimplementation would need cannot be established.
- **(b) b_machine_driven_by_game_or_qa_harness**: NOT CLOSED — Start function is private with [IteratorStateMachine]; no call site and no StartCoroutine/StopCoroutine anywhere in the owner file. Driver unknown.
- **(c) c_shared_types_fields_with_game_systems**: NOT OBSERVED — No game-type fields beyond the <>4__this owner back-reference; the machine only references its QA owner.
- **(d) d_exclusion_reason_matches_bytes_and_cs**: DOCUMENTED, NOT VERIFIED — The recorded reason text matches the queue and the global census disposition, but the bytes + .cs do not verify it: unresolvable callees leave the hidden-dependency question open.

## Divergências encontradas

- **Spec external_inputs_missing says libil2cpp.so is '404 on main (not versioned; user PC/Drive only)' at out/recon/il2cpp/libil2cpp.so.** out/recon/il2cpp/libil2cpp.so is indeed 404, but the file IS versioned at il2cpp_in/libil2cpp.so (commit d59ef7f3 per BASE_NOTE; HEAD 200 and Range-read 206 verified in this run). The spec path is stale; the file's existence does not unblock this verdict (callee names still need metadata_methods.jsonl).
- **Census reachable graph vs independent linear disassembly.** Census reachable 42 instructions / 5 calls vs linear 42 instructions / 5 BLs in the same window. No gap: the census graph covers the full linear window.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — MoveNext body coverage — reachable 42 of 42 linear instructions; no jump-table BR, census graph covers the full linear window. Resolve com: Resolution of the jump-table dispatch (requires the .rodata table bytes at a proven file offset) plus a metadata map for every BL target; for full-window children, the metadata map alone.
- **U2** — Unresolved BL targets: 0x1b88694, 0x1b886e8, 0x1b88980, 0x25cb0d0 (4 of 5 BL sites). Resolve com: metadata_methods.jsonl (SHA 7d6a73ce…, 404 on main) + global-metadata.dat (SHA 1ea14cf5…, 404 on main) mapping each vaddr to a MethodDef; the producer's own census files leave the same targets unresolved in siblings 0200139b–0200139e.
- **U4** — All lifecycle semantics: entry states, yields, completion, error, cancel, Dispose, Current, Reset, memory/callback/dependency effects, temporal boundaries. No semantic contract is fabricated. Resolve com: Resolution of U1/U2, then disassembly of the recovered full MoveNext body and sibling windows (ctor, Dispose, both Current getters, Reset).
- **U5** — Entry/factory/ctor — how the machine is created, its initial state, and whether any scheduler or caller ever drives it. The start function alone does NOT certify the coroutine. Resolve com: Factory/ctor windows plus call-site resolution for the start function and a scheduler contract for whatever drives the enumerator, if anything does.
- **U6** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled and T025 is partial (parent acceptance blockers). Resolve com: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish, plus a dependency check of the exclusion itself once MoveNext callees are resolved.
- **U7** — QA/autoplay boundary — whether anything in the game runs this machine at all, on what timing, and what happens on stop/host destruction. No game-type fields beyond the <>4__this owner back-reference. No claim is made that it is a running Unity coroutine. Resolve com: Call-site resolution for the start function plus runtime observation; out of scope for this static child.
- **U8** — Field layout beyond the Cpp2IL offsets shown (all offsets are shown recovered in this file, but no values were measured) and, where present, closure-class contents (DisplayClass) and their captured variables. Resolve com: The metadata field table (global-metadata.dat) for TypeDef index 5024 plus runtime observation.
- **U9** — Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates. Resolve com: Per-child contracts for the remaining 448 machines plus the discovery round for events/closures (parent T026 scope, not this child).

## O que falta para resolver o veredito

1. `metadata_methods.jsonl` + `global-metadata.dat` (ambos 404 no main, só no PC/Drive do usuário) para mapear cada alvo BL a um MethodDef e fechar a checagem (a).
3. Resolução/reconciliação de T024 e T025 (e exame de T022/T023) pelo plano do pai, e re-checagem deste registro contra o que eles estabelecerem.
4. Revisão independente deste registro antes que o filho possa sair de pending.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro **ainda não passou por revisão independente**.
- O aceite do pai **não** está atendido por este registro: ele revê a exclusão, não certifica lifecycle. Qualquer leitura futura que trate os alvos resolvidos por transferência (mesmo dono/UnityEngine) como prova de que nada de jogo é alcançado contradiz a evidência registrada aqui: os alvos não resolvidos continuam sem nome.
