# Notas — T026/STATE_MACHINE/02000355 (sub-lote 16 do lote 4, T026)

Máquina: `<SendGameDataCoroutine>d__24`, typedef 851, token `0x02000355`,
dono `PazuCore.PazuCloud.PazuCloudGameDataManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (540 bytes, SHA `e935e8ed…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **135/135 endereços alcançáveis, 20/20 calls, arestas taken idênticas (16/16)**, RET 1/1, ao `census.json` (SHA `58ffa22f…`). Janela `0x1ce78e0..0x1ce7afc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1ce7948`, `cmp #1` → estado 1 (`0x1ce79c4`), `cbnz -> 0x1ce7a58` (qualquer outro estado → `false`). Guarda lazy-init de 5 classes antes do despacho (`0x1ce790c-0x1ce793c`, flag byte `[x20,#0xfe1]`).

   - Estado 0 (`0x1ce795c`): `state=-1`; aloca `<>c__DisplayClass24_0`, guarda `<>4__this` (+0x20) no campo `+0x10` da closure e `onFinish` (+0x28) no campo `+0x18`; `safeTimer = 0.0`; cai na checagem de prontidão (`0x1ce7a60`).

   - Estado 1 (`0x1ce79c4`): `state=-1`; `safeTimer += Time.get_deltaTime()`; se `safeTimer <= 10.0`, volta à checagem de prontidão; se passa de 10.0, loga o erro, invoca `onFinish(false)` e retorna `false`.

   - Checagem de prontidão (`0x1ce7a60`): testa os 4 bytes de flag em `[<>4__this+0x20..0x23]`; se algum está setado, rende `null` (o único yield: `Current = null`, `state=1`, `return true`); se todos estão limpos, seta o primeiro flag (`[<>4__this+0x20] = 1`), monta o delegate `Action<bool>` para `b__0` e chama `SendGameDataInternal(delegate)`; `return false`.

   - Sumidouros: 5 `cbz` → `BL 0x1b88980` em `0x1ce7af8` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 170–184).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__24` (owner.cs:148), 6 campos (`<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `onFinish` +0x28, `<>8__1` +0x30, `<safeTimer>5__2` +0x38, float); factory `SendGameDataCoroutine` (owner.cs:266-267) com `[IteratorStateMachine]`; display class `<>c__DisplayClass24_0` (owner.cs:20-29: `<>4__this` +0x10, `onFinish` +0x18; `b__0(bool)` na linha 27).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 135 instr. (censo), 540 B, arestas, 20 calls (censo) | `census.json + census.bin` | `58ffa22f… / e935e8ed…` |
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

- Spec bytes field: the sub-batch-16 spec records 540 bytes for the flow census of this child; that is the inspection .bin byte count, not the census.json file size (30105 bytes). The census.json SHA matches the spec exactly (58ffa22f…), so the content is pinned; the byte-count field is the divergence, not the file.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.

- **U2** — Unidentified delegate-constructor helper 0x287d710, its return convention, and the method pointer from static slot [0x41b1000+0xe90] (presumed <SendGameDataCoroutine>b__0, NOT proven), plus the identities of the 5 classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of the `yield return null` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (Time.get_deltaTime, SendGameDataInternal, Int32.ToString, String.Concat, SystemLogError, the b__0 callback); in particular what SendGameDataInternal does, what b__0 does with success, and what onFinish does with false.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation), 0x1b88694 (write barrier) and 0x1b88980 (null-failure sink).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The closure and the started send (if any) are left in place on every exit path; whether anything cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and .rodata meanings: which class each static slot holds, what the init-flag byte guards, what the log prefix/suffix say, and what the four flag bytes at [<>4__this+0x20..0x23] mean (only the first is written here, set to 1 before the send).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O receptor (`this`) de `SendGameDataInternal` em `0x1ce7af0` NÃO está pinado: `x0` é o retorno do helper não identificado `0x287d710`, e o manager não é recarregado na janela (U2).
- O timeout de 10 segundos é medido (literal float `10.0` e `Time.get_deltaTime`), mas a duração de um frame e a ordem de retomada não foram observadas (U3).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).