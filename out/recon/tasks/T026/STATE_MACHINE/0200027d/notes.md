# Notas — T026/STATE_MACHINE/0200027d (sub-lote 15 do lote 4, T026)

Máquina: `<TryLoadGameplaySceneInternal>d__110`, typedef 635, token `0x0200027d`,
dono `PazuCore.Utils`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (600 bytes, SHA `80df0659…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **150/150 endereços alcançáveis, 22/22 calls, arestas taken idênticas (20/20)** ao `census.json` (SHA `b63f4d95…`). Janela `0x1cbf950..0x1cbfba8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: `strb wzr,[sp,#0xc]` inicializa o bool local `showTooManyDevices` em `0x1cbf994`; `ldr state` em `0x1cbf998`, `cmp #1` → estado 1 (`0x1cbfa78`), `cbnz -> 0x1cbfb98` (qualquer outro estado → `false`). Guarda lazy-init de 3 classes antes do despacho (`0x1cbf970`, `0x1cbf97c`, `0x1cbf988`).

   - Estado 0 (`0x1cbf9ac`): `state=-1`; copia os três campos públicos para a display class `<>8__1` em `+0x38` (`beforeLoadSceneAction` → `+0x38`, `overrideLoadSceneAction` → `+0x40`, `sceneName` → `+0x48`, com barreira após cada cópia); chama `ShouldUsePurchaseService(&showTooManyDevices, null)` em `0x1cbf9f0` e ramifica pelo retorno (T2/T3/T4).

   - Compra (T2, retorno true): `ShowClickBlocker(0.0, null)` em `0x1cbfa18` (instância de `WindowManager` via cadeia estática `0x41ae000+0x720`, com cheque de nulo); `GetDeviceTime()` em `0x1cbfa58` (instância de `TimeLimitDataManager` via `0x41ae000+0xec0`, com cheque de nulo); resultado guardado em `Current` (+0x18, `str` pré-indexado em `0x1cbfa5c`, barreira em `0x1cbfa68`); `state=1`; `return true` (yield).

   - Sem compra, sem excesso de dispositivos (T3): retorno false e `showTooManyDevices` == 0 → `g__LoadGameplayScene|110_0(ref <>8__1, null)` em `0x1cbfb90` (`x0` = `this+0x38`, o endereço da display class); `return false`.

   - Sem compra, excesso de dispositivos (T4): retorno false e `showTooManyDevices` != 0 → `ShowToManyDevicesMessage()` em `0x1cbfaf8`; guarda `0x1b8885c` em `0x1cbfb10` (roda quando `[x0,#0xe0]` == 0); `User.InitIfNeeded()` em `0x1cbfb18`; `return false`.

   - Estado 1, pode carregar (T5): `state=-1`; `HideClickBlocker()` em `0x1cbfa9c` (com cheque de nulo); `CanLoadGamplayScene()` em `0x1cbfadc` (com cheque de nulo); true → `g__LoadGameplayScene|110_0(ref <>8__1, null)` em `0x1cbfb90` (`x0` = `this+0x38`); `return false`.

   - Estado 1, não pode carregar (T6): `CanLoadGamplayScene()` false → invoca `onLoadTimeLimitAction` (+0x50) por `blr x9` em `0x1cbfb34` se não nulo; `LoadTimeLimitView(instância, [0x41b0000+0x650], null)` em `0x1cbfb80` (com cheque de nulo); `return false`.

   - Sumidouro: 5 `cbz` → `BL 0x1b88980` em `0x1cbfba4` (última instrução da janela, após o RET em `0x1cbfba0`); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 588–615; getters com hint `//Length: 8` nas linhas 591/597 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__110` nas linhas 578–617 (7 campos: `beforeLoadSceneAction` +0x20, `overrideLoadSceneAction` +0x28, `sceneName` +0x30, `<>8__1` +0x38, `onLoadTimeLimitAction` +0x50); struct `<>c__DisplayClass110_0` nas linhas 39–45 (campos em +0x0/+0x8/+0x10); factory `TryLoadGameplaySceneInternal` nas linhas 889–890 com `[IteratorStateMachine]` (privada, estática, 4 parâmetros); função local `g__LoadGameplayScene|110_0(ref <>c__DisplayClass110_0)` na linha 664; `ShouldUsePurchaseService(out bool showTooManyDevices)` na linha 865; `ShowToManyDevicesMessage()` na linha 869.

4. **Fila (rev 2124, cópia local verificada da main HEAD 91983211)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 150 instr. (censo), 600 B, arestas, 22 calls (censo) | `census.json` | `b63f4d95…` |
| MoveNext window, 600 B | `census.bin` | `80df0659…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `87538e96…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `de7e1a8a…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | `bf0d4777…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null path in this machine.

- **U2** — The identities of the classes initialized by the 6 lazy class-init calls to 0x1b886e8 (static slots 0x41ae000+0xf98, 0x41ae000+0x720, 0x41b0000+0x650 in the prologue; 0x41ae000+0xec0 twice; 0x41b0000+0x658).

- **U3** — Unity scheduler semantics of yielding the GetDeviceTime result and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (ShouldUsePurchaseService, ShowClickBlocker, GetDeviceTime, HideClickBlocker, CanLoadGamplayScene, ShowToManyDevicesMessage, User.InitIfNeeded, LoadTimeLimitView, g__LoadGameplayScene|110_0) and of the onLoadTimeLimitAction delegate target invoked by blr.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier) and 0x1b8885c (guard before User.InitIfNeeded).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. If the host is destroyed while waiting on GetDeviceTime, the scene load never resumes.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities: the declared names of the static slots used as receivers (0x41ae000+0xf98, 0x41ae000+0x720, 0x41b0000+0x650, 0x41ae000+0xec0, 0x41b0000+0x658).

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
