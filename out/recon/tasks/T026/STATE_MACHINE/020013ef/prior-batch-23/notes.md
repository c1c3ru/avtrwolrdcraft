# Notas — T026/STATE_MACHINE/020013ef (lote 23, filho 1/5)

Máquina: `<TestSwitcherFlowAsync_Internal>d__15`, typedef 5101, token `0x020013ef`,
dono `PWC.QA.RTA.RTALevelsTester`. Base: fila revisão 2210, main HEAD `5b583264`,
filho em estado `pending`, disposição `excluded_reimplementation_scope_only`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
PR #204 (lote 3) ainda aberta, não mergeada.

**Veredito: partial — hidden_dependency_proof NOT PROVEN.** A exclusão foi revista
contra bytes + `.cs` + inventário de corotinas e é consistente com o que mostram,
mas a prova de que ela não esconde nenhuma dependência exigida não fecha: o
inventário de callees é incompleto e o subconjunto resolvido já alcança código
de jogo. Nenhum contrato semântico de lifecycle foi fabricado. Detalhe no
`result.json` (cheque central, U1–U8).

## O que foi medido (nesta rodada)

1. **Censo verbatim** — `out/recon/t026-flow-census/020013ef.json` (273.187 bytes,
   SHA `334b28efa6bbe4f368942cff6af13b49d20d26f38674e436039589a6392efcdf`,
   re-baixado da main e conferido contra a spec — bate). Status
   `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine:
   false`. Método MoveNext: `method_definition_index` 28972, token `0x0600712d`,
   rid 28973, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, `vaddr: 0x221d1c0`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção
   `0x221d1c0–0x221e770` (5.552 bytes, `capped: false`, `complete_body_proven:
   false`, `next_metadata_start: 0x221e770`). 1.209 instruções alcançáveis,
   1.300 arestas, 265 chamadas, `unknown_control: []`,
   `exception_edges_recovered: false`. Premissas do censo: todas as chamadas
   podem retornar (não classificadas); a janela é limite de inspeção, não prova
   de extensão do corpo; semântica de estados/yields/campos não recuperada.
   (O campo `bytes: 5552` da spec é o tamanho da janela de inspeção, não o do
   JSON — divergência D4, só de interpretação.)
2. **`.bin` verificado** — `out/recon/t026-flow-census/020013ef.bin` (5.552 bytes,
   SHA `9c13a3731683c2b80c74bd9c9325f248d7d2fece62fdd6c774aa6df961d09bd5` ==
   `inspection.sha256`). Byte a byte idêntico a `il2cpp_in/libil2cpp.so` no
   offset de arquivo `0x22191c0` (= vaddr − 0x4000).
3. **Desassembly independente (capstone 5.0.7)** — varredura linear do `.bin`:
   1.388 instruções lineares, 1.209 alcançáveis (0 alcançáveis fora da
   desassembly linear; 179 decodificações lineares fora do conjunto alcançável
   são palavras de dados embutidas — jump tables/constantes — e NENHUM endereço
   delas é citado como instrução neste registro). Contagem estrita, só
   endereços alcançáveis: **265 BL, 0 BLR, 1 RET (`0x221e0b8`, alcançável)**,
   108 arestas de desvio tomado (b.cond 23, b 17, tbz 9, tbnz 8, cbz 23,
   cbnz 28); RET contado separadamente, nunca como tomado. Chamadas do censo ==
   chamadas BL alcançáveis do capstone (265/265, sites + alvos). Entrada:
   `sub sp, sp, #0x60`, `str x30, [sp, #0x20]`, `stp x24, x23`, `stp x22, x21`,
   `stp x20, x19` a partir de `0x221d1c0`. Epílogo de conclusão async em
   `0x221e654` (alcançável): `mov w8, #-2` / `str w8, [x19]` (estado −2) com
   limpeza dos campos awaiter; o padrão `mov w8, #-2` aparece em `0x221e038` e
   `0x221e688` (alcançáveis). Isso é observação de forma, não semântica de
   estados/yields.
