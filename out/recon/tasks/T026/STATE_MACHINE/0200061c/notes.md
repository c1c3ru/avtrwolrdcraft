# Notas — T026/STATE_MACHINE/0200061c (sub-lote 1 do lote 1, T026)

Máquina: `<LoadPrice>d__14`, typedef 1562, token `0x0200061c`,
dono `Game.Store.StorePackItemPriceViewer`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1008 bytes, SHA `36682b57d6106666129a3a2c579d897e0b1acb9719dd478e62c884823295e96e`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `3d52394185e0d124801984608df14ab3c616e29b0e43968e5db071f194599ccb`). Cruzamento com o censo: **252/252 endereços alcançáveis, 48/48 calls, 25/25 taken edges idênticos** ao `census.json` (SHA `b16af425efec23342fcfb4e841645667e94043486c425470879d0249aa3fe9e1`). Janela `0x1da0248..0x1da0638`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T9** construída sobre esse desassembly (a maior máquina do sub-lote: 252 instruções):

   - Despacho: `ldr state` em `0x1da02d4`, `cmp #1` → estado 1 (`0x1da0428`), `cbnz -> 0x1da05f8` (qualquer outro estado → `false`). Só há 2 estados (0/1).

   - Estado 0 (`0x1da02e8`): `state=-1`; `IsNullOrEmpty(productName)` → `false` imediato; `GetProductLocalPrice` → `<price>5__2`; se o preço está presente → re-check (T3); se ausente → ramo do preço em cache (T2).

   - Ramo do preço em cache (T2): se `_isoCodeText` é nulo → re-check; senão `PlayerPrefs.GetString(chave, default)`; se em cache e não-vazio → `SetPriceText(cached)` + checagem da segunda chave (se diferente do literal → esconde o GameObject do `_isoCodeText`; se igual → terceira chave + set-text virtual no `_isoCodeText`); depois re-check. `<price>5__2` NÃO é atualizado por esse ramo.

   - Re-check (T3, `0x1da0430`): `IsNullOrWhiteSpace(<price>5__2)` de novo; se presente → finish (T5); se ausente → `GetProductLocalPrice` de novo + yield com um `WaitForSeconds` NOVO a cada retry (duração = literal em `0xb30110`, valor não medido), `state = 1`, `true`. Retry sem limite até o preço aparecer.

   - Finish (T5, `0x1da04a0`): `SetPriceText(<price>5__2)`; `PlayerPrefs.SetString(chave do preço, <price>5__2)`; `GetProductLocalCurrencyCode(productName, out [sp,#8])`; se `_isoCodeText` não é nulo: código != literal → esconde o GameObject; código == literal e preço NÃO contém o literal → set-text virtual com x21 + mostra o GameObject; código == literal e preço contém o literal → esconde o GameObject; depois `SetString` das duas chaves de moeda; `false`. `Current` NÃO é limpo na completude.

   - Os CONTEÚDOS dos literais de string (prefixos de chave GOT `0x41b7000+0x590/+0x598/+0x5a0/+0x5a8`, default GOT `0x41ac000+0xba0`, literal de comparação GOT `0x41af000+0x818`) e da duração do wait (literal `0xb30110`) NÃO foram lidos (U10). Os papéis exatos do retorno vs out-param de `GetProductLocalCurrencyCode` não foram resolvidos (U4).

   - Sumidouro de nulo: 11 `cbz` convergem para `BL 0x1b88980` em `0x1da0634` (última instrução da janela); efeito desconhecido (U1). Helper `0x1b8885c` aparece 2 vezes (`0x1da034c`, `0x1da0504`) — U2.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 27–41; getters com hint `//Length: 8` nas linhas 17/23 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (2264 bytes, SHA `df5bd7c3d1fd43421ce3733094544ee639e8a9c25ee309eb02c11841ccc6f3b9`, re-verificado): classe `d__14` nas linhas 6–41 (5 campos: `productName` +0x20, `<>4__this` +0x28, `<price>5__2` +0x30), factory `LoadPrice(string)` na linha 74. Campos do dono: `_priceBadge` +0x20, `_priceText` +0x28, `_isoCodeText` +0x30, `_pazuCurrencyIcon` +0x38, `_discountOriginalPriceText` +0x40, `_discountGameObjects` +0x48, `_discountText` +0x50, `_loadPriceCoroutine` +0x58, `_itemData` +0x60.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 252 instr., 1008 B, arestas, 49 calls | `census.json` + `census.bin` | `b16af425…` / `36682b57…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `3d523941…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `df5bd7c3…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `inputs/tasks.json` (rev 1918, cópia local) | lido, não modificado |
| Aceite do filho / escopo do lote 1 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null-<>4__this / null-_isoCodeText / null-gameObject / null-<price>5__2 paths.

- **U2** — Helper 0x1b8885c — exact semantics (lazy type initialization guard). No branch count inside it is certified in this contract.

- **U3** — Unity scheduler semantics of the WaitForSeconds yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: the exact methods behind the two virtual set-text calls on _isoCodeText; the exact signature/roles of GetProductLocalCurrencyCode's return value vs its out param; the body/effects of StorePackItemPriceViewer.SetPriceText.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The contents of the PlayerPrefs key-prefix literals, the default/comparison string literals, and the numeric value of the WaitForSeconds duration literal at 0xb30110.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.