# Notas — T026/STATE_MACHINE/020005cd (sub-lote 1 do lote 1, T026)

Máquina: `<Start>d__5`, typedef 1483, token `0x020005cd`,
dono `Game.Store.StoreNewUserGiftCurrencyButton`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (784 bytes, SHA `f5ffc4e680bf7810ca749b3818ab03caa36eda19a830a5051fd1df60274ed41e`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `f27dfa6fc1d726789e71a633252264cd9a3a8155bc77b32011c2481ab458a368`). Cruzamento com o censo: **196/196 endereços alcançáveis, 25/25 calls, 14/14 taken edges idênticos** ao `census.json` (SHA `47250292488c137dd9e687be2d2fd2479dc80903eee8c022be25dc1c06cd5554`). Janela `0x1d74a80..0x1d74d90`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d74ad4`, `cmp #2` → estado 2 (`0x1d74b60`), `cmp #1` → estado 1 (`0x1d74b6c`), `cbnz -> 0x1d74d78` (qualquer outro estado → `false`). 3 estados (0/1/2).

   - Estado 0 (`0x1d74af0`): `state=-1`; `PazuCore.Utils.get_IsEditor`; se NÃO editor → checagem #1; se editor E o objeto estático (GOT `0x41ac000+0xbb8`, tipo não resolvido) for nulo (`Object.op_Equality`) → yield null estado 1; senão → checagem #1.

   - Estado 1 (`0x1d74b6c`): `state=-1`; cai na checagem #1. Estado 2 (`0x1d74b60`): `state=-1`; vai direto ao re-check (`0x1d74bf0`), pulando a checagem #1 e o `GetStoreData`.

   - Checagem #1 (`0x1d74b74`): `StoreManager.IsDataReady`; se pronto → completude (T6); se não → `GetStoreData` (salvo se o flag `[instance,#0x40]` estiver setado) → re-check.

   - Re-check (`0x1d74bf0`): `IsDataReady` de novo; se não pronto → yield null estado 2 (T5, sem limite temporal — repete a cada frame até os dados ficarem prontos); se pronto → completude (T6).

   - Completude (T6, `0x1d74c30`): lê um bool estático (GOT `0x41b5000+0x350`, nome não resolvido). Se setado: `SetActive(_view, false)` + `_giftDisableEvents?.Invoke()`. Se limpo: `StoreUtils.TryGetNewUserGiftItemIndex(out _itemIndex)`; se false → `w19 = 0`; se true → call não resolvida `0x2cf044c` + `w19 = (campo [x0,#0x20] != 2)`; `SetActive(_view, w19)`; `_giftEnableEvents?.Invoke()` (w19!=0) ou `_giftDisableEvents?.Invoke()` (w19==0). **Nuance medida (U10)**: no caminho `Invoke` há `mov w0,wzr` explícito antes do epílogo (retorno `false`); nos dois caminhos em que o UnityEvent é nulo, o epílogo é alcançado SEM escrita explícita em `w0` — o bool retornado não é determinado por esta janela (provavelmente `false` por intenção da fonte, mas se for `true` a máquina daria mais um yield null com `state=-1` e terminaria na próxima chamada via despacho).

   - Ambos os yields são yield-return-null (`Current = null`); não há `WaitForSeconds` nesta máquina.

   - Sumidouro de nulo: 10 `cbz` convergem para `BL 0x1b88980` em `0x1d74d8c` (última instrução da janela); efeito desconhecido (U1). Helper `0x1b8885c` aparece 2 vezes (`0x1d74b2c`, `0x1d74cbc`) — U2; a prosa do `helpers-byte-exploration.json` do piloto ('four B branches') NÃO é repetida aqui: a própria lista de words daquele arquivo tem seis B, então nenhuma contagem de branches é certificada.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 25–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (1589 bytes, SHA `323b228c8871a686ed5c257ace20d0c93435ae625a953bf632cf0e9c8385de6e`, re-verificado): classe `d__5` nas linhas 6–39 (3 campos), factory `Start()` na linha 58. Campos do dono: `_view` +0x20, `_giftEnableEvents` +0x28, `_giftDisableEvents` +0x30, `_itemIndex` +0x38.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 196 instr., 784 B, arestas, 24 calls | `census.json` + `census.bin` | `47250292…` / `f5ffc4e6…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `f27dfa6f…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `323b228c…` |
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

- **U1** — Helper 0x1b88980 — exact semantics on the null-static-instance / null-<>4__this / null-_view / null-StoreManager-field / null-item paths.

- **U2** — Helper 0x1b8885c — exact semantics (lazy type initialization guard). No branch count inside it is certified in this contract.

- **U3** — Unity scheduler semantics of the yield-return-null resumes and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: the exact method behind the 0x2cf044c call (x0 = item, w1 = _itemIndex, x2 = GOT 0x41b4000+0xe00 pointer) and the meaning of the compared field [result,#0x20] (vs 2); the type of the static object checked in editor mode (GOT 0x41ac000+0xbb8); the name/meaning of the static bool (GOT 0x41b5000+0x350); the name of the bool flag at [StoreManager instance,#0x40]; the bodies/effects of GameObject.SetActive and UnityEvent.Invoke.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The bool MoveNext returns on the null-UnityEvent completion paths (most likely false by source intent, but NOT proven by this window; if true, the machine yields one more null frame with state already -1 and terminates on the next MoveNext via the dispatch path).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.