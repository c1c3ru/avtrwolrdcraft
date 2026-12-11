# Notas — T026/STATE_MACHINE/02000f68 (sub-lote 10 do lote 2, T026)

Máquina: `<SpawnVehicles>d__8`, typedef 3942, token `0x02000f68`,
dono `PWC.Street.StreetVehiclesSpawner`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (216 bytes, SHA `92605d145ce2c42ca405582d2c8a390f0ac5916564932ede14d30e579e8d04b2`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA `f5669d57c189a46ef450888d7d7e30a9100020c446875f4e4c9d890126d565ec`). Cruzamento com o censo: **54/54 endereços alcançáveis, 9/9 calls, 4/4 taken edges (+1 RET edge = 5 non-fallthrough edges) idênticos** ao `census.json` (SHA `16ead46c06eceadd8141e994d4dcdec2dec8e46bd555dfaf991a6e5f50f5f311`). Janela `0x2092710..0x20927e8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Resumo temporal** — Every resume (states 0 and 1 alike) spawns one vehicle and yields a fresh WaitForSeconds of random 1.5-4.0s with state 1; MoveNext never sets state 2, so it spawns forever until stopped externally.

   Tabela de transições T0–T4 construída sobre esse desassembly:

   - **T0** — factory SpawnVehicles (start): new iterator (presumed state 0) (estado após: 0 (presumed, not measured)). Factory is [IteratorStateMachine(typeof(<SpawnVehicles>d__8))] private IEnumerator SpawnVehicles(). Allocation, .ctor call site, argument stores and the StartCoroutine call site were NOT measured in this run — no factory .bin/.asm.txt (U7). State 0 after construction is presumed per C# iterator convention, NOT measured.
   - **T1** — MoveNext (state 0 or 1: spawn one vehicle, yield random wait): True (estado após: 1). States 0 and 1 are NOT distinguished: both fall through the same body and both yield with state=1, so the spawner re-runs on every resume indefinitely — one vehicle per wait cycle.
   - **T2** — MoveNext (state 2 or -1 on entry: terminal check): False (estado após: unchanged). This path is unreachable from within the machine: MoveNext never writes state 2 or -1-on-entry-then-return (it writes -1 only as a transient before work). It exists so the scheduler's false return is defined for foreign states.
   - **T3** — MoveNext (null check): UNKNOWN_failure_helper_does_not_return_in_modeled_path (estado após: -1). Whether helper 0x1b88980 throws, returns, or never returns is UNKNOWN (U1); the modeled path treats it as not returning.
   - **T4** — Dispose / get_Current / Reset / .ctor (unmeasured): UNKNOWN — bodies not in evidence (estado após: unknown). Factory, .ctor, Dispose, get_Current (x2) and Reset were NOT measured in this run — no .bin/.asm.txt exists for them (U7). In particular Dispose CANNOT be claimed to be a noop here. The owner fields _endPoint/_isFacingRight/_vehiclePrefab/_vehicleTypes/_vehicleSprites/_vehicleLightsSprites (+0x20..+0x48, lines 51-57) are never touched in MoveNext — SpawnVehicle reads them, unmeasured.

3. **Cpp2IL** — `owner.cs` (1812 bytes, SHA `d4b735fbd0c2557b223908ffc7083bcd34050e30f0ff1a423757649070e1f2de`, re-verificado): classe `<SpawnVehicles>d__8` nas linhas 6–41 (3 campos), factory `SpawnVehicles` nas linhas 65-66 com `[IteratorStateMachine]`.

4. **Fila (main rev 2087, baixada nesta rodada)** — registro do filho lido em `reports/recon/tasks.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 54 instr., 216 B, arestas, 9 calls | `census.json` + `census.bin` | `16ead46c…` / `92605d14…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `f5669d57…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `d4b735fb…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `reports/recon/tasks.json` (rev 2087, main) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- State dispatch is cmp #1 + b.hi to a terminal check returning (state<2) via cset w0,lo at 0x20927d8 — same shape as 02000f1f, not the cmp/b.eq per-state dispatch of the other children. States 0 and 1 share one body.
- O censo e o desassembly concordam em 54/54 endereços, 9/9 calls e 4/4 taken edges (+1 RET edge = 5 non-fallthrough edges).
- Estados 0 e 1 executam o mesmo corpo: um veículo por ciclo, espera aleatória 1.5–4.0s, estado sempre 1 — sem término interno.
- SpawnVehicle é chamado em TODO resume, antes da espera.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null path in this machine (null <>4__this).
- **U2** — Unity scheduler semantics of the WaitForSeconds yield and StartCoroutine — resumption timing, scaled-time behavior, pause/timescale, host destruction and StopCoroutine dispatch unobserved; termination of this spawner is entirely external.
- **U3** — GetRandomNumberInRange semantics (RNG source, bound inclusivity, float vs int rounding).
- **U4** — Body and effects of SpawnVehicle (which prefab/type/sprite is chosen, where the vehicle is placed, what happens when the prefab list is empty).
- **U5** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b8885c guard, 0x1b88694 write barrier, 0x1b88970 allocation).
- **U6** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.
- **U7** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U8** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U9** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025.
