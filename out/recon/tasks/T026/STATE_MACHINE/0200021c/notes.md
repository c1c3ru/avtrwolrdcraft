# Notas — T026/STATE_MACHINE/0200021c (sub-lote 14 do lote 4, T026, grupo D)

Máquina: `<DownloadRequestsInQueue>d__22`, typedef 538, token `0x0200021c`,
dono `PazuCore.RemoteAssetsManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (464 bytes, SHA `79b4929d3a4707f76a4c0b22cb8ff50f1f10b1bfb3b183f6bd724b94c3640dc8`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **116/116 endereços alcançáveis, 13/13 calls, arestas taken idênticas (21/21)** ao `census.json` (SHA `2bc522b64a9262ddd1ab17cc905fbf0e6205bf1acda51cb1060715114f770fb6`). Janela `0x1caac14..0x1caade4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. RET único em `0x1caaddc` (nomeado separadamente, nunca contado como taken).

2. **Tabela de transições T0–T11** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1caac70`, `cmp #2` → estado 2 (`0x1caacbc`), `cmp #1` → estado 1 (`0x1caacc8`), `cbnz -> 0x1caacb4` (qualquer outro estado, incl. -1 → `false`). Guarda lazy-init de 5 classes antes do despacho (`0x1caac34-0x1caac64`, flag `[0x44f9000,#0xd2a]`).

   - Estado 0 (`0x1caac8c`): `state=-1`; `_isDownloadRequestsInQueueInProgress` (+0x38) já setado → `SystemLogError` (slot `0x41af000+0xa30`) + `return false` (início reentrante rejeitado). Senão, flag = 1 e vai ao cheque de drenagem (T6).

   - Estado 1 (`0x1caacc8`): `state=-1`; lê um byte de flag estática pela cadeia da classe no slot `0x41ae000+0xe20` — muito provavelmente `RemoteAssetsManager.AllowDownloads` (owner.cs linha 153, primeiro campo estático), identidade NÃO provada (U10). Byte 0 → `Current=null`, estado 1, `return true`. Byte != 0 → bloco de trabalho (T5).

   - Estado 2 (`0x1caacbc`): `state=-1`; salta direto ao bloco de trabalho (T5), pulando o gate de `AllowDownloads`.

   - Bloco de trabalho (`0x1caad08`): `_currentParallelDownloadsCount` (+0x48) > 9 → `Current=null`, estado 2, `return true` (espera downloads em voo; 10 = `MAX_PARALLEL_DOWNLOADS`, owner.cs linha 152). Senão, se a fila tem item: lê o primeiro request (helper `0x2cf044c`), remove-o (helper `0x2cf1f90`), contador++ e `DownloadAsset(request)` (retorna void, owner.cs linha 177); vai ao cheque de drenagem (T6).

   - Cheque de drenagem (`0x1caad7c`): fila com itens → volta à entrada do estado 1 (gate `AllowDownloads`); fila vazia → limpa a flag `+0x38` e `return false`.

   - Sumidouro: 5 `cbz` → `BL 0x1b88980` em `0x1caade0` (última instrução da janela); efeitos desconhecidos (U1). Não há sumidouro de bounds nesta janela.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 64–78; getters com hint `//Length: 8` nas linhas 54/60 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__22` nas linhas 45–80 (3 campos: só `<>4__this` +0x20 além de state/current), factory `DownloadRequestsInQueue` nas linhas 187–188 com `[IteratorStateMachine]`; campos do dono: `_assetDownloadRequestsQueue` +0x20 (linha 156), `_isDownloadRequestsInQueueInProgress` +0x38 (linha 159), `_currentParallelDownloadsCount` +0x48 (linha 161), `MAX_PARALLEL_DOWNLOADS = 10` (linha 152), `AllowDownloads` estático (linha 153); `DownloadAsset` void na linha 177.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. SHA da fila `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`, main HEAD `91983211`.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 116 instr. (censo), 464 B, arestas, 13 calls (censo) | `census.json` + `census.bin` | `2bc522b6…` / `79b4929d…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `29b0ad6a…` (capstone 5.0.7) |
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

- **U2** — Unidentified no-metadata call targets (list-index helper 0x2cf044c, dequeue helper 0x2cf1f90, guard helper 0x1b8885c) and the identities of the classes initialized by 0x1b886e8 (5 calls).

- **U3** — Unity scheduler semantics of the `yield return null` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (DownloadAsset, Utils.SystemLogError); in particular what DownloadAsset starts, who decrements _currentParallelDownloadsCount (+0x48), and who sets/clears AllowDownloads.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation) and 0x1b88694 (write barrier). Note: this window has 0 calls to 0x1b88970.

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The queue and the in-flight downloads are left in place on every exit path; whether anything cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and string meanings: what the LogError string at static slot 0x41af000+0xa30 says, and whether the gate byte at the [0x41ae000+0xe20] chain is RemoteAssetsManager.AllowDownloads (owner.cs line 153).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
