# Notas — T026/STATE_MACHINE/020013f5 (lote 23, filho 5/5)

Máquina: `<PerformTests_Internal>d__13`, typedef 5107, token `0x020013f5`, dono
`PWC.QA.RTA.RTAManager`. Base: fila revisão 2210, main HEAD `5b583264`, filho em
estado `pending`, disposição `excluded_reimplementation_scope_only`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
PR #204 (lote 3) ainda aberta, não mergeada.

**Veredito: partial — hidden_dependency_proof NOT PROVEN.** A exclusão foi revista
contra bytes + `.cs` + inventário de corotinas e é consistente com o que mostram,
mas a prova de que ela não esconde nenhuma dependência exigida não fecha: o
inventário de callees é incompleto (24 de 48 alvos sem nome, 144 de 185 chamadas)
e os 24 alvos não resolvidos incluem métodos reais com prólogo padrão cujo tipo
declarante é desconhecido — não se pode afirmar que nenhum deles é código de
jogo. Nenhum contrato semântico de lifecycle foi fabricado. Detalhe no
`result.json` (cheque central, U1–U8).

## O que foi medido (nesta rodada)

1. **Censo verbatim** — `out/recon/t026-flow-census/020013f5.json` (215.265 bytes,
   SHA `37c6ee769afca35c1f94bfb470b718c836ece1bc16332719a405856750194988`,
   re-baixado da main e conferido contra a spec — bate). Status
   `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine:
   false`. Método MoveNext: `method_definition_index` 28993, token `0x06007142`,
   rid 28994, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, `vaddr: 0x22229b8`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção
   `0x22229b8–0x2223af8` (4.416 bytes, `capped: false`, `complete_body_proven:
   false`, `next_metadata_start: 0x2223af8`). 973 instruções alcançáveis, 1.069
   arestas, 185 chamadas, `unknown_control: []`, `exception_edges_recovered:
   false`. Premissas do censo: todas as chamadas podem retornar (não
   classificadas); a janela é limite de inspeção, não prova de extensão do
   corpo; semântica de estados/yields/campos não recuperada.
2. **`.bin` verificado** — `out/recon/t026-flow-census/020013f5.bin` (4.416 bytes,
   SHA `36b0c2712abfe94e33d68c7a86a79c906c8c12004834b8a2636d290a6e8467b8` ==
   `inspection.sha256`). Byte a byte idêntico a `il2cpp_in/libil2cpp.so` no
   offset de arquivo `0x221e9b8` (= vaddr − 0x4000).
3. **Desassembly independente (capstone 5.0.7)** — varredura linear do `.bin`:
   1.104 instruções lineares, 973 alcançáveis (0 alcançáveis fora da desassembly
   linear; 131 decodificações lineares fora do conjunto alcançável são palavras
   de dados embutidas — e NENHUM endereço delas é citado como instrução neste
   registro). Contagem estrita, só endereços alcançáveis: **185 BL, 0 BLR,
   1 RET (`0x222375c`, alcançável)**, 116 arestas de desvio tomado (b.cond 11,
   b 20, tbz 16, tbnz 4, cbz 31, cbnz 34); RET contado separadamente, nunca como
   tomado. Chamadas do censo == chamadas BL alcançáveis do capstone (185/185).
   A varredura linear bruta encontra 9 BL extras (`0x2223354`, `0x222335c`,
   `0x2223610`, `0x2223618`, `0x222377c`, `0x222378c`, `0x22239d0`, `0x22239d8`,
   `0x2223ae8`) — todos em endereços NÃO alcançáveis, ausentes das chamadas e
   das arestas do censo: são decodificações de dados, não chamadas; os números
   do censo governam. Entrada: `sub sp, sp, #0x110`, `stp x29, x30, [sp, #0xb0]`,
   `stp x28, x27`, `stp x26, x25`, `stp x24, x23` a partir de `0x22229b8`.
   Padrão `mov w8, #-2` (conclusão async) em `0x2223a44` (alcançável) —
   observação de forma, não semântica.
