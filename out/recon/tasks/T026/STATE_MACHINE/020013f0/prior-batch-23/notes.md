# Notas — T026/STATE_MACHINE/020013f0 (lote 23, filho 2/5)

Máquina: `<TestWorldByNameAndGetErrorsAsync_Internal>d__13`, typedef 5102, token
`0x020013f0`, dono `PWC.QA.RTA.RTALevelsTester`. Base: fila revisão 2210, main
HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila,
nenhum clone, nenhum script do repo executado. PR #204 (lote 3) ainda aberta,
não mergeada.

**Veredito: partial — hidden_dependency_proof NOT PROVEN.** A exclusão foi revista
contra bytes + `.cs` + inventário de corotinas e é consistente com o que mostram,
mas a prova de que ela não esconde nenhuma dependência exigida não fecha: o
inventário de callees é incompleto (39 de 67 alvos sem nome) e o subconjunto
resolvido já alcança código de jogo (`PazuCore.WindowManager.HideClickBlocker`,
x5). Nenhum contrato semântico de lifecycle foi fabricado. Detalhe no
`result.json` (cheque central, U1–U8).

## O que foi medido (nesta rodada)

1. **Censo verbatim** — `out/recon/t026-flow-census/020013f0.json` (389.937 bytes,
   SHA `822f2dc0b6eee2ec31d80e1d2418d3590f465ca05f0cd72d954f0fee3e6f0df3`,
   re-baixado da main e conferido contra a spec — bate). Status
   `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine:
   false`. Método MoveNext: `method_definition_index` 28974, token `0x0600712f`,
   rid 28975, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, `vaddr: 0x221ebf0`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção
   `0x221ebf0–0x2220cb4` (8.388 bytes, `capped: false`, `complete_body_proven:
   false`, `next_metadata_start: 0x2220cb4`). 1.798 instruções alcançáveis,
   1.936 arestas, 343 chamadas, `unknown_control: []`,
   `exception_edges_recovered: false`. Premissas do censo: todas as chamadas
   podem retornar (não classificadas); a janela é limite de inspeção, não prova
   de extensão do corpo; semântica de estados/yields/campos não recuperada.
2. **`.bin` verificado** — `out/recon/t026-flow-census/020013f0.bin` (8.388 bytes,
   SHA `f625d193de983ae8a0c0f1e59bdbbc7f66c17e368b845f0d3a10019684dae8d7` ==
   `inspection.sha256`). Byte a byte idêntico a `il2cpp_in/libil2cpp.so` no
   offset de arquivo `0x221abf0` (= vaddr − 0x4000).
3. **Desassembly independente (capstone 5.0.7)** — varredura linear do `.bin`:
   2.097 instruções lineares, 1.798 alcançáveis (0 alcançáveis fora da
   desassembly linear; 299 decodificações lineares fora do conjunto alcançável
   são palavras de dados embutidas — e NENHUM endereço delas é citado como
   instrução neste registro). Contagem estrita, só endereços alcançáveis:
   **343 BL, 0 BLR, 1 RET (`0x221ff74`, alcançável)**, 180 arestas de desvio
   tomado (b.cond 17, b 42, tbz 20, tbnz 13, cbz 47, cbnz 41); RET contado
   separadamente, nunca como tomado. Chamadas do censo == chamadas BL
   alcançáveis do capstone (343/343). A varredura linear bruta encontra 8 BL
   extras (`0x221fe90`, `0x221fe98`, `0x221fec0`, `0x221fecc`, `0x222044c`,
   `0x2220454`, `0x22209f8`, `0x2220bf0`) — todos em endereços NÃO alcançáveis,
   ausentes das chamadas e das arestas do censo: são decodificações de dados,
   não chamadas; os números do censo governam. Entrada: `sub sp, sp, #0xf0`,
   `stp x29, x30, [sp, #0x90]`, `stp x28, x27`, `stp x26, x25`, `stp x24, x23`
   a partir de `0x221ebf0`. Padrão `mov w8, #-2` (conclusão async) em `0x221fedc`
   e `0x2220a38` (alcançáveis) — observação de forma, não semântica.
