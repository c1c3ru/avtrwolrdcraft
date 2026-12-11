# Notas — T026/STATE_MACHINE/02000601 (sub-lote 1 do lote 1, T026)

Máquina: `<SpawnPackWhenPossible>d__75`, typedef 1535, token `0x02000601`,
dono `Game.Store.StoreManager`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (380 bytes, SHA `da0213d33b654c3d8e9f3aef32b52a715dc166661636f94da53d50d513731373`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `21cfa10e1f74a9046221efc857d509c3b07d0d2a98df28141895098495e58ed4`). Cruzamento com o censo: **95/95 endereços alcançáveis, 15/15 calls, 9/9 taken edges idênticos** ao `census.json` (SHA `f06cc9dd5e0c1ac5be6ac530f6ff92330f99451e29ee400c32526d625ed011fe`). Janela `0x1d82cc4..0x1d82e40`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d82d18`, `cmp #1` → estado 1 (`0x1d82dfc`), `cbnz -> 0x1d82e28` (qualquer outro estado → `false`). Só há 2 estados (0/1).

   - Estado 0 (`0x1d82d2c`): `state=-1`; `LevelUpgradeTracker.ShouldResetCurrentLevelPD`; se FALSE → chama `SpawnPrefabPostClaimItem(sceneName, position)` direto, sem wait; se TRUE → carrega-ou-cria o delegate `Func<bool>` estático cacheado (`<>9__75_0`, owner.cs linha 10; call não resolvida `0x2b2b114` para o .ctor, consistente com `Func<bool>..ctor` em torno de `b__75_0`, linha 24 — inferência, não certificação), cria `WaitUntil(delegate)`, `Current = wait`, `state = 1`, `true`.

   - Estado 1 (`0x1d82dfc`): `state=-1`; se `[<>4__this,#0x28]` for não-nulo → `SpawnPrefabPostClaimItem`; se nulo → `false` SEM chamar (o spawn é pulado).

   - Completude (T3): `SpawnPrefabPostClaimItem` com `sceneName` (+0x28) e `position` (+0x30, `ldp s0,s1`); o retorno `PDPrefab` é descartado. `Current` NÃO é limpo na completude.

   - Sumidouro de nulo: 2 `cbz` convergem para `BL 0x1b88980` em `0x1d82e3c` (última instrução da janela); efeito desconhecido (U1). Helper `0x1b8885c` aparece 2 vezes (`0x1d82d54`, `0x1d82d70`) — U2.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/lambda `b__75_0`: **não medidos** nesta rodada (só stubs no .cs, linhas 111–135 e 24; getters com hint `//Length: 8` nas linhas 111/117 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (14114 bytes, SHA `d3bf708d3141436a42d8fb574e868589f6ed65569116d9cdfb771cb4a8262c62`, re-verificado — mesmo arquivo do filho 02000602): classe `d__75` nas linhas 100–135 (5 campos: `sceneName` +0x28, `position` +0x30), factory `SpawnPackWhenPossible(string, Vector2)` na linha 485.

4. **Fila (cópia local rev 1918)** — registro do filho lido em `inputs/tasks.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. (A base do lote é a rev 1919; não re-verificado contra ela nesta rodada.)

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 95 instr., 380 B, arestas, 15 calls | `census.json` + `census.bin` | `f06cc9dd…` / `da0213d3…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `21cfa10e…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `d3bf708d…` |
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

- **U2** — Helper 0x1b8885c — exact semantics (lazy type initialization guard). No branch count inside it is certified in this contract.

- **U3** — Unity scheduler semantics of the WaitUntil yield and StartCoroutine — no measured frame/time duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Callback target/side effects: the exact method behind the 0x2b2b114 delegate-construction call (inferred Func<bool>..ctor wrapping b__75_0, NOT certified); the body of the WaitUntil predicate b__75_0; the name/type of the field at [<>4__this,#0x28] that gates the spawn on state-1 resume; the body/effects of StoreManager.SpawnPrefabPostClaimItem.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier, 0x1b88970 allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 1918 (`inputs/tasks.json`, SHA `9a5a2c2f…`); a base do lote é a rev 1919 — o estado `pending` não foi re-verificado contra a rev 1919 nesta rodada.