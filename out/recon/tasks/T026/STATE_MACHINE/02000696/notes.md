# Notas — T026/STATE_MACHINE/02000696 (sub-lote 10 do lote 2, T026)

Máquina: `<DelayedStartFade>d__9`, typedef 1684, token `0x02000696`,
dono `Game.World.LevelSpriteRendererVisibleByWeatherManager`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (124 bytes, SHA `38ae0a3f4e01bc7f9d62466f9164cc6f2657d8086bfd0f761e9b71600cec5941`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **31/31 endereços alcançáveis, 3/3 calls, arestas taken idênticas** ao `census.json` (SHA `0755b1f351138bc0cc3f6e2bb42ff84ccb9a24b86545e7b05e57d16aed81d99c`). Janela `0x1db413c..0x1db41b8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1db4144`, `cmp #1` → estado 1 (`0x1db417c`), `cbnz -> 0x1db41a4` (qualquer outro estado → `false`).

   - Estado 0 (`0x1db4158`): `Current = null`, `state = 1`, `return true` — `yield return null` (um frame), só os stores de estado e a write barrier antes do retorno, e sem guarda lazy-init nesta janela.

   - Estado 1 (`0x1db417c`): `state=-1`; `StartFade(_fadeDuration)` em `0x1db4194` (s0 = float em `[x20,#0x2c]`); `_fadeScheduled = false` (`strb wzr`, `0x1db419c`); `return false` (término).

   - Sumidouro de nulo: 1 `cbz` (`<>4__this` nulo, `0x1db4188`) converge para `BL 0x1b88980` em `0x1db41b4` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 25, 30, 33, 36, 39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__9` declarada na linha 6 (3 campos), factory `DelayedStartFade` na linha 70 com `[IteratorStateMachine]`; a classe dona tem `_fadeDuration` (+0x2c, linha 56), `_fadeScheduled` (+0x28, linha 55) e os callbacks `<StartFade>b__10_0/b__10_1` (linhas 62 e 65, só stubs).

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/tasks_main.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 31 instr. (censo), 124 B, arestas, 3 calls (censo) | `census.json` + `census.bin` | `0755b1f3…` / `38ae0a3f…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `acc0a57f…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `f97a9f7e…` |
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

- **U3** — Unity scheduler semantics of the `yield return null` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — StartFade body, side effects, exceptions and thread behavior; what the fade does (tween id, targets, duration handling) and whether its callbacks can re-enter this machine.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper write-barrier internals (0x1b88694).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2087 (`batch-02/tasks_main.json`, SHA `dd1564be…`, baixado da main HEAD `08a0ac61` nesta rodada).