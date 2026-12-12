# Notas — T026/STATE_MACHINE/02000276 (sub-lote 15 do lote 4, T026)

Máquina: `<ExecuteAfterEndOfFrameCoroutine>d__40`, typedef 628, token `0x02000276`,
dono `PazuCore.Utils`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (176 bytes, SHA `a8fe0f61bf05f615c11aa594334321f86f76624835ec07ee44ae9c8a3d067cb6`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **44/44 endereços alcançáveis, 6/6 calls, arestas taken idênticas (5/5)** ao `census.json` (SHA `edc618cd353fbf842a20e1059511aa5670992ca670551f0a302efada432c1327`), mais 1 RET em `0x1cbecd8`. Janela `0x1cbec30..0x1cbece0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T3** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cbec5c`, `cmp #1` → estado 1 (`0x1cbecac`), `cbnz -> 0x1cbeccc` (qualquer outro estado → `false`). Guarda lazy-init de 1 classe antes do despacho (`0x1cbec50`).

   - Estado 0 (`0x1cbec6c`): `state=-1`; aloca um novo `UnityEngine.WaitForEndOfFrame` (`.ctor` em `0x1cbec8c`, token `0x060007e3`, mdi 87099, `UnityEngine.CoreModule.dll`); o objeto vai para `Current`; `state=1`; `return true`.

   - Estado 1 (`0x1cbecac`): `state=-1`; `action` nulo → sumidouro; não-nulo → invocado via `blr` em `0x1cbecc8`; `return false`.

   - Sumidouro: 1 `cbz` → `BL 0x1b88980` em `0x1cbecdc` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 317–331). Esta máquina não tem `<>m__Finally1` (sem try/finally na classe .cs).
3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__40` nas linhas 298–333 (3 campos: `action` +0x20), factory `ExecuteAfterEndOfFrameCoroutine` nas linhas 707–708 com `[IteratorStateMachine]`.
4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 44 instr. (censo), 176 B, arestas, 6 calls (censo) | `census.json` + `census.bin` | `edc618cd…` / `a8fe0f61…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `182dc311…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `de7e1a8a…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025 | `batch-04/tasks_base.json` (rev 2124, cópia local verificada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | `bf0d4777…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null path in this machine.

- **U2** — Unidentified no-metadata call target (lazy class-init helper 0x1b886e8) plus the identity of the 1 class it initializes (identified by shape/context as WaitForEndOfFrame, NOT proven).

- **U3** — Unity scheduler semantics of the `yield return new WaitForEndOfFrame()` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (UnityEngine.WaitForEndOfFrame..ctor and the action delegate target) — in particular what the constructor does beyond allocation and what the action does when invoked.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier) and 0x1b88970 (allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and literal meanings: the class pointer in the static slot (identified by shape/context as WaitForEndOfFrame, NOT proven).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- **Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
