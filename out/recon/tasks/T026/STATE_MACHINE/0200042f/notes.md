# Notas — T026/STATE_MACHINE/0200042f (sub-lote 17 do lote 4, T026)

Máquina: `<UpdateFeedViewWhenFinishedGetNewData>d__18`, typedef 1069, token `0x0200042f`,
dono `PazuCore.AF.Feed.FeedView`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1908 bytes, SHA `7582135cc3639c02fed5c3a0ea6c28056653deb4b465307558e18a797191e3ea`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **441/441 endereços alcançáveis, 87/87 calls, arestas taken idênticas (52/52)** ao `census.json` (SHA `78aad309c198fb6062d923ce22e00664dc97aa7b628ec2729bbff2491e47959b`). Janela `0x1d1cff0..0x1d1d764`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Um único `ret` em `0x1d1d614`. O desassembly linear tem 477 instruções — as 36 extras (35 trampolins mortos + 1 `mov` morto) são a divergência documentada abaixo; nenhuma contém call e nenhuma é alvo de aresta medida.

2. **Tabela de transições T0–T13** construída sobre esse desassembly:

   - Despacho (T1): guarda lazy-init (flag `[0x44fa000+0x22b]`, 20 `BL 0x1b886e8`); `ldr state` em `0x1d1d11c`, `cmp #2` → estado 2 (`0x1d1d220`), `cmp #1` → estado 1 (`0x1d1d158`), `cbnz -> 0x1d1d5f4` (qualquer outro estado → `false`). Despacho por `cmp` encadeado — **sem jump table**.

   - Estado 0 (T2): `Current=null` (`0x1d1d134`), `state=-1` transitório, write barrier, `state=1`, `return true`. Yield imediato com `Current=null`.

   - Estado 1 (T3): `state=-1`; constrói/cacheia o `Func<bool>` `<>9__18_0` (+0x10, owner.cs line 10; alvo presumido `<>c.<UpdateFeedViewWhenFinishedGetNewData>b__18_0`, owner.cs line 18, NÃO provado); `WaitWhile..ctor` em `0x1d1d1fc` (identidade por metadados do censo); `Current=WaitWhile`, `state=2`, `return true`.

   - Estado 2, prólogo (T4): `state=-1`; segundo guarda lazy-init (flag `[0x44fa000+0x272]`, 1 call); `_feedItemModels` carregado por cadeia de deref (static `[0x41b3000+0x8e8]` → … → `[x8,#0x10]`) e gravado em `<>4__this+0x80` (owner.cs line 124); `_scrollRect` null-check; se `[FeedView,#0x20]==2`, âncora = `Transform.GetChild([scrollRect,#0x20], Convert.ToInt32(_landscapeRightContent != 0))` em `[sp,#0x10]`; enumerador aberto pelo presumido `List<FeedItemData>.GetEnumerator` em `0x1d1d2fc`, struct de 24 bytes copiado para `sp+0x30`. O enumerador é **local de pilha** — esta máquina não tem campo `<>7__wrap` (owner.cs lines 77–79 listam só 3 campos).

   - Loop (T5–T9): `MoveNext` do enumerador em `0x1d1d34c`; `false` → dispose + `return false` (T10). Por item: aloca `<>c__DisplayClass18_0`, `itemModel = [sp,#0x40]` (terceira palavra do struct do enumerador, lida após `MoveNext` bem-sucedido; tipo `FeedItemData`, owner.cs line 25); constrói o predicado (alvo presumido `b__1`, owner.cs line 29); busca em `_feedItems` via call em forma de Find (`0x2cf0d84`); `Object.op_Equality(result, null)` decide: não-nulo → próximo item (já existe); nulo → cria o item (T7). Criação: orientação `[itemModel,#0x14]` — 1 → prefab landscape (+0x50), 2 → prefab portrait (+0x48), outro → log de erro (T8: `Enum.ToString` + `String.Concat` + `SystemLogError`, volta ao loop); `Instantiate` presumido, `GetComponent` presumido, `FeedItemView.SetModel(itemModel)` (metadados), `SetTexture` ×2, `OnItemReady` ×2, append em `_feedItems` com crescimento se cheio; toggle de `_landscapeRightContent` (+0x88) e recomputo da âncora quando `[FeedView,#0x20]==2` (T9).

   - Sumidouro (T11): 23 `cbz` → 18 stubs (`0x1d1d618..0x1d1d65c`), cada um um único `BL 0x1b88980`; efeitos desconhecidos (U1). Fall-through em cadeia chegaria ao trampolim `0x1d1d660` → região finally em `0x1d1d6f0` (T12).

   - Região finally/exceção (T12): `0x1d1d6f0..0x1d1d760`, dentro do conjunto alcançável do censo; ramifica por `w1==1`, disposes do enumerador, última instrução `BL 0x1914dc0` em `0x1d1d760` sem retorno na janela; condições de disparo e identidades dos helpers NÃO provadas (U2/U5).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 94, 99, 102, 105, 108).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__18` nas linhas 75–110 (3 campos); `<>c` linhas 6–18 (`<>9__18_0` +0x10 na linha 10, `b__18_0` na linha 18); `<>c__DisplayClass18_0` linhas 23–29 (`itemModel` `FeedItemData` +0x10 na linha 25, `b__1(FeedItemView)` na linha 29); campos de `FeedView` linhas 113–125 (prefabs +0x48/+0x50, `_scrollRect` +0x58, `_feedItems` +0x78, `_feedItemModels` +0x80, `_landscapeRightContent` bool +0x88); factory `UpdateFeedViewWhenFinishedGetNewData` nas linhas 176–177 com `[IteratorStateMachine]`. O campo int `FeedView+0x20` (comparado com 2) **não é declarado** em `FeedView.cs` — presumido herdado (U10).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

6. **Metadados do censo** — 15 das 87 calls trazem `metadata_targets` com identidade completa (usadas verbatim no contrato): `WaitWhile..ctor`, `Convert.ToInt32` ×2, `Transform.GetChild` ×2, `Object..ctor`, `Object.op_Equality`, `FeedItemView.SetModel`, `FeedTextureComponent.SetTexture` ×2, `FeedTextureComponent.OnItemReady` ×2, `Enum.ToString`, `String.Concat`, `PazuCore.Utils.SystemLogError`. O delta vaddr→file_offset (0x4000) é confirmado por esses alvos (ex.: `SetModel 0x1d1ad34 -> 0x1d16d34`).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 441 instr. (censo), 1908 B, arestas, 87 calls (censo) | `census.json` + `census.bin` | `78aad309…` / `7582135c…` |
| Desassembly MoveNext (esta rodada, 477 instr. lineares) | `move-next.asm.txt` | `da1d81bc…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c955d253…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, verificado contra main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-17.json` | `e7329342…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

