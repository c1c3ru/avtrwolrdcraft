# Notas — T026/STATE_MACHINE/0200021d (sub-lote 14 do lote 4, T026, grupo D)

Máquina: `<WaitForAsset>d__35`, typedef 539, token `0x0200021d`,
dono `PazuCore.RemoteAssetsManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (292 bytes, SHA `231b8f90c4da97f1dae28d81a5e648c985f114c5c1657cc23e884a508bb8a81e`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **73/73 endereços alcançáveis, 8/8 calls, arestas taken idênticas (16/16)** ao `census.json` (SHA `a377b389b4079071564fcf46c9915647b8f6f0490785287371e3c7f04c2d594f`). Janela `0x1caae30..0x1caaf54`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. RET único em `0x1caaf30` (nomeado separadamente, nunca contado como taken).

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1caae68`, `cmp #1` → estado 1 (`0x1caaeb0`), `cbnz -> 0x1caaf24` (qualquer outro estado, incl. -1 → `false`). Guarda lazy-init de 2 classes antes do despacho (`0x1caae50`, `0x1caae5c`, flag `[0x44f9000,#0xd2b]`).

   - Estado 0 (`0x1caae7c`): `state=-1`; busca `assetName` (+0x28) em `_assetDownloadsInProgress` (+0x28 do dono) via helper `0x28fb570` (x2 = `&<assetDownloadRequest>5__2` em +0x40, x3 = [classe no slot `0xa00`]). Achou → cheque do request (T3). Não achou → vai direto ao cheque do conjunto de sucesso (T5), SEM yield e SEM ler +0x40: um asset que não está em progresso é resolvido na mesma chamada de MoveNext.

   - Cheque do request (`0x1caaeb8`, compartilhado pelo estado 0 e pela retomada do estado 1): request nulo → sumidouro; `request.isDone` (+0x31, owner.cs linha 138) == 0 → yield estado 1 (T6); != 0 → cheque do conjunto de sucesso (T5). Observação: `request.isSuccess` (+0x32, linha 139) NUNCA é lido nesta janela — sucesso/falha é decidido pela pertinência a `_assetNamesSucceeded`, não por `isSuccess`. Na retomada do estado 1 o lookup NÃO é refeito: usa o request guardado em +0x40 mesmo que ele tenha saído de `_assetDownloadsInProgress`.

   - Cheque do conjunto (`0x1caaecc`): `_assetNamesSucceeded` (+0x30 do dono).Contains(assetName) via helper `0x2b5aab0`. Verdadeiro → dispatch de `assign(assetName)` (T7) e `false`. Falso → dispatch de `onFailure` (T8) e `false`.

   - Yield único (`0x1caaf34`): `Current=null` com write barrier (str pré-indexado + `bl 0x1b88694`), estado 1 via `stur w0,[x19,#-8]`, `return true`.

   - Sumidouro: 6 `cbz` → `BL 0x1b88980` em `0x1caaf50` (última instrução da janela); efeitos desconhecidos (U1). Não há sumidouro de bounds nesta janela. O `cbz` de `onFailure` nulo (`0x1caaf10`) NÃO vai ao sumidouro — retorna `false` (onFailure é opcional, default null).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 106–120; getters com hint `//Length: 8` nas linhas 96/102 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__35` nas linhas 83–122 (7 campos: `assetName` +0x28, `assign` +0x30, `onFailure` +0x38, `<assetDownloadRequest>5__2` +0x40), factory `WaitForAsset` nas linhas 224–225 com `[IteratorStateMachine]`; campos do dono: `_assetDownloadsInProgress` +0x28 (linha 157), `_assetNamesSucceeded` +0x30 (linha 158); `AssetDownloadRequest` linhas 124–143 (`isDone` +0x31 linha 138, `isSuccess` +0x32 linha 139); `TryGetAssetDownloadRequestnProgress` linha 222 (wrapper público, não é o helper chamado aqui — o helper recebe o dicionário como x0).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. SHA da fila `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`, main HEAD `91983211`.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 73 instr. (censo), 292 B, arestas, 8 calls (censo) | `census.json` + `census.bin` | `a377b389…` / `231b8f90…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `cfbd8f1e…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `1282e728…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-14.json` | ver result.json |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.

- **U2** — Unidentified no-metadata call targets (Dictionary TryGetValue helper 0x28fb570, HashSet Contains helper 0x2b5aab0) and the identities of the classes initialized by 0x1b886e8 (2 calls, static slots 0xa00 and 0x1f0); exact delegate-field identities for +0x28/+0x40 on the assign/onFailure dispatches.

- **U3** — Unity scheduler semantics of the `yield return null` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (the delegate targets of assign and onFailure, the Dictionary/HashSet helpers); in particular what assign does with the asset name and what onFailure does on a failed or missing download.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation) and 0x1b88694 (write barrier). Note: this window has 0 calls to 0x1b88970.

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. If the host is destroyed while waiting (state 1), whether the pending assign/onFailure ever runs is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and string meanings: what the class pointers at static slots 0x41af000+0xa00 (Dictionary) and 0x41af000+0x1f0 (HashSet) actually are; no string literal is referenced in this window.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