4. **Callees (48 alvos distintos, 185 chamadas)** — 24 alvos resolvidos por nome
   via `metadata_targets` do próprio censo (41 chamadas); 24 alvos sem
   resolução (144 chamadas). Resolvidos: QA —
   `RTALevelsTester.DictionaryToList` (x1), `RTALevelsTester.StartTestAsync`
   (x1), `RTALevelsTester.get_AllCachedLevelTypes` (x1), `RTALogger..ctor` (x1),
   `RTALogger.Stop` (x1), `RTAManager.GetDirectoryPath` (x1),
   `RTAStoreTester.StartTestAsync` (x1); framework — `Stopwatch..ctor/Start/Stop/
   get_Elapsed` (x4), `AsyncTaskMethodBuilder.SetException/SetResult` (x2),
   `String.Concat/CreateString/Format/IsNullOrEmpty` (x10),
   `TimeSpan.get_Hours/get_Minutes/get_Seconds` (x3); engine —
   `UnityEngine.Debug.Log` (x4), `Debug.LogError` (x9). **Nenhum callee de
   código de jogo resolvido neste filho** — mas isso NÃO prova ausência: os 24
   alvos não resolvidos incluem métodos reais com prólogo padrão e tipo
   desconhecido (`0x29c0b1c` x7, `0x29c0b20` x4, `0x2509300` x4, `0x2cf12b4` x4,
   `0x24d03c0` x2, `0x28b18e0` x1, além de `0x2fdf860`, `0x2fc1134`, `0x2fc1164`,
   `0x1c4d150`). Não resolvidos no total: cluster de thunks il2cpp na faixa 0x1b88694–0x1b88dac
   (108 chamadas), stubs `.plt` (6 chamadas), **alvo `0x1914dc0` (1 chamada,
   site alcançável `0x2223af4`, última chamada da janela — não decodifica como
   código no `.so` do repo, ver D2)** e os métodos reais acima. Todos os
   `file_offset` resolvidos do censo mostram delta exatamente 0x4000;
   `file_offset` de MoveNext: `0x221e9b8`; `calls[].file_offset` = alvo −
   0x4000 (igual ao do censo nos resolvidos; derivado pelo delta nos demais).
   Nota: o alvo `0x2223af8` (== `exclusive_stop` / `next_metadata_start`) é o
   wrapper de `RTAStoreTester.StartTestAsync` (resolvido no próprio censo) — a
   próxima função de metadados após esta janela.
