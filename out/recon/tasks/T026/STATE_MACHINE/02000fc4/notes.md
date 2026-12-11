# Notas — T026/STATE_MACHINE/02000fc4 (sub-lote 10 do lote 2, T026)

Máquina: `<Timer>d__43`, typedef 4034, token `0x02000fc4`,
dono `PWC.ScavengerHunt.ScavengerHuntTypeHandler`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (260 bytes, SHA `c1a1cf7b4df0b879e0c2f5a87111535473c0c0c75ba556f14b16467073e5b399`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA `d2def46828941b0ba824197006ba4b62acd35a69080e2568b62dd206575bd597`). Cruzamento com o censo: **65/65 endereços alcançáveis, 8/8 calls, 10/10 taken edges (+1 RET edge = 11 non-fallthrough edges) idênticos** ao `census.json` (SHA `320f31ccf3ebe9a3c64074d5530179d23436b4b1286512e4b24fde16c9caadd7`). Janela `0x20b1e50..0x20b1f54`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Resumo temporal** — State 0 creates one 1.0s WaitForSeconds and yields it (state 1); each state-1 resume decrements the clamped TimeLeft, invokes the OnTimeLeftChangedAction delegate, and re-yields the SAME wait object while time remains, or calls OnTimeUp and returns false when time runs out.

   Tabela de transições T0–T7 construída sobre esse desassembly:

   - **T0** — factory Timer (start): new iterator (presumed state 0) (estado após: 0 (presumed, not measured)). Factory is [IteratorStateMachine(typeof(<Timer>d__43))] private IEnumerator Timer(). Allocation, .ctor call site, argument stores and the StartCoroutine call site were NOT measured in this run — no factory .bin/.asm.txt (U8). State 0 after construction is presumed per C# iterator convention, NOT measured.
   - **T1** — MoveNext (state 0: create 1s wait, yield): True (estado após: 1). The wait object is created ONCE and stored in the machine field <wait>5__2 (+0x28, owner.cs line 36); every later yield re-uses it.
   - **T2** — MoveNext (state 1: tick - decrement, notify, yield while time remains): True (estado após: 1). The decrement happens BEFORE the notify and the time-up check, so subscribers always see the already-decremented value, and the final tick (TimeLeft reaching 0) still notifies before OnTimeUp.
   - **T3** — MoveNext (state 1: time up -> OnTimeUp -> terminal): False (estado após: -1). OnTimeUp runs on the same resume that observes TimeLeft 0; no further yield happens after it.
   - **T4** — MoveNext (yield site: re-yield the stored wait object): True (estado após: 1). T4 is the shared yield block reached from both state 0 (after creating the wait) and state 1 (while time remains). It re-uses the stored object; no fresh allocation happens here.
   - **T5** — MoveNext (other state): False (estado após: unchanged). No state is ever written except -1 (entry) and 1 (yield), so the other-state path is reachable only if the scheduler resumes the machine with a foreign state value.
   - **T6** — MoveNext (null checks): UNKNOWN_failure_helper_does_not_return_in_modeled_path (estado após: -1). The null OnTimeLeftChangedAction (cbz at 0x20b1ef4) does NOT go to the sink — it skips the invoke. Whether helper 0x1b88980 throws, returns, or never returns is UNKNOWN (U1); the modeled path treats it as not returning.
   - **T7** — Dispose / get_Current / Reset / .ctor (unmeasured): UNKNOWN — bodies not in evidence (estado após: unknown). Factory, .ctor, Dispose, get_Current (x2) and Reset were NOT measured in this run — no .bin/.asm.txt exists for them (U8). In particular Dispose CANNOT be claimed to be a noop here.

3. **Cpp2IL** — `owner.cs` (5480 bytes, SHA `d3e6df268b4ddf6cff8ab6ff910a70a42cca3bf02584aa96e4dbe08b8d9189e6`, re-verificado): classe `<Timer>d__43` nas linhas 31–67 (4 campos), factory `Timer` nas linhas 227-228 com `[IteratorStateMachine]`.

4. **Fila (main rev 2087, baixada nesta rodada)** — registro do filho lido em `reports/recon/tasks.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 65 instr., 260 B, arestas, 8 calls | `census.json` + `census.bin` | `320f31cc…` / `c1a1cf7b…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `d2def468…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `d3e6df26…` |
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
- O censo e o desassembly concordam em 65/65 endereços, 8/8 calls e 10/10 taken edges (+1 RET edge = 11 non-fallthrough edges).
- Único filho do sub-lote com chamada indireta (blr x9, 0x20b1f04): invoke do delegate OnTimeLeftChangedAction — alvo sem certificação estática (U2).
- O WaitForSeconds é criado UMA vez e reutilizado em todos os yields — diferente do padrão fresh-object do lote 1.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null <>4__this, null _state).
- **U2** — Identity and behavior of the OnTimeLeftChangedAction subscribers (the blr x9 target at 0x20b1f04): which methods run, in which order, whether they can throw or re-enter the timer.
- **U3** — Identity of the [ScavengerHuntTypeState+0x24] field (named TimeLeft here by inference from the owner get_TimeLeft and the decrement/clamp pattern, NOT certified by a field name).
- **U4** — Body and effects of OnTimeUp (what it changes, which events it raises, whether it can throw).
- **U5** — Unity scheduler semantics of the 1s WaitForSeconds ticks and StartCoroutine — resumption timing, scaled-time behavior, tick drift, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88970 allocation, 0x1b88694 write barrier).
- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025.
