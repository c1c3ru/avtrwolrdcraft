# Notas — T026/STATE_MACHINE/020013f9 (filho 3/5 do lote 23)

Máquina: `<<TryClaimItem_Internal>g__TryClickClaimButton|13_2>d`, typedef
5111, token `0x020013f9`, dono `PWC.QA.RTA.RTAStoreTester`. Base: fila
revisão 2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** As checagens (a) e (c) falham afirmativamente: os
callees nomeados alcançam UI do jogo — `PazuCore.WindowManager.ShowClickBlocker`
(×2), ou seja, a máquina exibe um overlay de bloqueio de clique na UI do
jogo — e o próprio struct da máquina carrega um campo
`UnityEngine.Component`. Somam-se 62 dos 68 call sites sem identificação.
A exclusão registrada bate nominalmente com a classe dona (`PWC.QA.RTA`),
mas `hidden_dependency_proof = NOT PROVEN`. O filho segue pending,
documentado. Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `census_020013f9.json` (72.259 bytes em disco, SHA
   `d45bfeb2b5d52c4aaf06892be8e5ff184cf847cc09deadccad8f46ed459e584c`,
   confere com a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método
   MoveNext: `method_definition_index` 29009, token `0x06007152`, rid
   29010, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x222511c`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x222511c`, exclusive stop `0x22256b4`, 1432 bytes, SHA
   `2e6157280243257d6c702ebf4fe87ade881cc0a7b5f2e843ef3c51b0c5679e8f`,
   `next_metadata_start: 0x22256b4`, capped false,
   `complete_body_proven: false`. 333 instruções alcançáveis,
   `exception_edges_recovered: false`, `unknown_control: []`.
2. **Bin + desassembly independente** — `census_020013f9.bin` (1432 bytes,
   SHA confere com `inspection.sha256`). Varredura linear com capstone
   5.0.7 a partir de `0x222511c`: 358 instruções, 0 gaps; última
   instrução `bl #0x1914dc0` em `0x22256b0`. Contagem estrita de arestas
   do censo, conferida: fallthrough 326, taken 32, RET 1 (site
   `0x222549c`; RET nomeado separadamente, nunca contado como taken),
   total 359. Todos os 68 sites BL do censo foram confirmados como
   instruções BL nos endereços citados; a lista de chamadas do censo
   bate exatamente com a varredura.
3. **Forma do fluxo** (fatos, sem semântica de estados): prólogo em
   `0x222511c` com guardas de inicialização estática; leitura do campo
   de estado em `[x19]` (offset `0x0`) com dispatch `tbnz` para
   `0x2225204`. Sequência nomeada: `PazuCore.WindowManager.ShowClickBlocker`
   (BL `0x2225280` e BL `0x2225360`), checagens
   `UnityEngine.Object.op_Equality`/`op_Inequality`,
   `RTAInput.TryClickAsync` (BL `0x22252f8` e BL `0x22254bc`). O campo
   `component` é lido de `[x19, #0x20]` (bate com o offset `0x20` no
   `.cs`). RET em `0x222549c`; caminho de exceção a partir de `0x2225604`
   após a jump table; a janela termina com dois BLs finais (`0x22256ac`,
   `0x22256b0`) sem RET após eles. Nenhum valor de estado, yield ou
   transição é afirmado.
4. **Jump table** — 25 entradas em `0x22255a0`–`0x2225600`, todas
   decodificando como `b #0x2225604`. Não há `br`/`blr` na janela; como
   um índice seleciona uma entrada **não foi recuperado**. O censo
   exclui corretamente as 25 palavras das instruções alcançáveis (a
   primeira palavra, em `0x222559c`, é contada como aresta taken para
   `0x2225604`).
5. **file_offset** — delta `0x4000` re-derivado dos próprios
   `metadata_targets` do censo deste filho: 6 de 6 dão
   vaddr − file_offset = `0x4000`. MoveNext: vaddr `0x222511c` →
   file_offset `0x222111c`. Os file_offsets dos calls sem alvo foram
   derivados como vaddr − `0x4000` e estão marcados como derivados no
   `result.json`.
6. **Chamadas nomeadas (6 sites)** — `PazuCore.WindowManager.ShowClickBlocker`
   (×2), `UnityEngine.Object.op_Equality` (×1),
   `UnityEngine.Object.op_Inequality` (×1), `RTAInput.TryClickAsync`
   (×2). **O call PazuCore é código de jogo** (`Assembly-CSharp.dll`,
   fora de qualquer namespace QA): a máquina manipula um overlay da UI
   do jogo e aciona cliques nele via `RTAInput.TryClickAsync`.
7. **Chamadas sem nome (62 sites, 24 alvos distintos)** — inclui alvos
   em faixas de código gerenciado (`0x23e2788`, `0x24f0964`, `0x24f13a8`,
   `0x250f6f0`, `0x25baf74`, `0x2b311e0`, `0x2fc0e34`, `0x2fc0e64`,
   `0x2fda800`, `0x3077750`, `0x3077980`) além dos helpers de runtime
   (`0x1b88xxx`, `0x1b88970`, `0x3f93xxx`, `0x1c4d150`, `0x1914dc0`). Ver U1.
8. **Owner .cs — EXISTE e foi lido** — `RTAStoreTester.cs` (10.211 bytes,
   281 linhas, SHA
   `618880f563db70336008dcc528853fee6d26832c16ca425b4963d55d1f728521`,
   mesmo arquivo do irmão 020013f8):
   - Namespace `PWC.QA.RTA` (linha 1); `public static class RTAStoreTester`
     (linha 3).
   - Struct `private struct <<TryClaimItem_Internal>g__TryClickClaimButton|13_2>d : IAsyncStateMachine`
     (linhas 20–32). Campos: `<>1__state` int @0x0 (22),
     `<>t__builder` AsyncTaskMethodBuilder<Boolean> @0x8 (23),
     `component` Component @0x20 (24),
     `<>u__1` TaskAwaiter<Boolean> @0x28 (25). Os offsets batem com o
     desassembly (estado em `[x19]` offset 0x0; `component` lido de
     `[x19, #0x20]`).
   - `MoveNext()` vazio (linha 27); `SetStateMachine` com
     `[DebuggerHidden]` (linhas 29–30).
   - Função de início
     `<TryClaimItem_Internal>g__TryClickClaimButton|13_2(Component component)`
     (`internal static Task<Boolean>`) com `[AsyncStateMachine(...)]`
     (linhas 258–260), corpo vazio no Cpp2IL. **A função de início
     sozinha NÃO certifica o driver da Task.** A máquina é uma função
     local gerada pelo compilador dentro de `TryClaimItem_Internal`
     (máquina pai `<TryClaimItem_Internal>d__13`, filho 02001404, também
     excluído); o irmão 020013f8 a chama diretamente (BL `0x2224ef0` →
     `0x2224a30`, verificado no censo e no desassembly do irmão).
   - **Nenhuma menção a `StartCoroutine` no arquivo** (grep: 0). Máquina
     de Task assíncrona, não coroutine Unity.
   - **Campo de tipo de jogo no struct**: `component` é
     `UnityEngine.Component` (linha 24) — ver U3.
9. **Fila (rev 2210)** — registro do filho em `tasks_main.json` (SHA
   `c1c36dfa…`, confere com a base): estado `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
   `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
   retain inventory and review dependencies." Lido apenas; não
   modificado.
10. **Inputs externos** — `out/recon/il2cpp/libil2cpp.so`: 404;
    `out/recon/il2cpp/global-metadata.dat`: 404;
    `out/recon/il2cpp/metadata_methods.jsonl`: 404 (todos confirmados
    nesta sessão, no filho 1 do lote). `il2cpp_in/libil2cpp.so`: HTTP 200
    — ver Divergências. O `.so` não foi baixado nem usado nesta rodada.

## A checagem central, item a item

- **(a) Callees alcançam código de jogo?** — **Sim, afirmativamente**:
  `PazuCore.WindowManager.ShowClickBlocker` (×2) é UI do jogo. A máquina
  exibe um overlay de bloqueio de clique na UI do jogo e clica via
  `RTAInput.TryClickAsync`. **Não fecha.**
- **(b) Acionada por código de jogo ou só pelo harness de QA?** — Pelo
  lado do chamador, só a cadeia QA (`TryClaimItem_Internal` → irmão
  020013f8 → esta máquina) é visível; não há chamador de jogo visível.
  Mas a máquina manipula UI viva do jogo no lado dos callees — **não
  fecha** como prova de isolamento.
- **(c) Tipos/campos compartilhados com sistemas de jogo?** — **Sim**:
  o campo `component` é `UnityEngine.Component` (linha 24, offset
  `0x20`), lido no desassembly. A máquina segura um objeto do jogo.
- **(d) O motivo de exclusão bate com bytes + .cs?** — Nominalmente sim
  (classe QA, função de teste), mas os bytes mostram dependência direta
  de UI do jogo e um campo de objeto do jogo — a exclusão como "sem
  dependência exigida" **não** é sustentada pelos bytes.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade dos 62 call sites sem alvo (24 alvos distintos),
  em especial os 11 em faixas gerenciadas. Resolve com:
  `metadata_methods.jsonl` ou desassembly somente-leitura no `libil2cpp.so`.
- **U2** — cadeia completa de drivers: quem aguarda a Task<Boolean>
  desta função local e se o pai `TryClaimItem_Internal` é acionado só
  pelo runner de testes QA. Resolve com: cross-references nativas ou
  call-sites em fonte.
- **U3** — se a dependência de UI PazuCore e o campo `Component` tornam
  a máquina dependência exigida da reimplementação (o fluxo de claim da
  loja precisaria deste passo de clique QA?) ou se é acionamento
  descartável. Resolve com: reconciliação T024/T025 + decisão de escopo
  do pai.
- **U4** — dependências T022/T023/T024/T025 (todas pending na rev 2210).
- **U5** — dispatch da jump table (25 entradas) e semântica do caminho
  de exceção (`complete_body_proven: false`).
- **U6** — entrada/factory/ctor (corpo da função de início vazio no
  Cpp2IL; sem bytes de factory/ctor; qual `Component` é passado não foi
  medido).
- **U7** — fronteira QA: se os testes RTA de loja chegam a rodar no
  build enviado e em que trigger.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## Divergências encontradas

1. **Spec desatualizada — `libil2cpp.so`**: a spec diz
   `out/recon/il2cpp/libil2cpp.so` 404 "not versioned; user PC/Drive
   only". O caminho `out/recon/il2cpp/` é de fato 404, mas o arquivo
   **está** versionado no main em `il2cpp_in/libil2cpp.so` (HTTP 200
   confirmado nesta sessão; BASE_NOTE: commit d59ef7f3, 74.680.624 bytes,
   SHA `b63661fa…`). SHA/tamanho não foram re-verificados aqui.
2. **`bytes: 1432` da spec** é o tamanho da janela de inspeção
   (`inspection.bytes`), não o tamanho do arquivo JSON (72.259 bytes).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente**.
- O aceite do pai **não** está atendido: o registro revê a exclusão
  (parcialmente) e mede a janela de MoveNext, não certifica lifecycle.
- Junto com o irmão 020013f8, este filho mostra que o par de funções
  locais de `TryClaimItem_Internal` lê e manipula UI viva do jogo
  (`GetActiveWindow`, `GetCTAButton`, `ShowClickBlocker`, clique via
  `RTAInput`). Se a revisão aceitar a exclusão mesmo assim, que registre
  explicitamente que essa dependência de UI PazuCore foi considerada
  descartável — este registro não afirma isso.
- O gap de alvos sem metadados é sistemático; sem
  `metadata_methods.jsonl`, nenhum filho deste lote fecha a checagem (a)
  por identificação completa.
