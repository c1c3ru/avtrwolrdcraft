# Notas — T026/STATE_MACHINE/020013f6 (filho 1/5 do lote 23)

Máquina: `<StartTestsAsync>d__12`, typedef 5108, token `0x020013f6`,
dono `PWC.QA.RTA.RTAManager`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** A exclusão registrada é consistente com o que os
bytes e o `.cs` mostram (driver de testes de QA; callees nomeados só em
QA/framework), mas a prova de que ela não esconde nenhuma dependência
exigida **não fecha**: 20 dos 31 call sites não têm alvo de metadados e
não podem ser identificados sem `metadata_methods.jsonl`; nenhum chamador
de `StartTestsAsync` é visível; e os campos da máquina carregam tipos de
dados do jogo (`Item`, `LevelWorldType`, `LevelType`). Pela regra da
tarefa, qualquer checagem central que não fecha torna
`hidden_dependency_proof = NOT PROVEN` e o veredito partial. O filho
segue pending, documentado. Nenhum contrato semântico de lifecycle foi
fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `census_020013f6.json` (37.372 bytes em disco, SHA
   `abb2de7bbd93557d6f9c1dfde8882a9f577daa5d0685a67da811b8bce504c131`,
   confere com a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método
   MoveNext: `method_definition_index` 28995, token `0x06007144`, rid
   28996, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x2223c68`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x2223c68`, exclusive stop `0x2223ef4`, 652 bytes, SHA
   `31f63ee4076ac26b6409d4736974e84157a075ea57e44994a715a38204a85c26`,
   `next_metadata_start: 0x2223ef4`, capped false,
   `complete_body_proven: false`. 153 instruções alcançáveis,
   `exception_edges_recovered: false`, `unknown_control: []`.
   (O campo `bytes: 652` da spec é o tamanho da janela de inspeção, não
   o tamanho do arquivo JSON — ver Divergências.)
2. **Bin + desassembly independente** — `census_020013f6.bin` (652 bytes,
   SHA confere com `inspection.sha256`). Varredura linear com capstone
   5.0.7 a partir de `0x2223c68`: 163 instruções, 0 gaps; última
   instrução `bl #0x1914dc0` em `0x2223ef0`. Contagem estrita de arestas
   do censo, conferida: fallthrough 149, taken 18, RET 1 (site
   `0x2223e1c`; RET nomeado separadamente, nunca contado como taken),
   total 168. Todos os 31 sites BL do censo foram confirmados como
   instruções BL nos endereços citados; a lista de chamadas do censo
   bate exatamente com a varredura.
3. **Forma do fluxo** (fatos, sem semântica de estados): prólogo em
   `0x2223c68` com guardas de inicialização estática por byte; leitura do
   campo de estado em `[x19]` (offset `0x0`) com `cbz` para o caminho de
   resume em `0x2223dcc`; gate `IsActive` (BL `0x2220cb4`) com `tbz`
   para o caminho de conclusão em `0x2223dec`; sequência
   `GetDirectoryPath` + `Directory.Exists`/`Delete` (`0x2223d30`–
   `0x2223d4c`); chamada a `PerformTests_Internal` (`0x2223d60`) cuja
   Task é aguardada via `GetAwaiter`/`get_IsCompleted`/`GetResult`
   (`0x2223d6c`–`0x2223de8`), com o awaiter guardado em `[x19, #0x40]`;
   conclusão via `AsyncTaskMethodBuilder.SetResult` (`0x2223e0c`) e RET
   em `0x2223e1c`; caminho de exceção a partir de `0x2223e50`
   (`SetException` em `0x2223eb8`, BLs finais em `0x2223eec`/`0x2223ef0`
   sem retorno dentro da janela). Nenhum valor de estado, yield ou
   transição é afirmado: o próprio censo assume que "State
   dispatch/yield/field semantics have not been recovered".
4. **Jump table** — 12 entradas em `0x2223e24`–`0x2223e4c`, todas
   decodificando como `b #0x2223e50`. Não há `br`/`blr` na janela; a
   tabela é alcançada por fallthrough após o BL em `0x2223e20`; como um
   índice seleciona uma entrada **não foi recuperado**. O censo exclui
   corretamente `0x2223e28`–`0x2223e4c` das instruções alcançáveis (são
   dados, não instruções). A tabela não precisou do `libil2cpp.so`.
5. **file_offset** — delta `0x4000` re-derivado dos próprios
   `metadata_targets` do censo deste filho: 11 de 11 dão
   vaddr − file_offset = `0x4000` (`IsActive`, `GetDirectoryPath` ×2,
   `Directory.Exists`, `Directory.Delete`, `PerformTests_Internal`,
   `Task.GetAwaiter`, `TaskAwaiter.get_IsCompleted`, `TaskAwaiter.GetResult`,
   `AsyncTaskMethodBuilder.SetResult`, `AsyncTaskMethodBuilder.SetException`).
   MoveNext: vaddr `0x2223c68` → file_offset `0x221fc68`. Os file_offsets
   dos calls sem alvo de metadados foram derivados como vaddr − `0x4000`
   e estão marcados como derivados no `result.json`.
6. **Chamadas nomeadas (11 sites)** — `RTAManager.IsActive`,
   `RTAManager.GetDirectoryPath` (×2), `System.IO.Directory.Exists`,
   `System.IO.Directory.Delete`, `RTAManager.PerformTests_Internal`,
   `Task.GetAwaiter`, `TaskAwaiter.get_IsCompleted`, `TaskAwaiter.GetResult`,
   `AsyncTaskMethodBuilder.SetResult`, `AsyncTaskMethodBuilder.SetException`.
   Nenhuma fora de QA/framework.
7. **Chamadas sem nome (20 sites, 13 alvos distintos)** —
   `0x1b886e8`, `0x1b88694`, `0x1b8885c`, `0x1b88980`, `0x1b886fc`,
   `0x1b88dac`, `0x24d1340`, `0x3f939e0`, `0x3f939f0`, `0x3f93aa0`,
   `0x3f93ab0`, `0x1c4d150`, `0x1914dc0`. Padrões de call-site são
   compatíveis com helpers de runtime IL2CPP (ex.: `adrp`+`ldr` de um
   ponteiro de classe imediatamente antes do BL `0x1b886e8`; checagem de
   nulo antes do BL `0x1b8885c`; BLs `0x3f93xxx` no caminho de exceção,
   perto do endereço de registro de código `0x3f9a2d0`), mas isso é
   observação de padrão, **não identificação**. Ver U1.
8. **Checagem transitiva** — o callee direto `PerformTests_Internal`
   (filho irmão 020013f5; censo `xref_020013f5.json`, SHA
   `37c6ee769afca35c1f94bfb470b718c836ece1bc16332719a405856750194988`,
   confere com a spec do lote 23): 973 instruções alcançáveis, 185
   chamadas, 41 sites nomeados — todos em `PWC.QA.RTA` (RTALevelsTester,
   RTAStoreTester, RTALogger, RTAManager), `System`/`mscorlib`
   (Stopwatch, String, TimeSpan) e `UnityEngine.Debug`. Nenhum callee
   nomeado fora de QA/framework. Porém 144 dos 185 sites do irmão também
   não têm alvo de metadados (mesmas faixas de endereço) — o gap é
   sistemático, não específico deste filho.
9. **Owner .cs — EXISTE e foi lido** — `RTAManager.cs` (3.509 bytes, 104
   linhas, SHA
   `5f2db9b8b47c12ca30f8e37e68fd1cf13668c7947e0c6383d4953d76fb119fcc`):
   - Namespace `PWC.QA.RTA` (linha 1); `public static class RTAManager`
     (linha 3).
   - Struct `private struct <StartTestsAsync>d__12 : IAsyncStateMachine`
     (linhas 44–61). Campos: `<>1__state` int @0x0 (46),
     `<>t__builder` AsyncTaskMethodBuilder @0x8 (47), `testStore` bool
     @0x20 (48), `testLevels` bool @0x21 (49),
     `items` List<ValueTuple`2<Int32, Item>> @0x28 (51),
     `levelsToTest` Dictionary<LevelWorldType, List`1<LevelType>> @0x30
     (52), `runWithSwitchers` bool @0x38 (53),
     `<>u__1` TaskAwaiter @0x40 (54). Os offsets batem com o desassembly
     (estado em `[x19]` offset 0x0; awaiter guardado em `[x19, #0x40]`).
   - `MoveNext()` vazio (linha 56); `SetStateMachine` com
     `[DebuggerHidden]` (linhas 58–59).
   - Função de início `StartTestsAsync(...)` com
     `[AsyncStateMachine(typeof(<StartTestsAsync>d__12))]` (linhas
     92–93), corpo vazio no Cpp2IL. **A função de início sozinha NÃO
     certifica o driver da Task.**
   - Vizinhos citados: `GetDirectoryPath()` (74), `IsActive()` (79),
     `PerformTests_Internal(...)` (89–90).
   - **Tipos de jogo compartilhados nos campos**: `Item` (linha 51),
     `LevelWorldType` e `LevelType` (linha 52) — ver U3.
   - **Nenhuma menção a `StartCoroutine` no arquivo** (grep: 0). Esta é
     uma máquina de Task assíncrona, não uma coroutine Unity — nenhum
     `StartCoroutine` é esperado; o driver é quem aguarda a Task
     retornada, e ele não foi identificado (ver U2).
10. **Busca de chamador** — outros 6 arquivos `.cs` do diretório RTA
    baixados (`RTAPanelUIHandler`, `RTAMonoBehaviour`,
    `RTACoroutineRunner`, `RTATaskCoroutineBridge`, `RTATasksUtils`,
    `RTAPanelAllTestsSettingsPageUI`): nenhum contém chamada a
    `StartTestsAsync` e nenhum menciona `StartCoroutine` (grep: 0).
    `RTAPanelUIHandler.StartTests()` (linha 110) é um candidato por nome
    a ponto de entrada do painel de QA, mas o corpo é vazio no Cpp2IL —
    a chamada **não** é visível e **não** é afirmada. Corpos vazios no
    Cpp2IL escondem todos os call sites; a ausência no texto `.cs` não
    prova ausência de chamador.
11. **Fila (rev 2210)** — registro do filho em `tasks_main.json` (SHA
    `c1c36dfa…`, confere com a base): estado `pending`, dependências
    `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
    `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
    retain inventory and review dependencies." Lido apenas; não
    modificado. T022, T023, T024 e T025 estão todos `pending` na fila.
12. **Inputs externos** — `out/recon/il2cpp/libil2cpp.so`: 404 (confirmado);
    `out/recon/il2cpp/global-metadata.dat`: 404 (confirmado);
    `out/recon/il2cpp/metadata_methods.jsonl`: 404 (confirmado).
    `il2cpp_in/libil2cpp.so`: HTTP 200 (confirmado) — ver Divergências.
    O `.so` não foi baixado (74 MB) nem usado nesta rodada.

## A checagem central, item a item

- **(a) Callees alcançam código de jogo?** — Entre os nomeados: não.
  Cadeia transitiva nomeada fica em `PWC.QA.RTA` + framework. Mas 20
  dos 31 sites não têm identificação — **não fecha**.
- **(b) Acionada por código de jogo ou só pelo harness de QA?** —
  Nenhum chamador visível; candidato por nome (`RTAPanelUIHandler.StartTests()`)
  sem corpo verificável — **não fecha**.
- **(c) Tipos/campos compartilhados com sistemas de jogo?** — Sim:
  `Item`, `LevelWorldType`, `LevelType` nos campos e nas assinaturas
  (linhas 51–52, 90, 93). São tipos de dados passados como parâmetros de
  teste, não comportamento de jogo implementado pela máquina — mas a
  partilha existe e impede afirmar "nenhum contato com sistemas de jogo".
- **(d) O motivo de exclusão bate com bytes + .cs?** — Sim: driver de
  testes QA (`IsActive`, apagar diretório de saída, rodar
  `PerformTests_Internal`, aguardar Task), dono `PWC.QA.RTA.RTAManager`.

Como (a) e (b) não fecham, `hidden_dependency_proof = NOT PROVEN`.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade dos 20 call sites sem alvo (13 alvos distintos).
  Resolve com: `metadata_methods.jsonl` ou desassembly somente-leitura
  dos alvos no `libil2cpp.so` (file_offset = vaddr − `0x4000`).
- **U2** — quem chama `StartTestsAsync` / aguarda sua Task. Resolve com:
  busca de cross-references nativas ou evidência de call-site em fonte.
- **U3** — se os tipos de jogo nos campos tornam a máquina dependência
  exigida da reimplementação. Resolve com: reconciliação T024/T025 +
  decisão de escopo do pai sobre drivers de QA sobre tipos de jogo.
- **U4** — dependências T022/T023/T024/T025 (todas pending na rev 2210;
  não examinadas nesta rodada).
- **U5** — dispatch da jump table e semântica do caminho de exceção
  (`complete_body_proven: false`, `exception_edges_recovered: false`).
- **U6** — entrada/factory/ctor (corpo da função de início vazio no
  Cpp2IL; sem bytes de factory/ctor).
- **U7** — fronteira QA: se a máquina chega a rodar no build enviado,
  em que trigger, e o que acontece em parada/destruição do host.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## Divergências encontradas

1. **Spec desatualizada — `libil2cpp.so`**: a spec diz
   `out/recon/il2cpp/libil2cpp.so` 404 "not versioned; user PC/Drive
   only". O caminho `out/recon/il2cpp/` é de fato 404, mas o arquivo
   **está** versionado no main em `il2cpp_in/libil2cpp.so` (HTTP 200
   confirmado nesta rodada; BASE_NOTE: commit d59ef7f3, 74.680.624 bytes,
   SHA `b63661fa…`). SHA/tamanho não foram re-verificados aqui (arquivo
   não baixado).
2. **`bytes: 652` da spec** é o tamanho da janela de inspeção
   (`inspection.bytes`), não o tamanho do arquivo JSON (37.372 bytes).
   Sem contradição, uma vez fixado o significado do campo.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o partial aqui depende
  dela, e o aceite do pai (T026) continua bloqueado por T024/T025 e
  pelos demais blockers.
- O aceite do pai **não** está atendido por este registro: ele revê a
  exclusão (parcialmente) e mede a janela de MoveNext, não certifica
  lifecycle. Qualquer leitura futura que trate os helpers de runtime não
  identificados como "provadamente fora do jogo" contradiz a evidência
  registrada aqui.
- O gap de alvos sem metadados é sistemático (144/185 no irmão
  020013f5): sem `metadata_methods.jsonl`, nenhum filho deste lote fecha
  a checagem (a) por identificação completa — o que resolveria U1
  resolveria o mesmo gap nos demais filhos.