**census_reachable_subset_of_linear_disassembly (documentada, não-bloqueante):** o desassembly linear tem 477 instruções; o conjunto alcançável do censo tem 441. As 36 instruções lineares adicionais são 35 trampolins `b 0x1d1d6f0` em `0x1d1d664..0x1d1d6ec` mais 1 `mov x19, x0` morto em `0x1d1d734` (pulado por `b 0x1d1d738` em `0x1d1d730`). Nenhuma é alvo de aresta medida do censo; nenhuma contém call. Os 35 trampolins somariam 35 arestas taken (taken linear 87 vs censo 52); o contrato conta o conjunto strict taken alcançável do censo (52). A região finally `0x1d1d6f0..0x1d1d760` ESTÁ no conjunto alcançável do censo (via fall-through `0x1d1d65c -> 0x1d1d660` e aresta taken `0x1d1d660 -> 0x1d1d6f0`), então as instruções extras não escondem nenhum corpo de estado: o despacho é `cmp` encadeado (sem jump table) e todos os corpos de estado estão no grafo do censo. Nenhuma outra divergência: calls 87/87, taken 52/52, RET `0x1d1d614`, offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de null desta máquina.

- **U2** — Alvos de chamada sem metadados (delegate-constructors, trio do enumerador, Find, Instantiate/GetComponent presumidos, list-grow, helpers da região finally) e guard helper 0x1b8885c; identidades presumidas são formas inferidas de padrões de argumento, NÃO provadas.

- **U3** — Semântica do scheduler Unity (`yield return WaitWhile`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (`SetModel`, `SetTexture`, `OnItemReady`, Instantiate/GetComponent presumidos, trio do enumerador, Find, list-grow, `Convert.ToInt32`, `GetChild`, `Enum.ToString`, `String.Concat`, `SystemLogError`, `op_Equality`) e dos dois predicados (`b__18_0`, `b__1`); em particular o que cada um faz, o que os predicados testam e o texto da mensagem de erro.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção); condições de disparo da região finally T12 e identidades dos seus helpers.

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init, ×21), 0x1b88694 (write barrier, ×6), 0x1b88970 (allocation, ×4), 0x1b8885c (pre-call guard, ×6), 0x1b88978 (região finally, ×2).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. O enumerador é local de pilha e é disposto no caminho normal (T10) e na região finally (T12), mas se o Dispose da máquina limpa `Current` ou `<>4__this` é desconhecido; as mutações em `_feedItems`/`_feedItemModels`/`_landscapeRightContent` persistem após a conclusão.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades/valores estáticos: as classes dos 21 slots GOT de lazy class-init; o static por trás da cadeia de deref de `_feedItemModels` (`[0x41b3000+0x8e8]`); o significado de `FeedView+0x20` (valor 2) e dos valores de orientação 1/2 em `FeedItemData+0x14`; os campos `[scrollRect,#0x20]` e `[itemModel,#0x38]+0x10/+0x18`.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.
