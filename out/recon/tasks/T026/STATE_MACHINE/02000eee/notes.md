# Notas — T026/STATE_MACHINE/02000eee (sub-lote 10 do lote 2, T026)

Máquina: `<Start>d__2`, typedef 3820, token `0x02000eee`,
dono `PWC.ItemShapeActivateForInventoryFlag`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (424 bytes, SHA `11527048eac3f47a21b1e7c113f272884a92d625b990f4511db36d99fdc4d945`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA `368b8c0b3ad1b75f374e981ccf513510e5175d039461ed54187626fb1528ab15`). Cruzamento com o censo: **106/106 endereços alcançáveis, 15/15 calls, 19/19 taken edges (+1 RET edge = 20 non-fallthrough edges) idênticos** ao `census.json` (SHA `c9959bf2e9a6a306ccf19b64c6cde36f975cf76bd79fb6d4441ce31e5e090d37`). Janela `0x207740c..0x20775b4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Resumo temporal** — Waits (yield null, state 1) while a GOT-loaded singleton object is null; once it exists, checks the inventory flag and calls SetFlagObject, then returns false.

   Tabela de transições T0–T6 construída sobre esse desassembly:

   - **T0** — factory Start (start): new iterator (presumed state 0) (estado após: 0 (presumed, not measured)). Factory is [IteratorStateMachine(typeof(<Start>d__2))] private IEnumerator Start(). Allocation, .ctor call site, argument stores and the StartCoroutine call site were NOT measured in this run — no factory .bin/.asm.txt (U8). State 0 after construction is presumed per C# iterator convention, NOT measured.
   - **T1** — MoveNext (state 0: editor check -> wait path -> yield): True (estado após: 1). State 0 with a zero _requiredFlagType never reaches the editor check: cbz at 0x207746c jumps straight to the false return at 0x207759c. The wait path loads the tested object through a GOT chain (0x41ac000+0xbb8 -> [x9,#8]) whose target type identity is unknown (U4).
   - **T2** — MoveNext (state 0: non-editor, or zero flag type -> flag path -> terminal): False (estado após: -1). The flag path never yields: once MoveNext takes it, the coroutine ends on this same call (false), whether or not the flag is contained.
   - **T3** — MoveNext (state 1: resume -> wait path -> yield, or flag path -> terminal): True (yield) or False (terminal) (estado após: 1 (yield) or -1 (terminal)). State 1 does NOT re-check get_IsEditor or _requiredFlagType: the resume goes straight to the wait path, so an editor-run coroutine that later finds the object proceeds to SetFlagObject without re-testing the flag type.
   - **T4** — MoveNext (other state): False (estado após: unchanged). No state is ever written except -1 (entry) and 1 (yield), so the other-state path is reachable only if the scheduler resumes the machine with a foreign state value.
   - **T5** — MoveNext (null checks): UNKNOWN_failure_helper_does_not_return_in_modeled_path (estado após: -1). Whether helper 0x1b88980 throws, returns, or never returns is UNKNOWN (U1); the modeled path treats it as not returning.
   - **T6** — Dispose / get_Current / Reset / .ctor (unmeasured): UNKNOWN — bodies not in evidence (estado após: unknown). Factory, .ctor, Dispose, get_Current (x2) and Reset were NOT measured in this run — no .bin/.asm.txt exists for them (U8). In particular Dispose CANNOT be claimed to be a noop here.

3. **Cpp2IL** — `owner.cs` (1439 bytes, SHA `c6291c702e924cb1f97fbb288dd40424987e7290500f41de962803109d20480c`, re-verificado): classe `<Start>d__2` nas linhas 6–41 (3 campos), factory `Start` nas linhas 52-53 com `[IteratorStateMachine]`.

4. **Fila (main rev 2087, baixada nesta rodada)** — registro do filho lido em `reports/recon/tasks.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 106 instr., 424 B, arestas, 15 calls | `census.json` + `census.bin` | `c9959bf2…` / `11527048…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `368b8c0b…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c6291c70…` |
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
- O censo e o desassembly concordam em 106/106 endereços, 15/15 calls e 19/19 taken edges (+1 RET edge = 20 non-fallthrough edges) (após normalizar o prefixo '#' do capstone).
- O objeto testado por op_Equality é carregado por cadeia GOT (0x41ac000+0xbb8) e sua identidade de tipo não está no censo — registrado como U4, não adivinhado.
- Estado 1 NÃO re-test get_IsEditor nem _requiredFlagType: o resume vai direto ao caminho de espera.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null <>4__this, null InventoryManager instance).
- **U2** — Helper 0x1b8885c — exact semantics of the guard calls on the singleton-load paths (does it throw, return, or only validate?).
- **U3** — Unity scheduler semantics of the null yield and StartCoroutine — resumption frame/timing, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — Identity of the GOT-loaded object tested by op_Equality (which singleton/manager; GOT 0x41ac000+0xbb8 -> [x9,#8]).
- **U5** — Body and effects of SetFlagObject (what it activates, which fields it touches, whether it can throw).
- **U6** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init, 0x1b88694 write barrier).
- **U7** — ContainsFlagType matching semantics (which inventory instance, how the flag type is compared, case/flag-set rules).
- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U10** — get_IsEditor semantics in the editor (why the editor branch waits on the singleton instead of taking the flag path; whether the editor ever reaches SetFlagObject through state 1).
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025.
