# Notas — T026/STATE_MACHINE/02000279 (sub-lote 15 do lote 4, T026)

Máquina: `<RateAppDirect>d__42`, typedef 631, token `0x02000279`,
dono `PazuCore.Utils`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1312 bytes, SHA `31fb96543dfc83a2…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **328/328 endereços alcançáveis, 51/51 calls, arestas taken idênticas (38/38)** ao `census.json` (SHA `c99e8957a086997f…`). Janela `0x1cbf008..0x1cbf528`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T11** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cbf0d8`, `cmp #2` → estado 2 (`0x1cbf164`), `cmp #1` → estado 1 (`0x1cbf1b8`), `cbnz -> 0x1cbf4f8` (qualquer outro estado → `false`). Guarda lazy-init de 15 classes antes do despacho (`0x1cbf028-0x1cbf0cc`).

   - Estado 0, jogo nulo: `GetCurrentGame` em `0x1cbf134` retorna nulo → `SystemLogError` (mensagem estática) → `false`.

   - Estado 0, iOS (`get_IsIOS` em `0x1cbf144`): lê a string de store por `[[[game+0x70]+0x10]+0x28]` (nulo em qualquer elo → `x1=null`); `String.Format` (formato estático) → URL; fora do editor, `IOSPazuAPI.RateApp(url)`; no editor, `Concat` + `SystemLog`. Sempre `false`, sem yield.

   - Estado 0, Android: `GetAndroidStoreUrl` em `0x1cbf2f4` preenche `<url>5__2` (+0x20), `<urlfallback>5__3` (+0x28), `<package>5__4` (+0x30). No editor: monta `string[5]` `[estático, url, estático, urlfallback, estático]` (stores em `0x1cbf338/0x1cbf358/0x1cbf380/0x1cbf3a0/0x1cbf3c8`, cada um com cheque de comprimento para o sumidouro de limite), `Concat` + `SystemLog` → `false`. Fora do editor: cadeia de config estática com `+0x40 == 1` exigido para o Play Review; se `!= 1`, `OpenSpecialUrlAndroid(url, package, urlfallback)` → `false`; se `== 1`, cria `ReviewManager` (alocado em `0x1cbf470`, `.ctor` em `0x1cbf47c`, guardado no holder estático), `RequestReviewFlow` em `0x1cbf4b8` → yield estado 1 com `Current` = request operation.

   - Estado 1 (`0x1cbf1b8`): `state=-1`; `[requestOp+0x14] != 0` → `Enum.ToString` do código (boxed com o klass `ReviewErrorCode`), `SystemLogError`, `OpenSpecialUrlAndroid` → `false`; `== 0` → helper `0x2ea4ba8` devolve o `PlayReviewInfo` (guardado no holder estático), `LaunchReviewFlow` em `0x1cbf29c` → yield estado 2 com `Current` = launch operation.

   - Estado 2 (`0x1cbf164`): `state=-1`; limpa o resultado cacheado no holder estático (`0x1cbf180`); `[launchOp+0x14] == 0` → limpa `+0x38` e `+0x40` → `false` (conclusão normal); `!= 0` → loga o `+0x14` da operação de **request** (não da de launch — medido: o desvio usa o launch, o valor logado é o request), `SystemLogError`, `OpenSpecialUrlAndroid` → `false`.

   - Yields: `Current` é a própria `PlayAsyncOperation` (request em `0x1cbf4d4`, launch em `0x1cbf2b8`, ambos `str` pré-indexado com writeback e barreira); `state` = 1/2 via `stur [x19,#-8]` (`0x1cbf4e4`/`0x1cbf2c8`); retorno `true`.

   - Sumidouros: 9 `cbz` → `BL 0x1b88980` em `0x1cbf520`; 1 `cbz` + 4 `b.ls` (cheques de comprimento do `string[5]`) → `BL 0x1b88988` em `0x1cbf524` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 428–455; getters com hint `//Length: 8` nas linhas 431/437 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__42` nas linhas 418–457 (7 campos: `<url>5__2` +0x20, `<urlfallback>5__3` +0x28, `<package>5__4` +0x30, `<requestFlowOperation>5__5` +0x38 `PlayAsyncOperation<PlayReviewInfo, ReviewErrorCode>`, `<launchFlowOperation>5__6` +0x40 `PlayAsyncOperation<VoidResult, ReviewErrorCode>`), factory `RateAppDirect` nas linhas 831–832 com `[IteratorStateMachine]`. Assinaturas usadas: `GetAndroidStoreUrl(LibraryGame, out url, out urlFallback, out package)` (linha 743), `OpenSpecialUrlAndroid(string url, string package, string fallbackUrl, Action)` (linha 827), `get_IsIOS` (734), `get_IsEditor` (732), `SystemLog` (873), `SystemLogError` (875).

4. **Fila (rev 2124, cópia local verificada da main HEAD 91983211)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 328 instr. (censo), 1312 B, arestas, 51 calls (censo) | `census.json` | `c99e8957…` |
| MoveNext window, 1312 B | `census.bin` | `31fb9654…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `0ff37afa…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `de7e1a8a…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | `bf0d4777…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. Detalhe medido (não é divergência): no estado 2 o desvio usa `[launchOp+0x14]`, mas o código logado é o `[requestOp+0x14]` — o bloco de erro é compartilhado com o estado 1.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88980 (null-failure sink) and 0x1b88988 (bounds-failure sink) — exact semantics on the null/bounds paths in this machine.

- **U2** — Unidentified no-metadata call targets (request-result helper 0x2ea4ba8, array-alloc helper 0x1b887cc) and the identities of the classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of yielding a PlayAsyncOperation and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (GetCurrentGame, GetAndroidStoreUrl, RequestReviewFlow, LaunchReviewFlow, RateApp, SystemLog/LogError, String ops, Enum.ToString); in particular what sets [op+0x14] and what the Play Review operations do internally.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation), 0x1b88694 (write barrier) and 0x1b887cc (array allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The static ReviewManager and cached result are left in place on every exit path except the state-2 entry clear.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and string contents: what the static strings say, the game+0x70 chain on the iOS path, the static holder/config chain, the +0x40 gate flag, and the declared name of the PlayAsyncOperation +0x14 field.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
