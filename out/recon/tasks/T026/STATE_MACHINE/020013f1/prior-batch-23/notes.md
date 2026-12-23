# Notas — T026/STATE_MACHINE/020013f1 (lote 23, filho 3/5)

Máquina: `<TryMoveToWorld_Internal>d__9`, typedef 5103, token `0x020013f1`, dono
`PWC.QA.RTA.RTALevelsTester`. Base: fila revisão 2210, main HEAD `5b583264`,
filho em estado `pending`, disposição `excluded_reimplementation_scope_only`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
PR #204 (lote 3) ainda aberta, não mergeada.

**Veredito: partial — hidden_dependency_proof NOT PROVEN.** A exclusão foi revista
contra bytes + `.cs` + inventário de corotinas e é consistente com o que mostram,
mas a prova de que ela não esconde nenhuma dependência exigida não fecha: o
inventário de callees é incompleto (29 de 43 alvos sem nome) e o subconjunto
resolvido já alcança código de jogo (`PWC.GameSceneManager.GetActiveSceneName`).
Nenhum contrato semântico de lifecycle foi fabricado. Detalhe no `result.json`
(cheque central, U1–U8).

## O que foi medido (nesta rodada)

1. **Censo verbatim** — `out/recon/t026-flow-census/020013f1.json` (130.230 bytes,
   SHA `dfd5af92d09d4272735af463cd5ad5b7c9559df77412afdc736b16338f9dffec`,
   re-baixado da main e conferido contra a spec — bate). Status
   `bounded_flow_only`, `semantic_completion: false`, `can_accept_machine:
   false`. Método MoveNext: `method_definition_index` 28976, token `0x06007131`,
   rid 28977, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, `vaddr: 0x2220f20`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção
   `0x2220f20–0x222196c` (2.636 bytes, `capped: false`, `complete_body_proven:
   false`, `next_metadata_start: 0x222196c`). 583 instruções alcançáveis, 628
   arestas, 132 chamadas, `unknown_control: []`, `exception_edges_recovered:
   false`. Premissas do censo: todas as chamadas podem retornar (não
   classificadas); a janela é limite de inspeção, não prova de extensão do
   corpo; semântica de estados/yields/campos não recuperada.
2. **`.bin` verificado** — `out/recon/t026-flow-census/020013f1.bin` (2.636 bytes,
   SHA `d38aadb6a963ea19b16556e69d6a084430339caeea3b9e56440db09914514db8` ==
   `inspection.sha256`). Byte a byte idêntico a `il2cpp_in/libil2cpp.so` no
   offset de arquivo `0x221cf20` (= vaddr − 0x4000).
3. **Desassembly independente (capstone 5.0.7)** — varredura linear do `.bin`:
   659 instruções lineares, 583 alcançáveis (0 alcançáveis fora da desassembly
   linear; 76 decodificações lineares fora do conjunto alcançável são palavras
   de dados embutidas — e NENHUM endereço delas é citado como instrução neste
   registro). Contagem estrita, só endereços alcançáveis: **132 BL, 0 BLR,
   1 RET (`0x22215c4`, alcançável)**, 56 arestas de desvio tomado (b.cond 6,
   b 11, tbz 7, tbnz 4, cbz 13, cbnz 15); RET contado separadamente, nunca como
   tomado. Chamadas do censo == chamadas BL alcançáveis do capstone (132/132,
   sites + alvos). Entrada: `sub sp, sp, #0x40`, `stp x30, x23, [sp, #0x10]`,
   `stp x22, x21`, `stp x20, x19`, `adrp x20, #0x44fd000` a partir de
   `0x2220f20`. Padrão `mov w8, #-2` (conclusão async) em `0x2221578` e
   `0x22218e8` (alcançáveis) — observação de forma, não semântica.
4. **Callees (43 alvos distintos, 132 chamadas)** — 14 alvos resolvidos por nome
   via `metadata_targets` do próprio censo (17 chamadas); 29 alvos sem
   resolução (115 chamadas). Resolvidos: QA — `RTAGameUtils.GetAllWorldTypesSceneNames`
   (x1), `RTAGameUtils.GetCurrentWorldSceneName` (x1), `RTAGameUtils.IsSceneLoaded`
   (x1), `RTAGameUtils.LoadSceneAsync` (x1), `RTAGameUtils.WaitUntilScenesLoadedAsync`
   (x1), `RTAInput.TryClickAsync` (x2), `<>c__DisplayClass9_0..ctor` (x1);
   **código de jogo — `PWC.GameSceneManager.GetActiveSceneName` (x1)**;
   framework — `String.Concat/IsNullOrEmpty` (x4); engine —
   `UnityEngine.Debug.Log` (x1), `Object.op_Equality` (x2). Não resolvidos:
   cluster de thunks il2cpp na faixa 0x1b88694–0x1b88dac (86 chamadas), stubs `.plt` (5 chamadas),
   **alvo `0x1914dc0` (1 chamada, site alcançável `0x2221968`, última chamada da
   janela — não decodifica como código no `.so` do repo, ver D2)** e 17 métodos
   reais com prólogo padrão e tipo declarante desconhecido. Todos os
   `file_offset` resolvidos do censo mostram delta exatamente 0x4000;
   `file_offset` de MoveNext: `0x221cf20`; `calls[].file_offset` = alvo −
   0x4000 (igual ao do censo nos resolvidos; derivado pelo delta nos demais).
   Nota: o alvo `0x222196c` (== `exclusive_stop` / `next_metadata_start`) é o
   wrapper de `RTAGameUtils.GetAllWorldTypesSceneNames` (resolvido no próprio
   censo) — a próxima função de metadados após esta janela.
