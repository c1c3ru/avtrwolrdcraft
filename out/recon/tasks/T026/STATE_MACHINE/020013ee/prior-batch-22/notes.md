# Notas — T026/STATE_MACHINE/020013ee (filho 5/5 do lote 22)

Máquina: `<TestBuildingByLevelTypeAsync_Internal>d__14`, typedef 5100,
token `0x020013ee`, dono `PWC.QA.RTA.RTALevelsTester`. Base: fila revisão
2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** A revisão da exclusão **não** fecha: o MoveNext
chama código de jogo fora do escopo QA — `PWC.CoreExtensions.
GetSceneName` (×2), `PazuCore.WindowManager.HideClickBlocker` (×2) e
`PWC.GameSceneManager.GetActiveSceneName` — e ainda invoca a máquina
do filho irmão 020013e9 (a função local `TryEnterLevelFromBuilding`),
ele próprio partial. O filho segue pending, documentado. Nenhum
contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo do slot** — `out/recon/t026-flow-census/020013ee.json`
   (SHA `b1d1f01d5937578a9778d66e0f5d32c5d662a9c4b7c7dc319cde882bab3ff4cd`,
   re-baixado da main e conferido contra a spec antes de usar):
   status `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28970, token `0x0600712b`, rid 28971,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x2206220`,
   `body_status: UNKNOWN_not_recovered_by_inventory`.
   Janela de inspeção: início `0x2206220`, parada exclusiva
   `0x2208614` (= `next_metadata_start`), 9204 bytes, SHA
   `f8e2e2e5ddf5b631968fcc01401948578759ee3baacefd777b604e4772eec42d`,
   `capped: false`, `complete_body_proven: false`.
   Fluxo: 1936 instruções alcançáveis, 2107 arestas (1897 fallthrough,
   208 taken, 1 BR, 1 RET), 414 chamadas (todas BL imediatos; 0 BLR),
   `unknown_control: []`, `exception_edges_recovered: false`.
   Suposições do censo: as mesmas 3 dos filhos anteriores.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/
   020013ee.bin` (9204 bytes, SHA `f8e2e2e5…` conferido contra o
   `inspection.sha256` do censo antes de desmontar). Capstone 5.0.7
   (AArch64, base `0x2206220`): 2301 instruções lineares; as 1936 do
   censo são todas instruções reais; 365 instruções lineares não estão
   no conjunto alcançável do censo. **414/414 chamadas do censo
   conferem (site + alvo)** — neste filho os conjuntos linear e do
   censo são **idênticos** (nenhuma chamada extra em nenhuma direção).
   0 BLR na janela. RET: 1, em `0x2207540`, contado separadamente
   (nunca como taken). Taken: 208, todos os alvos dentro da janela.
   BR: 1 (`0x220642c br x10`, alvo nulo no censo) — **resolvido
   nesta rodada, ver item 3**. Última instrução da janela:
   `0x2208610 b #0x2207358` (salto para trás) — a janela termina no
   meio do corpo. Prólogo: `0x2206220 sub sp, sp, #0x80`, mesma
   forma dos irmãos.
3. **Jump table resolvida (somente-leitura)** — a dispatch de estados
   em `0x22063fc`–`0x220642c`: `ldr w8, [x19]` (estado);
   `cmp w8, #0x16`; `b.hi #0x22066c4`; `adrp x9, #0xb56000`;
   `add x9, x9, #0x650`; `adr x10, #0x2206430`;
   `ldrb w11, [x9, x8]`; `add x10, x10, x11, lsl #2`; `br x10`.
   Tabela lida do `libil2cpp.so` do repo (cópia local mantida em
   `batch-22/020013ed/libil2cpp.so`, SHA `b63661fa…` verificado):
   vaddr `0xb56650` (file offset `0xb56650`, PT_LOAD 1 .rodata),
   23 entradas **uint8** (`ldrb` — diferente do irmão 020013ed,
   que usa uint16 com `ldrh`): `0x0`, `0x5c`, `0x44`, `0x50`,
   `0x32`, `0x6e`, `0x80`, `0x56`, `0x92`, `0x3e`, `0x8c`, `0x2c`,
   `0x38`, `0x7a`, `0x26`, `0x4a`, `0x20`, `0x62`, `0x86`, `0x9f`,
   `0x68`, `0x74`, `0x98`. Alvos (base `0x2206430` + entrada×4),
   todos instruções reais na janela, cada um começando com o `ldr`
   do awaiter cujo offset bate exatamente com o `.cs` (`<>u__1`
   em 0x88, `<>u__2` em 0x90):
   estados 0, 2, 5, 7, 8, 10, 13, 16, 17, 18, 20 → `<>u__1`
   (`ldr x8, [x19, #0x88]`); estados 1, 3, 4, 6, 9, 11, 12, 14, 15,
   19, 21, 22 → `<>u__2` (`ldr x8, [x19, #0x90]`). Detalhe no
   `result.json` (`jump_table_resolved.state_targets`, conferido
   programa contra programa após a escrita).
   A tabela começa em `0xb56650`, exatamente 14 bytes depois da
   tabela uint16 de 7 entradas do irmão 020013ed (`0xb56642` + 14)
   — layout adjacente consistente em `.rodata`.
   **Gap do censo**: nenhuma das 23 entradas está no conjunto
   alcançável do censo — o grafo não seguiu a aresta BR (alvo nulo),
   então as entradas de resume (e o que segue delas) faltam nas
   1936 instruções alcançáveis. A resolução da tabela documenta a
   forma do despacho, não o comportamento por estado.