4. **Callees (49 alvos distintos, 265 chamadas)** — 22 alvos resolvidos por nome
   via `metadata_targets` do próprio censo (55 chamadas); 27 alvos sem
   resolução (210 chamadas). Resolvidos: QA — `RTAGameUtils.LoadSceneAsync`
   (x1), `RTAGameUtils.TryClickBackButtonAsync` (x1),
   `RTAGameUtils.WaitUntilScenesLoadedAsync` (x2), `RTAInput.TryClickAsync`
   (x1, alvo `0x221e770`), `RTAScreenCapturer.SaveScreenCaptureAsync` (x5);
   **código de jogo — `PWC.CoreExtensions.GetSceneName` (x1)**; framework —
   `TaskAwaiter.GetResult`/`get_IsCompleted` (x10), `Task.GetAwaiter` (x5),
   `String.Concat/Format/IsNullOrEmpty` (x14); engine — `UnityEngine.Debug.Log/
   LogError`, `Object.get_name/op_Equality`, `Scene.get_name`,
   `SceneManager.GetActiveScene` (x10). Não resolvidos: cluster de thunks
   il2cpp `0x1b88694–0x1b88dac` (175 chamadas; corpos são desvios para outros helpers),
   stubs `.plt` (5 chamadas), **alvo `0x1914dc0` (1 chamada, site alcançável
   `0x221e73c` — não decodifica como código no `.so` do repo, ver D2)** e
   13 métodos reais com prólogo padrão e tipo declarante desconhecido.
   Todos os `file_offset` resolvidos do censo mostram delta exatamente 0x4000;
   `file_offset` de MoveNext: `0x22191c0`; `calls[].file_offset` = alvo −
   0x4000 (igual ao do censo nos resolvidos; derivado pelo delta nos demais).
