# Notas — T026/STATE_MACHINE/02001255 (sub-lote 11 do lote 2, T026)

Máquina: `<PlayAnimationsInternal>d__3`, typedef 4691, token `0x02001255`,
dono `PWC.AvatarMakerLobby.AvatarMakerLobbyFilledSlotAnimationsHandler`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (244 bytes, SHA `6e5e3347…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA a registrar no `_evidence.json`). Cruzamento com o censo: **61/61 endereços alcançáveis, 5/5 calls, 13/13 taken edges idênticos** ao `census.json` (SHA `992c5f24…`), incluindo o `blr x8` em `0x2198bec` (chamada indireta, alvo nulo no censo). Janela `0x2198b78..0x2198c6c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x2198b80`, `cmp #1` → estado 1 (`0x2198ba8`), `cbnz -> 0x2198c54` (qualquer outro estado → `false`). **Sem guarda de lazy class-init na entrada**.

   - Estado 0 (`0x2198b98`): `state=-1`; `<i>5__2 = 0` (`0x2198ba0`); checagem do loop (`0x2198bfc`): `i>=length` → `false` direto (array vazio termina sem yield); senão `PlayAnimationAndWait(name, repetitions, actions)` em `0x2198c34` (args de `[element+0x10/+0x28/+0x20]`) → `Current` = IEnumerator aninhado, `state = 1`, `return true`.

   - Estado 1 (`0x2198ba8`): `state=-1`; delegado em `animations[i]+0x18` invocado via `blr` (`0x2198bec`) quando não nulo (nulo → pula); `<i>5__2++`; volta à checagem do loop. Atenção: `i` fora do intervalo na retomada vai para o sumidouro de bounds (`0x2198c68`), não para o término.

   - Sumidouros: 5 `cbz` → `BL 0x1b88980` em `0x2198c64`; 2 `b.hs` → `BL 0x1b88988` em `0x2198c68` (últimas instruções da janela); efeito desconhecido (U1/U1b).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 73–87; getters com hint `//Length: 8` nas linhas 63/69 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (3559 bytes, SHA `7925e697…`, re-verificado; mesmo arquivo do 02001254, outra classe): classe `d__3` nas linhas 52–89 (5 campos), factory `PlayAnimationsInternal` nas linhas 105–106 com `[IteratorStateMachine]`. O tipo `AnimationsSetParams` NÃO está definido neste arquivo — seus offsets (+0x10 nome, +0x20 ações, +0x28 repetições, +0x18 delegado) foram lidos estruturalmente do call-site (U13).

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `batch-02/inputs/tasks_rev2087.json` (SHA `dd1564be…`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 61 instr., 244 B, arestas, 5 calls | `census.json` + `census.bin` | `992c5f24` / `6e5e3347` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `b784516f` (capstone 5.0.7) |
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

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null animations array, null element, null <>4__this).

- **U1b** — Helper 0x1b88988 — exact semantics on the out-of-range index paths (does it throw IndexOutOfRangeException, return, or never return?).

- **U3** — Unity scheduler semantics of the nested-coroutine yields (one PlayAnimationAndWait per element) yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Delegate target, side effects and exceptions; the AnimationsSetParams type definition (its +0x18 field's declared type) is not in evidence. PlayAnimationAndWait's body is certified separately by T026/STATE_MACHINE/02001254 in this same sub-batch.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation) and the unidentified helpers listed in the evidence.

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Values/identities of literals and GOT-loaded statics that live outside the measured window (see evidence).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

- **U13** — AnimationsSetParams field declarations (names/types), in particular the declared type of the +0x18 delegate invoked after each element.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- **Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main nesta rodada (rev 2087, SHA `dd1564be…`); o estado `pending` foi re-verificado contra a rev 2087.