4. **As chamadas de código de jogo (checagem central, item a)** —
   todas com alvo de metadados no censo e confirmadas na desassembly:
   - sites `0x220675c` e `0x2206898`, `bl #0x206a798` →
     `PWC.CoreExtensions.GetSceneName` (×2; token `0x0600561e`,
     def idx 22045, file_offset `0x2066798`);
   - sites `0x220759c` e `0x2207b1c`, `bl #0x1cb12f8` →
     `PazuCore.WindowManager.HideClickBlocker` (×2; token
     `0x060010f5`, def idx 4340, file_offset `0x1cad2f8`);
   - site `0x2207770`, `bl #0x2072c64` →
     `PWC.GameSceneManager.GetActiveSceneName` (token `0x06005705`,
     def idx 22276, file_offset `0x206ec64`).
   Outras chamadas com alvo de metadados (103 entradas no total):
   `<>c__DisplayClass14_0.<TestBuildingByLevelTypeAsync_Internal>
   g__TryEnterLevelFromBuilding|0` (sites `0x22068b4` e `0x22077d8`
   → `0x2201950` — a função local cuja máquina é o filho irmão
   020013e9; **duas** chamadas — isto fecha o U6 do filho 1: a
   função local É invocada a partir desta máquina),
   `TestSwitcherFlowAsync_Internal` (site `0x2207624` →
   `0x22014a4` — outra máquina T026),
   `RTAManager.IsActive`/`IsTesting`/`IsStopped`/`IsPaused`,
   `RTAGameUtils` (9), `RTAScreenCapturer.SaveScreenCaptureAsync`
   (7), `RTALogger` ctor/`Stop`, `RTATaskCoroutineBridge.
   WaitEndOfFrame`/`WaitNextFrame`, `Task.GetAwaiter`/
   `TaskAwaiter.get_IsCompleted`/`GetResult`, `System.String`
   (23), `UnityEngine.Debug` (10), `UnityEngine.Object.op_Equality`.
5. **file_offset** — delta medido nos alvos de metadados do
   **próprio filho**: todos `0x4000`, confirmado de forma
   independente pelos program headers ELF do `libil2cpp.so`
   (segmento de texto: vaddr `0x1914d6c`, offset `0x1910d6c`,
   delta `0x4000`). `methods.move`: vaddr `0x2206220` →
   file_offset `0x2202220`. Em `calls[]`: file_offset verbatim do
   censo onde há alvo de metadados; nos demais, derivado com o delta
   medido do próprio filho.
