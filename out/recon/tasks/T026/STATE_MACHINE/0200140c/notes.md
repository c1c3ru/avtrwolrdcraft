# Notas — T026/STATE_MACHINE/0200140c (lote 23, veredito de exclusão)

Máquina: `<WaitUntilSceneUnloadedAsync>d__9`, typedef 5130, token `0x0200140c`,
dono `PWC.QA.RTA.RTAGameUtils`. Base: fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

**Veredito: accept_exclusion_record** — hidden_dependency_proof **PROVEN**.
Este registro revê a exclusão registrada contra bytes medidos (censo + desassembly independente com capstone) e o .cs do
dono. NÃO é um contrato de lifecycle: nenhum estado, transição, efeito ou fronteira temporal de MoveNext é certificado,
e o aceite do pai para certificação de lifecycle NÃO é atendido por este registro.

## O que foi medido (nesta rodada)

1. **Censo verbatim** — `out/recon/t026-flow-census/0200140c.json` (JSON 63021 bytes, SHA `9e4fea595cabf608ffcdacee16a7f85f48366a3ad13a0a739cdb1db5220512a9`,
   re-verificado contra a spec antes do uso): status `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext: `method_definition_index` 29073,
   token `0x06007192`, rid 29074, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x22316b4`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: `0x22316b4..0x2231b64`, 1200 bytes,
   `capped: false`, `complete_body_proven: false`, `next_metadata_start: 0x2231b64`.
   Instruções alcançáveis no censo: 286.
2. **Desassembly independente (.bin)** — `out/recon/t026-flow-census/0200140c.bin` (1200 bytes, SHA `b9a6c69d7be87cd772abb265cbb66ed3c6fb1aa4b850a98037bbb63a5473dc4f`, re-verificado antes de
   desmontar; capstone 5.0.7, ARM64): 300 instruções na janela (0x22316b4..0x2231b60),
   1 RET (em 0x2231a60), 14 branches condicionais, 18 `b` incondicionais,
   59 BL, 0 BLR, 0 BR. Arestas do censo (strict): fallthrough 281, taken 18, RET 1 —
   RET é nomeado separadamente e nunca contado como taken. `unknown_control` vazio; `exception_edges_recovered: false`.
   Dispatch de estados: 0 + initial entry (cbz w8 -> state 0 block at 0x2231914; non-zero falls through to initial entry; single awaiter <>u__1 TaskAwaiter<Boolean> at 0x30). Não há jump table (0 BR/BLR; dispatch por cadeia de comparação/branch sobre `<>1__state`).
   Na janela há 14 instruções que decodificam como reais mas não estão no conjunto alcançável do censo:
   14 identical `b #0x2231aa4` instructions at 0x2231a6c-0x2231aa0 — nenhuma aresta do censo as atinge (ver U4). Nenhuma instrução alcançável do censo ficou fora do desassembly
   (`reachable_not_in_disassembly` vazio). Todos os call sites do censo batem com o desassembly (0 divergências).
