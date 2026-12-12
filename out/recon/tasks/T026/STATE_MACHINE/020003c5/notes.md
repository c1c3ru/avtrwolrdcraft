# Notas — T026/STATE_MACHINE/020003c5 (sub-lote 17 do lote 4, T026)

Máquina: `<DownloadJson>d__44`, typedef 963, token `0x020003c5`,
dono `PazuCore.AF.Library.LibraryDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1012 bytes, SHA `097cbe26867fbd7e7cc4ddfc95b433ece1acc0a71aecf2b6be057e70d4b35c7b`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **253/253 endereços alcançáveis, 42/42 calls, arestas taken idênticas (26/26)** ao `census.json` (SHA `eb9c2cb0d1f26b389013fbf935a1b5ecf68a7289878d98beb62b768a3f4d6259`), RET em `0x1d03a30`. Janela `0x1d03644..0x1d03a38`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T10** construída sobre esse desassembly: despacho: `ldr state` em `0x1d03718`, `cmp #1` → estado 1 (`0x1d0383c`), `cbnz -> 0x1d039fc` (qualquer outro estado → `false`). Guarda lazy-init de 14 classes antes do despacho (`0x1d03670-0x1d0370c`). Estado 0 (`0x1d03728`): `state=-1`; aloca `<>8__1` (+0x28), copia `<>4__this` e o `op` estático para o closure; request #1 (aloc + helper `0x28f8fa8`); `GetLanguageCodeAndCountryCode` (out `languageCode`/`countryCode`); `GetKeyForEnvironment` + `PlayerPrefs.GetString` duas vezes (língua em `x23`, país em `x22`); detecção de mudança (`IsNullOrEmpty` + `op_Inequality`): se mudou, helper `0x1b88864` e `0x28f9d50`; request #2 (aloc + `0x28f8fa8`, `0x28f9d50` com `CurrentLibraryData`+0x38 e com o request #1); `closure.isDone = 0`; delegate (`0x28802a0`, método presumido `<DownloadJson>b__0`); `SendOperation(op, request, delegate, w4=1)` em `0x1d039e8`. Estado 1 (`0x1d0383c`): `state=-1`; re-check de `isDone`: `!= 0` → conclusão (`false`); `== 0` → yield null (estado 1). Sumidouro: 13 `cbz` → `BL 0x1b88980` em `0x1d03a34` (última instrução da janela); efeitos desconhecidos (U1). `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 162–176; getters com hint `//Length: 8` nas linhas 152/158 — hint, não corpo medido). Este é o `DownloadJson` cujo enumerador é o yield do filho 020003c4 (T7) — ligação medida entre os dois filhos do mesmo sub-lote.
3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__44` nas linhas 142–178 (4 campos: `<>4__this` +0x20, `<>8__1` +0x28), factory `DownloadJson` nas linhas 267–268 com `[IteratorStateMachine]`; display class `<>c__DisplayClass44_0` (linhas 31–43: `op` +0x10, `languageCode` +0x20, `countryCode` +0x28, `isDone` +0x30; `b__0` linha 41).
4. **Fila (rev 2124, baixada da main)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 253 instr. (censo), 1012 B, arestas, 42 calls (censo) | `census.json` + `census.bin` | `eb9c2cb0…` / `097cbe26…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `10ecd52d…` (capstone 5.0.7) |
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
- **U2** — Unidentified no-metadata call targets (request constructor/factory 0x28f8fa8, the three-argument helper 0x28f9d50, delegate constructor 0x28802a0, helper 0x1b88864) and the identities of the classes initialized by 0x1b886e8, of the op/key strings, of the delegate method pointer, and of the SendOperation receiver.
- **U3** — Unity scheduler semantics of the `yield return null` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Bodies of the managed callees (SendOperation, GetLanguageCodeAndCountryCode, GetKeyForEnvironment, PlayerPrefs.GetString, IsNullOrEmpty, op_Inequality) and of the <DownloadJson>b__0 callback; in particular what sets closure.isDone to nonzero — the wait loop terminates only if that callback (or another writer) sets it, which is presumed from the field name and the wait logic, NOT proven.
- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).
- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation) and 0x1b88694 (write barrier).
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The allocated closure, the two request objects and the in-flight cloud operation are left in place on every exit path; whether anything cleans them up is unknown.
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — Static identities and values: what the op string says, which request class is allocated and what its factory argument is, which method the callback delegate points at, what the PlayerPrefs default is, which objects sit behind the [0x41ae000+0x5b0] and [0x41ae000+0xe80] statics, and what the LibraryData+0x38 string denotes.
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, baixado da main HEAD `91983211`).
