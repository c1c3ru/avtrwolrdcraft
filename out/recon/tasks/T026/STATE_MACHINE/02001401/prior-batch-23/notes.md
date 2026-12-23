# Notas — T026/STATE_MACHINE/02001401 (filho 5/5 do lote 23)

Máquina: `<CacheStoreDataItems>d__10`, typedef 5119, token `0x02001401`,
dono `PWC.QA.RTA.RTAStoreTester`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** A checagem (a) falha afirmativamente: os callees
nomeados alcançam o sistema vivo de loja do jogo —
`Game.Store.StoreManager.GetStoreData` (lê o catálogo da loja) e
`Item.IsRequireRealMoneyPurchase` (classifica itens) — ou seja, toda a
função da máquina é fotografar dados vivos da loja para os testes. O
closure ainda segura um objeto `StoreData` do jogo. Somam-se 124 dos 131
call sites sem identificação. A exclusão registrada bate nominalmente com
a classe dona (`PWC.QA.RTA`), mas `hidden_dependency_proof = NOT PROVEN`.
O filho segue pending, documentado. Nenhum contrato semântico de
lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `census_02001401.json` (142.308 bytes em disco, SHA
   `27065dccdb44dadbf5342e18ae3c5ef5917a6a671942c34e6a1509bb65636192`,
   confere com a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método
   MoveNext: `method_definition_index` 29033, token `0x0600716a`, rid
   29034, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x2226994`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x2226994`, exclusive stop `0x2227570`, 3036 bytes, SHA
   `8daf47ad9734de6dab1136ff357baccf3f5c6a064b053264c585bdf4c8d2b845`,
   `next_metadata_start: 0x2227570`, capped false,
   `complete_body_proven: false`. 668 instruções alcançáveis,
   `exception_edges_recovered: false`, `unknown_control: []`.
2. **Bin + desassembly independente** — `census_02001401.bin` (3036 bytes,
   SHA confere com `inspection.sha256`). Varredura linear com capstone
   5.0.7 a partir de `0x2226994`: 759 instruções, 0 gaps; última
   instrução `bl #0x1914dc0` em `0x222756c`. Contagem estrita de arestas
   do censo, conferida: fallthrough 643, taken 94, RET 1 (site
   `0x2227348`; RET nomeado separadamente, nunca contado como taken),
   total 738. Todos os 131 sites BL do censo foram confirmados como
   instruções BL nos endereços citados; a lista de chamadas do censo
   bate exatamente com a varredura.
3. **Forma do fluxo** (fatos, sem semântica de estados): prólogo em
   `0x2226994` (`sub sp, sp, #0xe0`) com guardas de inicialização
   estática; leitura do campo de estado em `[x19]` (w26) com `cbz` para
   `0x2226dbc` (estado 0); o caminho de estado ≠ 0 constrói o closure
   `<>c__DisplayClass10_0` (`System.Object..ctor` BL `0x2226bb4`,
   `System.Action..ctor` BL `0x2226ce4`) e chama
   `Game.Store.StoreManager.GetStoreData` (BL `0x2226cf8`) seguido de
   `RTATasksUtils.WaitUntilAsync` (BL `0x2226d40`); um loop longo sobre
   os dados da loja chama `Item.IsRequireRealMoneyPurchase` (BL
   `0x2226ff0`) e filtra itens para o conjunto em cache; conclusão via
   `AsyncTaskMethodBuilder.SetResult` (BL `0x2227328`) e RET em
   `0x2227348`; caminho de exceção via `AsyncTaskMethodBuilder.SetException`
   (BL `0x222751c`) com BLs finais (`0x222755c`–`0x222756c`) sem RET após
   eles. Nenhum valor de estado, yield ou transição é afirmado.
4. **Regiões não alcançáveis — NÃO resolvidas**: 91 words em 6 regiões
   (`0x2227124`–`0x2227184`, `0x22271c8`–`0x22271e8`,
   `0x2227208`–`0x2227254`, `0x2227354`–`0x2227358`,
   `0x22273d0`–`0x2227450`, `0x222755c`–`0x2227560`) fora do conjunto
   alcançável do censo. Diferente dos filhos 1–4, elas **não**
   decodificam como uma tabela uniforme de `b` (decodificadas como
   `b`, dão alvos espalhados, inclusive endereços negativos; as regiões
   contêm instruções `mov` e outro código). Não há `br`/`blr` na janela,
   então nenhum dispatch foi recuperado aqui — o método de tabela
   `.rodata` usado no filho 020013fe não foi aplicado porque nenhuma
   instrução de dispatch na janela aponta para uma tabela. Arestas taken
   entram nas regiões em `0x2227188`, `0x2227198`, `0x2227388`,
   `0x2227454` e `0x2227474`, então pelo menos parte das palavras é
   código — mas quais, e por qual dispatch, não foi estabelecido. Ver U5.
5. **file_offset** — delta `0x4000` re-derivado dos próprios
   `metadata_targets` do censo deste filho: 7 de 7 dão
   vaddr − file_offset = `0x4000`. MoveNext: vaddr `0x2226994` →
   file_offset `0x2222994`. Os file_offsets dos calls sem alvo foram
   derivados como vaddr − `0x4000` e estão marcados como derivados no
   `result.json`.
6. **Chamadas nomeadas (7 sites)** — `System.Object..ctor` (×1),
   `System.Action..ctor` (×1), `Game.Store.StoreManager.GetStoreData`
   (×1), `RTATasksUtils.WaitUntilAsync` (×1),
   `Item.IsRequireRealMoneyPurchase` (×1),
   `AsyncTaskMethodBuilder.SetResult` (×1),
   `AsyncTaskMethodBuilder.SetException` (×1).
   **`Game.Store.StoreManager.GetStoreData` e `Item.IsRequireRealMoneyPurchase`
   são o sistema de loja do jogo** (`Assembly-CSharp.dll`, namespaces
   `Game.Store` e raiz — fora de qualquer namespace QA).
7. **Chamadas sem nome (124 sites, 33 alvos distintos)** — inclui alvos
   em faixas de código gerenciado (`0x24cf89c`, `0x25c1828`, `0x29bb8d0`,
   `0x29bb8d4`, `0x29c0b1c`, `0x29c0b20`, `0x2b2b114`, `0x2b531ec`,
   `0x2b543f0`, `0x2b5aab0`, `0x2c5438c`, `0x2c54c0c`, `0x2ca41f8`,
   `0x2cf044c`, `0x2cf12b4`, `0x2fc0e34`, `0x2fc0e64`, `0x2fda800`,
   `0x30d7e38`) além dos helpers de runtime (`0x1b88xxx`, `0x1b88970`,
   `0x1b88978`, `0x1b88980`, `0x3f93xxx`, `0x1c4d150`, `0x1914dc0`). Os
   pares `0x29bb8d0`/`0x29bb8d4` e `0x29c0b1c`/`0x29c0b20` (4 bytes de
   distância) parecem acessores relacionados de um mesmo tipo de jogo.
   Ver U1.
8. **Owner .cs — EXISTE e foi lido** — `RTAStoreTester.cs` (10.211 bytes,
   281 linhas, SHA
   `618880f563db70336008dcc528853fee6d26832c16ca425b4963d55d1f728521`,
   mesmo arquivo dos irmãos 020013f8/020013f9/020013fe):
   - Namespace `PWC.QA.RTA` (linha 1); `public static class RTAStoreTester`
     (linha 3).
   - Struct `private struct <CacheStoreDataItems>d__10 : IAsyncStateMachine`
     (linhas 139–152). Campos: `<>1__state` int @0x0 (141),
     `<>t__builder` AsyncTaskMethodBuilder @0x8 (142),
     `<>8__1` <>c__DisplayClass10_0 @0x20 (143),
     `<_cachedIndexes>5__2` HashSet<Int32> @0x28 (144),
     `<>u__1` TaskAwaiter<Boolean> @0x30 (145). Os offsets batem com o
     desassembly (estado em `[x19]` offset 0x0; closure guardado em
     `[x19, #0x20]`).
   - `MoveNext()` vazio (linha 147); `SetStateMachine` com
     `[DebuggerHidden]` (linhas 149–150).
   - Função de início `CacheStoreDataItems()` (`public static Task`) com
     `[AsyncStateMachine(typeof(<CacheStoreDataItems>d__10))]` (linhas
     262–263), corpo vazio no Cpp2IL. **A função de início sozinha NÃO
     certifica o driver da Task.** É um ponto de entrada público da
     classe QA (não uma função local de outra máquina); quem chama
     `CacheStoreDataItems()` a aciona — nenhum chamador é visível no
     arquivo dono. O irmão `StartTestAsync` (linhas 271–272) é um
     candidato por nome e por fluxo (cache primeiro, depois teste), mas a
     chamada **não** é visível e **não** é afirmada.
   - Closure `<>c__DisplayClass10_0` (linhas 55–65): `storeData`
     StoreData @0x10 (57); membros `<CacheStoreDataItems>b__0()` (61) e
     `b__1()` (63).
   - Struct irmão `<StartTestAsync>d__11` (linhas 155–177) com
     `List<ValueTuple`2<Int32, Item>> items` (160) e `Item <item>5__7`
     (168) — tipos de jogo no irmão que plausivelmente consome os dados
     em cache.
   - **Nenhuma menção a `StartCoroutine` no arquivo** (grep: 0). Máquina
     de Task assíncrona, não coroutine Unity.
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
    — ver Divergências. O `.so` não foi baixado nem usado nesta rodada
    (nenhuma instrução de dispatch na janela aponta para uma tabela).

## A checagem central, item a item

- **(a) Callees alcançam código de jogo?** — **Sim, afirmativamente**:
  `Game.Store.StoreManager.GetStoreData` lê o catálogo vivo da loja e
  `Item.IsRequireRealMoneyPurchase` classifica itens do jogo. A máquina
  existe para fotografar o estado vivo da loja. **Não fecha.**
- **(b) Acionada por código de jogo ou só pelo harness de QA?** — Nenhum
  chamador visível; `CacheStoreDataItems()` é `public static`, então em
  princípio qualquer chamador poderia acioná-la. O candidato por nome
  (`StartTestAsync`) é QA, mas sem corpo verificável — **não fecha**.
- **(c) Tipos/campos compartilhados com sistemas de jogo?** — **Sim**:
  o closure segura `StoreData` (linha 57); o campo
  `<_cachedIndexes>5__2` é o conjunto de índices em cache produzido a
  partir dos dados vivos da loja; o irmão `StartTestAsync` segura
  `Item`.
- **(d) O motivo de exclusão bate com bytes + .cs?** — Nominalmente sim
  (classe QA, função de teste), mas os bytes mostram dependência direta
  do estado vivo da loja do jogo — a exclusão como "sem dependência
  exigida" **não** é sustentada pelos bytes.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade dos 124 call sites sem alvo (33 alvos distintos),
  em especial os 19 em faixas gerenciadas. Resolve com:
  `metadata_methods.jsonl` ou desassembly somente-leitura no `libil2cpp.so`.
- **U2** — quem chama o ponto de entrada público `CacheStoreDataItems`
  e aguarda sua Task. Resolve com: cross-references nativas ou
  call-sites em fonte.
- **U3** — se a dependência de loja viva (`GetStoreData`,
  `IsRequireRealMoneyPurchase`, closure `StoreData`, índices em cache)
  torna a máquina dependência exigida da reimplementação (a loja
  precisaria deste passo de cache?) ou se é fixture de QA descartável.
  Resolve com: reconciliação T024/T025 + decisão de escopo do pai.
- **U4** — dependências T022/T023/T024/T025 (todas pending na rev 2210).
- **U5** — dispatch e conteúdo das 6 regiões não alcançáveis (91 words)
  e semântica do caminho de exceção (`complete_body_proven: false`).
- **U6** — entrada/factory/ctor (corpo da função de início vazio no
  Cpp2IL; sem bytes de factory/ctor).
- **U7** — fronteira QA: se os testes RTA de loja chegam a rodar no
  build enviado, em que trigger, e se os dados em cache chegam a ser
  lidos por código do jogo.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## Divergências encontradas

1. **Spec desatualizada — `libil2cpp.so`**: a spec diz
   `out/recon/il2cpp/libil2cpp.so` 404 "not versioned; user PC/Drive
   only". O caminho `out/recon/il2cpp/` é de fato 404, mas o arquivo
   **está** versionado no main em `il2cpp_in/libil2cpp.so` (HTTP 200
   confirmado nesta sessão; BASE_NOTE: commit d59ef7f3, 74.680.624 bytes,
   SHA `b63661fa…`). SHA/tamanho não foram re-verificados aqui.
2. **`bytes: 3036` da spec** é o tamanho da janela de inspeção
   (`inspection.bytes`), não o tamanho do arquivo JSON (142.308 bytes).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente**.
- O aceite do pai **não** está atendido: o registro revê a exclusão
  (parcialmente) e mede a janela de MoveNext, não certifica lifecycle.
- Este filho é o que mais depende de estado vivo do jogo no lote 23:
  ele não apenas lê UI (como 020013f8/020013f9) nem alterna um modo
  (como 020013fe) — ele fotografa o catálogo da loja (`GetStoreData`) e
  classifica itens por compra com dinheiro real. Se a revisão aceitar a
  exclusão mesmo assim, que registre explicitamente que essa dependência
  de loja viva foi considerada descartável — este registro não afirma isso.
- O gap de alvos sem metadados é sistemático; sem
  `metadata_methods.jsonl`, nenhum filho deste lote fecha a checagem (a)
  por identificação completa.
