# Notas — T026/STATE_MACHINE/020005b8 (sub-lote 1 do lote 1, T026)

Máquina: `<SyncAvailableInDurationTimer>d__11`, typedef 1462, token `0x020005b8`,
dono `Game.Store.StoreAvatarPassStatusViewer`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (432 bytes, SHA `29370a7371878fa44d779cecad0afe054de3cf15b44aed27c8511dc8e9214c0a`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `21adff1595cde7515cce959d054cc6fc243fe176108aef5c39e1f4a1ac73d172`). Cruzamento com o censo: **108/108 endereços alcançáveis, 17/17 calls, 9/9 taken edges idênticos** ao `census.json` (SHA `23a85bf062cb3d197f649ee23bcb81083a3996a9f19c7f5a28b56bbe09f62fb2`). Janela `0x1d70d94..0x1d70f44`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d70dd4`, `cmp #1` → estado 1 (`0x1d70e58`), `cbnz -> 0x1d70f2c` (qualquer outro estado → `false`). Só há 2 estados (0/1).

   - Estado 0 (`0x1d70de8`): `state=-1`; struct embutida `<>8__1` preenchida (`<>4__this` em `+0x30`, `localizationKey` em `+0x38` — struct, linhas 6–10 do .cs); `g__SyncText|11_0` (`0x1d70e20`); `WaitForSeconds(1.0f)` criado e guardado em `+0x40`; cai no yield compartilhado.

   - Estado 1 (`0x1d70e58`): `state=-1`; `elapsed = realtimeSinceStartup - timeBefore`; `TimeSpan(0,0,0,0,(int)(elapsed*1000))` com saturação para +Inf (`fcmp`/`csel INT_MIN`); `remaining = [<>4__this,#0x58] - elapsed`, guardado de volta; `g__SyncText|11_0` de novo; `TotalSeconds <= 0` (`fcmp d0,#0.0` + `b.ls`) → `return false` (término); senão → yield compartilhado.

   - Yield compartilhado (`0x1d70f04`): `Current = wait` (o único `WaitForSeconds(1.0f)`, reutilizado), `timeBefore = realtimeSinceStartup`, `state = 1`, `return true`. O timer usa tempo real (`realtimeSinceStartup`), não tempo escalado do jogo.

   - Sumidouro de nulo: 2 `cbz` convergem para `BL 0x1b88980` em `0x1d70f40` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 50–64; getters com hint `//Length: 8` nas linhas 40/46 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (4349 bytes, SHA `65eed58eb9ce97ef3cfd4bdf05772935504314c4e8b360bfb6e0e726dc280d16`, re-verificado): classe `d__11` nas linhas 27–66 (7 campos), `<>c__DisplayClass11_0` é **struct** nas linhas 6–10 (2 campos: `<>4__this` +0x0, `localizationKey` +0x8), função local `g__SyncText|11_0` na linha 128, factory `SyncAvailableInDurationTimer(string localizationKey)` nas linhas 134–135 com `[IteratorStateMachine]`.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 108 instr., 432 B, arestas, 17 calls | `census.json` + `census.bin` | `23a85bf0…` / `29370a73…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `21adff15…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `65eed58e…` |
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

- **U1** — Helper 0x1b88980 — exact semantics on the null-<>4__this paths.

- **U2** — Helper 0x1b8885c — exact semantics of the guard call before the TimeSpan conversion (does it throw, return, or only validate?).

- **U3** — Unity scheduler semantics of the WaitForSeconds(1.0f) yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: what g__SyncText|11_0 updates (presumably a UI text from the remaining duration), and the name/meaning of the TimeSpan field at [<>4__this,#0x58]. No target execution or reentrancy experiment.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier/guard internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation, 0x1b8885c guard).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — The name/meaning of the TimeSpan field at [<>4__this,#0x58] (the countdown duration) and the exact behavior of g__SyncText|11_0.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.