3. **Chamadas** — 59 BL no censo, 10 com `metadata_target` nomeado, 49 alvos distintos sem metadados. Alvos nomeados:
   - site `0x22317f4` → `System.String.Join` (token `0x0600024d`, def idx 37009, vaddr `0x31e0c78`, file_offset `0x31dcc78`, delta 0x4000).
   - site `0x2231818` → `System.String.Concat` (token `0x0600023e`, def idx 36994, vaddr `0x31dfa68`, file_offset `0x31dba68`, delta 0x4000).
   - site `0x2231850` → `System.String.Concat` (token `0x0600023e`, def idx 36994, vaddr `0x31dfa68`, file_offset `0x31dba68`, delta 0x4000).
   - site `0x2231870` → `UnityEngine.Debug.Log` (token `0x060001cb`, def idx 85539, vaddr `0x3ca5578`, file_offset `0x3ca1578`, delta 0x4000).
   - site `0x2231898` → `PWC.QA.RTA.RTAGameUtils.WaitUntilSceneLoadedAsync_Internal` (token `0x06007178`, def idx 29047, vaddr `0x222ddd0`, file_offset `0x2229dd0`, delta 0x4000).
   - site `0x2231960` → `System.String.Concat` (token `0x0600023e`, def idx 36994, vaddr `0x31dfa68`, file_offset `0x31dba68`, delta 0x4000).
   - site `0x2231980` → `UnityEngine.Debug.Log` (token `0x060001cb`, def idx 85539, vaddr `0x3ca5578`, file_offset `0x3ca1578`, delta 0x4000).
   - site `0x22319d4` → `UnityEngine.SceneManagement.SceneManager.GetActiveScene` (token `0x060009ba`, def idx 87570, vaddr `0x3cdb658`, file_offset `0x3cd7658`, delta 0x4000).
   - site `0x22319e4` → `UnityEngine.SceneManagement.Scene.get_name` (token `0x060009a1`, def idx 87545, vaddr `0x3cdad18`, file_offset `0x3cd6d18`, delta 0x4000).
   - site `0x2231a04` → `System.String.Format` (token `0x06000243`, def idx 36999, vaddr `0x31e0450`, file_offset `0x31dc450`, delta 0x4000).
   Alvos sem metadados (família por prólogo no .so + padrão do call site + precedente do lote piloto/batch-01; identidade exata não estabelecida — ver U2):
   - `0x1914dc0`: shared finally/exception-region helper (precedent: batch-01 0200156a U13 lists it among the shared helpers); bytes at file_offset 0x1910dc0 in il2cpp_in/libil2cpp.so (SHA b63661fa...) do NOT decode as ARM64 code (0 instructions in 32 bytes) — target unidentified, recorded as unknown
   - `0x1b88694`: IL2CPP runtime trampoline (b to 0x1b7edbc region); batch-01 pilot U6 class-init/allocation-helper family
   - `0x1b886e8`: IL2CPP runtime class-init guard (str x30; bl 0x1bc8270; dmb ish; ldr x30; ret); batch-01 pilot 02000278 calls it 'Lazy class-init guard'
   - `0x1b886fc`: IL2CPP runtime trampoline (b to 0x1bc8270)
   - `0x1b8885c`: IL2CPP runtime trampoline (b to 0x1bd88ec/0x1bd8618/0x1bd8b3c/0x1bd8b44 dispatch table); batch-01 pilot U1 family
   - `0x1b88864`: IL2CPP runtime trampoline (b to 0x1bd8618/0x1bd8b3c/0x1bd8b44 dispatch table)
   - `0x1b88980`: IL2CPP runtime allocation helper (str x30; bl 0x1b48f78; ...); batch-01 pilot U1 family
   - `0x1b88dac`: IL2CPP runtime trampoline (b to 0x1bc3df0/0x1bc2efc/0x1bd8fc4); called after vtable load — interface-dispatch helper family
   - `0x1c4d150`: shared finally/exception-region helper (paciasp; stp x29,x30; sub sp,#0x480; mov x19,x0); precedent: batch-01 0200156a U13; exact semantics unresolved
   - `0x23ed194`: async-builder generic instantiation (same identical prologue); AwaitUnsafeOnCompleted family
   - `0x2fc0e34`: Task/GetAwaiter-family wrapper (twin of 0x2fc1134; tail-call b #0x33cbc60 into the System region); identity unresolved
   - `0x2fc0e64`: Task/GetAwaiter-family wrapper (twin of 0x2fc1164; same shape); identity unresolved
   - `0x2fda800`: type-init wrapper (bl #0x1b88694 init guard inside); identity unresolved
   - `0x307bb90`: AsyncTaskMethodBuilder SetResult/SetException instantiation (same identical prologue, flag offset 0xfa4; called with x0=machine x19, x1=x20 in epilogue region)
   - `0x307bdc0`: AsyncTaskMethodBuilder SetResult/SetException instantiation (same identical prologue, flag offset 0xfa5; called with x0=machine x19, x1=x20)
   - `0x3f939e0`: PLT-style indirect-call stub (adrp x16; ldr x17,[x16,#0xa08]; br x17); GOT target not resolved from the file (dynamic relocations); precedent: batch-01 0200156a finally/exception helpers
   - `0x3f939f0`: PLT-style indirect-call stub (adrp x16; ldr x17,[x16,#0xa10]; br x17); GOT target not resolved from the file
   - `0x3f93aa0`: PLT-style indirect-call stub (adrp x16; ldr x17,[x16,#0xa68]; br x17); GOT target not resolved from the file
   - `0x3f93ab0`: PLT-style indirect-call stub (adrp x16; ldr x17,[x16,#0xa70]; br x17); GOT target not resolved from the file
4. **file_offset** — delta re-derivado dos `metadata_targets` do censo DESTE filho: 10 alvos, todos com delta 0x4000.
   Conferência cruzada: o segmento .text de `il2cpp_in/libil2cpp.so` tem `p_vaddr - p_offset = 0x4000` (program headers), e os 64 bytes
   iniciais do .bin batem com os bytes do .so no file_offset de MoveNext (`0x222d6b4`). file_offset incluído em
   `methods.move` e em cada entrada de `calls[]` (para alvos sem metadados, file_offset = vaddr − 0x4000 pelo delta verificado).
5. **.cs do dono — EXISTE e foi lido** — `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAGameUtils.cs` (5988 bytes, SHA `d013cdbdeea1882da7d7328f8b5f06e7a9205f75924e2dcfb601f0ffc04063fa`,
   re-verificado). Namespace `PWC.QA.RTA` (linha 1); classe `public static class RTAGameUtils` (linha 3).
   Struct `private struct <WaitUntilSceneUnloadedAsync>d__9 : IAsyncStateMachine` (declaração linha 119); campos (linhas 121-125):
   - line 121: `<>1__state` (`int`)
   - line 122: `<>t__builder` (`AsyncTaskMethodBuilder<String>`)
   - line 123: `sceneNames` (`String[]`)
   - line 124: `<sceneNamesString>5__2` (`string`)
   - line 125: `<>u__1` (`TaskAwaiter<Boolean>`)
   Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 127), `SetStateMachine` com `[DebuggerHidden]` (linha 130).
   Função de início (lines 180-181): `[AsyncStateMachine(typeof(<WaitUntilSceneUnloadedAsync>d__9))] public static Task<String> WaitUntilSceneUnloadedAsync(String[] sceneNames)` — corpo vazio no Cpp2IL; a função de início sozinha NÃO
   certifica a coroutine. Nenhuma menção a `StartCoroutine`/`StopCoroutine` no arquivo do dono (grep: 0 ocorrências) — nada mostra como,
   ou se, a máquina é acionada. O que o .cs NÃO mostra: nenhum byte de MoveNext, nenhum valor de estado, nenhuma ordem de yield,
   nenhum comportamento de término/erro/cancelamento, nenhum byte de factory/ctor, nenhum caller visível neste arquivo.
6. **Checagem central (dependência oculta)** — (a) callees nomeados: nenhum fora de QA/UnityEngine/System. (b) nenhum driver de código de jogo observado; drivers observados são só QA-internos. (c) tipos compartilhados: só engine/QA. (d) o motivo de exclusão registrado bate com bytes + .cs; a prova fecha.
7. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json` (SHA `c1c36dfa…`, 4.567.858 bytes): estado `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies." Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim: método, janela, status, contagens | `out/recon/t026-flow-census/0200140c.json` | `9e4fea59…` |
| .bin da janela, desassembly capstone | `out/recon/t026-flow-census/0200140c.bin` | `b9a6c69d…` |
| Classe/máquina/função de início, linhas; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAGameUtils.cs` | `d013cdbd…` |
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
- **U7** — Global coverage — no claim about the other T026 children, the 458 events or the 1147 closure candidates.

## O que falta

1. Revisão independente deste veredito antes de marcar o filho como done.
2. Para as identidades exatas dos alvos sem metadados (U2/U3): `metadata_methods.jsonl` + `global-metadata.dat` (só no PC/Drive do usuário).
3. O aceite do pai (T026) continua bloqueado por T024/T025 e pelos demais blockers; este veredito não o atende (não é um contrato de lifecycle).
