# Notas — T026/STATE_MACHINE/020013f4 (lote 23, filho 4/5)

Máquina: `<Init>d__3`, typedef 5106, token `0x020013f4`, dono `PWC.QA.RTA.RTAManager`.
Base: fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`,
disposição `excluded_reimplementation_scope_only`, dependências `T022, T023, T024,
T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na
fila, nenhum clone, nenhum script do repo executado. PR #204 (lote 3) ainda
aberta, não mergeada.

**Veredito: partial — hidden_dependency_proof NOT PROVEN.** A exclusão foi revista
contra bytes + `.cs` + inventário de corotinas e é consistente com o que mostram,
mas a prova de que ela não esconde nenhuma dependência exigida não fecha: o
inventário de callees é incompleto (17 de 28 alvos sem nome) e o subconjunto
resolvido já alcança código de jogo (`PazuCore.WindowManager.HideClickBlocker` e
`ShowClickBlocker`); além disso a função de início `Init()` é pública, então nem
o condutor transitivo último está provado como só-QA. Nenhum contrato semântico
de lifecycle foi fabricado. Detalhe no `result.json` (cheque central, U1–U8).

## O que foi medido (nesta rodada)

1. **Censo verbatim** — `out/recon/t026-flow-census/020013f4.json` (53.290 bytes,
   SHA `f367c67ca8ba9bb8bf8ec75a3bcbff87e1231caf161ab03e664b2dbc277c330f`,
   re-baixado da main e conferido contra a spec — bate). Status
   `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine:
   false`. Método MoveNext: `method_definition_index` 28991, token `0x06007140`,
   rid 28992, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, `vaddr: 0x2222420`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção
   `0x2222420–0x22227ec` (972 bytes, `capped: false`, `complete_body_proven:
   false`, `next_metadata_start: 0x22227ec`). 231 instruções alcançáveis, 249
   arestas, 48 chamadas, `unknown_control: []`, `exception_edges_recovered:
   false`. Premissas do censo: todas as chamadas podem retornar (não
   classificadas); a janela é limite de inspeção, não prova de extensão do
   corpo; semântica de estados/yields/campos não recuperada.
2. **`.bin` verificado** — `out/recon/t026-flow-census/020013f4.bin` (972 bytes,
   SHA `ba9b8852e43182f0fd485235fc328f35eed9aea67d209f2b83134b711ec9eed5` ==
   `inspection.sha256`). Byte a byte idêntico a `il2cpp_in/libil2cpp.so` no
   offset de arquivo `0x221e420` (= vaddr − 0x4000).
3. **Desassembly independente (capstone 5.0.7)** — varredura linear do `.bin`:
   243 instruções lineares, 231 alcançáveis (0 alcançáveis fora da desassembly
   linear; 12 decodificações lineares fora do conjunto alcançável são palavras
   de dados embutidas — e NENHUM endereço delas é citado como instrução neste
   registro). Contagem estrita, só endereços alcançáveis: **48 BL, 0 BLR,
   1 RET (`0x2222700`, alcançável)**, 24 arestas de desvio tomado (b.cond 2,
   b 6, tbz 2, tbnz 2, cbz 6, cbnz 6); RET contado separadamente, nunca como
   tomado. Chamadas do censo == chamadas BL alcançáveis do capstone (48/48,
   sites + alvos). Entrada: `sub sp, sp, #0x40`, `str x30, [sp, #0x10]`,
   `stp x22, x21`, `stp x20, x19`, `adrp x20, #0x44fd000` a partir de
   `0x2222420`. Padrão `mov w8, #-2` (conclusão async) em `0x22225d4` e
   `0x2222784` (alcançáveis) — observação de forma, não semântica.
