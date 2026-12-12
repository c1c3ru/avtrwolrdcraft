# Notas — T026/STATE_MACHINE/0200020d (sub-lote 14 do lote 4, T026, grupo D)

Máquina: `<Start>d__19`, typedef 523, token `0x0200020d`,
dono `PazuCore.PazuUnityPurchaser`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (532 bytes, SHA `ac07f4b8bd0ec20cf7e086208b8063b5362854b82c8f0114d8d3c8f23c15f505`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **133/133 endereços alcançáveis, 19/19 calls, arestas taken idênticas (17/17)** ao `census.json` (SHA `e1ecf8db22ba70151487db14a752cf642b4bece8b32b21811f76f7e9451877d8`). Janela `0x1ca3fb0..0x1ca41c4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. RET único em `0x1ca41bc` (nomeado separadamente, nunca contado como taken).

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1ca3ff4`, `cmp #2` → estado 2 (`0x1ca4050`), `cmp #1` → estado 1 (`0x1ca409c`), `cbnz -> 0x1ca413c` (qualquer outro estado, incl. -1 → `false`). Guarda lazy-init de 3 classes antes do despacho (`0x1ca3fd0-0x1ca3fe8`, flag `[0x44f9000,#0xce5]`).

   - Estado 0 (`0x1ca4010`): `state=-1`; aloca `WaitForSeconds` (float da .rodata `0xb30110`) e o guarda em `<wait>5__2` (+0x28); salta para a cauda compartilhada (T4) — estado 0 nunca faz yield sozinho.

   - Estado 1 (`0x1ca409c`): `state=-1`; cai na cauda compartilhada (T4). É o ponto de retomada do yield de `<wait>5__2` (T6).

   - Cauda compartilhada (`0x1ca40a4`): `CanUseCloud` falso → yield de `<wait>5__2` como estado 1 (T6). Verdadeiro → `<counter>5__3 = 0`; flag estática setada (0x1ca4100) e `UnityServices.get_State == 2` → `InitializePurchasing` (0x1ca4138) e `return false`. Se algum cheque falha → yield de retry como estado 2 (T7).

   - Estado 2 (`0x1ca4050`): `state=-1`; `PazuGameModeManager.OnGameResume` (0x1ca4094, cadeia estática slot `0x41ae000+0x6f0`) e volta à cauda compartilhada (T4). É o ponto de retomada do yield de retry (T7).

   - Yield estado 1 (`0x1ca419c`): `Current` = `<wait>5__2`, estado 1, `return true`. Yield estado 2 (`0x1ca4144`): `<counter>5__3++` e `Current` = novo `WaitForSeconds` (`counter *` float base, `scvtf`+`fmul` em 0x1ca4168–0x1ca4174), estado 2, `return true` — o wait cresce linearmente a cada retry, sem teto medido.

   - Sumidouro: 2 `cbz` → `BL 0x1b88980` em `0x1ca41c0` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 156–170; getters com hint `//Length: 8` nas linhas 146/152 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado; mesmo arquivo do filho 0200020c, SHA `c508d2ae…`): classe `d__19` nas linhas 135–172 (5 campos: `<>4__this` +0x20, `<wait>5__2` +0x28, `<counter>5__3` +0x30), factory `Start()` nas linhas 287–288 com `[IteratorStateMachine]` — é o `MonoBehaviour.Start` do Unity, que o Unity executa como coroutine por retornar `IEnumerator`.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado. SHA da fila `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`, main HEAD `91983211`.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido (o Unity aciona o `Start()` diretamente).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 133 instr. (censo), 532 B, arestas, 19 calls (censo) | `census.json` + `census.bin` | `e1ecf8db…` / `ac07f4b8…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c66aef4c…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c508d2ae…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-14.json` | ver result.json |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.

- **U2** — Unidentified no-metadata call targets (guard helper 0x1b8885c x2) and the identities of the classes initialized by 0x1b886e8 (5 calls) and of the static receiver chains (PazuGameModeManager at slot 0x41ae000+0x6f0, UnityServices class at slot 0x41af000+0x448).

- **U3** — Unity scheduler semantics of the `yield return new WaitForSeconds(...)` and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved. Unity drives Start() as a coroutine; that driving was not observed.

- **U4** — Bodies of the managed callees (PazuCloud.User.CanUseCloud, UnityServices.get_State, PazuUnityPurchaser.InitializePurchasing, PazuGameModeManager.OnGameResume, WaitForSeconds..ctor); in particular what CanUseCloud gates and what InitializePurchasing does.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation) and 0x1b88694 (write barrier).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The created WaitForSeconds objects are left in place on every exit path; whether anything cleans them up is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and .rodata meanings: the base wait duration (.rodata float at 0xb30110), what UnityServices.State value 2 denotes, what the static flag byte at the [0x41ae000+0x6f0] chain is, and which objects the static chains resolve to.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