6. **.cs do dono** — mesmo arquivo dos filhos 1–4
   (`RTALevelsTester.cs`, 281 linhas, SHA `0fc85464…`
   re-verificado): máquina `private struct
   <TestBuildingByLevelTypeAsync_Internal>d__14 :
   IAsyncStateMachine` (linhas 143–170). Campos (linhas 145–163):
   `<>1__state` (`int`, 0x0), `<>t__builder`
   (`AsyncTaskMethodBuilder<List`1<String>>`, 0x8), `buildingType`
   (`Type`, 0x20), `levelType` (`LevelType`, 0x28),
   `parentDirectory` (`string`, 0x30), `worldName` (`string`,
   0x38), `<>8__1` (`<>c__DisplayClass14_0`, 0x40),
   `runWithSwitchers` (`bool`, 0x48), `<errors>5__2`
   (`List<String>`, 0x50), `<filesName>5__3` (`string`, 0x58),
   `<directory>5__4` (`string`, 0x60), `<logger>5__5`
   (`RTALogger`, 0x68), `<clickBuildErrorMessage>5__6`
   (`string`, 0x70), `<sceneLoadError>5__7` (`string`, 0x78),
   `<error>5__8` (`string`, 0x80), `<>u__1` (`TaskAwaiter`,
   0x88), `<>u__2` (`TaskAwaiter<String>`, 0x90),
   `<switchers>5__9` (`LevelLevelSwitcher[]`, 0x98), `<i>5__10`
   (`int`, 0xA0). Os offsets 0x88/0x90 batem exatamente com os
   `ldr` das entradas da jump table. O campo `<>8__1` (0x40) é a
   display class que contém a máquina do filho 020013e9. Métodos
   com corpo vazio no Cpp2IL: `MoveNext()` (linha 165),
   `SetStateMachine` (linha 168, `[DebuggerHidden]`). Função de
   início (linhas 268–269):
   `[AsyncStateMachine(typeof(<TestBuildingByLevelTypeAsync_
   Internal>d__14))]` `private static Task<List`1<String>>
   TestBuildingByLevelTypeAsync_Internal(LevelType levelType, Type
   buildingType, string worldName, string parentDirectory, bool
   runWithSwitchers) { }` — entrada privada; **nenhum chamador
   visível neste arquivo**. A função de início sozinha NÃO certifica
   a execução async. **Nenhuma menção a `StartCoroutine`**
   (grep: 0) e **nenhuma menção a `GetSceneName`,
   `HideClickBlocker` ou `GetActiveSceneName`** (grep: 0) — as
   chamadas de jogo só são visíveis nos bytes nativos.
7. **Fila (rev 2210)** — registro do filho em
   `batch-20-24/tasks_main.json` (SHA `c1c36dfa…`): estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason` idêntico ao dos filhos 1–4. Lido
   apenas; não modificado.
8. **Entradas externas** — mesmas verificações HEAD de 2026-12-12:
   `il2cpp_in/libil2cpp.so` → 200; `out/recon/il2cpp/libil2cpp.so`,
   `global-metadata.dat`, `metadata_methods.jsonl` → 404. O
   `libil2cpp.so` do repo **não** foi baixado de novo neste filho —
   foi lido da cópia local já verificada em `020013ed/libil2cpp.so`
   para a jump table.

## A exclusão de escopo registrada — por que NÃO PROVEN

A fila registra a disposição `excluded_reimplementation_scope_only`
com o motivo "Existing explicit QA/automation/lobby exclusion; retain
inventory and review dependencies", e o censo concorda. A máquina de
fato vive no namespace QA (`PWC.QA.RTA`) e é o driver por prédio do
teste. **Mas** o MoveNext medido lê nomes de cenas do jogo
(`PWC.CoreExtensions.GetSceneName` ×2), desliga o bloqueador de
clique do jogo (`PazuCore.WindowManager.HideClickBlocker` ×2) e
consulta a cena ativa do jogo (`PWC.GameSceneManager.
GetActiveSceneName`): a reimplementação precisaria desses contratos
de jogo. Além disso ela invoca a máquina do irmão 020013e9 (partial)
e outra máquina T026. A checagem central (a) não fecha. A exclusão
está documentada, não verificada, e o veredito é **partial** — o
filho segue pending. A jump table resolvida (23 estados) fortalece o
registro, mas não muda o veredito.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U9)

- **U1** — dependências exigidas ocultas: `GetSceneName` (×2),
  `HideClickBlocker` (×2), `GameSceneManager.GetActiveSceneName`
  (jogo).
- **U2** — dependências T022/T023/T024/T025.
- **U3** — corpo completo de MoveNext: janela termina no meio do
  corpo (`0x2208614`); 365 instruções lineares fora do conjunto
  alcançável do censo, incluindo as 23 entradas de resume.
- **U4** — comportamento por estado após cada entrada de resume
  (despacho resolvido; blocos de handler não analisados).
- **U5** — arestas de exceção (`exception_edges_recovered: false`).
- **U6** — entrada/factory: nenhum chamador desta entrada privada
  visível neste arquivo; a direção inversa está medida (esta
  máquina chama o filho 020013e9 duas vezes); função de início
  sozinha não certifica.
- **U7** — identidade dos BL sem alvo de metadados. Resolve com
  `metadata_methods.jsonl` (404 on main). O BR foi resolvido; não
  há BLR nesta janela.
- **U8** — fronteira QA/jogo: driver QA por prédio que lê e aciona
  estado de cena/UI do jogo e depende de um irmão partial —
  fronteira não limpa.
- **U9** — cobertura global: este registro cobre exatamente 1 das
  449 máquinas.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: mesma dos filhos
   1–4 (caminho antigo 404, mas o `.so` está em `il2cpp_in/`).
   Neste filho o arquivo do repo **foi lido** (cópia de 020013ed)
   para a jump table.
2. **Spec `flow_census.bytes` 9204**: contagem da janela de
   inspeção, não do arquivo JSON do censo.
3. **Gap do censo — conjunto alcançável**: o grafo não seguiu a
   aresta BR (`0x220642c`, alvo nulo), então nenhuma das 23 entradas
   de resume resolvidas está no conjunto alcançável. Gap documentado,
   não erro de leitura. Diferente dos irmãos, aqui os conjuntos de
   chamadas linear e do censo são idênticos (414/414).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o filho
  segue pending.
- O aceite do pai **não** está atendido: este registro documenta a
  falha medida da revisão de exclusão, não certifica lifecycle.
- Os fatos decisivos: `GetSceneName` (`0x220675c`, `0x2206898`),
  `HideClickBlocker` (`0x220759c`, `0x2207b1c`) e
  `GetActiveSceneName` (`0x2207770`), todos com alvo de metadados
  no censo + desassembly independente — qualquer leitura futura que
  trate a exclusão como verificada contradiz os bytes medidos aqui.
- Efeito colateral para o filho 020013e9: este registro prova que a
  função local `TryEnterLevelFromBuilding` é invocada a partir
  desta máquina (sites `0x22068b4` e `0x22077d8` → `0x2201950`) —
  o U6 do filho 1 está parcialmente respondido na direção
  chamador→chamado, mas o filho 1 continua partial pelo seu próprio
  U1 (`SaveBuildingData`).
