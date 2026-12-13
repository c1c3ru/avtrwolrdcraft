# Notas — T026/STATE_MACHINE/0200140f (lote 23, veredito de exclusão)

Máquina: `<PrepareInteractionAsync_Internal>d__5`, typedef 5133, token `0x0200140f`,
dono `PWC.QA.RTA.RTAInput`. Base: fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

**Veredito: partial** — hidden_dependency_proof **NOT PROVEN**.
Este registro revê a exclusão registrada contra bytes medidos (censo + desassembly independente com capstone) e o .cs do
dono. NÃO é um contrato de lifecycle: nenhum estado, transição, efeito ou fronteira temporal de MoveNext é certificado,
e o aceite do pai para certificação de lifecycle NÃO é atendido por este registro.

## O que foi medido (nesta rodada)

1. **Censo verbatim** — `out/recon/t026-flow-census/0200140f.json` (JSON 63697 bytes, SHA `8c1f36b36cb838162a572a77519d8566a952f2d7ad6532634ccb10e8557ab28e`,
   re-verificado contra a spec antes do uso): status `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext: `method_definition_index` 29083,
   token `0x0600719c`, rid 29084, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x22324c0`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: `0x22324c0..0x2232984`, 1220 bytes,
   `capped: false`, `complete_body_proven: false`, `next_metadata_start: 0x2232984`.
   Instruções alcançáveis no censo: 285.
2. **Desassembly independente (.bin)** — `out/recon/t026-flow-census/0200140f.bin` (1220 bytes, SHA `9b74c1e71345359e9c10ea704ede1548a7b828b20dfb7ff2a165a091cbff4168`, re-verificado antes de
   desmontar; capstone 5.0.7, ARM64): 305 instruções na janela (0x22324c0..0x2232980),
   1 RET (em 0x223280c), 26 branches condicionais, 24 `b` incondicionais,
   52 BL, 0 BLR, 0 BR. Arestas do censo (strict): fallthrough 280, taken 30, RET 1 —
   RET é nomeado separadamente e nunca contado como taken. `unknown_control` vazio; `exception_edges_recovered: false`.
   Dispatch de estados: 0 + initial entry (cbz w8 -> state 0 block at 0x2232704; non-zero falls through to initial entry, which calls RTAInput.GetCamera_Internal at 0x2232570; single awaiter <>u__1 TaskAwaiter at 0x38). Não há jump table (0 BR/BLR; dispatch por cadeia de comparação/branch sobre `<>1__state`).
   Na janela há 20 instruções que decodificam como reais mas não estão no conjunto alcançável do censo:
   20 identical `b #0x22328c4` instructions at 0x2232874-0x22328c0 — nenhuma aresta do censo as atinge (ver U4). Nenhuma instrução alcançável do censo ficou fora do desassembly
   (`reachable_not_in_disassembly` vazio). Todos os call sites do censo batem com o desassembly (0 divergências).