5. **`.cs` do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs`
   (11.284 bytes, SHA `0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8`,
   281 linhas, re-baixado da main). Namespace `PWC.QA.RTA` (linha 1), classe
   `public static class RTALevelsTester` (linha 3). Máquina `private struct
   <TestSwitcherFlowAsync_Internal>d__15 : IAsyncStateMachine` (linhas 173–195),
   campos com offsets RECUPERADOS: `<>1__state` (175, 0x0), `<>t__builder`
   `AsyncTaskMethodBuilder<String>` (176, 0x8), `originalSceneName` (177, 0x20),
   `switcherIndex` (178, 0x28), `parentDirectory` (179, 0x30), `worldName` (180,
   0x38), `<screenShotName>5__2` (181, 0x40), **`<switcher>5__3`
   `LevelLevelSwitcher` (182, 0x48)** — tipo de jogo —, `<switcherName>5__4`
   (183, 0x50), `<targetScene>5__5` (184, 0x58), `<error>5__6` (185, 0x60),
   `<>u__1` (186, 0x68), `<>u__2 TaskAwaiter<Boolean>` (187, 0x70), `<>u__3
   TaskAwaiter<String>` (188, 0x78). `MoveNext()` vazio (linha 190),
   `SetStateMachine` com `[DebuggerHidden]` (linhas 192–193). Função de início
   (linhas 271–272): `[AsyncStateMachine(typeof(<TestSwitcherFlowAsync_Internal>d__15))]`
   + `private static Task<String> TestSwitcherFlowAsync_Internal(int switcherIndex,
   string worldName, string parentDirectory, string originalSceneName) { }`.
   **0 menções a `StartCoroutine`/`StopCoroutine` no arquivo** (grep). Corpos de
   todos os métodos vazios no Cpp2IL — nenhum chamador da função de início é
   visível. A função de início sozinha NÃO certifica coroutine.
6. **Inventário de corotinas** — `out/recon/tasks/T032/coroutines.jsonl`
   (87.603 bytes, SHA `cd2f04fb27ca363c6543cba4867b63eb77d5c19df405cce37f2718d9eb4e2601`
   == input_ref da fila): entrada para esta máquina bate com o censo (vaddr
   `0x221d1c0`, 5.552 bytes), `wait_calls: ["RTAGameUtils.WaitUntilScenesLoadedAsync"]`,
   `callee_count: 6`.
7. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA `c1c36dfa…`):
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review dependencies."
   Lido apenas; não modificado.

## Cheque central (resumo; detalhe no result.json)

- **(a) Callees alcançam código de jogo? NÃO FECHA.** Resolvido: sim —
  `PWC.CoreExtensions.GetSceneName` (x1). Não resolvido: 27 alvos / 210 chamadas
  sem nome; o conjunto completo de callees não pode ser enumerado sem
  `metadata_methods.jsonl` (404). Logo "nenhum código de jogo exigido é
  alcançado" não pode ser estabelecido.
- **(b) Acionada por código de jogo ou só pelo harness de QA? APOIA QA, NÃO
  FECHA TOTALMENTE.** Função de início `private static` numa classe QA estática
  (chamadores diretos confinados por acessibilidade C# a `RTALevelsTester`,
  cujos métodos são todos entradas de teste QA); async Task (não coroutine
  Unity); 0 StartCoroutine; registrada como fluxo RTA no inventário. Mas a
  cadeia exata de chamadas não foi traçada (corpos `.cs` vazios) — ver U3.
- **(c) Tipos/campos compartilhados com sistemas de jogo? SIM (consumo, não
  provisão).** Campo `<switcher>5__3` do tipo `LevelLevelSwitcher` (linha 182)
  e parâmetros de nomes de mundo/cena. A máquina segura referências a tipos de
  jogo enquanto testa; não define nenhum deles.
- **(d) Motivo de exclusão registrado bate com bytes + `.cs`? FECHA.** Dono
  `PWC.QA.RTA`, máquina async de teste QA (troca de levels, cliques, cenas,
  logs de erro).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim, método, janela, chamadas | `out/recon/t026-flow-census/020013ef.json` | `334b28ef…` |
| Bytes de MoveNext, SHA da janela | `out/recon/t026-flow-census/020013ef.bin` | `9c13a373…` |
| Desassembly, contagens estritas, epílogo | capstone 5.0.7 sobre o `.bin` verificado | — |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `RTALevelsTester.cs` | `0fc85464…` |
| Entrada do inventário (vaddr/bytes/wait_calls) | `out/recon/tasks/T032/coroutines.jsonl` | `cd2f04fb…` |
| Estado pending, deps, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| `.so` para identidade de bytes e prólogos de alvos | `il2cpp_in/libil2cpp.so` | `b63661fa…` |

## Divergências encontradas

- **D1** — Os program headers do `libil2cpp.so` do repo não cobrem o espaço de
  vaddr do censo (único LOAD R-X: vaddr `0x1914d6c–0x1b795d80`; vaddrs do censo
  acima disso). O delta 0x4000 usado aqui NÃO vem dos program headers: vem da
  identidade total de bytes (5/5 filhos do lote), dos section headers
  (`.text`/il2cpp/`.plt`, todos delta 0x4000) e dos 99 `file_offset` resolvidos
  nos 5 censos (todos delta exatamente 0x4000).
- **D2** — Alvo BL `0x1914dc0` (1 chamada alcançável, site `0x221e73c`, última
  chamada da janela): bytes no offset `0x1910dc0` do `.so` do repo não
  decodificam como ARM64; a região do entry point contém bytes não-código. O
  `.so` do censo evidentemente tinha código ali. Ver U2.
- **D3** — A spec diz que `libil2cpp.so` é "404 on main" em
  `out/recon/il2cpp/libil2cpp.so`. Esse caminho dá 404 mesmo, mas o arquivo
  ESTÁ versionado na main em `il2cpp_in/libil2cpp.so` (commit d59ef7f3, SHA
  `b63661fa…`, 74.680.624 bytes, 200, ELF confirmado) e foi usado somente-leitura
  aqui. `global-metadata.dat` e `metadata_methods.jsonl` continuam 404
  (re-checado por HEAD nesta rodada).
- **D4** — O `bytes: 5552` da spec é o tamanho da janela de inspeção (`.bin`),
  não o tamanho do JSON do censo (273.187 bytes). Conteúdo sem divergência
  (SHA do censo bate com a spec).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidades de 27 alvos / 210 chamadas sem `metadata_targets`.
  Resolve com: `metadata_methods.jsonl` + `global-metadata.dat` (404).
- **U2** — alvo BL `0x1914dc0` não decodifica no `.so` do repo. Resolve com: o
  build do `.so` usado pelo censo, ou um índice de métodos que nomeie o alvo.
- **U3** — cadeia exata de chamadas QA / chamador direto da função de início
  (corpos `.cs` vazios; endereço do wrapper desconhecido sem metadados).
- **U4** — semântica de lifecycle: estados, yields, término/erro/cancelamento,
  Dispose/Current/Reset (premissa do censo: não recuperada).
- **U5** — dependências T022/T023/T024/T025 (não examinadas nesta rodada; T024
  pendente, T025 parcial no contexto do pai).
- **U6** — semântica dos campos em runtime (valores/efeitos dos tipos de jogo
  segurados; offsets recuperados, valores não medidos).
- **U7** — fronteira QA em runtime (observação estática, não evidência de
  runtime; nenhuma afirmação de coroutine em execução).
- **U8** — cobertura global (1 de 449 máquinas; 458 eventos, 1147 closures
  fora deste filho).

## O que falta para fechar a prova

1. `metadata_methods.jsonl` + `global-metadata.dat` para resolver os 27 alvos
   restantes (U1) e confirmar que nenhum deles é código de jogo exigido que a
   exclusão esconderia — ou, se algum for, reavaliar a exclusão com o conjunto
   completo.
2. Resolução do alvo `0x1914dc0` (U2) e da cadeia de chamadas QA (U3).
3. Revisão independente deste registro antes de qualquer done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro **ainda
  não passou por revisão independente**.
- O aceite do pai **não** está atendido: este registro revê a exclusão, não
  certifica lifecycle e não prova que a exclusão não esconde dependência
  exigida. Qualquer leitura futura que trate o inventário parcial de callees
  como prova de ausência de dependência contradiz a evidência registrada aqui.
