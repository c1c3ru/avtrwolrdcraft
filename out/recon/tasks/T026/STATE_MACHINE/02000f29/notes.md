# Notas — T026/STATE_MACHINE/02000f29 (sub-lote 10 do lote 2, T026)

Máquina: `<Start>d__3`, typedef 3879, token `0x02000f29`,
dono `PWC.SpriteChangerForInventoryFlag`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (516 bytes, SHA `4c7c6296fc7a7ec94c7892b591aaf76a03b396037a647d57b3a5334e97c0b3f5`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA `f00bb5f575d2ec27ab471bb1956183fbf9cd075d7b9b9c115296c07ed52bbb91`). Cruzamento com o censo: **129/129 endereços alcançáveis, 19/19 calls, 24/24 taken edges (+1 RET edge = 25 non-fallthrough edges) idênticos** ao `census.json` (SHA `cabaa315499ad0ae990a4b6a90ebfce7366c49c7e762ec0663ebf8647c374716`). Janela `0x2087e7c..0x2088080`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Resumo temporal** — Waits (yield null, state 1) while a GOT-loaded singleton object is null; once it exists, checks the inventory flag, sets the sprite, and initializes the CShape on the GameObject, then returns false.

   Tabela de transições T0–T6 construída sobre esse desassembly:

   - **T0** — factory Start (start): new iterator (presumed state 0) (estado após: 0 (presumed, not measured)). Factory is [IteratorStateMachine(typeof(<Start>d__3))] private IEnumerator Start(). Allocation, .ctor call site, argument stores and the StartCoroutine call site were NOT measured in this run — no factory .bin/.asm.txt (U10). State 0 after construction is presumed per C# iterator convention, NOT measured.
   - **T1** — MoveNext (state 0: editor check -> wait path -> yield): True (estado após: 1). State 0 non-editor branches to the flag path (T2) instead of yielding. The wait path loads the tested object through a GOT chain (0x41ac000+0xbb8 -> [x9,#8]) whose target type identity is unknown (U4).
   - **T2** — MoveNext (state 0 non-editor, or state 1 once the object exists: flag path): False (estado após: -1). The flag path never yields: once MoveNext takes it, the coroutine ends on this same call (false). The 0x25751c8 helper is the one call in this window with NO metadata target in the census (U3) — its identity is not certified.
   - **T3** — MoveNext (state 1: resume -> wait path -> yield, or flag path -> terminal): True (yield) or False (terminal) (estado após: 1 (yield) or -1 (terminal)). State 1 does NOT re-check get_IsEditor: the resume goes straight to the wait path.
   - **T4** — MoveNext (other state): False (estado após: unchanged). No state is ever written except -1 (entry) and 1 (yield), so the other-state path is reachable only if the scheduler resumes the machine with a foreign state value.
   - **T5** — MoveNext (null checks): UNKNOWN_failure_helper_does_not_return_in_modeled_path (estado após: -1). Whether helper 0x1b88980 throws, returns, or never returns is UNKNOWN (U1); the modeled path treats it as not returning.
   - **T6** — Dispose / get_Current / Reset / .ctor (unmeasured): UNKNOWN — bodies not in evidence (estado após: unknown). Factory, .ctor, Dispose, get_Current (x2) and Reset were NOT measured in this run — no .bin/.asm.txt exists for them (U10). In particular Dispose CANNOT be claimed to be a noop here.

3. **Cpp2IL** — `owner.cs` (1466 bytes, SHA `dca66bc91768af546be354682a9541194c2c39d8b935c4e3dc2bc444dbc93808`, re-verificado): classe `<Start>d__3` nas linhas 6–41 (3 campos), factory `Start` nas linhas 52-53 com `[IteratorStateMachine]`.

4. **Fila (main rev 2087, baixada nesta rodada)** — registro do filho lido em `reports/recon/tasks.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 129 instr., 516 B, arestas, 19 calls | `census.json` + `census.bin` | `cabaa315…` / `4c7c6296…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `f00bb5f5…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `dca66bc9…` |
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

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.
- O censo e o desassembly concordam em 129/129 endereços, 19/19 calls e 24/24 taken edges (+1 RET edge = 25 non-fallthrough edges).
- A chamada 0x25751c8 (0x2088040) é a única do lote sem metadata target no censo — identidade NÃO certificada (U3).
- O caminho de flag nunca dá yield: uma vez tomado, a coroutine termina na mesma chamada.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null <>4__this, null InventoryManager instance, null _spriteRenderer, null gameObject, null lookup result, null [x0,#0x38] object).
- **U2** — Helper 0x1b8885c — exact semantics of the guard calls on the singleton-load paths (does it throw, return, or only validate?).
- **U3** — Identity and semantics of helper 0x25751c8 at 0x2088040 (x0=gameObject, x1=sp+8 out slot, x2=type value; boolean result in w0).
- **U4** — Identity of the GOT-loaded object tested by op_Equality (which singleton/manager; GOT 0x41ac000+0xbb8 -> [x9,#8]).
- **U5** — Identity of the [x0,#0x38] object and its [x8,#0x10] int checked before CShape.Init (what state gates the Init call).
- **U6** — Bodies and effects of ContainsFlagType, SpriteRenderer.set_sprite and CShape.Init (what Init initializes, whether it can throw, whether set_sprite triggers rendering).
- **U7** — ContainsFlagType matching semantics (which inventory instance, how the flag type is compared).
- **U8** — Unity scheduler semantics of the null yield and StartCoroutine — resumption frame/timing, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U9** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier).
- **U10** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior). Also the editor-branch rationale (U: get_IsEditor).
- **U11** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U12** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025.
