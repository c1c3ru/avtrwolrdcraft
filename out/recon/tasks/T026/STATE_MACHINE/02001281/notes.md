# Notas — T026/STATE_MACHINE/02001281 (sub-lote 11 do lote 2, T026)

Máquina: `<AnimationTimer>d__29`, typedef 4735, token `0x02001281`,
dono `PWC.AvatarMaker.AvatarMakerAvatarManagerBase`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (180 bytes, SHA `7797e911614843dd24fdf7c0220b68fd2c46f79e55c7a521c6ed24f8332f219c`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **45/45 endereços alcançáveis, 5/5 calls (contando `bl` e `blr`, como o censo faz), 6/6 taken edges idênticos** ao `census.json` (SHA `ac88a60cc92855bc0710da273d454325bbba65fa4cf33a90c215ff548ff5e968`). Janela `0x21aba48..0x21abafc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x21aba74`, `cmp #1` → estado 1 (`0x21abac8`), `cbnz -> 0x21abae8` (qualquer outro estado → `false`).

   - Estado 0 (`0x21aba84`): `state=-1` em `0x21aba88` **antes** de qualquer alocação; `WaitForSeconds` alocado com duração **6.0 s medida** (`fmov s0, #6.00000000`, `0x21aba9c`), `Current = wait`, `state = 1`, `return true`.

   - Estado 1 (`0x21abac8`): `state=-1`; `<>4__this._canAnimate` (`+0x44`, owner.cs linha 56) = `true` (`strb`, `0x21abae0`); `return false` (término, sem yield).

   - Sumidouro de nulo: 1 `cbz` (`0x21abad4`, `<>4__this` nulo) → `BL 0x1b88980` em `0x21abaf8` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 15–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (4221 bytes, SHA `a2fc5941154cc59e63d10314ca23ee2e99cb7687b3c99982f9cceb7c2d04b871`, re-verificado): classe `d__29` nas linhas 6–41 (3 campos), factory `AnimationTimer` nas linhas 85–86 com `[IteratorStateMachine]`.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `reports/recon/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 45 instr., 180 B, arestas, 5 calls | `census.json` + `census.bin` | `ac88a60c…` / `7797e911…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `204713e5…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `a2fc5941…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `reports/recon/tasks.json` (rev 2087, baixado da main) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas (contando `blr` como call, como o censo faz).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null path in this machine (null <>4__this on the state-1 path).

- **U2** — NOT APPLICABLE in this window: no 0x1b8885c guard call exists here, so no unknown of this kind arises for this child.

- **U3** — Unity scheduler semantics of the single WaitForSeconds yield and StartCoroutine — no measured frame/time duration beyond the 6.0 s literal; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — NOT APPLICABLE in this window: no callback target exists here, so no unknown of this kind arises for this child.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — NOT APPLICABLE in this window: no unmeasured .rodata literal is read here — the 6.0 s duration was measured as an immediate.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main em revisão 2087 (`reports/recon/tasks.json`, SHA `dd1564be…`); a base do lote é a mesma revisão — o estado `pending` foi verificado contra ela nesta rodada.
