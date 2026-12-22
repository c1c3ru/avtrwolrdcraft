# Notas — T026/STATE_MACHINE/0200139f (lote 20, veredito)

Máquina: `<ClickOnRandomCAAnimationUIItem>d__16`, typedef 5021, token `0x0200139f`,
dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

**Veredito: PARTIAL — hidden_dependency_proof NOT PROVEN; o filho segue pending.** Census graph covers only 37 of 178 linear instructions; state dispatch is an unresolved jump-table BR and the linear window holds 25 BLs to 13 distinct targets, of which only 2 are resolvable (UnityEngine.Object.op_Equality, QAAutoPlayLevel::Click); the machine holds game-type fields (LevelContextualAnimationMenu, LevelContextualAnimationItem[]); no caller/StartCoroutine is visible; metadata_methods.jsonl is absent (404).
Nenhum contrato semântico de lifecycle foi fabricado. A exclusão registrada foi revista como registrada, não certificada.

## O que foi medido (nesta rodada)

1. **Censo verbatim** — `out/recon/t026-flow-census/0200139f.json` (712 bytes, SHA `36f5c903a02ce9b329e6f8b13fe021863143bb630b7c937321d2f91029a95ee7`,
   re-baixado e re-verificado): status `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext: `method_definition_index` 28561,
   token `0x06006f92`, rid 28562, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f2a08`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: `0x21f2a08`–`0x21f2cd0` (712 bytes,
   `capped: false`, `complete_body_proven: false`, `next_metadata_start: 0x21f2cd0`).
   Alcançáveis no censo: 37 instruções. Arestas (contagem strict): fallthrough=34, taken=3, BR=1, RET=1 — RET nomeado separadamente, nunca contado como taken.
   Taken: 0x21f2a20→0x21f2a5c, 0x21f2a64→0x21f2b68, 0x21f2b6c→0x21f2cbc. RET: 0x21f2cc8. BR: 0x21f2a80.
   Chamadas no censo: 4, com metadata_targets em 0 delas.
2. **Desassembly independente (.bin)** — `out/recon/t026-flow-census/0200139f.bin` (712 bytes, SHA `c995fb552330105e767ae531075ce7be7539060f96ca0657669da1ab77afb63a`,
   re-baixado e re-verificado): capstone 5.0.7, ARM64 little-endian, linear sobre a janela inteira: 178 instruções,
   25 BL para 13 alvos distintos, 0 BLR, RET em 0x21f2cc8, BR em 0x21f2a80.
   Alvos BL (contagens): 0x1b88694 ×7, 0x1b886e8 ×4, 0x1b8885c ×1, 0x1b88970 ×1, 0x1b88980 ×1, 0x213654c ×1, 0x21ef684 ×1, 0x21f090c ×3, 0x25cb0d0 ×2, 0x25cb4f8 ×1, 0x3ccb8d8 ×1, 0x3cd11cc ×1, 0x3cd1b3c ×1.
   Resolvidos: 0x21ef684 = PWC.QA.Autoplay.QAAutoPlayLevel::Click, 0x3ccb8d8 = UnityEngine.Object::op_Equality.
   NÃO resolvidos: 0x1b88694, 0x1b886e8, 0x1b8885c, 0x1b88970, 0x1b88980, 0x213654c, 0x21f090c, 0x25cb0d0, 0x25cb4f8, 0x3cd11cc, 0x3cd1b3c.
3. **file_offset** — MoveNext `0x21f2a08` → `0x21eea08` (delta 0x4000). NOT derivable from this child's own census: 0 metadata_targets. Delta 0x4000 taken from the batch delta (proven from ELF program headers in batch 3; also confirmed by 3/3, 1/1 and 2/2 metadata_targets in siblings 020013a1/020013a2/020013a3). FLAGGED explicitly.
   file_offset incluído em methods.move e em cada entrada de calls[] (site e alvo).
