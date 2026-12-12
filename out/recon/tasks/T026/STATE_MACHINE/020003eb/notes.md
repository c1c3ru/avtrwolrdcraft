# Notas — T026/STATE_MACHINE/020003eb (sub-lote 17 do lote 4, T026)

Máquina: `<Start>d__54`, typedef 1001, token `0x020003eb`,
dono `PazuCore.AF.Library.LibraryManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1404 bytes, SHA `87a6dd6f9b02d73c616c37be27bee27a2b1a40ebefddd67469137060a677b109`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. **Divergência documentada**: o desassembly linear decodifica **351** instruções, mas o censo alcança só **338** — o bloco de 13 instruções em `0x1d12db0..0x1d12de0` não tem nenhuma aresta direta de entrada nem chamada no censo (consistente com landing pads de exceção — `exception_edges_recovered=false` — mas NÃO provado); ele foi excluído do grafo contratado e registrado como U12. No grafo contratado: **338/338 endereços alcançáveis, 59/59 calls, arestas taken idênticas (44/44)** ao `census.json` (SHA `bbe9660f96146dcebfd029c278e4db91376eb6fc5d3d1379e0d3d43a1e5eda9b`), RET em `0x1d12e74`. Janela `0x1d12938..0x1d12eb4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T10** construída sobre esse desassembly: despacho: `ldr state` em `0x1d12a3c`, `cmp #2` → estado 2 (`0x1d12be0`), `cmp #1` → estado 1 (`0x1d12b18`), `cbnz -> 0x1d12e54` (qualquer outro estado → `false`). Guarda lazy-init de 17 classes antes do despacho (`0x1d12968-0x1d12a28`). Estado 0 (`0x1d12a58`): `state=-1`; `get_IsEditor`: não-editor → corpo principal e conclusão no 1º call; editor + objeto nulo → corpo principal; editor + objeto → `LoadScene` (w1=1) + yield null (estado 1). Estado 1 (`0x1d12b18`): `state=-1`; predicado `Func<bool>` cacheado no slot +8 (criado via helper `0x2b2b114` se vazio); `WaitUntil` alocado e construído, `Current = WaitUntil`, `state=2`, `return true`. Estado 2 (`0x1d12be0`): `state=-1`; escrita em slot estático (`[0x41af000+0xde0]`, valor de `[0x41b0000+0xf60]`) + barreira; cai no corpo principal. Corpo (`0x1d12c28`): `RefreshSectionsIfNeeded`, `InitFeaturedGames`, `InitSections`, `ForceUpdateCanvases` x2, `FreeLayouts`, `CalculateTexturesLoadingAreaBounds`; loop de seções (campo +0x40 == 5 ou 2 → sequência de helpers + `SetAsFirstSibling` em while; `CorrectContentWidth` por seção); loop de itens (`OnItemReady` por item, callee começa exatamente no fim da janela, `0x1d12eb4`); `PlaySound`; `false`. Sumidouros: 14 `cbz` → `BL 0x1b88980` (`0x1d12e78`/`0x1d12da8`); 2 `b.hs` → `BL 0x1b88988` em `0x1d12e7c`; região final compartilhada `0x1d12e80–0x1d12eb0` (a janela termina dentro dela, em `BL 0x1914dc0`, sem retorno medido — U5). Achado: o `PlaySound` em `0x1d12e50` recebe `x0` sem atribuição no caminho (último item ou coleção) — papéis de receptor/argumento desconhecidos (U2). `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 70–84; getters com hint `//Length: 8` nas linhas 60/66 — hint, não corpo medido).
3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__54` nas linhas 51–86 (3 campos: `<>4__this` +0x20), factory `Start` nas linhas 316–317 com `[IteratorStateMachine]`; display class `<>c` (linhas 6–20: `<>9__54_0` Func<bool> +0x8; `<>9__71_0` Predicate<int> +0x10; `b__54_0` linha 18).
4. **Fila (rev 2124, baixada da main)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 338 instr. (censo), 1404 B, arestas, 59 calls (censo) | `census.json` + `census.bin` | `bbe9660f…` / `87a6dd6f…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `0926624b…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `76e81ca0…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, baixado da main) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `specs_sub-batch-17.json` | `e7329342…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- Linear capstone disassembly decodes 351 instructions, but the flow census reaches only 338: the 13-instruction block at 0x1d12db0..0x1d12de0 (entry stubs 0x1d12db0/0x1d12db4, both b -> 0x1d12db8; cmp w1,#1; b.ne -> 0x1d12e80; BL 0x3f939e0; BL 0x3f939f0; BL 0x29c0b1c; cbz x22 -> 0x1d12d88; BL 0x1b88978) has no incoming direct branch, no br/blr indirect branch exists in the window, and no census edge or call references it. It is excluded from the contracted graph and recorded as U12. All other addresses (338/338), calls (59/59) and strict taken edges (44/44) agree with the census.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null-failure sink) and 0x1b88988 (bounds-failure sink) — exact semantics on the null/bounds paths in this machine.
- **U2** — Unidentified no-metadata call targets (collection/section/item helpers 0x24f13a8, 0x260be90, 0x2cf12b4, 0x29c0b20, 0x29c0b1c, delegate constructor 0x2b2b114, tail helpers 0x1c4d150, 0x1b88978, 0x1914dc0) and the guard helper 0x1b8885c (exact semantics of the pre-call guard), plus the identities of the classes initialized by 0x1b886e8, of the PlaySound receiver/argument, of the state-2 static slot, and of the +8 cached-delegate slot owner.
- **U3** — Unity scheduler semantics of the `yield return null` and `yield return new WaitUntil(predicate)` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed callees (LoadScene, RefreshSectionsIfNeeded, InitFeaturedGames, InitSections, FreeLayouts, CalculateTexturesLoadingAreaBounds, CorrectContentWidth, OnItemReady, PlaySound, WaitUntil..ctor, get_IsEditor, op_Equality, ForceUpdateCanvases, SetAsFirstSibling) and of the <Start>b__54_0 predicate; in particular what makes the predicate return true — the WaitUntil wait terminates only if that callback returns true, which is presumed from WaitUntil semantics, NOT proven — and what PlaySound plays, given its x0 anomaly (U2).
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window); in particular the continuation after the tail region (0x1d12eb0) is unmeasured.
- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation), 0x1b8885c (pre-call guard) and 0x1b88694 (write barrier).
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The allocated WaitUntil object and the cached predicate delegate are left in place on every exit path; the LoadScene started in state 0 persists regardless of a later stop; whether anything cleans them up is unknown.
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — Static identities and values: which scene LoadScene loads, which object sits behind the [0x41ae000+0x780] chain and what its +0x80 field is, which static slot the state-2 store writes and what the value means, what the section/item key statics denote, what PlaySound plays, and which method the delegate points at.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.
- **U12** — 13-instruction region at 0x1d12db0..0x1d12de0, decoded by linear disassembly but unreachable in the flow census — consistent with exception landing pads (entered only via the unrecovered exception table) but NOT proven; it could also be dead code or a compiler-emitted fault block. Excluded from the contracted graph.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, baixado da main HEAD `91983211`).
