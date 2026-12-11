# Notas — T026/STATE_MACHINE/020011b1 (sub-lote 11 do lote 2, T026)

Máquina: `<SendUploadRequest>d__40`, typedef 4527, token `0x020011b1`,
dono `PWC.CloudProgress.CPManager`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1068 bytes, SHA `38c67ca0…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA a registrar no `_evidence.json`). Cruzamento com o censo: **246/246 endereços alcançáveis do censo, 55/55 calls, 28/28 taken edges idênticos** ao `census.json` (SHA `f86a4f1d…`); a decodificação linear encontrou **267 instruções** — ver divergências. Janela `0x21511c4..0x21515f0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x2151254`, `cmp #1` → estado 1 (`0x2151360`), `cbnz -> 0x21514f0` (qualquer outro estado, incluindo −1 e −3 → `false`).

   - Estado 0 (`0x2151268`): `bytes` nulo → sumidouro; `state=-1`; tamanho → `Int32.ToString` (`0x2151288`) → `String.Concat` (`0x21512ac`) → `Debug.Log` (`0x21512d4`); `UnityWebRequest.Put(url, bytes)` (`0x21512e4`) → `<webRequest>5__2` (+0x40); `state=-3` (marcador de try, `0x2151304`); `SetRequestHeader` (`0x2151328`, nome/valor GOT não lidos); `SendWebRequest` (`0x215133c`) → `Current` = operação assíncrona, `state = 1`, `return true`.

   - Estado 1 (`0x2151360`): `state=-3`; `get_result` + `IsError` (`0x2151374`/`0x215137c`): erro → caminho de erro (`0x21513c4`); ok → `get_downloadHandler` uma vez, só checado por nulo (valor descartado — upload não lê o download), `onFinish(lastSaveDate, true)` via `blr` (`0x21513bc`).

   - Erro (`0x21513c4`): `string[5]` (helper `0x1b887cc`, w1=5) com `[url, get_error]` entre literais GOT, `String.Concat` (`0x21514a0`), `SystemLogError` (`0x21514ac`), `onFinish(0, false)` via `blr` (`0x21514d0`).

   - Ambos os términos: `<>m__Finally1` (`0x21514d8`, vaddr `0x21515f0`, próximo método), `<webRequest>5__2 = null`, `return false`.

   - Região de finally (`0x2151590–0x21515ec`): entrada pela cadeia de sumidouros e pelos 22 slots `b #0x2151590`; `<>m__Finally1` só quando `state==1` ou `state==-3`; sai da janela em `0x21515f0` (sem `ret`).

   - Sumidouros: 14 `cbz` em slots distintos `0x2151500–0x2151534` (9 para `0x1b88980`, 5 para `0x1b88988` nos bounds do array); efeito desconhecido (U1/U1b).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 219–235; getters com hint `//Length: 8` nas linhas 209/215 — hint, não corpo medido). `<>m__Finally1` (stub linha 221) é chamado mas seu corpo não foi medido.

3. **Cpp2IL** — `owner.cs` (11212 bytes, SHA `11cb837f…`, re-verificado; mesmo arquivo do 020011b0, outra classe): classe `d__40` nas linhas 196–237 (7 campos: `<>1__state` +0x10, `<>2__current` +0x18, `bytes` +0x20, `url` +0x28, `onFinish` +0x30, `lastSaveDate` +0x38, `<webRequest>5__2` +0x40), factory `SendUploadRequest` nas linhas 348–349 com `[IteratorStateMachine]`.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/inputs/tasks_rev2087.json` (SHA `dd1564be…`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 267 instr., 1068 B, arestas, 55 calls | `census.json` + `census.bin` | `f86a4f1d` / `38c67ca0` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `43e7e57f` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `11cb837f` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `inputs/tasks.json` (rev 2087, cópia em batch-02/inputs/tasks_rev2087.json, baixada da main nesta rodada) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- Census reachable set (246 instructions) vs linear disassembly (267 instructions): the 21 instructions at 0x215153c–0x215158c decode as `b #0x2151590` (unconditional branch to the finally region) and have NO in-window branch targeting them; only 0x2151538 (the first slot) is census-reachable (fallthrough from the null-sink chain at 0x2151534). No `br`/indirect branch exists in the window, so their dispatch — if any — lives outside the measured window (exception-table landing pads are the plausible source, but that table needs global-metadata.dat, absent locally). All 22 slots converge on the SAME target (0x2151590), so the transition table is unaffected: whatever dispatches into a slot ends in the finally region (T5). Recorded as unknown U12, not as a blocker: the reachable graph (246 instructions, 55/55 calls) is fully contracted.

- The `bl #0x21515f0` calls at 0x21514d8 and 0x21515e0 target the next metadata start (0x21515f0), which the census resolves to <SendUploadRequest>d__40.<>m__Finally1 (token 0x060065d4, mdef 26067): the finally helper is the very next method after MoveNext. Its body is NOT measured (outside the window).

- The finally region 0x2151590–0x21515ec has no `ret`: its last instruction is `bl #0x1914dc0` at 0x21515ec, so after that call returns control reaches 0x21515f0 — the <>m__Finally1 entry itself. The window ends at the next metadata start, so what follows is NOT measured (complete_body_proven=false).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null bytes, null webRequest, null downloadHandler, null onFinish, null string-array, null error string, null request on the error path).

- **U1b** — Helper 0x1b88988 — exact semantics on the out-of-range index paths (does it throw IndexOutOfRangeException, return, or never return?).

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls before the managed calls (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the one async-operation yield (UnityWebRequestAsyncOperation) yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — onFinish target, side effects and exceptions; whether it is ever non-null, and when, is outside this window. The bodies of Int32.ToString, String.Concat, Debug.Log, UnityWebRequest.Put/SetRequestHeader/SendWebRequest/get_result/get_downloadHandler/get_error, IsError and SystemLogError are also outside this window.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation) and the unidentified helpers listed in the evidence.

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Values/identities of literals and GOT-loaded statics that live outside the measured window (see evidence).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

- **U12** — Dispatch into the 21 unreachable `b` slots (0x215153c–0x215158c): which sites branch into them, and from where. All slots converge on the finally region (0x2151590), so the outcome is the same regardless; only the entry source is unknown.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- **Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main nesta rodada (rev 2087, SHA `dd1564be…`); o estado `pending` foi re-verificado contra a rev 2087.
