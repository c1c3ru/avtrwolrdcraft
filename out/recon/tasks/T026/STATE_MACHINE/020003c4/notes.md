# Notas — T026/STATE_MACHINE/020003c4 (sub-lote 17 do lote 4, T026)

Máquina: `<DownloadEverythingIfNeeded>d__40`, typedef 962, token `0x020003c4`,
dono `PazuCore.AF.Library.LibraryDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (436 bytes, SHA `0e431e4c5c968cf274af692e5509c3b7d142265d3aa97ff9ce8cd00bf03ad59c`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **109/109 endereços alcançáveis, 13/13 calls, arestas taken idênticas (21/21)** ao `census.json` (SHA `4f76155b5c446add8fb4208714c4427587f671663f12ffdb76809e124313abfe`), RET em `0x1d035f0`. Janela `0x1d03444..0x1d035f8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T10** construída sobre esse desassembly: despacho: `ldr state` em `0x1d03474`, `cmp #2` → estado 2 (`0x1d034ac`), `cmp #1` → estado 1 (`0x1d03508`), `cbnz -> 0x1d034a4` (qualquer outro estado → `false`); `<>4__this` carregado antes do despacho (`0x1d03478`). Estado 0 (`0x1d03490`): `state=-1`; `_isDownloadEverythingInProgress` (+0xa8) != 0 → `false` imediato (já em andamento); senão marca flag=1 e grava `realtimeSinceStartup` em `_lastDownloadEverythingCallTime` (+0xac). Junção (`0x1d03528`): flag estático +0x20 == 0 → yield null (estado 1); != 0 → salva `<dateModifiedBeforeDownload>5__2` (string de `CurrentLibraryData`+0x38 ou null), chama `DownloadJson()` e yield do enumerador aninhado (estado 2). Estado 2 (`0x1d034ac`): `state=-1`; `DownloadGamesTexturesIfNeeded(CurrentLibraryData)`; `op_Inequality` entre as strings de data → diferente chama `UpdateRemoteTexturesGC`; limpeza: flag=0, `IsReady = (CurrentLibraryData != null)`, `false`. Achados: o const de 1800 s (`ALLOW_DOWNLOAD_EVENRYTHING_AGAIN_AFTER_DURATION`, linha 189) **nunca é lido** nesta janela e o timestamp é escrito mas nunca comparado — o throttle não é aplicado aqui; a flag de progresso só é limpa no caminho de limpeza do estado 2 — se a coroutine parar/estourar nos estados 1/2, a flag fica em 1 e chamadas posteriores retornam `false` de imediato (U7). Sumidouro: 4 `cbz` → `BL 0x1b88980` em `0x1d035f4` (última instrução da janela); efeitos desconhecidos (U1). `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 123–137; getters com hint `//Length: 8` nas linhas 113/119 — hint, não corpo medido).
3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__40` nas linhas 103–139 (4 campos: `<>4__this` +0x20, `<dateModifiedBeforeDownload>5__2` +0x28), factory `DownloadEverythingIfNeeded` nas linhas 262–263 com `[IteratorStateMachine]`; campos do dono: `_isDownloadEverythingInProgress` +0xa8 (linha 200), `_lastDownloadEverythingCallTime` +0xac (201), `CurrentLibraryData` +0x80 (194), `IsReady` +0x88 (196); const 1800 linha 189.
4. **Fila (rev 2124, baixada da main)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 109 instr. (censo), 436 B, arestas, 13 calls (censo) | `census.json` + `census.bin` | `4f76155b…` / `0e431e4c…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `2ffd4a41…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `73862c17…` |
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

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.
- **U2** — Unidentified no-metadata call targets: none in this window. The guard helper 0x1b8885c (exact semantics of the pre-call guard) plus the identities of the class initialized by 0x1b886e8, of the static object at [0x41ae000+0xf98], and of its +0x20 byte flag that gates the DownloadJson path.
- **U3** — Unity scheduler semantics of the `yield return null` and `yield return DownloadJson()` (nested coroutine) and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed callees (DownloadJson, DownloadGamesTexturesIfNeeded, UpdateRemoteTexturesGC, String.op_Inequality, Time.get_realtimeSinceStartup); in particular what sets CurrentLibraryData — the nested DownloadJson enumerator presumably writes it, but that is NOT proven, and neither is what the +0x20 static flag (T5) waits for.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).
- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b8885c (pre-call guard) and 0x1b88694 (write barrier).
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. If the coroutine is stopped, disposed or throws while in states 1/2 (or after T3 sets the flag), _isDownloadEverythingInProgress stays 1 and every later call returns false immediately via T2 — whether anything ever resets it is unknown.
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — Static identities and values: which object sits behind static [0x41ae000+0xf98] and what its +0x20 flag means; what the LibraryData+0x38 string denotes; and where (if anywhere) the 1800s re-download throttle is enforced — it is not enforced in this window.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, baixado da main HEAD `91983211`).
