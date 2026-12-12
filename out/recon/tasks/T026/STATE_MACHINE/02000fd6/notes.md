# Notas — T026/STATE_MACHINE/02000fd6 (sub-lote 10 do lote 2, T026)

Máquina: `<Init>d__18`, typedef 4052, token `0x02000fd6`,
dono `PWC.RemoteConfig.PWCRemoteConfigManager`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (544 bytes, SHA `0abb4df481243890e6890ca0d82b408b5917d76fe52b277064e14285f8ed36b1`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA `1842bb341014e361da603de2678447927a483aff2e755761db6ae483fea39f6e`). Cruzamento com o censo: **136/136 endereços alcançáveis, 23/23 calls, 14/14 taken edges (+1 RET edge = 15 non-fallthrough edges) idênticos** ao `census.json` (SHA `2e0f4aa78aa25df921e905fdc9ba187adf097c07e1746120a6eefe53c59b6ffd`). Janela `0x20b5050..0x20b5270`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Resumo temporal** — State 0 builds the Init display class, links it to this, and sets _isInProgress (returning false at once if already in progress); then, while PazuCloud.User.CanUseCloud is false, it yields null (state 1); once true, it builds the integrity-token request with an Action callback and calls GetGooglePlayIntegrityToken, then returns false.

   Tabela de transições T0–T8 construída sobre esse desassembly:

   - **T0** — factory Init (start): new iterator (presumed state 0) (estado após: 0 (presumed, not measured)). Factory is [IteratorStateMachine(typeof(<Init>d__18))] private IEnumerator Init(). Allocation, .ctor call site, argument stores and the StartCoroutine call site were NOT measured in this run — no factory .bin/.asm.txt (U13). State 0 after construction is presumed per C# iterator convention, NOT measured.
   - **T1** — MoveNext (state 0: display class + _isInProgress guard): True (yield) or False (terminal) (estado após: 1 (yield, cloud not ready) or -1 (terminal)). The _isInProgress guard means a second concurrent Init coroutine returns false immediately WITHOUT clearing or re-setting the flag; who clears _isInProgress afterwards is not in this window (U9).
   - **T2** — MoveNext (state 0: already in progress -> immediate terminal): False (estado após: -1). This path skips the CanUseCloud check, the request build and the token call entirely.
   - **T3** — MoveNext (shared path: CanUseCloud check): True (yield) or False (terminal) (estado após: 1 (yield) or -1 (terminal)). State 1 does NOT rebuild the display class or re-check _isInProgress: the resume goes straight to the CanUseCloud check, re-using the <>8__1 built in state 0.
   - **T4** — MoveNext (cloud not ready -> yield null): True (estado após: 1). The yield stores null, not a WaitForSeconds: the coroutine resumes on the next frame and re-checks CanUseCloud.
   - **T5** — MoveNext (cloud ready -> build request + token call -> terminal): False (estado após: -1). MoveNext does NOT wait for the token: it returns false right after issuing the request, so the callback runs after this coroutine has already terminated.
   - **T6** — MoveNext (other state): False (estado após: unchanged). No state is ever written except -1 (entry) and 1 (yield), so the other-state path is reachable only if the scheduler resumes the machine with a foreign state value.
   - **T7** — MoveNext (null checks): UNKNOWN_failure_helper_does_not_return_in_modeled_path (estado após: -1). Whether helper 0x1b88980 throws, returns, or never returns is UNKNOWN (U1); the modeled path treats it as not returning.
   - **T8** — Dispose / get_Current / Reset / .ctor (unmeasured): UNKNOWN — bodies not in evidence (estado após: unknown). Factory, .ctor, Dispose, get_Current (x2) and Reset were NOT measured in this run — no .bin/.asm.txt exists for them (U13). In particular Dispose CANNOT be claimed to be a noop here.

3. **Cpp2IL** — `owner.cs` (3734 bytes, SHA `a533026d3cbd36b8013537e906b48cab538ff6e634cefd7b58fb7032958fdab4`, re-verificado): classe `<Init>d__18` nas linhas 34–70 (4 campos), factory `Init` nas linhas 122-123 com `[IteratorStateMachine]`.

4. **Fila (main rev 2087, baixada nesta rodada)** — registro do filho lido em `reports/recon/tasks.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 136 instr., 544 B, arestas, 23 calls | `census.json` + `census.bin` | `2e0f4aa7…` / `0abb4df4…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `1842bb34…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `a533026d…` |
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

- The owner.cs parser must be scoped to the machine class (lines 34-70): lines 8-11 belong to <>c__DisplayClass18_0 (op +0x10, data +0x18, <>4__this +0x20, <>9__1 +0x28) and lines 24-25 to <>c__DisplayClass19_0 — they are the display-class fields written by MoveNext, not machine fields.
- O censo e o desassembly concordam em 136/136 endereços, 23/23 calls e 14/14 taken edges (+1 RET edge = 15 non-fallthrough edges).
- A chamada 0x28f8fa8 (0x20b5190) é a única do filho sem metadata target no censo — identidade NÃO certificada (U3).
- MoveNext NÃO espera o token: retorna false logo após emitir a requisição; o callback Action roda depois que a coroutine já terminou.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on all null paths in this machine (null display class, null <>4__this, null singleton).
- **U2** — Helper 0x1b8885c — exact semantics of the guard call on the PazuCloud.User type load (does it throw, return, or only validate?).
- **U3** — Identity and semantics of helper 0x28f8fa8 at 0x20b5190 (x0=new object of GOT type 0x41ad000+0x938, x1=value from GOT 0x41ad000+0x930; result stored as display class .data).
- **U4** — Method-pointer target of the Action created at 0x20b5224 (GOT 0x41ca000+0x440): which display-class method is the token callback (<Init>b__0 / <Init>b__1 in owner.cs lines 15/17 are candidates, NOT certified).
- **U5** — Identity of the singleton loaded via the GOT chain at 0x20b51e4-0x20b5200 (GOT 0x41ae000+0xe80 -> [x8,#0xb8] -> [x8]) and passed as x0 to GetGooglePlayIntegrityToken.
- **U6** — Value of the display class .op string (GOT 0x41ca000+0x450, stored at 0x20b51bc) and of the .data object built by 0x28f8fa8 (U3).
- **U7** — PazuCloud.User.CanUseCloud semantics — what 'can use cloud' means, what makes it flip from false to true, and whether it can flip back.
- **U8** — GetGooglePlayIntegrityToken async behavior — when the Action callback fires, on which thread, what happens on token failure, and whether the callback re-enters this manager.
- **U9** — Who clears _isInProgress (+0x28) after the token flow, and what happens if Init is started again while a previous run is still waiting (state 1) or after it returned false.
- **U10** — Unity scheduler semantics of the null yield and StartCoroutine — resumption frame/timing, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U11** — Helper initialization/allocation/write-barrier internals (0x1b886e8 lazy class init x7, 0x1b88970 allocation, 0x1b88694 write barrier).
- **U12** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Dispose CANNOT be claimed to be a single RET here.
- **U13** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).
- **U14** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.
- **U15** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025.
