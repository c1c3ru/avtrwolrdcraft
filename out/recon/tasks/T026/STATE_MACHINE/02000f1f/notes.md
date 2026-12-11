# Notas — T026/STATE_MACHINE/02000f1f (sub-lote 10 do lote 2, T026)

Máquina: `<Animate>d__5`, typedef 3869, token `0x02000f1f`,
dono `PWC.RawImageOffsetTweener`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (168 bytes, SHA `55a700b7e3780399df626ccbde6cf34c55f1ad210efe519afe7d537886049ef8`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA `7107f720f4a7127605543cb20f6a3549802f5325033bb61ed89454e2547b9fe1`). Cruzamento com o censo: **42/42 endereços alcançáveis, 4/4 calls, 4/4 taken edges (+1 RET edge = 5 non-fallthrough edges) idênticos** ao `census.json` (SHA `9e87e3fbb278714d7eebf64d56017d54d7ebe3a894d3cbeddc53c1d239bbc6dc`). Janela `0x208633c..0x20863e4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Resumo temporal** — Every frame (states 0 and 1 alike) advances the RawImage uvRect offset by _speed * deltaTime and yields null with state 1; MoveNext never sets state 2, so it runs forever until stopped externally.

   Tabela de transições T0–T4 construída sobre esse desassembly:

   - **T0** — factory Animate (start): new iterator (presumed state 0) (estado após: 0 (presumed, not measured)). Factory is [IteratorStateMachine(typeof(<Animate>d__5))] private IEnumerator Animate(). Allocation, .ctor call site, argument stores and the StartCoroutine call site were NOT measured in this run — no factory .bin/.asm.txt (U7). State 0 after construction is presumed per C# iterator convention, NOT measured.
   - **T1** — MoveNext (state 0 or 1: advance offset, yield null): True (estado após: 1). States 0 and 1 are NOT distinguished: both fall through the same body and both yield with state=1, so the coroutine re-runs the body on every resume indefinitely.
   - **T2** — MoveNext (state 2 or -1 on entry: terminal check): False (estado após: unchanged). This path is unreachable from within the machine: MoveNext never writes state 2 or -1-on-entry-then-return (it writes -1 only as a transient before work). It exists so the scheduler's false return is defined for foreign states.
   - **T3** — MoveNext (null checks): UNKNOWN_failure_helper_does_not_return_in_modeled_path (estado após: -1). Whether helper 0x1b88980 throws, returns, or never returns is UNKNOWN (U1); the modeled path treats it as not returning.
   - **T4** — Dispose / get_Current / Reset / .ctor (unmeasured): UNKNOWN — bodies not in evidence (estado após: unknown). Factory, .ctor, Dispose, get_Current (x2) and Reset were NOT measured in this run — no .bin/.asm.txt exists for them (U7). In particular Dispose CANNOT be claimed to be a noop here. The owner field _coroutine (+0x30, line 47) is never touched in MoveNext; who starts/stops this coroutine (OnEnable/OnDisable, lines 54/56) is unmeasured.

3. **Cpp2IL** — `owner.cs` (1466 bytes, SHA `050f17196e6dc01f5df452d58fe57f97cfc6125193ee5cb5e8c59f60e5b2a6ea`, re-verificado): classe `<Animate>d__5` nas linhas 6–41 (3 campos), factory `Animate` nas linhas 51-52 com `[IteratorStateMachine]`.

4. **Fila (main rev 2087, baixada nesta rodada)** — registro do filho lido em `reports/recon/tasks.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 42 instr., 168 B, arestas, 4 calls | `census.json` + `census.bin` | `9e87e3fb…` / `55a700b7…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `7107f720…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `050f1719…` |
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

- Unlike the other children in this sub-batch, this window has NO lazy class-init prologue (no 0x1b886e8 calls and no tbnz init flag at entry): the first instruction is the state load at 0x208634c.
- State dispatch is not cmp/b.eq per state: it is cmp #1 + b.hi to a terminal check that returns (state<2) via cset w0,lo at 0x20863d4. States 0 and 1 share one body.
- O censo e o desassembly concordam em 42/42 endereços, 4/4 calls e 4/4 taken edges (+1 RET edge = 5 non-fallthrough edges).
- MoveNext nunca escreve estado 2: a coroutine só termina por parada externa (OnDisable/StopCoroutine), não por lógica interna.
- Sem prólogo de lazy class-init — divergência registrada, não erro do censo.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null <>4__this, null _rawImage).
- **U2** — Unity scheduler semantics of the per-frame null yield and StartCoroutine — resumption timing, pause/timescale, host destruction and StopCoroutine dispatch unobserved; termination of this coroutine is entirely external (OnDisable is the probable stop, unmeasured).
- **U3** — Exact Rect argument layout of set_uvRect (which components s0/s1 carry; whether s8/s9 loaded at 0x2086378 are width/height, and whether width/height are preserved or recomputed).
- **U4** — Time.get_deltaTime value and its timescale behavior (scaled vs unscaled time, pause behavior).
- **U5** — Helper write-barrier internals (0x1b88694).
- **U6** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.
- **U7** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started/stopped (StartCoroutine call site, OnEnable/OnDisable, _coroutine field).
- **U8** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U9** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025.
