# Notas — T026/STATE_MACHINE/020011b0 (sub-lote 11 do lote 2, T026)

Máquina: `<SendDownloadRequest>d__41`, typedef 4526, token `0x020011b0`,
dono `PWC.CloudProgress.CPManager`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (960 bytes, SHA `43806134…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA a registrar no `_evidence.json`). Cruzamento com o censo: **220/220 endereços alcançáveis do censo, 52/52 calls, 28/28 taken edges idênticos** ao `census.json` (SHA `110ec69b…`); a decodificação linear encontrou **240 instruções** — ver divergências. Janela `0x2150cf0..0x21510b0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x2150d64`, `cmp #1` → estado 1 (`0x2150e04`), `cbnz -> 0x2150fb0` (qualquer outro estado, incluindo −1 e −3 → `false`).

   - Estado 0 (`0x2150d74`): `state=-1` em `0x2150d78`; `Debug.Log` (`0x2150da4`); `UnityWebRequest.Get(url)` (`0x2150db4`) → `<webRequest>5__2` (+0x38); `state=-3` (marcador de try, `0x2150dd4`); `SendWebRequest` (`0x2150de0`) → `Current` = operação assíncrona, `state = 1`, `return true`.

   - Estado 1 (`0x2150e04`): `state=-3`; `get_result` + `IsError` (`0x2150e18`/`0x2150e20`): erro → caminho de erro (`0x2150e88`); ok → `get_downloadHandler` duas vezes (a segunda com sumidouro próprio), `get_data` (`0x2150e5c`), `onFinish(lastSaveDate, data)` via `blr` (`0x2150e80`).

   - Erro (`0x2150e88`): `string[5]` (helper `0x1b887cc`, w1=5) com `[url, get_error]` entre literais GOT, `String.Concat` (`0x2150f64`), `SystemLogError` (`0x2150f70`), `onFinish(0, null)` via `blr` (`0x2150f94`).

   - Ambos os términos: `<>m__Finally1` (`0x2150f9c`, vaddr `0x21510b0`, próximo método), `<webRequest>5__2 = null`, `return false`.

   - Região de finally (`0x2151050–0x21510ac`): entrada pela cadeia de sumidouros e pelos 21 slots `b #0x2151050`; `<>m__Finally1` só quando `state==1` ou `state==-3`; sai da janela em `0x21510b0` (sem `ret`).

   - Sumidouros: 14 `cbz` em slots distintos `0x2150fc4–0x2150ff8` (9 para `0x1b88980`, 5 para `0x1b88988` nos bounds do array); efeito desconhecido (U1/U1b).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 175–191; getters com hint `//Length: 8` nas linhas 165/171 — hint, não corpo medido). `<>m__Finally1` (stub linha 177) é chamado mas seu corpo não foi medido.

3. **Cpp2IL** — `owner.cs` (11212 bytes, SHA `11cb837f…`, re-verificado): classe `d__41` nas linhas 153–193 (6 campos: `<>1__state` +0x10, `<>2__current` +0x18, `url` +0x20, `onFinish` +0x28, `lastSaveDate` +0x30, `<webRequest>5__2` +0x38), factory `SendDownloadRequest` nas linhas 345–346 com `[IteratorStateMachine]`.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/inputs/tasks_rev2087.json` (SHA `dd1564be…`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 240 instr., 960 B, arestas, 52 calls | `census.json` + `census.bin` | `110ec69b` / `43806134` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c61f4de1` (capstone 5.0.7) |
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

- Census reachable set (220 instructions) vs linear disassembly (240 instructions): the 20 instructions at 0x2151000–0x215104c decode as `b #0x2151050` (unconditional branch to the finally region) and have NO in-window branch targeting them; only 0x2150ffc (the first slot) is census-reachable (fallthrough from the null-sink chain at 0x2150ff8). No `br`/indirect branch exists in the window, so their dispatch — if any — lives outside the measured window (exception-table landing pads are the plausible source, but that table needs global-metadata.dat, absent locally). All 21 slots converge on the SAME target (0x2151050), so the transition table is unaffected: whatever dispatches into a slot ends in the finally region (T5). Recorded as unknown U12, not as a blocker: the reachable graph (220 instructions, 52/52 calls) is fully contracted.

- The `bl #0x21510b0` calls at 0x2150f9c and 0x21510a0 target the next metadata start (0x21510b0), which the census resolves to <SendDownloadRequest>d__41.<>m__Finally1 (token 0x060065cd, mdef 26060): the finally helper is the very next method after MoveNext. Its body is NOT measured (outside the window).

- The finally region 0x2151050–0x21510ac has no `ret`: its last instruction is `bl #0x1914dc0` at 0x21510ac, so after that call returns control reaches 0x21510b0 — the <>m__Finally1 entry itself. The window ends at the next metadata start, so what follows is NOT measured (complete_body_proven=false).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null webRequest, null downloadHandler, null onFinish, null string-array, null error string, null request on the error path).

- **U1b** — Helper 0x1b88988 — exact semantics on the out-of-range index paths (does it throw IndexOutOfRangeException, return, or never return?).

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls before the managed calls (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the one async-operation yield (UnityWebRequestAsyncOperation) yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — onFinish target, side effects and exceptions; whether it is ever non-null, and when, is outside this window. The bodies of Debug.Log, UnityWebRequest.Get/SendWebRequest/get_result/get_downloadHandler/get_data/get_error, IsError, String.Concat and SystemLogError are also outside this window.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation) and the unidentified helpers listed in the evidence.

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Values/identities of literals and GOT-loaded statics that live outside the measured window (see evidence).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

- **U12** — Dispatch into the 20 unreachable `b` slots (0x2151000–0x215104c): which sites branch into them, and from where. All slots converge on the finally region (0x2151050), so the outcome is the same regardless; only the entry source is unknown.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- **Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main nesta rodada (rev 2087, SHA `dd1564be…`); o estado `pending` foi re-verificado contra a rev 2087.