4. **Callees (28 alvos distintos, 48 chamadas)** — 11 alvos resolvidos por nome
   via `metadata_targets` do próprio censo (11 chamadas); 17 alvos sem
   resolução (37 chamadas). Resolvidos: QA —
   `RTALevelsTester.ClearAllCachedLevelTypes` (x1),
   `RTALevelsTester.GetAllLevelsToTestAsync` (x1),
   `RTAStoreTester.CacheStoreDataItems` (x1), `RTAStoreTester.ClearCachedItems`
   (x1); **código de jogo — `PazuCore.WindowManager.HideClickBlocker` (x1) e
   `PazuCore.WindowManager.ShowClickBlocker` (x1)**; framework —
   `AsyncTaskMethodBuilder.SetException` (x1), `AsyncTaskMethodBuilder.SetResult`
   (x1), `TaskAwaiter.GetResult`/`get_IsCompleted` (x2), `Task.GetAwaiter` (x1).
   Não resolvidos: cluster de thunks il2cpp na faixa 0x1b88694–0x1b88dac (25 chamadas), stubs
   `.plt` (5 chamadas), **alvo `0x1914dc0` (1 chamada, site alcançável
   `0x22227e8`, última chamada da janela — não decodifica como código no `.so`
   do repo, ver D2)** e 6 métodos reais com prólogo padrão e tipo declarante
   desconhecido (`0x24d12c4`, `0x24d0344`, `0x2fdf860`, `0x2fc1134`, `0x2fc1164`,
   `0x1c4d150`). Todos os `file_offset` resolvidos do censo mostram delta
   exatamente 0x4000; `file_offset` de MoveNext: `0x221e420`; `calls[].file_offset`
   = alvo − 0x4000 (igual ao do censo nos resolvidos; derivado pelo delta nos
   demais). Nota: o alvo `0x22227ec` (== `exclusive_stop` / `next_metadata_start`)
   é o wrapper de `RTAStoreTester.ClearCachedItems` (resolvido no próprio censo)
   — a próxima função de metadados após esta janela.
