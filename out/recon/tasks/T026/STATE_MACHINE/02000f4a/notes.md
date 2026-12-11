# Notas — T026/STATE_MACHINE/02000f4a (sub-lote 10 do lote 2, T026)

Máquina: `<Start>d__6`, typedef 3912, token `0x02000f4a`,
dono `PWC.SUTSystem.SUTSystemTester`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1308 bytes, SHA `d7975410f79db54c7aca466b57a5e1ddcbe4bccbc19c341c7ef27bb57b36d1d9`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA `777a512816026d231b584eb21bd419495164813cac42f4b08890c0ae7a2261ca`). Cruzamento com o censo: **327/327 endereços alcançáveis, 60/60 calls, 22/22 taken edges (+1 RET edge = 23 non-fallthrough edges) idênticos** ao `census.json` (SHA `b446a90f6b765e676673887258df65771d8f1c7d2929dcfa0dfa6733b35edaa4`). Janela `0x208b498..0x208b9b4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Resumo temporal** — State 0 resolves the SkeletonAnimation, ensures a skin and adds 7 skins by _spineType case, then yields WaitForSeconds (state 1); state 1 reloads materials and the skin-name list, then yields 1s (state 2); state 2 applies one clothing item per second until the list is exhausted, then returns false.

   Tabela de transições T0–T9 construída sobre esse desassembly:

   - **T0** — factory Start (start): new iterator (presumed state 0) (estado após: 0 (presumed, not measured)). Factory is [IteratorStateMachine(typeof(<Start>d__6))] private IEnumerator Start(). Allocation, .ctor call site, argument stores and the StartCoroutine call site were NOT measured in this run — no factory .bin/.asm.txt (U11). State 0 after construction is presumed per C# iterator convention, NOT measured.
   - **T1** — MoveNext (state 0: skeleton/skin setup + 7 AddSkin + yield): True (estado após: 1). The two _spineType cases differ only in the first skin name (case 2 adds one at 0x208b6f0 before the shared tail; case 1 jumps straight to the tail at 0x208b844). Both cases total 7 AddSkin calls with names from GOT strings (U7).
   - **T2** — MoveNext (state 0: unknown _spineType -> LogError -> terminal): False (estado após: -1). The default case returns false without yielding and without touching _items or <i>5__2; the coroutine ends on its first call.
   - **T3** — MoveNext (state 1: materials reload + skin list + counter reset -> loop check): True (yield) or False (terminal) (estado após: 2 (yield) or -1 (empty list)). State 1 does NOT re-run the state-0 skin setup; it only reloads materials and rebuilds the skin-name list. The owner field _currentItemIndex (+0x30, line 56) is never touched — the loop counter is the machine field <i>5__2 (+0x28).
   - **T4** — MoveNext (state 2: one clothing item, counter++, loop check): True (yield) or False (terminal) (estado após: 2 (yield) or -1 (exhausted)). Each state-2 resume applies exactly one item and then re-checks the bound; the increment happens before the check, so the item count applied equals the final counter.
   - **T5** — MoveNext (loop check: yield 1s or terminate): True (yield) or False (terminal) (estado após: 2 (yield) or -1 (terminal)). The loop yields a FRESH WaitForSeconds object on every iteration (alloc at 0x208b810 + .ctor at 0x208b820); unlike 02000fc4, no wait object is reused here.
   - **T6** — MoveNext (state 1 case-1 entry: 6 AddSkin via shared tail): True (estado após: 1). T6 is the case-1 entry into the shared AddSkin tail already described in T1; it is listed separately so the dispatch (cmp #1 at 0x208b6cc) has an explicit transition.
   - **T7** — MoveNext (other state): False (estado após: unchanged). States written by MoveNext are only -1 (entry), 1 (state-0 yield) and 2 (loop yield), so the other-state path is reachable only if the scheduler resumes the machine with a foreign state value.
   - **T8** — MoveNext (null checks): UNKNOWN_failure_helper_does_not_return_in_modeled_path (estado após: -1). Whether helper 0x1b88980 throws, returns, or never returns is UNKNOWN (U1); the modeled path treats it as not returning.
   - **T9** — Dispose / get_Current / Reset / .ctor (unmeasured): UNKNOWN — bodies not in evidence (estado após: unknown). Factory, .ctor, Dispose, get_Current (x2) and Reset were NOT measured in this run — no .bin/.asm.txt exists for them (U11). In particular Dispose CANNOT be claimed to be a noop here.

3. **Cpp2IL** — `owner.cs` (2296 bytes, SHA `e5a8ccbc8801a87511bd1e5c30ac7a1b5449f3725bf2141ee9f7db30fdc16f13`, re-verificado): classe `<Start>d__6` nas linhas 14–50 (4 campos), factory `Start` nas linhas 76-77 com `[IteratorStateMachine]`.

4. **Fila (main rev 2087, baixada nesta rodada)** — registro do filho lido em `reports/recon/tasks.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 327 instr., 1308 B, arestas, 60 calls | `census.json` + `census.bin` | `b446a90f…` / `d7975410…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `777a5128…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `e5a8ccbc…` |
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

- The owner.cs parser must be scoped to the machine class (lines 14-50): lines 8-9 belong to <>c__DisplayClass6_0 (<>4__this +0x0, currentSkin +0x8), not to <Start>d__6.
- The loop counter is the machine field <i>5__2 (+0x28), NOT the owner field _currentItemIndex (+0x30, line 56), which MoveNext never touches.
- O censo e o desassembly concordam em 327/327 endereços, 60/60 calls e 22/22 taken edges (+1 RET edge = 23 non-fallthrough edges) — a maior janela do sub-lote.
- WaitForSeconds #1 (estado 0) tem duração em .rodata (0xb2f000+0xdfc) NÃO lida (libil2cpp.so ausente) — U5. WaitForSeconds #2 é exatamente 1.0f (fmov medido).
- Helper 0x24f0700 sem metadata target (U3); 13 strings de skin via GOT não lidas (U7).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null <>4__this, null _skeletonAnimation, null Skeleton, null _items).
- **U2** — Helper 0x1b8885c — exact semantics of the guard call on the SkeletonRenderer type load (does it throw, return, or only validate?).
- **U3** — Identity and semantics of helper 0x24f0700 at 0x208b624 (x0=<>4__this, x1=type value from GOT 0x41ac000+0xbb0; result stored as _skeletonAnimation).
- **U4** — Identity of the [Skeleton+0x58] field read at 0x208b650 (loaded into the stack display-class slot sp+0x28 as currentSkin; null triggers a new Skin creation).
- **U5** — WaitForSeconds #1 duration (float32 at .rodata 0xb2f000+0xdfc, loaded at 0x208b8f0).
- **U6** — Bodies and effects of the local methods AddSkin|6_0, RefreshSkeletonAnimation|6_1, SetClothing, SetMaterialsStrightAlpha, LoadMaterialsOriginalTextures and SUTUtils.GetAllSkinsNamesFromFolders (only call sites measured).
- **U7** — Values of the 13 GOT skin-name strings used by the AddSkin calls (GOT 0x41c9000 slots 0x88-0x100) and the two Enum.ToString/String.Concat message texts.
- **U8** — Unity scheduler semantics of the two WaitForSeconds yields and StartCoroutine — resumption timing, scaled-time behavior, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U9** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init x24, 0x1b88694 write barrier, 0x1b88970 allocation).
- **U10** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.
- **U11** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U12** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U13** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025.