3. **Chamadas** — 52 BL no censo, 12 com `metadata_target` nomeado, 40 alvos distintos sem metadados. Alvos nomeados:
   - site `0x2232570` → `PWC.QA.RTA.RTAInput.GetCamera_Internal` (token `0x0600719a`, def idx 29081, vaddr `0x2232394`, file_offset `0x222e394`, delta 0x4000).
   - site `0x22325e0` → `UnityEngine.Object.op_Inequality` (token `0x060007c7`, def idx 87071, vaddr `0x3ccab90`, file_offset `0x3cc6b90`, delta 0x4000).
   - site `0x223264c` → `PWC.CameraMovementClampper.TweenToXPosition` (token `0x0600567e`, def idx 22141, vaddr `0x206d4bc`, file_offset `0x20694bc`, delta 0x4000).
   - site `0x2232698` → `PWC.QA.RTA.RTATasksUtils.SafeDelayAsync` (token `0x060071b0`, def idx 29103, vaddr `0x2234fbc`, file_offset `0x2230fbc`, delta 0x4000).
   - site `0x22326a4` → `System.Threading.Tasks.Task.GetAwaiter` (token `0x06001422`, def idx 41574, vaddr `0x33cbf2c`, file_offset `0x33c7f2c`, delta 0x4000).
   - site `0x22326b4` → `System.Runtime.CompilerServices.TaskAwaiter.get_IsCompleted` (token `0x060020df`, def idx 44835, vaddr `0x3283b04`, file_offset `0x327fb04`, delta 0x4000).
   - site `0x2232720` → `System.Runtime.CompilerServices.TaskAwaiter.GetResult` (token `0x060020e1`, def idx 44837, vaddr `0x3283bd0`, file_offset `0x327fbd0`, delta 0x4000).
   - site `0x2232730` → `PWC.QA.Autoplay.QAAutoPlayUtils.SetPointerIndicatorPosition` (token `0x06007061`, def idx 28768, vaddr `0x21faa3c`, file_offset `0x21f6a3c`, delta 0x4000).
   - site `0x223274c` → `UnityEngine.Camera.WorldToScreenPoint` (token `0x0600019f`, def idx 85495, vaddr `0x3ca4854`, file_offset `0x3ca0854`, delta 0x4000).
   - site `0x2232774` → `UnityEngine.EventSystems.EventSystem.get_current` (token `0x06000650`, def idx 101105, vaddr `0x3f313b0`, file_offset `0x3f2d3b0`, delta 0x4000).
   - site `0x2232798` → `UnityEngine.EventSystems.PointerEventData..ctor` (token `0x06000636`, def idx 101079, vaddr `0x3f30380`, file_offset `0x3f2c380`, delta 0x4000).
   - site `0x2232824` → `UnityEngine.Camera.WorldToViewportPoint` (token `0x060001a0`, def idx 85496, vaddr `0x3ca485c`, file_offset `0x3ca085c`, delta 0x4000).
   Alvos sem metadados (família por prólogo no .so + padrão do call site + precedente do lote piloto/batch-01; identidade exata não estabelecida — ver U2):
   - `0x1914dc0`: shared finally/exception-region helper (precedent: batch-01 0200156a U13 lists it among the shared helpers); bytes at file_offset 0x1910dc0 in il2cpp_in/libil2cpp.so (SHA b63661fa...) do NOT decode as ARM64 code (0 instructions in 32 bytes) — target unidentified, recorded as unknown
   - `0x1b88694`: IL2CPP runtime trampoline (b to 0x1b7edbc region); batch-01 pilot U6 class-init/allocation-helper family
   - `0x1b886e8`: IL2CPP runtime class-init guard (str x30; bl 0x1bc8270; dmb ish; ldr x30; ret); batch-01 pilot 02000278 calls it 'Lazy class-init guard'
   - `0x1b886fc`: IL2CPP runtime trampoline (b to 0x1bc8270)
   - `0x1b8885c`: IL2CPP runtime trampoline (b to 0x1bd88ec/0x1bd8618/0x1bd8b3c/0x1bd8b44 dispatch table); batch-01 pilot U1 family
   - `0x1b88970`: IL2CPP runtime trampoline (b to 0x1bd86d0/0x1bd8610)
   - `0x1b88980`: IL2CPP runtime allocation helper (str x30; bl 0x1b48f78; ...); batch-01 pilot U1 family
   - `0x1b88dac`: IL2CPP runtime trampoline (b to 0x1bc3df0/0x1bc2efc/0x1bd8fc4); called after vtable load — interface-dispatch helper family
   - `0x1c4d150`: shared finally/exception-region helper (paciasp; stp x29,x30; sub sp,#0x480; mov x19,x0); precedent: batch-01 0200156a U13; exact semantics unresolved
   - `0x23fe49c`: async-builder generic instantiation (same identical prologue); AwaitUnsafeOnCompleted family
   - `0x307bb90`: AsyncTaskMethodBuilder SetResult/SetException instantiation (same identical prologue, flag offset 0xfa4; called with x0=machine x19, x1=x20 in epilogue region)
   - `0x307bdc0`: AsyncTaskMethodBuilder SetResult/SetException instantiation (same identical prologue, flag offset 0xfa5; called with x0=machine x19, x1=x20)
   - `0x3f939e0`: PLT-style indirect-call stub (adrp x16; ldr x17,[x16,#0xa08]; br x17); GOT target not resolved from the file (dynamic relocations); precedent: batch-01 0200156a finally/exception helpers
   - `0x3f939f0`: PLT-style indirect-call stub (adrp x16; ldr x17,[x16,#0xa10]; br x17); GOT target not resolved from the file
   - `0x3f93aa0`: PLT-style indirect-call stub (adrp x16; ldr x17,[x16,#0xa68]; br x17); GOT target not resolved from the file
   - `0x3f93ab0`: PLT-style indirect-call stub (adrp x16; ldr x17,[x16,#0xa70]; br x17); GOT target not resolved from the file
4. **file_offset** — delta re-derivado dos `metadata_targets` do censo DESTE filho: 12 alvos, todos com delta 0x4000.
   Conferência cruzada: o segmento .text de `il2cpp_in/libil2cpp.so` tem `p_vaddr - p_offset = 0x4000` (program headers), e os 64 bytes
   iniciais do .bin batem com os bytes do .so no file_offset de MoveNext (`0x222e4c0`). file_offset incluído em
   `methods.move` e em cada entrada de `calls[]` (para alvos sem metadados, file_offset = vaddr − 0x4000 pelo delta verificado).
5. **.cs do dono — EXISTE e foi lido** — `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAInput.cs` (2576 bytes, SHA `839d6d18c5d24a308b9ce709dd133558e1ec42c39ba33b983587c97e8edcd849`,
   re-verificado). Namespace `PWC.QA.RTA` (linha 1); classe `public static class RTAInput` (linha 3).
   Struct `private struct <PrepareInteractionAsync_Internal>d__5 : IAsyncStateMachine` (declaração linha 6); campos (linhas 8-13):
   - line 8: `<>1__state` (`int`)
   - line 9: `<>t__builder` (`AsyncTaskMethodBuilder<PointerEventData>`)
   - line 10: `forceMoveCamera` (`bool`)
   - line 11: `worldPos` (`Vector2`)
   - line 12: `<mainCamera>5__2` (`Camera`)
   - line 13: `<>u__1` (`TaskAwaiter`)
   Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 15), `SetStateMachine` com `[DebuggerHidden]` (linha 18).
   Função de início (lines 66-67): `[AsyncStateMachine(typeof(<PrepareInteractionAsync_Internal>d__5))] private static Task<PointerEventData> PrepareInteractionAsync_Internal(Vector2 worldPos, bool forceMoveCamera = false)` — corpo vazio no Cpp2IL; a função de início sozinha NÃO
   certifica a coroutine. Nenhuma menção a `StartCoroutine`/`StopCoroutine` no arquivo do dono (grep: 0 ocorrências) — nada mostra como,
   ou se, a máquina é acionada. O que o .cs NÃO mostra: nenhum byte de MoveNext, nenhum valor de estado, nenhuma ordem de yield,
   nenhum comportamento de término/erro/cancelamento, nenhum byte de factory/ctor, nenhum caller visível neste arquivo.
6. **Checagem central (dependência oculta)** — (a) callees nomeados: FALHA: PWC.CameraMovementClampper.TweenToXPosition. (b) nenhum driver de código de jogo observado; drivers observados são só QA-internos. (c) tipos compartilhados: FALHA: Camera (engine) + chamada a PWC.CameraMovementClampper (jogo). (d) o motivo de exclusão registrado bate com bytes + .cs, mas a prova NÃO fecha por (a)/(c).
7. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json` (SHA `c1c36dfa…`, 4.567.858 bytes): estado `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies." Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim: método, janela, status, contagens | `out/recon/t026-flow-census/0200140f.json` | `8c1f36b3…` |
| .bin da janela, desassembly capstone | `out/recon/t026-flow-census/0200140f.bin` | `9b74c1e7…` |
| Classe/máquina/função de início, linhas; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAInput.cs` | `839d6d18…` |
| Prólogos dos alvos sem metadados; delta 0x4000 do .text | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| `PWC/CameraMovementClampper.cs` é arquivo de jogo (não QA) | `inputs/assembly_csharp_tree.json` | local |

## Divergências encontradas

**D1** — A spec diz que `out/recon/il2cpp/libil2cpp.so` é "404 on main (not versioned; user PC/Drive only)". O caminho continua 404,
mas o `libil2cpp.so` ESTÁ versionado no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3): HTTP 200 nesta rodada, 74.680.624 bytes,
SHA `b63661fa…` (confere com o SHA fixado na spec). A afirmação da spec está desatualizada para o arquivo e correta só para o caminho.
O .so foi usado somente para leitura (delta, match do .bin, prólogos). `global-metadata.dat` e `metadata_methods.jsonl` continuam 404
(confirmado por tentativa de leitura nesta rodada).
**D2** — `evidence.flow_census.bytes` na spec (ex.: 2040) é a contagem de bytes da janela de inspeção, não o tamanho do arquivo JSON do
censo (maior, porque embute a lista de endereços alcançáveis e as tabelas de calls/edges). Sem divergência de conteúdo: SHA, status,
contagem de alcançáveis e bytes da janela batem com a spec.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion.
- **U2** — Exact identities of the unnamed BL targets — family classification (runtime trampoline / async-builder instantiation / Task wrapper / interface stub / PLT stub / finally-helper) is shape evidence, not a name.
- **U3** — What 0x1914dc0 is — the shared finally/exception helper is unidentified, and the in-repo .so bytes at its address are not valid code.
- **U4** — Purpose of the branch sled — a switch/finally dispatch table emitted by codegen, or dead code; the census graph does not reach it and no claim is made about which (if any) runtime path uses it.
- **U5** — All lifecycle semantics: entry, states/yields, completion, error, cancel, Dispose/Current/Reset behaviour, memory/callback/dependency effects and temporal boundaries. None is certified by this record.
- **U6** — QA/automation boundary — whether anything outside the files read (in particular any game code) ever calls the start function, on what timing, and what happens on stop/host destruction. No claim is made that this is a running Unity coroutine.
- **U7** — Whether PWC.CameraMovementClampper is required reimplementation scope, whether any required machine shares this interaction path, and whether excluding this machine hides a required dependency on the game camera system.
- **U8** — Global coverage — no claim about the other T026 children, the 458 events or the 1147 closure candidates.

## O que falta

1. Decisão de escopo para `PWC.CameraMovementClampper` (qual T-task o cobre, exigido ou excluído) e checagem de dependência das máquinas exigidas contra ele (U7).
2. Re-revisão desta exclusão depois de U7; o filho segue pending, documentado.
3. Para as identidades exatas dos alvos sem metadados (U2/U3): `metadata_methods.jsonl` + `global-metadata.dat` (só no PC/Drive do usuário).
4. Revisão independente deste registro parcial.
