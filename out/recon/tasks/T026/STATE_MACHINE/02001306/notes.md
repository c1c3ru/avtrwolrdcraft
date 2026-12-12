# Notas — T026/STATE_MACHINE/02001306 (sub-lote 11 do lote 2, T026)

Máquina: `<Start>d__12`, typedef 4868, token `0x02001306`,
dono `PWC.Achievements.AWAManager`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (256 bytes, SHA `4f5375dddd05eeb4d3e3f88179a4c09493916312b365ac5044ca10e582bc4b55`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **64/64 endereços alcançáveis, 11/11 calls, 7/7 taken edges idênticos** ao `census.json` (SHA `8ff10d1c318224190bf3318e3c35b9860dd2628394349c68239a7a75d3dfe412`). Janela `0x21d3a1c..0x21d3b1c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x21d3a54`, `cmp #2` / `b.hs -> 0x21d3aec` (estado >= 2 ou -1 → `false`); estados 0 e 1 **compartilham o mesmo corpo** (não há `b.eq` separado para o estado 1).

   - Corpo compartilhado (`0x21d3a60`): `state=-1`; `CanUseCloud` em `0x21d3a88` (falso → yield null, T2); `TryLoadData` em `0x21d3aa0` com `x0` = endereço do campo `_deviceData` (convenção não resolvida — U4); `_deviceData ??= new AWADeviceData()` (`0x21d3ab8`/`0x21d3ac4`/`0x21d3ad0`); `_isReady` (`+0x29`) = `true` (`0x21d3ae4`); `TryClaimPendingAchievements_OnSystemEvent` em `0x21d3ae8`; `return false`.

   - Yield null (`0x21d3af4`): `Current = null`, `state = 1`, `return true`; na retomada (estado 1) o corpo compartilhado re-avalia `CanUseCloud` — poll de um frame por vez.

   - Sumidouro de nulo: 1 `cbz` (`0x21d3a90`, `<>4__this` nulo) → `BL 0x1b88980` em `0x21d3b18` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 57–81; getters com hint `//Length: 8` nas linhas 57/63 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (4188 bytes, SHA `dc3a9814df156761ee9e5e4f0b267c6e53e95d835e0c3628ed5aa490e5cfff5d`, re-verificado): classe `d__12` nas linhas 48–83 (3 campos), `_deviceData` em `+0x20` (linha 88), `_isReady` em `+0x29` (linha 90), factory `Start` nas linhas 137–138 com `[IteratorStateMachine]`.

4. **Fila (rev 2087, baixada da main nesta rodada)** — registro do filho lido em `reports/recon/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 64 instr., 256 B, arestas, 11 calls | `census.json` + `census.bin` | `8ff10d1c…` / `4f5375dd…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c474df4b…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `dc3a9814…` |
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

- **U1** — Helper 0x1b88980 — exact semantics on the null path in this machine (null <>4__this on the setup path).

- **U2** — Helper 0x1b8885c — exact semantics of the guard call before CanUseCloud (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the null yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — TryLoadData receiver-passing convention (address-of-field rather than field value — struct receiver, ref parameter, or codegen quirk, NOT resolved) and the side effects/exceptions of TryClaimPendingAchievements_OnSystemEvent.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier/guard internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b8885c guard, 0x1b88970 allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — NOT APPLICABLE in this window: no unmeasured .rodata literal is read here.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi lido da main em revisão 2087 (`reports/recon/tasks.json`, SHA `dd1564be…`); a base do lote é a mesma revisão — o estado `pending` foi verificado contra ela nesta rodada.
