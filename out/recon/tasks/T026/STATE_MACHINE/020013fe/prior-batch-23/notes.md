# Notas — T026/STATE_MACHINE/020013fe (filho 4/5 do lote 23)

Máquina: `<<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d`,
typedef 5115, token `0x020013fe`, dono `PWC.QA.RTA.RTAStoreTester`. Base:
fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`,
disposição `excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Uso somente-leitura do `libil2cpp.so` via HTTP range fetches
apenas para resolver a jump table, conforme a tarefa.

**Veredito: PARTIAL.** As checagens (a) e (c) falham afirmativamente: os
callees nomeados alcançam sistemas vivos do jogo — `PWC.UGC.UGCManager.ToggleEditMode`
(alterna o modo de edição UGC do jogo) e
`SceneManager.GetActiveScene` / `Scene.get_name` (lê a cena ativa) — e o
closure da máquina carrega tipos de jogo (`Item`,
`StoreClaimItemCloudResponse`). Somam-se 143 dos 162 call sites sem
identificação. **Destaque positivo desta rodada: o dispatch de estados
via jump table FOI resolvido** (tabela de bytes no `.rodata` do
`libil2cpp.so`, estados 0–4 mapeados para os 5 blocos de resume e
validados contra os offsets de awaiter do `.cs`) — mas isso não fecha a
prova de dependência. `hidden_dependency_proof = NOT PROVEN`. O filho
segue pending, documentado. Nenhum contrato semântico de lifecycle foi
fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `census_020013fe.json` (170.517 bytes em disco, SHA
   `89b9d268e28a74b0d2d25f1a0d638d648efd0abb71b441f14ed9489f219cda93`,
   confere com a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método
   MoveNext: `method_definition_index` 29025, token `0x06007162`, rid
   29026, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x2225aec`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x2225aec`, exclusive stop `0x2226884`, 3480 bytes, SHA
   `08fa1a9c7e847666bfd08b19c06d8fc3202098def98d02eb48a6eed029e1c37e`,
   `next_metadata_start: 0x2226884`, capped false,
   `complete_body_proven: false`. 777 instruções alcançáveis no grafo do
   censo (804 com os blocos de resume resolvidos — ver item 4),
   `exception_edges_recovered: false`, `unknown_control: []`.
2. **Bin + desassembly independente** — `census_020013fe.bin` (3480 bytes,
   SHA confere com `inspection.sha256`). Varredura linear com capstone
   5.0.7 a partir de `0x2225aec`: 870 instruções, 0 gaps; última
   instrução `bl #0x1914dc0` em `0x2226880`. Contagem estrita de arestas
   do censo, conferida: fallthrough 764, taken 85, BR 1 (site `0x2225cd0`,
   alvo null no censo), RET 1 (site `0x22264d0`), total 851. BR e RET
   nomeados separadamente, nunca contados como taken. Todos os 162 sites
   BL do censo foram confirmados como instruções BL nos endereços
   citados; a lista de chamadas do censo bate exatamente com a varredura.
   O `br x10` em `0x2225cd0` foi confirmado na varredura — é o único
   desvio indireto da janela.
3. **Forma do fluxo** (fatos, sem semântica de estados além do dispatch
   resolvido): prólogo em `0x2225aec` com guardas de inicialização
   estática; leitura do campo de estado em `[x19]` (offset `0x0`),
   `cmp w8, #4` com `b.hi` para `0x2226008` (estados acima de 4), depois
   o dispatch por tabela de bytes (item 4). Sequência nomeada:
   `PWC.UGC.UGCManager.ToggleEditMode` (BL `0x2226134`),
   `SceneManager.GetActiveScene` (BL `0x2226154`) + `Scene.get_name`
   (BL `0x2226164`) com comparação `String.op_Equality` do nome da cena
   (BL `0x2226190`), `RTAInput.TryClickAsync` (BL `0x222653c`),
   `RTAGameUtils.WaitUntilScenesLoadedAsync` (BL `0x2225edc`) e
   `TryClickBackButtonAsync` (BL `0x22265d4`),
   `RTATasksUtils.SafeDelayAsync` (BL `0x2225d0c`) e `WaitUntilAsync`
   (BL `0x2226424`), maquinaria de await (`GetAwaiter`/`get_IsCompleted`/
   `GetResult`). Awaiters guardados em `[x19, #0x30]` / `#0x38` / `#0x40`
   (batem com os offsets `0x30`/`0x38`/`0x40` do `.cs`). RET em
   `0x22264d0`; handler de exceção a partir de `0x22267c4`.
4. **Jump table de estados — RESOLVIDA**: código de dispatch em
   `0x2225ca4`–`0x2225cd0` (`ldr w8, [x19]`; `cmp w8, #4`;
   `b.hi #0x2226008`; `adrp x9, #0xb56000`; `add x9, x9, #0x68d`;
   `adr x10, #0x2225cd4`; `ldrb w11, [x9, x8]`;
   `add x10, x10, x11, lsl #2`; `br x10`). A tabela de bytes está em
   vaddr `0xB5668D` no primeiro segmento PT_LOAD (R, delta 0) do
   `libil2cpp.so` — file offset 11888269, buscada por HTTP range
   (`bytetable.bin`, 16 bytes, SHA
   `e612a5dfe0573c1d56f53934969b23d85bb379e07af965c7360f9e837c425de8`).
   Bytes para estados 0–4: `[0, 65, 48, 59, 42]`, mapeando estado 0 →
   `0x2225cd4`, 1 → `0x2225dd8`, 2 → `0x2225d94`, 3 → `0x2225dc0`,
   4 → `0x2225d7c`. Validação cruzada: cada bloco de resume lê o awaiter
   no offset que o `.cs` atribui àquele campo (`0x30`/`0x38`/`0x40`), e
   os valores `[0, 65, 48, 59, 42]` são exatamente os offsets dos 5
   blocos a partir da base `0x2225cd4`. O build do `.so` foi confirmado
   idêntico ao do censo: 16 bytes em vaddr `0x2225aec` (file offset
   35789548) são byte-idênticos ao início do `.bin` (`codecheck.bin`).
   Com a tabela resolvida, o conjunto alcançável sobe de 777 para 804
   instruções (os 27 words dos blocos de resume). Nota de método: o
   operando `#0xb56000` impresso pelo capstone para o `adrp` é o alvo
   absoluto da página, não um offset relativo — duas leituras erradas
   (vaddr `0x2d7b68d` e file offset 11894669) foram descartadas após os
   bytes buscados não formarem tabela; só o fetch verificado está
   registrado. Os headers ELF (`so_head.bin`, 4096 bytes por range)
   confirmam a magia ELF e os deltas: RX delta `0x4000`, R delta 0.
5. **Tabela de exceção — NÃO resolvida**: 66 entradas em
   `0x22266bc`–`0x22267c0`, todas decodificando como `b #0x22267c4`
   (handler em `0x22267c4`: `mov x20, x0; cmp w1, #1; ...`). Entrada por
   fallthrough após a sequência de BLs em `0x2226688`–`0x22266b4`
   (`0x1b88980`/`0x1b88988`) e o `b` em `0x22266b8`; como uma entrada é
   selecionada **não foi recuperado**. O censo exclui corretamente as 66
   palavras das instruções alcançáveis.
6. **file_offset** — delta `0x4000` re-derivado dos próprios
   `metadata_targets` do censo deste filho: 19 de 19 dão
   vaddr − file_offset = `0x4000`; confirmado independentemente pelos
   program headers ELF (RX LOAD: offset `0x1910d6c`, vaddr `0x1914d6c`)
   e pelo code-check byte-idêntico. MoveNext: vaddr `0x2225aec` →
   file_offset `0x2221aec`. Atenção: a tabela de bytes do `.rodata`
   usa delta 0, não `0x4000` — a distinção foi necessária para a
   resolução. Os file_offsets dos calls sem alvo foram derivados como
   vaddr − `0x4000` e estão marcados como derivados no `result.json`.
7. **Chamadas nomeadas (19 sites)** — `UnityEngine.Object.op_Inequality`
   (×1), `PWC.UGC.UGCManager.ToggleEditMode` (×1),
   `SceneManager.GetActiveScene` (×1), `Scene.get_name` (×1),
   `System.String.op_Equality` (×1), `UnityEngine.Object.op_Equality`
   (×2), `System.String.Concat` (×3), `RTAInput.TryClickAsync` (×1),
   `RTATasksUtils.SafeDelayAsync` (×1), `Task.GetAwaiter` (×1),
   `TaskAwaiter.get_IsCompleted` (×1), `TaskAwaiter.GetResult` (×1),
   `RTAGameUtils.WaitUntilScenesLoadedAsync` (×1),
   `System.String.IsNullOrEmpty` (×1), `RTATasksUtils.WaitUntilAsync`
   (×1), `RTAGameUtils.TryClickBackButtonAsync` (×1).
   **`PWC.UGC.UGCManager.ToggleEditMode` e os reads de cena são sistemas
   do jogo** (`Assembly-CSharp.dll` / `UnityEngine.CoreModule.dll`, fora
   de qualquer namespace QA). Note que `RTAGameUtils.WaitUntilScenesLoadedAsync`
   e `TryClickBackButtonAsync` são os filhos 0200140d e 0200140a do mesmo
   lote 23 (também excluídos, pendentes).
8. **Chamadas sem nome (143 sites, 29 alvos distintos)** — inclui alvos
   em faixas de código gerenciado (`0x23ede24`, `0x23fd3f4`, `0x23ff53c`,
   `0x250e30c`, `0x25bb11c`, `0x2b2b114`, `0x2fc0e34`, `0x2fc0e64`,
   `0x2fc1134`, `0x2fc1164`, `0x2fda800`, `0x2fdf860`, `0x307bb90`,
   `0x307bdc0`) além dos helpers de runtime (`0x1b88xxx`, `0x1b88970`,
   `0x1b88980`, `0x1b88988`, `0x3f93xxx`, `0x1c4d150`, `0x1914dc0`). Ver U1.
9. **Owner .cs — EXISTE e foi lido** — `RTAStoreTester.cs` (10.211 bytes,
   281 linhas, SHA
   `618880f563db70336008dcc528853fee6d26832c16ca425b4963d55d1f728521`,
   mesmo arquivo dos irmãos 020013f8/020013f9):
   - Namespace `PWC.QA.RTA` (linha 1); `public static class RTAStoreTester`
     (linha 3).
   - Struct `private struct <<TestStorePackItemAsync_Internal>g__ClickStoreButton|1>d : IAsyncStateMachine`
     (linhas 81–96). Campos: `<>1__state` int @0x0 (83),
     `<>t__builder` AsyncTaskMethodBuilder<String> @0x8 (84),
     `<>4__this` <>c__DisplayClass12_0 @0x20 (85),
     `<sceneName>5__2` string @0x28 (86),
     `<>u__1` TaskAwaiter<Boolean> @0x30 (87),
     `<>u__2` TaskAwaiter @0x38 (88),
     `<>u__3` TaskAwaiter<String> @0x40 (89). Os offsets batem com o
     desassembly (estado em `[x19]` offset 0x0; awaiters em
     `[x19, #0x30/#0x38/#0x40]`; `<>4__this` lido de `[x19, #0x20]`).
   - `MoveNext()` vazio (linha 91); `SetStateMachine` com
     `[DebuggerHidden]` (linhas 93–94).
   - Função de início
     `<TestStorePackItemAsync_Internal>g__ClickStoreButton|1()`
     (`internal Task<String>`) com `[AsyncStateMachine(...)]` (linhas
     105–106), corpo vazio no Cpp2IL. **A função de início sozinha NÃO
     certifica o driver da Task.** A máquina é uma função local gerada
     pelo compilador dentro de `TestStorePackItemAsync_Internal`
     (máquina pai `<TestStorePackItemAsync_Internal>d__12`, filho
     02001403, também excluído; struct do pai nas linhas 180–213, com
     campos de tipos de jogo: `Item` (184), `DeliverySystemDrone` (201),
     `LevelDropArea` (202), `LevelItem`/`List<LevelItem>` (203–204),
     `LevelPDBulkDataShopPack` (206)).
   - Closure `<>c__DisplayClass12_0`: `response`
     StoreClaimItemCloudResponse @0x10 (98), `item` Item @0x18 (99).
   - **Nenhuma menção a `StartCoroutine` no arquivo** (grep: 0). Máquina
     de Task assíncrona, não coroutine Unity.
10. **Fila (rev 2210)** — registro do filho em `tasks_main.json` (SHA
    `c1c36dfa…`, confere com a base): estado `pending`, dependências
    `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
    `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
    retain inventory and review dependencies." Lido apenas; não
    modificado.
11. **Inputs externos** — `out/recon/il2cpp/libil2cpp.so`: 404;
    `out/recon/il2cpp/global-metadata.dat`: 404;
    `out/recon/il2cpp/metadata_methods.jsonl`: 404 (todos confirmados
    nesta sessão, no filho 1 do lote). `il2cpp_in/libil2cpp.so`: HTTP 200
    — usado somente-leitura por range fetches nesta rodada (tabela de
    bytes, headers ELF, code-check); o arquivo inteiro (74 MB) **não**
    foi baixado.

## A checagem central, item a item

- **(a) Callees alcançam código de jogo?** — **Sim, afirmativamente**:
  `PWC.UGC.UGCManager.ToggleEditMode` alterna o modo de edição UGC do
  jogo; `SceneManager.GetActiveScene`/`Scene.get_name` leem a cena ativa
  e o nome é comparado com `String.op_Equality`. A máquina ainda aciona
  cliques (`RTAInput.TryClickAsync`, `TryClickBackButtonAsync`) e esperas
  de cena (`WaitUntilScenesLoadedAsync`). **Não fecha.**
- **(b) Acionada por código de jogo ou só pelo harness de QA?** — Pelo
  lado do chamador, só a cadeia QA (`TestStorePackItemAsync_Internal` →
  esta função local) é visível; não há chamador de jogo visível. Mas a
  máquina alterna e lê sistemas vivos do jogo no lado dos callees —
  **não fecha** como prova de isolamento.
- **(c) Tipos/campos compartilhados com sistemas de jogo?** — **Sim**:
  o closure `<>4__this` carrega `Item` e `StoreClaimItemCloudResponse`
  (linhas 98–99); o campo `<sceneName>5__2` guarda o nome da cena lida
  do jogo; o pai carrega `DeliverySystemDrone`, `LevelDropArea`,
  `LevelItem`, `LevelPDBulkDataShopPack`.
- **(d) O motivo de exclusão bate com bytes + .cs?** — Nominalmente sim
  (classe QA, função de teste), mas os bytes mostram dependência direta
  de sistemas do jogo (UGC, cenas) — a exclusão como "sem dependência
  exigida" **não** é sustentada pelos bytes.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade dos 143 call sites sem alvo (29 alvos distintos),
  em especial os 14 em faixas gerenciadas. Resolve com:
  `metadata_methods.jsonl` ou desassembly somente-leitura no `libil2cpp.so`.
- **U2** — cadeia completa de drivers: quem aguarda a Task<String>
  desta função local e se o pai `TestStorePackItemAsync_Internal` é
  acionado só pelo runner de testes QA. Resolve com: cross-references
  nativas ou call-sites em fonte.
- **U3** — se a dependência de sistemas do jogo (UGC edit mode, cenas,
  closure com `Item`/`StoreClaimItemCloudResponse`) torna a máquina
  dependência exigida da reimplementação ou se é acionamento descartável.
  Resolve com: reconciliação T024/T025 + decisão de escopo do pai.
- **U4** — dependências T022/T023/T024/T025 (todas pending na rev 2210).
- **U5** — **dispatch de estados: RESOLVIDO** (tabela `[0, 65, 48, 59, 42]`,
  estados → blocos de resume). Permanece desconhecida a semântica do
  caminho de exceção (tabela de 66 entradas, `complete_body_proven: false`).
- **U6** — entrada/factory/ctor (corpo da função de início vazio no
  Cpp2IL; sem bytes de factory/ctor; qual closure `<>4__this` é passado
  não foi medido).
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
   SHA `b63661fa…`). SHA/tamanho completos não foram re-verificados aqui
   (só ranges).
2. **`bytes: 3480` da spec** é o tamanho da janela de inspeção
   (`inspection.bytes`), não o tamanho do arquivo JSON (170.517 bytes).
3. **Contagem alcançável do censo é um limite inferior**: o censo diz 777
   instruções alcançáveis com o BR sem alvo; com a tabela resolvida, os
   5 blocos de resume (27 words) são alcançáveis — conjunto resolvido de
   804 instruções. A tabela de exceção (66 words) continua sendo dados.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente**.
- O aceite do pai **não** está atendido: o registro revê a exclusão
  (parcialmente) e mede a janela de MoveNext com o dispatch resolvido,
  não certifica lifecycle.
- A resolução da jump table é o resultado técnico mais forte do lote 23
  até aqui e é reutilizável: o método (adrp absoluto + delta de segmento
  + range fetch + validação cruzada com offsets do `.cs`) serve para os
  demais filhos com `br` não resolvido. O erro de leitura do operando
  `adrp` (alvo absoluto vs. offset relativo) e o slip decimal estão
  documentados no `result.json` para que a revisão não repita o caminho
  errado.
- O gap de alvos sem metadados é sistemático; sem
  `metadata_methods.jsonl`, nenhum filho deste lote fecha a checagem (a)
  por identificação completa.
