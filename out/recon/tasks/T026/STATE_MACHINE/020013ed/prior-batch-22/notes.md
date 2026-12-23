# Notas — T026/STATE_MACHINE/020013ed (filho 4/5 do lote 22)

Máquina: `<StartTestAsync>d__12`, typedef 5099, token `0x020013ed`,
dono `PWC.QA.RTA.RTALevelsTester`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** A revisão da exclusão **não** fecha: o MoveNext
chama código de jogo fora do escopo QA — `PazuCore.WindowManager.
HideClickBlocker` (×2) e `PWC.UGC.UGCManager.ToggleEditMode` — e
ainda aguarda o filho irmão 020013ec (`GetAllLevelsToTestAsync`),
ele próprio partial, e outra máquina T026
(`TestWorldByNameAndGetErrorsAsync_Internal`). O filho segue pending,
documentado. Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo do slot** — `out/recon/t026-flow-census/020013ed.json`
   (SHA `6d600bc57b1de1d034f45a5d0cc14e70c359ce76021bf977c4b0ebc6fc9e4da0`,
   re-baixado da main e conferido contra a spec antes de usar):
   status `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28968, token `0x06007129`, rid 28969,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x220457c`,
   `body_status: UNKNOWN_not_recovered_by_inventory`.
   Janela de inspeção: início `0x220457c`, parada exclusiva
   `0x22061a4` (= `next_metadata_start`), 7208 bytes, SHA
   `564483869398e8b5cbf4fbb08687ac182e7383d040044bf40b3ea94f084c7d29`,
   `capped: false`, `complete_body_proven: false`.
   Fluxo: 1587 instruções alcançáveis, 1706 arestas (1559 fallthrough,
   145 taken, 1 BR, 1 RET), 324 chamadas (todas BL imediatos; 0 BLR),
   `unknown_control: []`, `exception_edges_recovered: false`.
   Suposições do censo: as mesmas 3 dos filhos anteriores.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/
   020013ed.bin` (7208 bytes, SHA `56448386…` conferido contra o
   `inspection.sha256` do censo antes de desmontar). Capstone 5.0.7
   (AArch64, base `0x220457c`): 1802 instruções lineares; as 1587 do
   censo são todas instruções reais; 215 instruções lineares não estão
   no conjunto alcançável do censo. **324/324 chamadas do censo
   conferem (site + alvo)**; 0 BLR na janela. A varredura linear tem
   331 BL: os 7 extras (sites `0x2205854`, `0x220585c`,
   `0x2205d88`, `0x2205d90`, `0x2205db8`, `0x22060d4`,
   `0x2206180`) estão todos nas faixas não alcançáveis — instruções
   reais fora do fluxo alcançável, registradas, não usadas como
   evidência. RET: 1, em `0x2205fd0`, contado separadamente (nunca
   como taken). Taken: 145, todos os alvos dentro da janela. BR: 1
   (`0x2204994 br x9`, alvo nulo no censo) — **resolvido nesta
   rodada, ver item 3**. Última instrução da janela: `0x22061a0
   b #0x2205dc0` (salto para trás) — a janela termina no meio do
   corpo. Prólogo: `0x220457c sub sp, sp, #0x110`, mesma forma dos
   irmãos.
3. **Jump table resolvida (somente-leitura)** — a dispatch de estados
   em `0x2204974`–`0x2204994`: `ldr w11, [x19]` (estado);
   `cmp w11, #6`; `b.hi #0x2204ea4`; `adrp x8, #0xb56000`;
   `add x8, x8, #0x642`; `adr x9, #0x2204998`;
   `ldrh w10, [x8, x11, lsl #1]`; `add x9, x9, x10, lsl #2`;
   `br x9`. `libil2cpp.so` baixado da main (`il2cpp_in/`,
   74.680.624 bytes, SHA `b63661fa…` verificado antes do uso,
   somente-leitura, nenhum código executado): tabela em vaddr
   `0xb56642` (file offset `0xb56642`, PT_LOAD 1 .rodata), 7
   uint16: `0x0`, `0x157`, `0x3b`, `0xa7`, `0x35`, `0x163`,
   `0x16b`. Alvos (base `0x2204998` + entrada×4), todos instruções
   reais na janela, cada um começando com o `ldr` do awaiter cujo
   offset bate exatamente com o `.cs`:
   - estado 0 → `0x2204998`, `ldr x8, [x19, #0x60]` (`<>u__1`);
   - estado 1 → `0x2204ef4`, `ldr x8, [x19, #0x68]` (`<>u__2`);
   - estado 2 → `0x2204a84`, `ldr x8, [x19, #0x60]` (`<>u__1`);
   - estado 3 → `0x2204c34`, `ldr x8, [x19, #0x70]` (`<>u__3`);
   - estado 4 → `0x2204a6c`, `ldr x8, [x19, #0x60]` (`<>u__1`);
   - estado 5 → `0x2204f24`, `ldr x8, [x19, #0x78]` (`<>u__4`);
   - estado 6 → `0x2204f44`, `ldr x8, [x19, #0x90]` (`<>u__5`).
   **Gap do censo**: nenhum dos 7 alvos está no conjunto alcançável
   do censo — o grafo não seguiu a aresta BR (alvo nulo), então as
   entradas de resume (e o que segue delas) faltam nas 1587
   instruções alcançáveis. A resolução da tabela documenta a forma
   do despacho, não o comportamento por estado.
   (Nota de método: a primeira leitura da tabela usou um endereço
   errado por erro de aritmética manual no `adrp`; a leitura correta
   — página `0xb56000`, tabela `0xb56642` — foi confirmada pelos
   7 alvos caírem em `ldr` dos awaiters exatos do `.cs`. A leitura
   errada foi descartada e não aparece nos registros.)