5. **`.cs` do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAManager.cs` (3.509 bytes,
   SHA `5f2db9b8b47c12ca30f8e37e68fd1cf13668c7947e0c6383d4953d76fb119fcc`,
   104 linhas, re-baixado da main). Namespace `PWC.QA.RTA` (linha 1), classe
   `public static class RTAManager` (linha 3). Máquina `private struct
   <Init>d__3 : IAsyncStateMachine` (linhas 6–19), campos com offsets
   RECUPERADOS: `<>1__state` (8, 0x0), `<>t__builder` `AsyncTaskMethodBuilder`
   (9, 0x8), `<>u__1 TaskAwaiter` (10, 0x20), `<>u__2
   TaskAwaiter<Dictionary<LevelWorldType, List<LevelType>>>` (11, 0x28).
   `MoveNext()` vazio (linha 13), `SetStateMachine` com `[DebuggerHidden]`
   (linhas 15–16). Função de início (linhas 76–77):
   `[AsyncStateMachine(typeof(<Init>d__3))]` + `public static Task Init() { }`
   — **pública**, ao contrário das funções de início dos irmãos (privadas).
   **0 menções a `StartCoroutine`/`StopCoroutine` no arquivo** (grep). Corpos de
   todos os métodos vazios no Cpp2IL — nenhum chamador de `Init()` é visível. A
   função de início sozinha NÃO certifica coroutine. O arquivo mostra ainda o
   enum `TestPlayMode` (linhas 64–70) e os campos estáticos `playMode` e
   `_isInitiating` (linhas 72–73).
6. **Inventário de corotinas** — `out/recon/tasks/T032/coroutines.jsonl`
   (SHA `cd2f04fb…` == input_ref da fila): entrada para esta máquina bate com o
   censo (vaddr `0x2222420`, 972 bytes), `wait_calls: []`, `callee_count: 6`.
7. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA `c1c36dfa…`):
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review dependencies."
   Lido apenas; não modificado.

## Cheque central (resumo; detalhe no result.json)

- **(a) Callees alcançam código de jogo? NÃO FECHA.** Resolvido: sim —
  `PazuCore.WindowManager.HideClickBlocker` e `ShowClickBlocker` (x1 cada). Não
  resolvido: 17 alvos / 37 chamadas sem nome; o conjunto completo não pode ser
  enumerado sem `metadata_methods.jsonl` (404).
- **(b) Acionada por código de jogo ou só pelo harness de QA? APOIA QA, NÃO
  FECHA TOTALMENTE — e aqui com uma ressalva a mais.** `Init()` é `public
  static`: qualquer código poderia chamá-la em princípio, então o condutor
  transitivo último não está provado como só-QA (só há evidência circunstancial:
  classe QA estática, async Task, 0 StartCoroutine, registrada como fluxo RTA).
  A cadeia exata de chamadas não foi traçada (corpos `.cs` vazios) — ver U3.
- **(c) Tipos/campos compartilhados com sistemas de jogo? SIM (consumo, não
  provisão).** Awaiter `<>u__2` de `Dictionary<LevelWorldType, List<LevelType>>`
  (linha 11); os callees resolvidos operam sobre cache de levels e itens da
  loja. A máquina segura referências a tipos de jogo enquanto inicializa o
  harness; não define nenhum deles.
- **(d) Motivo de exclusão registrado bate com bytes + `.cs`? FECHA.** Dono
  `PWC.QA.RTA`, inicializador async do harness QA (limpa caches, busca levels a
  testar, cacheia itens da loja, alterna o click-blocker da UI do jogo).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim, método, janela, chamadas | `out/recon/t026-flow-census/020013f4.json` | `f367c67c…` |
| Bytes de MoveNext, SHA da janela | `out/recon/t026-flow-census/020013f4.bin` | `ba9b8852…` |
| Desassembly, contagens estritas | capstone 5.0.7 sobre o `.bin` verificado | — |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `RTAManager.cs` | `5f2db9b8…` |
| Entrada do inventário (vaddr/bytes/wait_calls) | `out/recon/tasks/T032/coroutines.jsonl` | `cd2f04fb…` |
| Estado pending, deps, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| `.so` para identidade de bytes e prólogos de alvos | `il2cpp_in/libil2cpp.so` | `b63661fa…` |

## Divergências encontradas

- **D1** — Program headers do `libil2cpp.so` do repo não cobrem o espaço de
  vaddr do censo (mesmo caso do filho 020013ef; ver `result.json`).
- **D2** — Alvo BL `0x1914dc0` (1 chamada alcançável, site `0x22227e8`, última
  chamada da janela): não decodifica como ARM64 no `.so` do repo. Ver U2.
- **D3** — Spec desatualizada sobre `libil2cpp.so` ("404 on main"): o arquivo
  ESTÁ na main em `il2cpp_in/libil2cpp.so` (SHA `b63661fa…`, 200). `global-
  metadata.dat` e `metadata_methods.jsonl` continuam 404.
- **D4** — O `bytes: 972` da spec é o tamanho da janela de inspeção (`.bin`),
  não o do JSON do censo (53.290 bytes). SHA do censo bate com a spec.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidades de 17 alvos / 37 chamadas sem `metadata_targets`.
  Resolve com: `metadata_methods.jsonl` + `global-metadata.dat` (404).
- **U2** — alvo BL `0x1914dc0` não decodifica no `.so` do repo.
- **U3** — cadeia exata de chamadas / quem chama `Init()` (pública) e o que a
  dispara; corpos `.cs` vazios.
- **U4** — semântica de lifecycle (estados/yields/término/erro/cancelamento/
  Dispose/Current/Reset — não recuperada pelo censo).
- **U5** — dependências T022/T023/T024/T025.
- **U6** — semântica dos campos em runtime (valores/efeitos; offsets
  recuperados, valores não medidos).
- **U7** — fronteira QA em runtime (sem observação de runtime).
- **U8** — cobertura global (1 de 449 máquinas).

## O que falta para fechar a prova

1. `metadata_methods.jsonl` + `global-metadata.dat` para resolver os 17 alvos
   restantes (U1) e confirmar o alcance total em código de jogo.
2. Resolução do alvo `0x1914dc0` (U2) e da cadeia de chamadas de `Init()` (U3) —
   em particular quem dispara o harness (painel RTA? outro ponto de entrada?).
3. Revisão independente deste registro antes de qualquer done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro **ainda
  não passou por revisão independente**.
- O aceite do pai **não** está atendido: este registro revê a exclusão, não
  certifica lifecycle e não prova que a exclusão não esconde dependência
  exigida. A função de início pública (`Init()`) é a ressalva distintiva deste
  filho frente aos irmãos de função privada.
