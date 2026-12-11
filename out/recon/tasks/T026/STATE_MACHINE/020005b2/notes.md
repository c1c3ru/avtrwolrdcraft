# Notas — T026/STATE_MACHINE/020005b2 (sub-lote 1 do lote 1, T026)

Máquina: `<Start>d__2`, typedef 1456, token `0x020005b2`,
dono `Game.Store.StoreAvatarPassButtonBase`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (572 bytes, SHA `8aa51593f51ced6ade707c53f7b2fe4cb92bb4d5a4419dfe0cddef2ef2f5a3c7`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `50b591af2273cd136d7e268fd93185f3ed05d1bf227e38fe522e871f205394fd`). Cruzamento com o censo: **143/143 endereços alcançáveis, 17/17 calls, 24/24 taken edges idênticos** ao `census.json` (SHA `7b17c8c30fc99e62f33095b1054446b60361103e842ceaef6b1688c83ad32508`). Janela `0x1d6f208..0x1d6f444`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d6f234`, `cmp #2` → estado 2 (`0x1d6f2c4`), `cmp #1` → estado 1 (`0x1d6f2d0`), `cbnz -> 0x1d6f410` (qualquer outro estado → `false`).

   - Estado 0 (`0x1d6f24c`): `state=-1`; `get_IsEditor` (`0x1d6f258`); não-editor → checagem de dados (T3); editor + instância estática nula (`op_Equality`, `0x1d6f2b8`) → yield null, estado 1; editor + instância não nula → checagem de dados.

   - Estado 1 (`0x1d6f2d0`): `state=-1`; instância ainda nula → `Current = null`, `state = 1`, `return true` (yield de um frame, sem limite medido); instância presente → checagem de dados.

   - Checagem de dados (`0x1d6f354`): `StoreManager.IsDataReady` (`0x1d6f38c`); pronto → `return false`; não pronto + campo bool `[instance,#0x40]` setado → re-checagem; campo limpo → `GetStoreData` (`0x1d6f3cc`) e re-checagem.

   - Re-checagem (`0x1d6f3d0`, também entrada do estado 2): `IsDataReady` (`0x1d6f408`); pronto → `return false`; não pronto → `Current = null`, `state = 2`, `return true` (poll de um frame por retomada, sem limite medido).

   - Sumidouro de nulo: 3 `cbz` convergem para `BL 0x1b88980` em `0x1d6f440` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 24–38; getters com hint `//Length: 8` nas linhas 14/20 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (1320 bytes, SHA `a99b7ddc5238a62de5175f00ab04aa30af0441a404f6939eff62de3f01327368`, re-verificado): classe `d__2` nas linhas 6–40 (só os 2 campos padrão), factory `Start()` na linha 52 com `[IteratorStateMachine]`.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 143 instr., 572 B, arestas, 17 calls | `census.json` + `census.bin` | `7b17c8c3…` / `8aa51593…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `50b591af…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `a99b7ddc…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `inputs/tasks.json` (rev 1918, cópia local) | lido, não modificado |
| Aceite do filho / escopo do lote 1 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null-static-instance paths.

- **U2** — Helper 0x1b8885c — exact semantics of the guard calls before the op_Equality null checks (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the null yields and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved. Whether Unity ever invokes this Start coroutine at all (and when) was NOT observed.

- **U4** — Callback targets/side effects: what get_IsEditor reads, what IsDataReady checks, what GetStoreData loads, and whether the bool field at [instance,#0x40] is set by GetStoreData or elsewhere. No target execution or reentrancy experiment.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/write-barrier/guard internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b8885c guard).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The declaring type/field name of the static instance (GOT 0x41af000+0x3c8, field +0x18) and the name/meaning of the bool field at [instance,#0x40] (including whether GetStoreData sets it).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.