4. **As chamadas de código de jogo (checagem central, item a)** —
   todas com alvo de metadados no censo e confirmadas na desassembly:
   - sites `0x2204ee8` e `0x2205294`, `bl #0x1cb12f8` →
     `PazuCore.WindowManager.HideClickBlocker` (×2; token
     `0x060010f5`, def idx 4340, file_offset `0x1cad2f8`);
   - site `0x2204d88`, `bl #0x209a8f8` →
     `PWC.UGC.UGCManager.ToggleEditMode` (token `0x06005b0c`,
     def idx 23307, file_offset `0x20968f8`).
   Outras chamadas com alvo de metadados (68 entradas no total):
   `RTAManager.IsActive`/`IsTesting`/`IsStopped`/`IsPaused`/
   `GetDirectoryPath`, `RTAGameUtils.ResetWorld`/
   `GetAllWorldTypesSceneNames`/`IsSceneLoaded`/
   `GetCurrentWorldSceneName`/`LoadSceneAsync`,
   `RTALogger` ctor/`Stop`, `RTATaskCoroutineBridge.WaitEndOfFrame`,
   `RTAScreenCapturer.SaveScreenCaptureAsync`, `RTAErrorData` ctor,
   `RTALevelsTester.GetAllLevelsToTestAsync` (site `0x2204fa0` →
   `0x21fdecc` — irmão 020013ec, partial),
   `TestWorldByNameAndGetErrorsAsync_Internal` (site `0x2205674` →
   `0x2201208` — outra máquina T026), `DictionaryToList`,
   `StartTestAsync` (site `0x22049e4` → `0x22010f4` — auto-entrada:
   o MoveNext chama o wrapper de entrada do próprio método; motivo
   não provado), `System.IO.Directory.Exists`/`Delete` (o teste
   apaga diretórios — site `0x2204b18`), `Stopwatch` ctor/`Start`/
   `Stop`/`get_Elapsed`, `Task.GetAwaiter`/`TaskAwaiter.get_IsCompleted`/
   `GetResult`, `System.String`/`Enum`/`TimeSpan`, `UnityEngine.
   Debug.Log`/`LogError`, `SceneManager.GetActiveScene`,
   `Scene.get_name`, `Object.op_Equality`/`op_Inequality`.
5. **file_offset** — delta medido nos alvos de metadados do
   **próprio filho**: todos `0x4000`, confirmado de forma
   independente pelos program headers ELF do `libil2cpp.so`
   (segmento de texto: vaddr `0x1914d6c`, offset `0x1910d6c`,
   delta `0x4000`). `methods.move`: vaddr `0x220457c` →
   file_offset `0x220057c`. Em `calls[]`: file_offset verbatim do
   censo onde há alvo de metadados; nos demais, derivado com o delta
   medido do próprio filho.
