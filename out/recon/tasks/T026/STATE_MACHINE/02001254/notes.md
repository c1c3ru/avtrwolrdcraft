# Notas — T026/STATE_MACHINE/02001254 (sub-lote 11 do lote 2, T026)

Máquina: `<PlayAnimationAndWait>d__4`, typedef 4690, token `0x02001254`,
dono `PWC.AvatarMakerLobby.AvatarMakerLobbyFilledSlotAnimationsHandler`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (772 bytes, SHA `36a89c34…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA a registrar no `_evidence.json`). Cruzamento com o censo: **193/193 endereços alcançáveis, 26/26 calls, 26/26 taken edges idênticos** ao `census.json` (SHA `c94db7c8…`), incluindo o `blr x9` em `0x2198998` (chamada indireta, alvo nulo no censo). Janela `0x2198828..0x2198b2c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `(state-2)` sem sinal `< 2` → estados 2/3 (`0x2198970`, terminal); `cmp #1` → estado 1 (`0x2198978`); `cbnz -> 0x2198b14` (qualquer outro estado → `false`).

   - Estado 0 (`0x2198890`): `state=-1`; `get_AnimationState` + `SetAnimation(name, track 0, loop false)` (`0x21988ac`/`0x21988c4`); duração lida em `[TrackEntry+0x10]+0x28` e acumulada em `<animationDuration>5__2` (+0x40) pelo loop de `AddAnimation` (`repetitions-1` vezes, `0x21988ec–0x2198944`); `actionsAfterDurations` nulo → yield `WaitForSeconds(animationDuration)`, `state = 3`; não nulo → setup do foreach (`wrap3`, `totalDurations=0`, `wrap4=0`).

   - Foreach (`0x21989b8`): por elemento (16 bytes: float + Action): `totalDurations += duração`; se o novo total excede a duração → `String.Concat` + `Debug.LogError` (`0x2198a20`/`0x2198a4c`); yield `WaitForSeconds(duração do elemento)`, `state = 1`. Índice ≥ tamanho → `wrap3=null`, yield `WaitForSeconds(animationDuration - totalDurations)`, `state = 2`.

   - Estado 1 (`0x2198978`): `state=-1`; invoca `<action>5__6` via `blr` (`0x2198998`), limpa a ação, `wrap4++`, volta ao foreach.

   - Estados 2/3 → `state=-1`, `return false` (término). Outros estados → `false`.

   - Sumidouros: 11 `cbz` → `BL 0x1b88980` em `0x2198b24`; 1 `b.hs` (índice fora do intervalo) → `BL 0x1b88988` em `0x2198b28` (últimas instruções da janela); efeito desconhecido (U1/U1b).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 33–47; getters com hint `//Length: 8` nas linhas 23/29 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (3559 bytes, SHA `7925e697…`, re-verificado; mesmo arquivo do 02001255, outra classe): classe `d__4` nas linhas 6–49 (11 campos), factory `PlayAnimationAndWait` nas linhas 100–101 com `[IteratorStateMachine]`.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/inputs/tasks_rev2087.json` (SHA `dd1564be…`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 193 instr., 772 B, arestas, 26 calls | `census.json` + `census.bin` | `c94db7c8` / `36a89c34` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `26528677` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `7925e697` |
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

Nenhuma.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null <>4__this, null SkeletonAnimation, null AnimationState, null TrackEntry, null duration holder, null foreach array, null action).

- **U1b** — Helper 0x1b88988 — exact semantics on the out-of-range index paths (does it throw IndexOutOfRangeException, return, or never return?).

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls before the managed calls (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the three WaitForSeconds yields (element duration, remaining duration, full duration) yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — <action>5__6 target, side effects and exceptions; whether it is ever non-null, and when, is outside this window. The bodies of the Spine calls (get_AnimationState, SetAnimation, AddAnimation), String.Concat, Debug.LogError and WaitForSeconds..ctor are also outside this window.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation) and the unidentified helpers listed in the evidence.

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Values/identities of literals and GOT-loaded statics that live outside the measured window (see evidence).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

- **U13** — Which Spine property the [TrackEntry+0x10]+0x28 float names (presumably TrackEntry.Animation.Duration, NOT certified).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- **Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main nesta rodada (rev 2087, SHA `dd1564be…`); o estado `pending` foi re-verificado contra a rev 2087.
