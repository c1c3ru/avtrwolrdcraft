# Notas — T026/STATE_MACHINE/02000354 (sub-lote 16 do lote 4, T026)

Máquina: `<RetryConsumeNotConsumedProducts>d__28`, typedef 850, token `0x02000354`,
dono `PazuCore.PazuCloud.PazuCloudGameDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (548 bytes, SHA `5cb0cd8b…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **137/137 endereços alcançáveis, 24/24 calls, arestas taken idênticas (9/9)**, RET 1/1, ao `census.json` (SHA `c38fd031…`). Janela `0x1ce7670..0x1ce7894`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1ce7704`, `cmp #1` → estado 1 (`0x1ce7728`), `cbnz -> 0x1ce7874` (qualquer outro estado → `false`). Guarda lazy-init de 9 classes antes do despacho (`0x1ce7698-0x1ce76f8`, flag byte `[x20,#0xfe0]`).

   - Estado 0 (`0x1ce7718`): `state=-1`; `<triesCounter>5__2 = 0`; cai no corpo compartilhado (`0x1ce7730`).

   - Corpo compartilhado (estados 0 e 1): `PlayerPrefs.HasKey` (`0x1ce7740`); sem a chave → `return false`. Com a chave: aloca `<>c__DisplayClass28_0` e zera `done`; se `triesCounter < 3`, incrementa, monta o delegate `Action<bool>` para `b__0` (helper `0x287d710`) e chama `ConsumeNotConsumedProducts(<->4__this, delegate, 0, 1)`; monta o delegate `Func<bool>` para `b__1` (helper `0x2b2b114`) e o `WaitUntil`; `Current = WaitUntil` (+0x18, com write barrier); `state=1`; `return true` — o único yield. Cada passagem consome uma das 3 tentativas.

   - Tentativas esgotadas (`triesCounter >= 3`): `Int32.ToString(3)` + `String.Concat` + `SystemLogError`; `return false`.

   - Sumidouros: 2 `cbz` → `BL 0x1b88980` em `0x1ce7890` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 129–143).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__28` (owner.cs:109), 4 campos (`<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `<triesCounter>5__2` +0x28); factory `RetryConsumeNotConsumedProducts` (owner.cs:261-262) com `[IteratorStateMachine]`; display class `<>c__DisplayClass28_0` (owner.cs:79-89: `done` +0x10; `b__0(bool)` na linha 85, `b__1()` na linha 87).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 137 instr. (censo), 548 B, arestas, 24 calls (censo) | `census.json + census.bin` | `c38fd031… / 5cb0cd8b…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `ver _evidence.json (capstone 5.0.7)` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `2e165af5…` |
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

- Spec bytes field: the sub-batch-16 spec records 548 bytes for the flow census of this child; that is the inspection .bin byte count, not the census.json file size (30945 bytes). The census.json SHA matches the spec exactly (c38fd031…), so the content is pinned; the byte-count field is the divergence, not the file.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.

- **U2** — Unidentified delegate-constructor helpers 0x287d710 and 0x2b2b114 and the method pointers from static slots [0x41b1000+0xe60] (presumed <RetryConsumeNotConsumedProducts>b__0, NOT proven) and [0x41b1000+0xe68] (presumed <RetryConsumeNotConsumedProducts>b__1, NOT proven), plus the identities of the 9 classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of the `yield return new WaitUntil(predicate)` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (PlayerPrefs.HasKey, ConsumeNotConsumedProducts, WaitUntil..ctor, Int32.ToString, String.Concat, SystemLogError, the b__0 callback and the b__1 predicate); in particular what b__1 checks — presumed closure.done from the .cs field and the WaitUntil shape, NOT proven — what b__0 does with success, and what ConsumeNotConsumedProducts does with its (0, 1) arguments.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation), 0x1b88694 (write barrier) and 0x1b88980 (null-failure sink).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The WaitUntil, delegates and closure are left in place on every exit path; whether anything cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and .rodata meanings: which class each static slot holds, what the init-flag byte guards, what the PlayerPrefs key names, and what the log prefix/suffix say.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- As tentativas são no máximo 3 por iterador (o contador zera no estado 0); cada retomada após o `WaitUntil` consome uma tentativa — mas o que `b__1` verifica (presumido `done`) e o que `b__0` faz com `success` não foram medidos (U4).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).