4. **Jump table (dispatch de estados)** — BR em `0x21f2a80` (cmp w8, #3; b.hi; adrp x9; add #0x5ea; adr x10; ldrb; add x10, x11, lsl #2; br x10). Range read 4 bytes at file_offset 0x2d445ea from il2cpp_in/libil2cpp.so (HTTP 206): bytes 7d 93 88 0a -> states map to 0x21f2c78, 0x21f2cd0, 0x21f2ca4, 0x21f2aac; state 1 target 0x21f2cd0 is the window exclusive_stop, not an instruction start; 8 neighbouring base offsets also fail 4/4. NOT RESOLVED.
5. **.cs do dono — EXISTE e foi lido** — `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs`
   (56562 bytes, SHA `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`, 1819 linhas, re-baixado nesta rodada). Namespace `PWC.QA.Autoplay` (linha 1),
   `public class QAAutoPlayLevel` (linha 3). Classe `<ClickOnRandomCAAnimationUIItem>d__16` (linhas 420–459):
   - campo linha 422: `private int <>1__state; //Field offset: 0x10`
   - campo linha 423: `private object <>2__current; //Field offset: 0x18`
   - campo linha 424: `public QAAutoPlayLevel <>4__this; //Field offset: 0x20`
   - campo linha 425: `private LevelContextualAnimationMenu <menu>5__2; //Field offset: 0x28`
   - campo linha 426: `private float <safeTimer>5__3; //Field offset: 0x30`
   - campo linha 427: `private LevelContextualAnimationItem[] <animationItems>5__4; //Field offset: 0x38`
   - campo linha 428: `private float <timeToWait>5__5; //Field offset: 0x40`
   - método linha 433: `private get { } //Length: 8`
   - método linha 439: `private get { } //Length: 8`
   - método linha 443: `public <ClickOnRandomCAAnimationUIItem>d__16(int <>1__state) { }`
   - método linha 445: `private override bool MoveNext() { }`
   - método linha 448: `private override object System.Collections.Generic.IEnumerator<System.Object>.get_Current() { }`
   - método linha 451: `private override object System.Collections.IEnumerator.get_Current() { }`
   - método linha 454: `private override void System.Collections.IEnumerator.Reset() { }`
   - método linha 457: `private override void System.IDisposable.Dispose() { }`
   Função de início (linhas 1687–1688) com `[IteratorStateMachine(typeof(<ClickOnRandomCAAnimationUIItem>d__16))]`, corpo vazio no Cpp2IL.
   **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o arquivo** (grep: 0 ocorrências) — nada mostra como, ou se, a máquina é acionada.
   Nenhum call site da função de início visível no arquivo.
6. **Fila (rev 2210)** — registro do filho lido em `batch-20-24/tasks_main.json` (SHA `c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd`): estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review dependencies." Lido apenas; não modificado.
7. **Censo global** — `inputs/t026_flow_census.json` (SHA `f1cdf5e525fde533a974be72e6ad32aa5e3300bbfb13950a8d95fe7f3b5c3e56`): a entrada de `0200139f` bate exatamente com o arquivo
   do slot (mesmo status, bytes, alcançáveis, mesmo SHA).

## Checagem central (dependência requerida oculta)

- **(a) a_callees_reach_game_code**: NOT CLOSED — 2 of 13 distinct BL targets resolvable (0x21ef684, 0x3ccb8d8); 11 targets unresolvable without metadata_methods.jsonl, including 0x1b88694, 0x1b886e8, 0x1b8885c, 0x1b88970, 0x1b88980, 0x213654c.... Whether any callee reaches game code the reimplementation would need cannot be established.
- **(b) b_machine_driven_by_game_or_qa_harness**: NOT CLOSED — Start function is private with [IteratorStateMachine]; no call site and no StartCoroutine/StopCoroutine anywhere in the owner file. Driver unknown.
- **(c) c_shared_types_fields_with_game_systems**: SHARED — Game-type fields present: LevelContextualAnimationMenu <menu>5__2; LevelContextualAnimationItem[] <animationItems>5__4.
- **(d) d_exclusion_reason_matches_bytes_and_cs**: DOCUMENTED, NOT VERIFIED — The recorded reason text matches the queue and the global census disposition, but the bytes + .cs do not verify it: unresolvable callees and game-type fields leave the hidden-dependency question open.

## Divergências encontradas

- **Spec external_inputs_missing says libil2cpp.so is '404 on main (not versioned; user PC/Drive only)' at out/recon/il2cpp/libil2cpp.so.** out/recon/il2cpp/libil2cpp.so is indeed 404, but the file IS versioned at il2cpp_in/libil2cpp.so (commit d59ef7f3 per BASE_NOTE; HEAD 200 and Range-read 206 verified in this run). The spec path is stale; the file's existence does not unblock this verdict (callee names still need metadata_methods.jsonl).
- **Census reachable graph vs independent linear disassembly.** Census reachable 37 instructions / 4 calls vs linear 178 instructions / 25 BLs in the same window. The gap is the unresolved jump-table dispatch (states beyond the entry path are not followed by the census graph).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — MoveNext body coverage — reachable 37 of 178 linear instructions; state dispatch via unresolved jump-table BR. Resolve com: Resolution of the jump-table dispatch (requires the .rodata table bytes at a proven file offset) plus a metadata map for every BL target; for full-window children, the metadata map alone.
- **U2** — Unresolved BL targets: 0x1b88694, 0x1b886e8, 0x1b8885c, 0x1b88970, 0x1b88980, 0x213654c, 0x21f090c, 0x25cb0d0, 0x25cb4f8, 0x3cd11cc, 0x3cd1b3c (23 of 25 BL sites). Resolve com: metadata_methods.jsonl (SHA 7d6a73ce…, 404 on main) + global-metadata.dat (SHA 1ea14cf5…, 404 on main) mapping each vaddr to a MethodDef; the producer's own census files leave the same targets unresolved in siblings 0200139b–0200139e.
- **U3** — Jump-table dispatch — state-to-handler mapping is not proven. Resolve com: The .rodata jump-table bytes at a file offset proven from the .so program headers (the 0x4000 delta was proven for the code segment, not for .rodata), or a fresh census run that follows the BR.
- **U4** — All lifecycle semantics: entry states, yields, completion, error, cancel, Dispose, Current, Reset, memory/callback/dependency effects, temporal boundaries. No semantic contract is fabricated. Resolve com: Resolution of U1/U2, then disassembly of the recovered full MoveNext body and sibling windows (ctor, Dispose, both Current getters, Reset).
- **U5** — Entry/factory/ctor — how the machine is created, its initial state, and whether any scheduler or caller ever drives it. The start function alone does NOT certify the coroutine. Resolve com: Factory/ctor windows plus call-site resolution for the start function and a scheduler contract for whatever drives the enumerator, if anything does.
- **U6** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled and T025 is partial (parent acceptance blockers). Resolve com: Reconciliation/acceptance of T024 and T025 and examination of T022/T023 under the parent T026 plan; then a re-check of this record against what they establish, plus a dependency check of the exclusion itself once MoveNext callees are resolved.
- **U7** — QA/autoplay boundary — whether anything in the game runs this machine at all, on what timing, and what happens on stop/host destruction. Game-type fields are present: LevelContextualAnimationMenu <menu>5__2; LevelContextualAnimationItem[] <animationItems>5__4. No claim is made that it is a running Unity coroutine. Resolve com: Call-site resolution for the start function plus runtime observation; out of scope for this static child.
- **U8** — Field layout beyond the Cpp2IL offsets shown (all offsets are shown recovered in this file, but no values were measured) and, where present, closure-class contents (DisplayClass) and their captured variables. Resolve com: The metadata field table (global-metadata.dat) for TypeDef index 5021 plus runtime observation.
- **U9** — Global async/event/coroutine coverage — this record covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates. Resolve com: Per-child contracts for the remaining 448 machines plus the discovery round for events/closures (parent T026 scope, not this child).

## O que falta para resolver o veredito

1. `metadata_methods.jsonl` + `global-metadata.dat` (ambos 404 no main, só no PC/Drive do usuário) para mapear cada alvo BL a um MethodDef e fechar a checagem (a).
2. A tabela de jump em `.rodata` com file offset provado pelos program headers do `.so` (o delta 0x4000 foi provado para o segmento de código, não para `.rodata`), ou um novo censo que siga o BR.
3. Resolução/reconciliação de T024 e T025 (e exame de T022/T023) pelo plano do pai, e re-checagem deste registro contra o que eles estabelecerem.
4. Revisão independente deste registro antes que o filho possa sair de pending.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro **ainda não passou por revisão independente**.
- O aceite do pai **não** está atendido por este registro: ele revê a exclusão, não certifica lifecycle. Qualquer leitura futura que trate os alvos resolvidos por transferência (mesmo dono/UnityEngine) como prova de que nada de jogo é alcançado contradiz a evidência registrada aqui: os alvos não resolvidos continuam sem nome.
