# Notas — T026/STATE_MACHINE/02000eff (sub-lote 10 do lote 2, T026)

Máquina: `<Start>d__2`, typedef 3837, token `0x02000eff`,
dono `PWC.PazuWorldCoreInitiator`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (256 bytes, SHA `5e39afc299954439be4f9581667cb5a7f2eba0689d9bbb22d514dd2cbd12f5c4`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA `6b535e0b5940dfe73966c594fd1f7d2dd2815e5ced5ae758cfc3b8323a5c2986`). Cruzamento com o censo: **64/64 endereços alcançáveis, 11/11 calls, 9/9 taken edges (+1 RET edge = 10 non-fallthrough edges) idênticos** ao `census.json` (SHA `dd6d20f772e5e27dc01e368b9eec6c41f18a0f33b65716bc76b6b043dbd9c20b`). Janela `0x207be9c..0x207bf9c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Resumo temporal** — Initializes the avatar spine data once (state 0), then waits (yield null, state 1) while the KeychainManager is not ready; once ready, runs the two file-migration steps and returns false.

   Tabela de transições T0–T6 construída sobre esse desassembly:

   - **T0** — factory Start (start): new iterator (presumed state 0) (estado após: 0 (presumed, not measured)). Factory is [IteratorStateMachine(typeof(<Start>d__2))] private IEnumerator Start(). Allocation, .ctor call site, argument stores and the StartCoroutine call site were NOT measured in this run — no factory .bin/.asm.txt (U7). State 0 after construction is presumed per C# iterator convention, NOT measured.
   - **T1** — MoveNext (state 0: Init, then readiness check): True (yield) or False (terminal) (estado após: 1 (not ready) or -1 (ready, terminal)). Init runs exactly once per coroutine lifetime: state 1 resumes at 0x207bf1c and jumps straight to the shared readiness check at 0x207bf24 without re-running Init.
   - **T2** — MoveNext (state 0 or 1: not ready -> yield null): True (estado após: 1). The yield stores null, not a WaitForSeconds: the coroutine resumes on the next frame and re-checks IsReady.
   - **T3** — MoveNext (ready -> both migrations -> terminal): False (estado após: -1). The two migrations run in fixed order (extra animations first, BWYW/Android second) and only after IsReady reads true; neither runs on a not-ready resume.
   - **T4** — MoveNext (other state): False (estado após: unchanged). No state is ever written except -1 (entry) and 1 (yield), so the other-state path is reachable only if the scheduler resumes the machine with a foreign state value.
   - **T5** — MoveNext (guard checks): UNKNOWN_guard_helper_behavior (estado após: -1). Whether helper 0x1b8885c throws, returns, or never returns on a failed guard is UNKNOWN (U1); the modeled path treats it as returning. There is NO null-sink 0x1b88980 call in this window — do not import one from other children.
   - **T6** — Dispose / get_Current / Reset / .ctor (unmeasured): UNKNOWN — bodies not in evidence (estado após: unknown). Factory, .ctor, Dispose, get_Current (x2) and Reset were NOT measured in this run — no .bin/.asm.txt exists for them (U7). In particular Dispose CANNOT be claimed to be a noop here. The owner field _referenceToSpineAtlasAsset (+0x20, line 43) is never touched in MoveNext.

3. **Cpp2IL** — `owner.cs` (1272 bytes, SHA `6cdc51e195b5e6a1cab4121052e7e9485d9df139e3502af80d586bade6c884e8`, re-verificado): classe `<Start>d__2` nas linhas 6–40 (2 campos), factory `Start` nas linhas 49-50 com `[IteratorStateMachine]`.

4. **Fila (main rev 2087, baixada nesta rodada)** — registro do filho lido em `reports/recon/tasks.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 64 instr., 256 B, arestas, 11 calls | `census.json` + `census.bin` | `dd6d20f7…` / `5e39afc2…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `6b535e0b…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `6cdc51e1…` |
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
- O censo e o desassembly concordam em 64/64 endereços, 11/11 calls e 9/9 taken edges (+1 RET edge = 10 non-fallthrough edges).
- Não há chamada ao helper de sumidouro de nulo 0x1b88980 nesta janela — nenhum cbz converge para ele; não importar esse achado de outros filhos.
- AvatarSpineDataManager.Init roda só no estado 0; o resume (estado 1) vai direto à checagem de IsReady.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b8885c — exact semantics of the guard calls on the Init/IsReady/migration type loads (does it throw, return, or only validate?).
- **U2** — Unity scheduler semantics of the null yield and StartCoroutine — resumption frame/timing, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U3** — Bodies and effects of AvatarSpineDataManager.Init and the two migrations (which files move where, what happens on missing files or I/O errors).
- **U4** — KeychainManager.IsReady semantics — what 'ready' means, what makes it flip from false to true, and whether it can flip back.
- **U5** — Helper initialization/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier).
- **U6** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.
- **U7** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U8** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U9** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025.
