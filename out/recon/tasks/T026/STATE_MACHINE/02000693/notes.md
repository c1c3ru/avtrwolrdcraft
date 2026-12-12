# Notas — T026/STATE_MACHINE/02000693 (sub-lote 10 do lote 2, T026)

Máquina: `<Start>d__1`, typedef 1681, token `0x02000693`,
dono `Game.World.WorldDeliveryNotification`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (232 bytes, SHA `4f6e5b2a93163906a81386511fa2f083fdeba589485f1c6abbb48e89b767898d`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **58/58 endereços alcançáveis, 8/8 calls, arestas taken idênticas** ao `census.json` (SHA `a14bfaddec2c40050dfa222a9fc51875b95f9f5eb2f6918ac250a2f01937a12f`). Janela `0x1db3940..0x1db3a28`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1db3978`, `cmp #1` → estado 1 (`0x1db39a4`), `cbnz -> 0x1db3a14` (qualquer outro estado → `false`).

   - Estado 0 (`0x1db398c`): `state=-1`, `get_IsEditor()` em `0x1db3998`; se editor → check compartilhado, se não → `Init()` + `false`.

   - Estado 1 (`0x1db39a4`): `state=-1`; entra no check compartilhado.

   - Check + yield (`0x1db39ac`): objeto estático carregado em `x21`; `op_Equality(x21, null)` em `0x1db39e4`; se nulo → `Current = null`, `state = 1`, `return true` (um frame por chamada); se presente → `Init()` em `0x1db3a10`, `return false` (término).

   - Sumidouro de nulo: 1 `cbz` (`<>4__this` nulo, `0x1db3a08`) converge para `BL 0x1b88980` em `0x1db3a24` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 15–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__1` nas linhas 6–41 (3 campos), factory `Start` nas linhas 52–53 com `[IteratorStateMachine]`; a classe dona tem `_view` (+0x20, linha 44), `GlobalSpawnerGUID` (linha 48) e `Init` (linha 50).

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/tasks_main.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 58 instr. (censo), 232 B, arestas, 8 calls (censo) | `census.json` + `census.bin` | `a14bfadd…` / `4f6e5b2a…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `18acd94d…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `737f3bca…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-02/tasks_main.json` (rev 2087, baixado da main nesta rodada) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null path in this machine (null <>4__this).

- **U2** — Guard helper 0x1b8885c — exact semantics of the pre-call guard (runs when the flag at [x0,#0xe0] is 0) — and the identities of the two classes initialized at 0x1db3960 and 0x1db396c.

- **U3** — Unity scheduler semantics of the `yield return null` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees get_IsEditor, op_Equality and Init; what Init does and whether it can throw or re-enter this machine.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init) and 0x1b88694 (write barrier).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Identity of the two statics read in the shared check (the class pointers at 0x41ac000+0xbb8 and 0x41ac000+0xb88, the object at [x8,#0xb8], and the flag at [x0,#0xe0]) — which game object or singleton is awaited is UNKNOWN.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2087 (`batch-02/tasks_main.json`, SHA `dd1564be…`, baixado da main HEAD `08a0ac61` nesta rodada).