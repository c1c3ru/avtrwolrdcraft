# Notas — T026/STATE_MACHINE/0200036d (sub-lote 16 do lote 4, T026)

Máquina: `<PrepareIntegrityToken>d__42`, typedef 875, token `0x0200036d`,
dono `PazuCore.PazuCloud.PazuCloudManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1308 bytes, SHA `1c416d3d…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **80/80 endereços alcançáveis, 18/18 calls, arestas taken idênticas (2/2)**, RET 1/1, ao `census.json` (SHA `9c78f3aa…`). Janela `0x1cece64..0x1ced380`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. O próprio censo declara: 'State dispatch/yield/field semantics have not been recovered by this graph extraction.'

2. **Jump table ilegível — filho PARCIAL**: o despacho usa `br x10` (`0x1cecf88`) com tabela em `0xb321e7` (5 entradas de 1 byte, estados 0..4) e base `0x1cecf8c`. A tabela vive em `.rodata` e **não está no `.bin`** (só código) nem em nenhuma evidência local — o mapeamento estado→corpo **não pode ser resolvido sem `libil2cpp.so`** (só no PC/Drive do usuário). Por isso este filho fica como **pending documentado**: o contrato cobre despacho + caudas compartilhadas + sumidouro, e descreve os 5 corpos de caso em `unassigned_case_bodies` **sem atribuir estados** — nada foi forçado.

3. **Desassembly linear: 327 instruções** (vs 80 alcançáveis). Região extra: `0x1cecf8c..0x1ced360` + `0x1ced37c` (247 endereços): 5 corpos de caso + cauda de yield compartilhada (`0x1ced1f8`, estados 2/3/4) + cauda de conclusão (`0x1ced34c`, invoke de `onFinish` + `return false`) + sumidouro (`0x1ced37c`, 7 `cbz`). Os 5 corpos: A (`0x1cecf8c`, guarda + inicia operação, yield estado 1 ou conclusão), B (`0x1cecfb8`, espera operação com `WaitUntil`, yield estado 2), C (`0x1ced0a8`, espera com `WaitUntil`, yield estado 3), D (`0x1ced168`, requisita token, yield estado 4), E (`0x1ced204`, token pronto → grava em `[<>4__this+0x28]` + `onFinish` + `return false`).

4. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__42` (owner.cs:220), 7 campos (`<>1__state` +0x10, `<>2__current` +0x18, `onFinish` +0x20, `<>4__this` +0x28, `<integrityTokenProviderOperation>5__2` +0x30, `<integrityTokenProvider>5__3` +0x38, `<integrityTokenOperation>5__4` +0x40); factory `PrepareIntegrityToken` (owner.cs:508-509) com `[IteratorStateMachine]`; lambdas `b__42_0`/`b__42_1` (owner.cs:18, 20) como `Func<bool>` estáticos em `<>c` (owner.cs:9-10).

5. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 80 instr. (censo), 1308 B, arestas, 18 calls (censo); linear 327 instr. | `census.json + census.bin` | `9c78f3aa… / 1c416d3d…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `ver _evidence.json (capstone 5.0.7)` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `3313bc36…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json (rev 2124, cópia local verificada da main)` | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-16.json` | `91577145…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

- Spec bytes field: the sub-batch-16 spec records 1308 bytes for the flow census of this child; that is the inspection .bin byte count, not the census.json file size (17933 bytes). The census.json SHA matches the spec exactly (9c78f3aa…), so the content is pinned; the byte-count field is the divergence, not the file.

- Independent linear disassembly has 327 instructions vs census 80 reachable: the 247 extra addresses 0x1cecf8c..0x1ced360 plus 0x1ced37c are the 5 case bodies, the shared yield/completion tails and the null-failure sink. They are NOT in the census reachable set because the census could not follow the indirect `br x10` at 0x1cecf88 (jump-table dispatch). The census itself states 'State dispatch/yield/field semantics have not been recovered by this graph extraction.' The reachable subset agrees 80/80 addresses, 18/18 calls, 2/2 taken edges, 1/1 RET. The extra region is described from the independent linear disassembly in unassigned_case_bodies, WITHOUT state assignment — never counted as census-confirmed transitions/calls.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null paths in this machine.

- **U2** — Identities of the 18 classes initialized by 0x1b886e8 at the entry guard.

- **U3** — Unity scheduler semantics of yielding a WaitUntil and an async operation and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies and exact identities of the case-body callees (Play Integrity provider operations, the b__42_0/b__42_1 predicates, the token-request builder) and of the onFinish delegate; in particular what the provider returns, what the predicates test, and what onFinish does.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88970 (allocation), 0x1b88694 (write barrier), 0x1b88980 (null-failure sink) and 0x1b8885c (guarded call, w9==0 guard before a call).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The started integrity-token operation (if any) is left in place on every exit path; whether anything cleans it up is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what Dispose clears (if anything), what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities and .rodata meanings: which class each static slot holds, what the init-flag byte guards, what the 64-bit constant in body A means, and which strings/values the token-request builder uses.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

- **U12** — Field meanings on the owner and provider objects: what [<>4__this+0x28] is (presumed the integrity-token store, NOT proven), what the cached delegate slots hold, and the exact types of the objects at [x0,#0x14]/[x0,#0x10].

- **U13** — STATE-TO-BODY MAPPING UNRESOLVED (key gap for this child): which case body runs for each state 0..4. The jump table (5 byte entries at 0xb321e7) is absent from local evidence; the .bin contains only code, not the .rodata table.

- **U14** — Callee identities for case-body calls are NOT in this child's census. Unresolved raw targets include 0x1ca6610, 0x1ca6e84, 0x2ea4ba8, 0x2b2b114, 0x3cd1334, 0x1b8885c, 0x1cdb078, 0x1ce8a24, 0x319ad4c, 0x319a3d8, 0x31991d8, 0x31991b0, 0x3199668, 0x338d9a0, 0x31d3914 and 0x3ca5b88; their names, declaring types and bodies are unproven.

- **U15** — Whether 0x1ced204 (body E) is a jump-table target, and the exact reachability of the shared tails — they are reached from the case bodies, but if a body is never entered (unresolved mapping), its tail path is equally unentered.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- Este filho é um CONTRATO PARCIAL: o mapeamento estado→corpo (U13) é o gap-chave e só se resolve com os 5 bytes da jump table em `0xb321e7` (de `libil2cpp.so`, só no PC/Drive do usuário) ou com uma desassembly de programa completo que inclua `.rodata`.
- Os 5 corpos somam exatamente 5 entradas para os estados 0..4 — a contagem bate, mas a atribuição de qual corpo é qual estado NÃO foi inferida a partir disso.
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
## Fix-up lote 4 — file_offset (2026-12-12)

- `methods.move.file_offset` corrigido em `result.json`: `0x1cace64` → `0x1ce8e64`.
- Censo próprio do filho (`out/recon/t026-flow-census/0200036d.json`, main) tem **0 metadata_targets** em `flow.calls` (18 calls, todas com lista vazia) e o registro `method` não contém `file_offset` — sem pin próprio.
- Valor derivado do delta **0x4000** estabelecido no lote 4: vaddr `0x1cece64` − `0x4000` = `0x1ce8e64`.
- O valor anterior `0x1cace64` usava delta `0x40000` (`0x1cece64` − `0x40000`) sem nenhuma fonte no censo.
- Status inalterado: accept-partial (pending, U13 jump table).