5. **`.cs` do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAManager.cs` (3.509 bytes,
   SHA `5f2db9b8b47c12ca30f8e37e68fd1cf13668c7947e0c6383d4953d76fb119fcc`,
   104 linhas — mesmo arquivo do filho 020013f4). Máquina `private struct
   <PerformTests_Internal>d__13 : IAsyncStateMachine` (linhas 21–41), campos com
   offsets RECUPERADOS: `<>1__state` (23, 0x0), `<>t__builder`
   `AsyncTaskMethodBuilder` (24, 0x8), `testStore` (25, 0x20), **`items`
   `List<ValueTuple<Int32, Item>>` (27, 0x28)** — `Item` é tipo de jogo —,
   `testLevels` (28, 0x30), **`levelsToTest`
   `Dictionary<LevelWorldType, List<LevelType>>` (29, 0x38)**,
   `runWithSwitchers` (30, 0x40), `<currentLogger>5__2` `RTALogger` (31, 0x48),
   `<stopWatch>5__3` `Stopwatch` (32, 0x50), `<storeErrorsList>5__4`
   `List<RTAErrorData>` (33, 0x58), `<>u__1 TaskAwaiter<List<RTAErrorData>>`
   (34, 0x60). `MoveNext()` vazio (linha 36), `SetStateMachine` com
   `[DebuggerHidden]` (linhas 38–39). Função de início (linhas 89–90):
   `[AsyncStateMachine(typeof(<PerformTests_Internal>d__13))]` + `private
   static Task PerformTests_Internal(bool testStore, bool testLevels,
   List<ValueTuple<Int32, Item>> items, Dictionary<LevelWorldType,
   List<LevelType>> levelsToTest, bool runWithSwitchers) { }`. **0 menções a
   `StartCoroutine`/`StopCoroutine` no arquivo** (grep). Corpos de todos os
   métodos vazios no Cpp2IL — nenhum chamador da função de início é visível. A
   função de início sozinha NÃO certifica coroutine.
6. **Inventário de corotinas** — `out/recon/tasks/T032/coroutines.jsonl`
   (SHA `cd2f04fb…` == input_ref da fila): entrada para esta máquina bate com o
   censo (vaddr `0x22229b8`, 4.416 bytes), `wait_calls: []`, `callee_count: 7`.
7. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA `c1c36dfa…`):
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review dependencies."
   Lido apenas; não modificado.

## Cheque central (resumo; detalhe no result.json)

- **(a) Callees alcançam código de jogo? NÃO FECHA.** Resolvido: nenhum callee
  de jogo — mas 24 alvos / 144 chamadas sem nome incluem métodos reais de tipo
  desconhecido; "nenhum código de jogo alcançado" não pode ser estabelecido sem
  `metadata_methods.jsonl` (404). Este é o filho com a maior cauda não resolvida
  em proporção (78% das chamadas).
- **(b) Acionada por código de jogo ou só pelo harness de QA? APOIA QA, NÃO
  FECHA TOTALMENTE.** Função de início `private static` numa classe QA estática
  (chamadores diretos confinados a `RTAManager`); async Task; 0 StartCoroutine;
  registrada como fluxo RTA no inventário. Cadeia exata de chamadas não traçada
  (corpos `.cs` vazios) — ver U3.
- **(c) Tipos/campos compartilhados com sistemas de jogo? SIM (consumo, não
  provisão).** `Item` (linha 27), `Dictionary<LevelWorldType, List<LevelType>>`
  (linha 29). A máquina segura referências a tipos de jogo enquanto orquestra os
  testes; não define nenhum deles.
- **(d) Motivo de exclusão registrado bate com bytes + `.cs`? FECHA.** Dono
  `PWC.QA.RTA`, orquestrador async do harness QA (executa testes de loja e de
  levels, mede tempo com `Stopwatch`, registra erros via `RTALogger`).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim, método, janela, chamadas | `out/recon/t026-flow-census/020013f5.json` | `37c6ee76…` |
| Bytes de MoveNext, SHA da janela | `out/recon/t026-flow-census/020013f5.bin` | `36b0c271…` |
| Desassembly, contagens estritas | capstone 5.0.7 sobre o `.bin` verificado | — |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `RTAManager.cs` | `5f2db9b8…` |
| Entrada do inventário (vaddr/bytes/wait_calls) | `out/recon/tasks/T032/coroutines.jsonl` | `cd2f04fb…` |
| Estado pending, deps, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| `.so` para identidade de bytes e prólogos de alvos | `il2cpp_in/libil2cpp.so` | `b63661fa…` |

## Divergências encontradas

- **D1** — Program headers do `libil2cpp.so` do repo não cobrem o espaço de
  vaddr do censo (mesmo caso do filho 020013ef; ver `result.json`).
- **D2** — Alvo BL `0x1914dc0` (1 chamada alcançável, site `0x2223af4`, última
  chamada da janela): não decodifica como ARM64 no `.so` do repo. Ver U2.
- **D3** — Spec desatualizada sobre `libil2cpp.so` ("404 on main"): o arquivo
  ESTÁ na main em `il2cpp_in/libil2cpp.so` (SHA `b63661fa…`, 200). `global-
  metadata.dat` e `metadata_methods.jsonl` continuam 404.
- **D4** — O `bytes: 4416` da spec é o tamanho da janela de inspeção (`.bin`),
  não o do JSON do censo (215.265 bytes). SHA do censo bate com a spec.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidades de 24 alvos / 144 chamadas sem `metadata_targets` —
  inclui os métodos reais `0x29c0b1c` (x7), `0x29c0b20` (x4), `0x2509300` (x4),
  `0x2cf12b4` (x4). Resolve com: `metadata_methods.jsonl` +
  `global-metadata.dat` (404).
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

1. `metadata_methods.jsonl` + `global-metadata.dat` para resolver os 24 alvos
   restantes (U1) — em particular `0x29c0b1c`, `0x29c0b20`, `0x2509300`,
   `0x2cf12b4` — e confirmar o alcance total em código de jogo.
2. Resolução do alvo `0x1914dc0` (U2) e da cadeia de chamadas QA (U3).
3. Revisão independente deste registro antes de qualquer done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro **ainda
  não passou por revisão independente**.
- O aceite do pai **não** está atendido: este registro revê a exclusão, não
  certifica lifecycle e não prova que a exclusão não esconde dependência
  exigida. A ausência de callee de jogo *resolvido* neste filho não é prova de
  ausência — a cauda não resolvida (144/185 chamadas) impede essa conclusão.
