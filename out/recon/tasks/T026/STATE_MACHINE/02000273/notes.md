# Notas — T026/STATE_MACHINE/02000273 (sub-lote 15 do lote 4, T026)

Máquina: `<DownloadAudioClipAndSave>d__59`, typedef 625, token `0x02000273`,
dono `PazuCore.Utils`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (288 bytes, SHA `f1cce16969039a742497266898dcbb17904050f622b03a3bba81ec54d46f47e4`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **72/72 endereços alcançáveis, 12/12 calls, arestas taken idênticas (5/5)** ao `census.json` (SHA `4675f994908d549a43829d8e4f87d4ba7b52248bc097457c4ffc1eb2b0ca5da8`), mais 1 RET em `0x1cbe29c`. Janela `0x1cbe184..0x1cbe2a4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T3** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cbe1cc`, `w0` pré-ajustado para 0 (`false`) em `0x1cbe1d0`, `cmp #1` → estado 1 (`0x1cbe288`), `cbnz -> 0x1cbe290` (qualquer outro estado → `false`). Guarda lazy-init de 3 classes antes do despacho (`0x1cbe1a8-0x1cbe1c0`).

   - Estado 0 (`0x1cbe1e0`): `state=-1`; aloca o closure `<>c__DisplayClass59_0` (`0x1cbe1f4`, `Object..ctor` em `0x1cbe200`) e guarda `name` (+0x20) em closure+0x10 e `assign` (+0x28) em closure+0x18; aloca o delegate `Action<AudioClip, Byte[]>` (`0x1cbe238`) e o constrói com o helper `0x2889574` (`0x1cbe254`: alvo = closure, método = `b__0`); chama `PazuCore.Utils.DownloadAudioClip(url, delegate, onFailure)` em `0x1cbe268`; o `IEnumerator` interno vai para `Current` (+0x18); `state=1`; `return true`.

   - Estado 1 (`0x1cbe288`): `state=-1`; `return false` (o `w0=0` pré-ajustado). O `IEnumerator` interno em `Current` nunca é avançado, observado ou descartado por esta máquina.

   - Sumidouro: 1 `cbz` (`0x1cbe204`) → `BL 0x1b88980` em `0x1cbe2a0` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 192–206). Esta máquina não tem `<>m__Finally1` (sem try/finally na classe .cs).
3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__59` nas linhas 170–208 (6 campos: `name` +0x20, `assign` +0x28, `url` +0x30, `onFailure` +0x38), display class `<>c__DisplayClass59_0` nas linhas 92–101 (`name` +0x10, `assign` +0x18, `b__0` linha 99), factory `DownloadAudioClipAndSave` nas linhas 695–696 com `[IteratorStateMachine]`.
4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 72 instr. (censo), 288 B, arestas, 12 calls (censo) | `census.json` + `census.bin` | `4675f994…` / `f1cce169…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `dffafdf3…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `de7e1a8a…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025 | `batch-04/tasks_base.json` (rev 2124, cópia local verificada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | `bf0d4777…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — exact semantics on the null path in this machine.

- **U2** — Unidentified no-metadata call target (delegate-constructor helper 0x2889574) plus the identities of the 3 classes initialized by 0x1b886e8.

- **U3** — Unity scheduler semantics of the `yield return <IEnumerator>` (nested coroutine) and StartCoroutine — no measured frame duration; resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.

- **U4** — Bodies of the managed callees (PazuCore.Utils.DownloadAudioClip, <DownloadAudioClipAndSave>b__0, the assign/onFailure delegate targets) — in particular what b__0 does with the clip/bytes (presumably saves the clip to disk, NOT proven) and whether the inner enumerator completes before this machine's state-1 return.

- **U5** — Full exception regions and complete method bodies for all methods of this machine (only MoveNext was measured, and only inside its inspection window).

- **U6** — Helper internals: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier) and 0x1b88970 (allocation).

- **U7** — Dispose effect, StopCoroutine, host destruction, pause/timescale and cancellation dispatch — external to this machine. Unlike the pilot children, Dispose CANNOT be claimed to be a single RET here. The inner IEnumerator in Current is never advanced or disposed by this machine; whether Unity disposes it on stop/completion is unknown.

- **U8** — Internal structure of the factory, .ctor, Dispose, get_Current and Reset beyond the .cs stubs; in particular whether the factory passes state 0, what get_Current returns, whether Reset throws, and how the coroutine is started (StartCoroutine call site, host-null behavior).

- **U9** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker, 'Parent prerequisite not accepted'); T025 is partial (parent acceptance blocker, same reason); T022/T023 were not examined in this run. No required dependency is hidden or fabricated: whatever T022–T025 certify (helpers, generics, scheduler contracts) is outside this recut.

- **U10** — Static identities: the class pointers and the method pointer in the static slots are identified by shape/context only; the delegate-constructor helper 0x2889574's exact identity is unrecovered.

- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- **Factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
