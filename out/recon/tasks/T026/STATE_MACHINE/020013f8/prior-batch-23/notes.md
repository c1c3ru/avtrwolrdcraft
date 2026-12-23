# Notas — T026/STATE_MACHINE/020013f8 (filho 2/5 do lote 23)

Máquina: `<<TryClaimItem_Internal>g__EnsureClaimMade|13_1>d`, typedef 5110,
token `0x020013f8`, dono `PWC.QA.RTA.RTAStoreTester`. Base: fila revisão
2210, main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** A checagem (a) falha afirmativamente: os callees
nomeados alcançam código de jogo vivo — `PazuCore.WindowManager.GetActiveWindow`
e `PazuCore.Message.GetCTAButton` — ou seja, a máquina decide se um
"claim" de loja foi feito lendo o estado da UI do jogo, não só código de
harness de QA. Somam-se 51 dos 59 call sites sem identificação. A exclusão
registrada bate nominalmente com a classe dona (`PWC.QA.RTA`), mas
`hidden_dependency_proof = NOT PROVEN`. O filho segue pending,
documentado. Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `census_020013f8.json` (69.627 bytes em disco, SHA
   `b2f448aa1f5388f8069ca1e8a65bf92705d6bb682ba21705d092915a005cbcaf`,
   confere com a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método
   MoveNext: `method_definition_index` 29007, token `0x06007150`, rid
   29008, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x2224b3c`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x2224b3c`, exclusive stop `0x22250a0`, 1380 bytes, SHA
   `0a97955f6ee8427e9318d5c8ffadd53519fdb587a0f3aefb168836e391f99254`,
   `next_metadata_start: 0x22250a0`, capped false,
   `complete_body_proven: false`. 319 instruções alcançáveis,
   `exception_edges_recovered: false`, `unknown_control: []`.
2. **Bin + desassembly independente** — `census_020013f8.bin` (1380 bytes,
   SHA confere com `inspection.sha256`). Varredura linear com capstone
   5.0.7 a partir de `0x2224b3c`: 345 instruções, 0 gaps; última
   instrução `bl #0x1914dc0` em `0x222509c`. Contagem estrita de arestas
   do censo, conferida: fallthrough 310, taken 40, RET 1 (site
   `0x2224ce4`; RET nomeado separadamente, nunca contado como taken),
   total 351. Todos os 59 sites BL do censo foram confirmados como
   instruções BL nos endereços citados; a lista de chamadas do censo
   bate exatamente com a varredura (59 sites, mesmos alvos).
3. **Forma do fluxo** (fatos, sem semântica de estados): prólogo em
   `0x2224b3c` com guardas de inicialização estática (11 BL `0x1b886e8`
   no bloco de guarda); leitura do campo de estado em `[x19]` (offset
   `0x0`): `cbz` para `0x2224c30` (estado 0), `cmp #1` / `b.ne` para
   `0x2224c60`, caminho de resume em `0x2224c04`. Sequência nomeada:
   `PazuCore.WindowManager.GetActiveWindow` (BL `0x2224d74`),
   checagens `UnityEngine.Object.op_Equality`/`op_Inequality`,
   `PazuCore.Message.GetCTAButton` (BL `0x2224e10`),
   `RTAInput.TryClickAsync` (BL `0x2224e58`), e chamada direta à função
   local irmã `g__TryClickClaimButton|13_2` em `0x2224ef0` (alvo
   `0x2224a30`). Awaiter guardado em `[x19, #0x20]` (bate com o offset
   `0x20` do campo `<>u__1` no `.cs`). RET em `0x2224ce4`; caminho de
   exceção a partir de `0x2224ff0` após cinco BL `0x1b88980`
   (`0x2224f70`–`0x2224f80`) e a jump table. Nenhum valor de estado, yield
   ou transição é afirmado.
4. **Jump table** — 26 entradas em `0x2224f88`–`0x2224fec`, todas
   decodificando como `b #0x2224ff0`. Não há `br`/`blr` na janela; a
   tabela é alcançada por fallthrough após o BL em `0x2224f84`; como um
   índice seleciona uma entrada **não foi recuperado**. O censo exclui
   corretamente as 26 palavras das instruções alcançáveis.
5. **file_offset** — delta `0x4000` re-derivado dos próprios
   `metadata_targets` do censo deste filho: 8 de 8 dão
   vaddr − file_offset = `0x4000`. MoveNext: vaddr `0x2224b3c` →
   file_offset `0x2220b3c`. Os file_offsets dos calls sem alvo foram
   derivados como vaddr − `0x4000` e estão marcados como derivados no
   `result.json`.
6. **Chamadas nomeadas (8 sites)** — `UnityEngine.Object.op_Equality`
   (×1), `PazuCore.WindowManager.GetActiveWindow` (×1),
   `UnityEngine.Object.op_Inequality` (×3),
   `PazuCore.Message.GetCTAButton` (×1), `RTAInput.TryClickAsync` (×1),
   `RTAStoreTester.<TryClaimItem_Internal>g__TryClickClaimButton|13_2`
   (×1, o filho 020013f9). **Os dois calls PazuCore são código de jogo**
   (`Assembly-CSharp.dll`, fora de qualquer namespace QA).
7. **Chamadas sem nome (51 sites, 18 alvos distintos)** — inclui alvos
   em faixas de código gerenciado (`0x23e2574`, `0x2fc0e34`, `0x2fc0e64`,
   `0x2fda800`, `0x3077750`, `0x3077980`) além dos helpers de runtime
   (`0x1b88xxx`, `0x3f93xxx`, `0x1c4d150`, `0x1914dc0`). Como os dois
   calls PazuCore provam que parte dos callees desta janela é código de
   jogo, os alvos gerenciados sem nome tampouco podem ser excluídos de
   ser código de jogo. Ver U1.
8. **Owner .cs — EXISTE e foi lido** — `RTAStoreTester.cs` (10.211 bytes,
   281 linhas, SHA
   `618880f563db70336008dcc528853fee6d26832c16ca425b4963d55d1f728521`):
   - Namespace `PWC.QA.RTA` (linha 1); `public static class RTAStoreTester`
     (linha 3).
   - Struct `private struct <<TryClaimItem_Internal>g__EnsureClaimMade|13_1>d : IAsyncStateMachine`
     (linhas 6–18). Campos: `<>1__state` int @0x0 (8),
     `<>t__builder` AsyncTaskMethodBuilder<Boolean> @0x8 (9),
     `<>u__1` TaskAwaiter<Boolean> @0x20 (10). Os offsets batem com o
     desassembly (estado em `[x19]` offset 0x0; awaiter em `[x19, #0x20]`).
   - `MoveNext()` vazio (linha 12); `SetStateMachine` com
     `[DebuggerHidden]` (linhas 14–15).
   - Função de início `<TryClaimItem_Internal>g__EnsureClaimMade|13_1()`
     (`internal static Task<Boolean>`) com `[AsyncStateMachine(...)]`
     (linhas 254–256), corpo vazio no Cpp2IL. **A função de início
     sozinha NÃO certifica o driver da Task.** A máquina é uma função
     local gerada pelo compilador dentro de `TryClaimItem_Internal`
     (máquina pai `<TryClaimItem_Internal>d__13`, filho 02001404, também
     excluído); é acionada de dentro desse pai QA, não diretamente por
     código de jogo — mas seus bytes leem estado vivo da UI do jogo.
   - Vizinhos citados: struct irmã `g__TryClickClaimButton|13_2`
     (linhas 20–32), sua função de início (linhas 258–260),
     `TryClaimItem_Internal(int itemIndex, Item item)` (linhas 277–278),
     lambdas `<TryClaimItem_Internal>b__13_4(Button b)` / `b__13_7`
     (linhas 48, 50) que recebem `UnityEngine.UI.Button`.
   - **Nenhuma menção a `StartCoroutine` no arquivo** (grep: 0). Máquina
     de Task assíncrona, não coroutine Unity.
   - O struct desta máquina **não** tem campos de tipos de jogo (só
     estado, builder, awaiter) — a dependência de código de jogo é
     comportamental (calls PazuCore), não via campos.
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
  `PazuCore.WindowManager.GetActiveWindow` e
  `PazuCore.Message.GetCTAButton` são UI do jogo. A máquina lê a janela
  ativa e seu botão CTA para decidir se o claim foi feito, e ainda chama
  `RTAInput.TryClickAsync` + a irmã `g__TryClickClaimButton|13_2` (que
  clica no botão). **Não fecha** — e aqui o problema não é só ausência
  de prova, é evidência positiva de dependência de UI do jogo.
- **(b) Acionada por código de jogo ou só pelo harness de QA?** — Pelo
  lado do chamador, só o pai QA (`TryClaimItem_Internal`) é visível; não
  há chamador de jogo visível. Mas a máquina depende de estado vivo da
  UI do jogo no lado dos callees, então "só harness de QA" não descreve
  o comportamento medido — **não fecha** como prova de isolamento.
- **(c) Tipos/campos compartilhados com sistemas de jogo?** — Nos campos
  do struct, não. No comportamento, sim: objetos `Message`/`WindowManager`
  do PazuCore e `Button` (UnityEngine.UI) no arquivo dono. A partilha é
  comportamental, não de layout.
- **(d) O motivo de exclusão bate com bytes + .cs?** — Nominalmente sim
  (classe QA, função de teste), mas os bytes mostram dependência direta
  de UI do jogo — a exclusão como "sem dependência exigida" **não** é
  sustentada pelos bytes.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade dos 51 call sites sem alvo (18 alvos distintos),
  em especial os 6 em faixas gerenciadas. Resolve com:
  `metadata_methods.jsonl` ou desassembly somente-leitura no `libil2cpp.so`.
- **U2** — cadeia completa de drivers: quem aguarda a Task<Boolean>
  desta função local e se o pai `TryClaimItem_Internal` é acionado só
  pelo runner de testes QA. Resolve com: cross-references nativas ou
  call-sites em fonte.
- **U3** — se a dependência de UI PazuCore torna a máquina dependência
  exigida da reimplementação (o fluxo de claim da loja precisaria deste
  passo de verificação QA?) ou se é observação descartável. Resolve com:
  reconciliação T024/T025 + decisão de escopo do pai.
- **U4** — dependências T022/T023/T024/T025 (todas pending na rev 2210).
- **U5** — dispatch da jump table (26 entradas) e semântica do caminho
  de exceção (`complete_body_proven: false`).
- **U6** — entrada/factory/ctor (corpo da função de início vazio no
  Cpp2IL; sem bytes de factory/ctor).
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
2. **`bytes: 1380` da spec** é o tamanho da janela de inspeção
   (`inspection.bytes`), não o tamanho do arquivo JSON (69.627 bytes).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente**.
- O aceite do pai **não** está atendido: o registro revê a exclusão
  (parcialmente) e mede a janela de MoveNext, não certifica lifecycle.
- Este é o filho do lote 23 com a evidência mais forte contra a
  exclusão "limpa": dois calls nomeados para UI do jogo. Se a revisão
  aceitar a exclusão mesmo assim, que registre explicitamente que a
  dependência de UI PazuCore foi considerada descartável — este registro
  não afirma isso.
- O gap de alvos sem metadados é sistemático; sem
  `metadata_methods.jsonl`, nenhum filho deste lote fecha a checagem (a)
  por identificação completa.
