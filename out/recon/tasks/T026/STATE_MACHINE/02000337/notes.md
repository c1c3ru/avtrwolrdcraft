# Notas — T026/STATE_MACHINE/02000337 (sub-lote 16 do lote 4, T026)

Máquina: `<LoadNextBatch>d__32`, typedef 821, token `0x02000337`,
dono `PazuCore.Analytics.Internal.EventQueueManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (2312 bytes, SHA `503f2388…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **545/545 endereços alcançáveis, 99/99 calls, arestas taken idênticas (64/64)**, RET 1/1, ao `census.json` (SHA `0bc4d11d…`). Janela `0x1ce301c..0x1ce3924`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. O desassembly linear tem 578 instruções: 33 endereços fora do conjunto alcançável do censo (ver Divergências).

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1ce31e4`, `cmp #1` → estado 1 (`0x1ce3320`), `cbnz -> 0x1ce3790` (qualquer outro estado → `false`). Guarda lazy-init de 32 classes antes do despacho (`0x1ce3050-0x1ce31c4`, flag byte `[x20,#0xfa5]`).

   - Estado 0 (`0x1ce31fc`): `state=-1`; aloca `<>c__DisplayClass32_0` e guarda `<>4__this` (+0x20) no campo `+0x10` da closure; aloca o `Dictionary<String,QueueItem>` em `+0x48` e o preenche com os primeiros `min(_queueItems.Count, maxEvents)` itens; log de editor do contador (se `get_IsEditor` e o flag de `PlayerPrefs`); monta `filesNamesToUse` (string[]) e `missingEventFiles` (List<String>) na closure; `itemsFromFiles = null`; desvia por `shouldLoadEventsOnMainThread` (+0x2c).

   - Estado 0, main thread: `LoadEvents(filesNamesToUse, missingEventFiles)` → `itemsFromFiles`; cai na conclusão compartilhada (`0x1ce356c`).

   - Estado 0, thread de fundo: `isDone = false`; cria `ThreadStart` (ponteiro de método para `b__0`) e `Thread`; `Thread.Start`; cai na checagem do estado 1, que rende `null` (o único yield: `Current = null`, `state=1`, `return true`).

   - Estado 1, `isDone` (`0x1ce3328`): se o contador estático é igual a `applicationPauseCount`, vai para `0x1ce356c`: remove os `missingEventFiles` de `_eventfilesNames`, mescla `itemsFromFiles` no dicionário (pulando chaves já presentes, contadas em `[sp,#0x68]`), log de editor do contador, monta a lista de valores e invoca `useItems(lista)`; `return false`. Se o contador difere, loga e invoca `useItems` com `x1 = null`; `return false`. Sem yield neste caminho; `Current` nunca recebe valor não-nulo.

   - Sumidouros: 25 sítios de salto → `BL 0x1b88980` em `0x1ce3530`; 1 `b.hs` → `BL 0x1b88988` em `0x1ce381c`; efeitos desconhecidos (U1). A cadeia de sumidouros cai no stub de despacho genérico em `0x1ce38b0` (U12).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 86–100).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__32` (owner.cs:61), 9 campos (`<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `maxEvents` +0x28, `shouldLoadEventsOnMainThread` +0x2c, `<>8__1` +0x30, `applicationPauseCount` +0x38, `useItems` +0x40, `<itemsDictionary>5__2` +0x48); factory `LoadNextBatch` (owner.cs:193-194) com `[IteratorStateMachine]`; display class `<>c__DisplayClass32_0` (owner.cs:47-58: `<>4__this` +0x10, `itemsFromFiles` +0x18, `filesNamesToUse` +0x20, `missingEventFiles` +0x28, `isDone` +0x30; `b__0` na linha 56); `LoadEvents` na linha 191.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 545 instr. (censo), 2312 B, arestas, 99 calls (censo) | `census.json + census.bin` | `0bc4d11d… / 503f2388…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `ver _evidence.json (capstone 5.0.7)` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c6adede1…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json (rev 2124, cópia local verificada da main)` | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-16.json` | `91577145…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- Independent disassembly has 578 instructions vs census 545 reachable: the 33 extra addresses (0x1ce3830..0x1ce38ac and 0x1ce38f4) are post-RET code with no incoming edge in the census flow graph — four branch stubs (0x1ce3830..0x1ce383c) and two near-duplicate copies of the reachable generic-dispatch stub (0x1ce3840..0x1ce3874, 0x1ce3878..0x1ce38ac, plus the single entry 0x1ce38f4) that branch back into reachable code (0x1ce38b0, 0x1ce35fc, 0x1ce38e4, 0x1ce3910). They hold 5 BL and 12 taken edges that are NOT counted in the contract's 99 calls / 64 taken edges. All reachable addresses (545/545), all 99 calls (99/99) and all 64 taken edges (64/64, RET counted separately) agree.

- Spec bytes field: the sub-batch-16 spec records 2312 bytes for the flow census of this child; that is the inspection .bin byte count, not the census.json file size (118067 bytes). The census.json SHA matches the spec exactly (0bc4d11d…), so the content is pinned; the byte-count field is the divergence, not the file.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) and helper 0x1b88988 (bounds-failure sink) — exact semantics on the null/bounds paths in this machine.

- **U2** — Unidentified no-metadata call targets (presumed Dictionary/List/enumerator/generic helpers, NOT proven) and the identities of the 33 classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of the `yield return null` and StartCoroutine — no measured frame duration; resumption order, thread-completion timing, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (LoadEvents, SystemLog, get_IsEditor, PlayerPrefs.GetInt, Int32.ToString, String.Concat, ThreadStart/Thread ctors, Thread.Start) and of the b__0 thread body — in particular what the thread loads, when it sets closure.isDone, and what useItems does with its argument.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation), 0x1b88694 (write barrier), 0x1b887cc (presumed array allocation), 0x1b88978, 0x1b88980 (null-failure sink) and 0x1b88988 (bounds-failure sink).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The background thread, the closure and the dictionary are left in place on every exit path; whether anything stops the thread or cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and .rodata meanings: which class each static slot holds, what the init-flag bytes guard, what the two PlayerPrefs keys name, and what the static count compared with applicationPauseCount at 0x1ce3370 measures.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

- **U12** — Post-RET region reachability and stub semantics: whether the failure helpers 0x1b88980/0x1b88988 return into the stub at 0x1ce38b0, what the duplicate thunks at 0x1ce3840/0x1ce3878/0x1ce38f4 are entered from (no incoming edge in the census graph), and what 0x3f939e0/0x3f939f0/0x29c0b1c/0x1c4d150/0x1914dc0 do.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O desassembly linear tem 578 instruções, mas o contrato cobre o conjunto alcançável do censo (545): as 33 instruções extras (thunks pós-RET) estão fora do grafo medido e registradas como divergência + U12, não como transições.
- O único yield é `yield return null` enquanto uma Thread de fundo carrega: a conclusão depende de `b__0` (não medido) pôr `isDone = true`; não há timeout medido.
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).