4. **Callees (67 alvos distintos, 343 chamadas)** — 28 alvos resolvidos por nome
   via `metadata_targets` do próprio censo (69 chamadas); 39 alvos sem
   resolução (274 chamadas). Resolvidos: QA — `RTAGameUtils.LoadSceneAsync`
   (x3), `RTAGameUtils.WaitUntilScenesLoadedAsync` (x1),
   `RTALevelsTester.TestBuildingByLevelTypeAsync_Internal` (x1),
   `RTALevelsTester.TestWorldByNameAndGetErrorsAsync_Internal` (x1, o próprio
   wrapper da função de início),
   `RTALevelsTester.TryMoveToWorld_Internal` (x1), `RTALogger..ctor` (x1),
   `RTALogger.Stop` (x1), `RTAManager.IsActive` (x2),
   `RTAScreenCapturer.SaveScreenCaptureAsync` (x4),
   `RTATaskCoroutineBridge.WaitEndOfFrame` (x2), `<>c__DisplayClass13_0..ctor`
   (x1); **código de jogo — `PazuCore.WindowManager.HideClickBlocker` (x5)**;
   framework — `TaskAwaiter.GetResult`/`get_IsCompleted` (x12),
   `Task.GetAwaiter` (x6), `String.Concat/Format/IsNullOrEmpty/op_Inequality`
   (x13), `Type.GetTypeFromHandle` (x2); engine — `UnityEngine.Debug.Log/
   LogError` (x7), `Object.op_Inequality` (x2), `Scene.get_name` (x2),
   `SceneManager.GetActiveScene` (x2). Não resolvidos: cluster de thunks
   il2cpp `0x1b88694–0x1b88dac` (202 chamadas), stubs `.plt` (4 chamadas), **alvo
   `0x1914dc0` (1 chamada, site alcançável `0x2220bfc` — não decodifica como
   código no `.so` do repo, ver D2)** e 23 métodos reais com prólogo padrão e
   tipo declarante desconhecido (ex.: `0x2fdf860` x7, `0x2fc1134` x7,
   `0x23f7c4c` x7, `0x2fc1164` x7, `0x23fecec` x6, `0x2cf071c` x5). Todos os
   `file_offset` resolvidos do censo mostram delta exatamente 0x4000;
   `file_offset` de MoveNext: `0x221abf0`; `calls[].file_offset` = alvo −
   0x4000 (igual ao do censo nos resolvidos; derivado pelo delta nos demais).