6. **.cs do dono** — mesmo arquivo dos filhos 1–3
   (`RTALevelsTester.cs`, 281 linhas, SHA `0fc85464…`
   re-verificado): máquina `private struct <StartTestAsync>d__12 :
   IAsyncStateMachine` (linhas 115–140). Campos (linhas 117–133):
   `<>1__state` (`int`, 0x0), `<>t__builder`
   (`AsyncTaskMethodBuilder<List`1<RTAErrorData>>`, 0x8),
   `levelsToTest` (`Dictionary<...>`, 0x20), `runWithSwitchers`
   (`bool`, 0x28), `<stopWatch>5__2` (`Stopwatch`, 0x30),
   `<name>5__3` (`string`, 0x38), `<directory>5__4` (`string`,
   0x40), `<logger>5__5` (`RTALogger`, 0x48),
   `<levelsToTestList>5__6` (`List<LevelType>`, 0x50),
   `<failedWorldNameWithErrors>5__7` (`List<RTAErrorData>`, 0x58),
   `<>u__1` (`TaskAwaiter`, 0x60), `<>u__2`
   (`TaskAwaiter<List`1<RTAErrorData>>`, 0x68), `<>u__3`
   (`TaskAwaiter<String>`, 0x70), `<>u__4`
   (`TaskAwaiter<Dictionary`2<...>>`, 0x78), `<i>5__8` (`int`,
   0x80), `<worldName>5__9` (`string`, 0x88), `<>u__5`
   (`TaskAwaiter<List`1<String>>`, 0x90). Os offsets 0x60/0x68/
   0x70/0x78/0x90 batem exatamente com os `ldr` das entradas da
   jump table. Métodos com corpo vazio no Cpp2IL: `MoveNext()`
   (linha 135), `SetStateMachine` (linha 138, `[DebuggerHidden]`).
   Função de início (linhas 265–266):
   `[AsyncStateMachine(typeof(<StartTestAsync>d__12))]`
   `public static Task<List`1<RTAErrorData>> StartTestAsync(
   Dictionary<LevelWorldType, List`1<LevelType>> levelsToTest =
   null, bool runWithSwitchers = true) { }` — entrada pública com
   defaults; **nenhum chamador visível neste arquivo**. A função de
   início sozinha NÃO certifica a execução async.
   **Nenhuma menção a `StartCoroutine`** (grep: 0) e **nenhuma
   menção a `HideClickBlocker` ou `ToggleEditMode`** (grep: 0) — as
   chamadas de jogo só são visíveis nos bytes nativos.
7. **Fila (rev 2210)** — registro do filho em
   `batch-20-24/tasks_main.json` (SHA `c1c36dfa…`): estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason` idêntico ao dos filhos 1–3. Lido
   apenas; não modificado.
8. **Entradas externas** — mesmas verificações HEAD de 2026-12-12:
   `il2cpp_in/libil2cpp.so` → 200; `out/recon/il2cpp/libil2cpp.so`,
   `global-metadata.dat`, `metadata_methods.jsonl` → 404. Neste
   filho o `libil2cpp.so` do repo **foi** baixado (somente-leitura)
   e usado para a jump table e a confirmação do delta ELF.

## A exclusão de escopo registrada — por que NÃO PROVEN

A fila registra a disposição `excluded_reimplementation_scope_only`
com o motivo "Existing explicit QA/automation/lobby exclusion; retain
inventory and review dependencies", e o censo concorda. A máquina de
fato vive no namespace QA (`PWC.QA.RTA`) e é o driver de nível mais
alto do teste. **Mas** o MoveNext medido desliga o bloqueador de
clique do jogo (`PazuCore.WindowManager.HideClickBlocker` ×2) e
alterna o modo de edição UGC do jogo (`PWC.UGC.UGCManager.
ToggleEditMode`): a reimplementação precisaria desses contratos de
jogo. Além disso ela aguarda o irmão 020013ec (partial) e outra
máquina T026. A checagem central (a) não fecha. A exclusão está
documentada, não verificada, e o veredito é **partial** — o filho
segue pending. A jump table resolvida fortalece o registro (despacho
de 7 estados com awaiters), mas não muda o veredito.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U9)

- **U1** — dependências exigidas ocultas: `HideClickBlocker` (×2)
  e `UGCManager.ToggleEditMode` (jogo).
- **U2** — dependências T022/T023/T024/T025.
- **U3** — corpo completo de MoveNext: janela termina no meio do
  corpo (`0x22061a4`); 215 instruções lineares fora do conjunto
  alcançável do censo, incluindo as 7 entradas de resume.
- **U4** — comportamento por estado após cada entrada de resume
  (despacho resolvido; blocos de handler não analisados).
- **U5** — arestas de exceção (`exception_edges_recovered: false`).
- **U6** — entrada/factory: nenhum chamador da entrada pública
  visível neste arquivo; auto-entrada em `0x22049e4` sem motivo
  provado; função de início sozinha não certifica.
- **U7** — identidade dos BL sem alvo de metadados. Resolve com
  `metadata_methods.jsonl` (404 on main). O BR foi resolvido; não
  há BLR nesta janela.
- **U8** — fronteira QA/jogo: driver de teste QA que muta UI de jogo,
  modo UGC e filesystem, e depende de irmãos partial — fronteira
  não limpa.
- **U9** — cobertura global: este registro cobre exatamente 1 das
  449 máquinas.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: mesma dos filhos
   1–3 (caminho antigo 404, mas o `.so` está em `il2cpp_in/`).
   Neste filho o arquivo do repo **foi usado**.
2. **Spec `flow_census.bytes` 7208**: contagem da janela de
   inspeção, não do arquivo JSON do censo.
3. **Varredura linear 331 BL vs 324 do censo**: não é contradição
   — os 7 extras estão nas faixas lineares que o grafo do censo não
   alcança. Todas as 324 chamadas do censo conferem.
4. **Gap do censo — conjunto alcançável**: o grafo não seguiu a
   aresta BR (`0x2204994`, alvo nulo), então nenhuma das 7 entradas
   de resume resolvidas está no conjunto alcançável. Gap documentado,
   não erro de leitura.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o filho
  segue pending.
- O aceite do pai **não** está atendido: este registro documenta a
  falha medida da revisão de exclusão, não certifica lifecycle.
- Os fatos decisivos: `HideClickBlocker` (`0x2204ee8`,
  `0x2205294`) e `ToggleEditMode` (`0x2204d88`), todos com alvo de
  metadados no censo + desassembly independente — qualquer leitura
  futura que trate a exclusão como verificada contradiz os bytes
  medidos aqui.