5. **`.cs` do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTALevelsTester.cs`
   (11.284 bytes, SHA `0fc85464a354648e907739dc5062fa8e7d6dcedc0b518e631ea47d796e4574a8`,
   281 linhas — mesmo arquivo dos filhos 020013ef/020013f0). Máquina `private
   struct <TryMoveToWorld_Internal>d__9 : IAsyncStateMachine` (linhas 224–239),
   campos com offsets RECUPERADOS: `<>1__state` (226, 0x0), `<>t__builder`
   `AsyncTaskMethodBuilder<String>` (227, 0x8), `worldName` (228, 0x20),
   `<>8__1` `<>c__DisplayClass9_0` (229, 0x28), `<>u__1 TaskAwaiter<String>`
   (230, 0x30), `<>u__2 TaskAwaiter<Boolean>` (231, 0x38). A display class
   `<>c__DisplayClass9_0` (linhas 86–93) guarda `worldName` e o predicado
   `<TryMoveToWorld_Internal>b__0(ChangeWorldButton b)` — `ChangeWorldButton` é
   tipo de jogo. `MoveNext()` vazio (linha 233), `SetStateMachine` com
   `[DebuggerHidden]` (linhas 235–236). Função de início (linhas 277–278):
   `[AsyncStateMachine(typeof(<TryMoveToWorld_Internal>d__9))]` + `private
   static Task<String> TryMoveToWorld_Internal(string worldName) { }`.
   **0 menções a `StartCoroutine`/`StopCoroutine` no arquivo** (grep). Corpos de
   todos os métodos vazios no Cpp2IL — nenhum chamador da função de início é
   visível. A função de início sozinha NÃO certifica coroutine.
6. **Inventário de corotinas** — `out/recon/tasks/T032/coroutines.jsonl`
   (SHA `cd2f04fb…` == input_ref da fila): entrada para esta máquina bate com o
   censo (vaddr `0x2220f20`, 2.636 bytes), `wait_calls:
   ["RTAGameUtils.WaitUntilScenesLoadedAsync"]`, `callee_count: 8`.
7. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA `c1c36dfa…`):
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review dependencies."
   Lido apenas; não modificado.

## Cheque central (resumo; detalhe no result.json)

- **(a) Callees alcançam código de jogo? NÃO FECHA.** Resolvido: sim —
  `PWC.GameSceneManager.GetActiveSceneName` (x1). Não resolvido: 29 alvos /
  115 chamadas sem nome; o conjunto completo não pode ser enumerado sem
  `metadata_methods.jsonl` (404).
- **(b) Acionada por código de jogo ou só pelo harness de QA? APOIA QA, NÃO
  FECHA TOTALMENTE.** Função de início `private static` numa classe QA estática
  (chamadores diretos confinados a `RTALevelsTester`); async Task; 0
  StartCoroutine; registrada como fluxo RTA no inventário. Cadeia exata de
  chamadas não traçada (corpos `.cs` vazios) — ver U3.
- **(c) Tipos/campos compartilhados com sistemas de jogo? SIM (consumo, não
  provisão).** Display class `<>c__DisplayClass9_0` com predicado sobre
  `ChangeWorldButton` (tipo de jogo) e `worldName`; o fluxo move o jogador para
  um mundo do jogo. A máquina segura referências a tipos de jogo enquanto testa;
  não define nenhum deles.
- **(d) Motivo de exclusão registrado bate com bytes + `.cs`? FECHA.** Dono
  `PWC.QA.RTA`, máquina async de teste QA (tenta mover para um mundo, aguarda
  cenas carregadas, clica em botões de troca de mundo).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim, método, janela, chamadas | `out/recon/t026-flow-census/020013f1.json` | `dfd5af92…` |
| Bytes de MoveNext, SHA da janela | `out/recon/t026-flow-census/020013f1.bin` | `d38aadb6…` |
| Desassembly, contagens estritas | capstone 5.0.7 sobre o `.bin` verificado | — |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `RTALevelsTester.cs` | `0fc85464…` |
| Entrada do inventário (vaddr/bytes/wait_calls) | `out/recon/tasks/T032/coroutines.jsonl` | `cd2f04fb…` |
| Estado pending, deps, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| `.so` para identidade de bytes e prólogos de alvos | `il2cpp_in/libil2cpp.so` | `b63661fa…` |

## Divergências encontradas

- **D1** — Program headers do `libil2cpp.so` do repo não cobrem o espaço de
  vaddr do censo (mesmo caso do filho 020013ef; ver `result.json`).
- **D2** — Alvo BL `0x1914dc0` (1 chamada alcançável, site `0x2221968`, última
  chamada da janela): não decodifica como ARM64 no `.so` do repo. Ver U2.
- **D3** — Spec desatualizada sobre `libil2cpp.so` ("404 on main"): o arquivo
  ESTÁ na main em `il2cpp_in/libil2cpp.so` (SHA `b63661fa…`, 200). `global-
  metadata.dat` e `metadata_methods.jsonl` continuam 404.
- **D4** — O `bytes: 2636` da spec é o tamanho da janela de inspeção (`.bin`),
  não o do JSON do censo (130.230 bytes). SHA do censo bate com a spec.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidades de 29 alvos / 115 chamadas sem `metadata_targets`.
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

1. `metadata_methods.jsonl` + `global-metadata.dat` para resolver os 29 alvos
   restantes (U1) e confirmar o alcance total em código de jogo.
2. Resolução do alvo `0x1914dc0` (U2) e da cadeia de chamadas QA (U3).
3. Revisão independente deste registro antes de qualquer done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro **ainda
  não passou por revisão independente**.
- O aceite do pai **não** está atendido: este registro revê a exclusão, não
  certifica lifecycle e não prova que a exclusão não esconde dependência
  exigida.
