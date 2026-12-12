# Notas — T026/STATE_MACHINE/0200027c (sub-lote 15 do lote 4, T026)

Máquina: `<SetTimerCoroutine>d__34`, typedef 634, token `0x0200027c`,
dono `PazuCore.Utils`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (192 bytes, SHA `2570a1a4…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **48/48 endereços alcançáveis, 6/6 calls, arestas taken idênticas (5/5)** ao `census.json` (SHA `84db1e21…`). Janela `0x1cbf81c..0x1cbf8dc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cbf84c`, `cmp #1` → estado 1 (`0x1cbf8a4`), `cbnz -> 0x1cbf8c4` (qualquer outro estado → `false`). Guarda lazy-init de 1 classe antes do despacho (`0x1cbf840`).

   - Estado 0 (`0x1cbf85c`): `state=-1`; lê `duration` (+0x20, float); aloca e constrói `WaitForSeconds(duration)` (`.ctor` em `0x1cbf884`); guarda em `Current` (+0x18, `str` pré-indexado em `0x1cbf88c`, barreira em `0x1cbf894`); `state=1`; `return true` (yield). Nunca completa na primeira chamada.

   - Estado 1 (`0x1cbf8a4`): `state=-1`; `action` (+0x28) com cheque de nulo (`cbz` em `0x1cbf8b0` → sumidouro); invoca o delegate por `blr x9` em `0x1cbf8c0` (ponteiro de método de `[x8,#0x18]`, `x0=[x8,#0x40]`, `x1=[x8,#0x28]`); `return false` (conclusão normal: a ação roda exatamente uma vez, após o wait em tempo real).

   - Sumidouro: 1 `cbz` → `BL 0x1b88980` em `0x1cbf8d8` (última instrução da janela, após o RET em `0x1cbf8d4`); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 546–573; getters com hint `//Length: 8` nas linhas 549/555 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__34` nas linhas 539–575 (4 campos: `duration` +0x20 float, `action` +0x28), factory `SetTimerCoroutine` nas linhas 860–861 com `[IteratorStateMachine]` (privada, estática, 2 parâmetros).

4. **Fila (rev 2124, cópia local verificada da main HEAD 91983211)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 48 instr. (censo), 192 B, arestas, 6 calls (censo) | `census.json` | `84db1e21…` |
| MoveNext window, 192 B | `census.bin` | `2570a1a4…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `f0d4e89a…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `de7e1a8a…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | `bf0d4777…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null path in this machine.

- **U2** — The identity of the class initialized by the single lazy class-init call to 0x1b886e8 (static slot 0x41ac000+0xf80).

- **U3** — Unity scheduler semantics of yielding a WaitForSeconds and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (WaitForSeconds..ctor) and of the action delegate target invoked by blr.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation) and 0x1b88694 (write barrier).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. If the host is destroyed while waiting, the action is never invoked by this machine.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities: the declared name of the static slot 0x41ac000+0xf80 (used as the WaitForSeconds class pointer).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