5. **`.cs` do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs`
   (11.284 bytes, SHA `0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8`,
   281 linhas — mesmo arquivo do filho 020013ef). Máquina `private struct
   <TestWorldByNameAndGetErrorsAsync_Internal>d__13 : IAsyncStateMachine`
   (linhas 198–221), campos com offsets RECUPERADOS: `<>1__state` (200, 0x0),
   `<>t__builder` `AsyncTaskMethodBuilder<List<String>>` (201, 0x8), `worldName`
   (202, 0x20), `parentDirectory` (203, 0x28), **`levelTypes`
   `List<LevelType>` (204, 0x30)** — tipo de jogo —, `runWithSwitchers` (205,
   0x38), `<errors>5__2` (206, 0x40), `<directory>5__3` (207, 0x48),
   `<logger>5__4` `RTALogger` (208, 0x50), **`<buildingsToTest>5__5`
   `List<ValueTuple<Type, LevelType>>` (210, 0x58)**, `<>u__1` (211, 0x60),
   `<>u__2 TaskAwaiter<List<String>>` (212, 0x68), `<>u__3 TaskAwaiter<String>`
   (213, 0x70), `<i>5__6` (214, 0x78). `MoveNext()` vazio (linha 216),
   `SetStateMachine` com `[DebuggerHidden]` (linhas 218–219). Função de início
   (linhas 274–275): `[AsyncStateMachine(typeof(<TestWorldByNameAndGetErrorsAsync_Internal>d__13))]`
   + `private static Task<List<String>> TestWorldByNameAndGetErrorsAsync_Internal(string
   worldName, string parentDirectory, List<LevelType> levelTypes, bool
   runWithSwitchers) { }`. **0 menções a `StartCoroutine`/`StopCoroutine` no
   arquivo** (grep). Corpos de todos os métodos vazios no Cpp2IL — nenhum
   chamador da função de início é visível. A função de início sozinha NÃO
   certifica coroutine.
6. **Inventário de corotinas** — `out/recon/tasks/T032/coroutines.jsonl`
   (SHA `cd2f04fb…` == input_ref da fila): entrada para esta máquina bate com o
   censo (vaddr `0x221ebf0`, 8.388 bytes), `wait_calls:
   ["RTAGameUtils.WaitUntilScenesLoadedAsync"]`, `callee_count: 12`.
7. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA `c1c36dfa…`):
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review dependencies."
   Lido apenas; não modificado.

## Cheque central (resumo; detalhe no result.json)

- **(a) Callees alcançam código de jogo? NÃO FECHA.** Resolvido: sim —
  `PazuCore.WindowManager.HideClickBlocker` (x5, `PazuCore` é biblioteca do
  jogo, fora de QA/lobby/automation). Não resolvido: 39 alvos / 274 chamadas
  sem nome; o conjunto completo não pode ser enumerado sem
  `metadata_methods.jsonl` (404).
- **(b) Acionada por código de jogo ou só pelo harness de QA? APOIA QA, NÃO
  FECHA TOTALMENTE.** Função de início `private static` numa classe QA estática
  (chamadores diretos confinados a `RTALevelsTester`); async Task; 0
  StartCoroutine; registrada como fluxo RTA no inventário. Cadeia exata de
  chamadas não traçada (corpos `.cs` vazios) — ver U3.
- **(c) Tipos/campos compartilhados com sistemas de jogo? SIM (consumo, não
  provisão).** `List<LevelType>` (linha 204) e
  `List<ValueTuple<Type, LevelType>>` (linha 210). A máquina segura referências
  a tipos de jogo enquanto testa; não define nenhum deles.
- **(d) Motivo de exclusão registrado bate com bytes + `.cs`? FECHA.** Dono
  `PWC.QA.RTA`, máquina async de teste QA (testa mundos por nome, coleta erros,
  aguarda cenas, captura telas, esconde click-blocker).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim, método, janela, chamadas | `out/recon/t026-flow-census/020013f0.json` | `822f2dc0…` |
| Bytes de MoveNext, SHA da janela | `out/recon/t026-flow-census/020013f0.bin` | `f625d193…` |
| Desassembly, contagens estritas | capstone 5.0.7 sobre o `.bin` verificado | — |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `RTALevelsTester.cs` | `0fc85464…` |
| Entrada do inventário (vaddr/bytes/wait_calls) | `out/recon/tasks/T032/coroutines.jsonl` | `cd2f04fb…` |
| Estado pending, deps, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| `.so` para identidade de bytes e prólogos de alvos | `il2cpp_in/libil2cpp.so` | `b63661fa…` |

## Divergências encontradas

- **D1** — Program headers do `libil2cpp.so` do repo não cobrem o espaço de
  vaddr do censo (mesmo caso do filho 020013ef; ver `result.json`).
- **D2** — Alvo BL `0x1914dc0` (1 chamada alcançável, site `0x2220bfc`, última
  chamada da janela): não decodifica como ARM64 no `.so` do repo. Ver U2.
- **D3** — Spec desatualizada sobre `libil2cpp.so` ("404 on main"): o arquivo
  ESTÁ na main em `il2cpp_in/libil2cpp.so` (SHA `b63661fa…`, 200). `global-
  metadata.dat` e `metadata_methods.jsonl` continuam 404.
- **D4** — O `bytes: 8388` da spec é o tamanho da janela de inspeção (`.bin`),
  não o do JSON do censo (389.937 bytes). SHA do censo bate com a spec.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidades de 39 alvos / 274 chamadas sem `metadata_targets`.
  Resolve com: `metadata_methods.jsonl` + `global-metadata.dat` (404).
- **U2** — alvo BL `0x1914dc0` não decodifica no `.so` do repo.
- **U3** — cadeia exata de chamadas QA / chamador direto da função de início.
- **U4** — semântica de lifecycle (estados/yields/término/erro/cancelamento/
  Dispose/Current/Reset — não recuperada pelo censo).
- **U5** — dependências T022/T023/T024/T025.
- **U6** — semântica dos campos em runtime (valores/efeitos; offsets
  recuperados, valores não medidos).
- **U7** — fronteira QA em runtime (sem observação de runtime).
- **U8** — cobertura global (1 de 449 máquinas).

## O que falta para fechar a prova

1. `metadata_methods.jsonl` + `global-metadata.dat` para resolver os 39 alvos
   restantes (U1) — em particular os 23 métodos reais com prólogo padrão e
   tipo desconhecido — e confirmar o alcance total em código de jogo.
2. Resolução do alvo `0x1914dc0` (U2) e da cadeia de chamadas QA (U3).
3. Revisão independente deste registro antes de qualquer done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro **ainda
  não passou por revisão independente**.
- O aceite do pai **não** está atendido: este registro revê a exclusão, não
  certifica lifecycle e não prova que a exclusão não esconde dependência
  exigida. A presença de um callee de jogo resolvido (`HideClickBlocker`, x5)
  é evidência positiva de alcance em código de jogo, não uma suposição.
